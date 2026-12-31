"""Run after hdkModuleCoverage and hdkRepositoryCoverage from a clean checkout."""
import json
from pathlib import Path
from xml.etree import ElementTree

reports = Path("build/reports/hdk-coverage")
snapshot = json.loads((reports / "class-input-snapshot.json").read_bytes())


def instructions(path):
    root = ElementTree.parse(path)
    counts = {}
    for node in root.iter("class"):
        name = node.attrib["name"] + ".class"
        if name in counts:
            raise ValueError(f"duplicate {name} in {path}")
        counter = node.find("counter[@type='INSTRUCTION']")
        if counter is None and not len(node):
            counts[name] = 0
            continue
        counts[name] = sum(int(counter.attrib[key]) for key in ("covered", "missed"))
    return counts


combined = {}
for module in snapshot["modules"]:
    owned = {item["class_id"] for item in module["classes"]}
    if not owned:
        continue
    xml = Path(module["project_directory"]) / reports / "hdkModuleCoverage.xml"
    counts = instructions(xml)
    if counts.keys() - owned or counts.keys() & combined.keys():
        raise ValueError(f"foreign or duplicate class in {xml}")
    combined.update(counts)

repo = instructions(reports / "repository.xml")
for short in ("OutcomeKt", "FunctionalCatchingKt"):
    if not repo.get(f"com/chimali/core/common/result/{short}.class"):
        raise ValueError(f"missing inline regression case {short}")
if combined != repo:
    raise ValueError([(k, combined.get(k), repo.get(k)) for k in combined.keys() | repo.keys()
                      if combined.get(k) != repo.get(k)])
print(f"Matched {len(repo)} classes and {sum(repo.values())} instructions")

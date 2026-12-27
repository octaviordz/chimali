import csv,hashlib,json,pathlib,subprocess,sys,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).resolve().parent; r=Path(sys.argv[1]); d=json.loads((p/"candidate-equivalence.json").read_text());
def g(*a):return subprocess.check_output(["git","-C",str(r),*a])
def h(b):return hashlib.sha256(b).hexdigest()
for k in ("current_candidate","prior_execution_candidate"):
 c=d[k]["commit"]; assert g("rev-parse",c).decode().strip()==c and g("rev-parse",f"{c}^{{tree}}").decode().strip()==d[k]["tree"]
assert subprocess.call(["git","-C",str(r),"merge-base","--is-ancestor",d["prior_execution_candidate"]["commit"],d["current_candidate"]["commit"]])==0
for x in d["source_bindings"]:
 c=d["current_candidate"]["commit"];q=d["prior_execution_candidate"]["commit"];rel=x["repository_path"];assert g("rev-parse",f"{c}:{rel}").decode().strip()==g("rev-parse",f"{q}:{rel}").decode().strip()==x["candidate_git_blob"]==x["prior_candidate_git_blob"];b=g("show",f"{c}:{rel}");assert h(b)==x["sha256"] and b==(p/x["snapshot"]).read_bytes()
changed=g("diff","--name-only",f'{d["prior_execution_candidate"]["commit"]}..{d["current_candidate"]["commit"]}',"--","*.gradle","*.gradle.kts","gradle.properties","gradle-wrapper.properties","libs.versions.toml","gradle/**","buildSrc/**","build-logic/**").decode().splitlines();assert changed==d["gradle_build_configuration_diff_paths"]==[]
x=ET.parse(p/d["prior_report"]).getroot();assert (x.get("tests"),x.get("failures"),x.get("errors"),x.get("skipped"))==("3","0","0","0") and h((p/d["prior_report"]).read_bytes())==d["prior_report_sha256"]
with (p/"review-response-template.csv").open(newline="",encoding="utf-8") as f:
 q=list(csv.DictReader(f));assert len(q)==1 and q[0]["register"]=="T181" and q[0]["review_item_id"]==d["row_id"] and q[0]["candidate_commit"]==d["current_candidate"]["commit"]
for line in (p/"SHA256SUMS.txt").read_text().splitlines():a,n=line.split("  ",1);assert h((p/n).read_bytes())==a,n
with zipfile.ZipFile(p.parent/(p.name+".zip")) as z:
 assert z.testzip() is None; names={n for n in z.namelist() if not n.endswith("/")};expect={str(x.relative_to(p)).replace("\\","/") for x in p.rglob("*") if x.is_file()};assert names==expect;assert all(z.read(n)==(p/n).read_bytes() for n in names)
print("PASS: exact trees, five source blobs/bytes, no tracked Gradle config delta, prior report, response row, manifest and ZIP CRC/members")

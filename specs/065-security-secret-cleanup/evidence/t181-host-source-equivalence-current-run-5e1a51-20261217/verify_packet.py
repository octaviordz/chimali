import csv,hashlib,json,pathlib,subprocess,sys,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).resolve().parent;r=Path(sys.argv[1]);run=json.loads((p/"run-record.json").read_text());c=run["candidate_commit"];t=run["candidate_tree"]
def g(*a):return subprocess.check_output(["git","-C",str(r),*a])
def h(b):return hashlib.sha256(b).hexdigest()
assert g("rev-parse",c).decode().strip()==c and g("rev-parse",f"{c}^{{tree}}").decode().strip()==t
for fn in ("source-bindings.json","build-input-bindings.json"):
 for x in json.loads((p/fn).read_text()):
  q=x["path"];assert g("rev-parse",f"{c}:{q}").decode().strip()==x["git_blob"];b=g("show",f"{c}:{q}");assert h(b)==x["sha256"] and b==(p/x["snapshot"]).read_bytes() and (r/q).read_bytes()==b,q
for x in run["reports"]:
 q=ET.parse(p/x["report"]).getroot();assert {k:int(q.get(k,"0")) for k in ("tests","failures","errors","skipped")}==x["counts"];assert h((p/x["report"]).read_bytes())==x["sha256"];assert [z.get("name") for z in q.findall(".//testcase")]==x["tests"]
assert sum(x["counts"]["tests"] for x in run["reports"])==7 and all(x["counts"]["failures"]==x["counts"]["errors"]==x["counts"]["skipped"]==0 for x in run["reports"])
log=(p/"gradle-console.log").read_text(encoding="utf-8-sig",errors="replace");assert "BUILD SUCCESSFUL" in log and "56 actionable tasks: 56 executed" in log
with (p/"review-response-template.csv").open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f));assert len(rows)==3 and len({x["review_item_id"] for x in rows})==3 and all(x["candidate_commit"]==c and x["candidate_tree"]==t for x in rows)
for line in (p/"SHA256SUMS.txt").read_text().splitlines():a,n=line.split("  ",1);assert h((p/n).read_bytes())==a,n
with zipfile.ZipFile(p.parent/(p.name+".zip")) as z:
 assert z.testzip() is None;names={n for n in z.namelist() if not n.endswith("/")};expect={str(x.relative_to(p)).replace("\\","/") for x in p.rglob("*") if x.is_file()};assert names==expect and all(z.read(n)==(p/n).read_bytes() for n in names)
print("PASS: candidate/tree, source and build-input Git blobs and bytes, 7/7 host tests, console, response IDs, manifest and ZIP CRC/members")

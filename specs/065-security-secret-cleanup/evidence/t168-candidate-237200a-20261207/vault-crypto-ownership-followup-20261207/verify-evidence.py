from __future__ import annotations
import hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent;ROOT=HERE.parents[4]
COMMIT="237200aa3f4e05c346e8cb3f4be27aaff600b07a";TREE="a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6"
def sha(p:pathlib.Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args:str)->bytes:return subprocess.check_output(["git","-C",str(ROOT),*args],stderr=subprocess.DEVNULL)
def main()->int:
 m=json.loads((HERE/"evidence-manifest.json").read_text(encoding="utf-8"))
 if git("rev-parse",f"{COMMIT}^{{tree}}").decode().strip()!=TREE:raise ValueError("candidate tree mismatch")
 if (m.get("candidateCommit"),m.get("candidateTree"),m.get("canonicalCaptureRun"))!=(COMMIT,TREE,"8910af3d-9b5a-425b-8361-8f276f6748b6"):raise ValueError("manifest identity mismatch")
 for s in m["sourceBindings"]:
  blob=git("show",f"{COMMIT}:{s['path']}")
  if hashlib.sha256(blob).hexdigest()!=s["sha256"] or sha(HERE/s["artifact"])!=s["sha256"]:raise ValueError(f"source hash mismatch: {s['path']}")
 total=0
 for r in m["reports"]:
  p=HERE/r["path"];x=ET.parse(p).getroot()
  if sha(p)!=r["sha256"] or (x.get("tests"),x.get("failures"),x.get("errors"),x.get("skipped"))!=(str(r["tests"]),"0","0","0"):raise ValueError(f"JUnit hash/counters mismatch: {r['path']}")
  if [c.get("name") for c in x.findall("testcase")]!=r["cases"]:raise ValueError(f"JUnit testcase list mismatch: {r['path']}")
  total+=int(r["tests"])
 if total!=18 or total!=m.get("totalTests"):raise ValueError("expected 18 passing tests")
 listed={}
 for line in (HERE/"SHA256SUMS.txt").read_text(encoding="ascii").splitlines():d,n=line.split("  ",1);listed[n]=d
 actual={p.name for p in HERE.iterdir() if p.is_file() and p.name!="SHA256SUMS.txt"}
 if set(listed)!=actual:raise ValueError("checksum file set mismatch")
 for n,d in listed.items():
  if sha(HERE/n)!=d:raise ValueError(f"checksum mismatch: {n}")
 print("PASS: exact candidate source/resource bindings and 18/18 host tests verified; supplemental limits retained; reviewer dispositions unchanged.")
 return 0
if __name__=="__main__":
 try:sys.exit(main())
 except (OSError,ValueError,KeyError,json.JSONDecodeError,subprocess.CalledProcessError) as e:print(f"ERROR: {e}",file=sys.stderr);sys.exit(1)

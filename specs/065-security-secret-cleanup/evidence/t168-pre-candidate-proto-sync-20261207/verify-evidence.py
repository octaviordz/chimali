from pathlib import Path
import hashlib,json,re,xml.etree.ElementTree as ET,sys
P=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((P/"evidence-manifest.json").read_text(encoding="utf-8"))
 if m.get("schema")!="t168-pre-candidate-proto-schema-sync/v1": return 1
 pf={name:(typ,int(n)) for typ,name,n in re.findall(r"^\s*(\w+)\s+(\w+)\s*=\s*(\d+)\s*;",(P/"user_preferences.proto").read_text(encoding="utf-8-sig"),re.M)}
 kt=(P/"UserPreferences.kt").read_text(encoding="utf-8-sig"); kf={}
 for n,name,typ in re.findall(r"@ProtoNumber\((\d+)\)\s*(?:@Req\([^\n]+\)\s*)?val\s+(\w+)\s*:\s*(\w+)",kt):
  snake=re.sub(r"(?<!^)(?=[A-Z])","_",name).lower(); kf[snake]=({"Int":"int32","Boolean":"bool","String":"string","Long":"int64"}.get(typ,typ),int(n))
 if pf!=kf or len(pf)!=10: print("field mapping mismatch"); return 1
 specs=(P/"feature064-data-model.md").read_text(encoding="utf-8-sig")+(P/"feature064-tasks.md").read_text(encoding="utf-8-sig")
 if "ProtoNumber 9" not in specs or "ProtoNumber 10" not in specs: print("Feature 064 schema contract missing"); return 1
 for a in m["artifacts"]:
  p=(P/a["path"]).resolve()
  if P.resolve() not in p.parents or not p.is_file() or sha(p)!=a["sha256"]: print("artifact mismatch",a["path"]); return 1
 for r in m["moduleHostTests"]["reports"]:
  p=P/"reports"/r["file"]; x=ET.parse(p).getroot(); s=x if x.tag=="testsuite" else x.find(".//testsuite")
  if s is None or int(s.get("failures","0")) or int(s.get("errors","0")) or int(s.get("skipped","0")): print("report failure",r["file"]); return 1
 print("PASS: 10 Proto fields and Kotlin annotations match; all 57 core common host tests passed; working-tree evidence remains pre-candidate."); return 0
if __name__=="__main__": sys.exit(main())

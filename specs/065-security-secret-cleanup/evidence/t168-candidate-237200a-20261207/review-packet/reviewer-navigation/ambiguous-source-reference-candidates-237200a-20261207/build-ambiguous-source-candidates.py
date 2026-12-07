from __future__ import annotations
import argparse,csv,hashlib,importlib.util,json,pathlib,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
PACKET=HERE.parents[1]
REF=PACKET/"reviewer-navigation"/"source-reference-candidates-237200a-20261207"/"build-source-reference-candidates.py"
spec=importlib.util.spec_from_file_location("source_ref",REF); sr=importlib.util.module_from_spec(spec);sys.modules[spec.name]=sr;spec.loader.exec_module(sr)
COMMIT=sr.COMMIT;TREE=sr.TREE;RUN=sr.RUN_ID
NAME="ambiguous-source-reference-candidates.csv"
FIELDS=["usage_id","candidate_source_path","candidate_source_sha256","source_declared_identifiers","canonical_usage_symbol","candidate_test_source_path","candidate_test_source_sha256","matched_identifiers","suite_name","suite_identity","report_path","report_sha256","tests","executed","successful","failures","errors","skipped","test_case_names","attribution_basis","coverage_claim"]
REVIEW_FIELDS=sr.REVIEW_FIELDS
def sha(b):return hashlib.sha256(b).hexdigest()
def readcsv(p):
 with p.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def expected():
 if sr.git("rev-parse",f"{COMMIT}^{{tree}}").decode().strip()!=TREE:raise ValueError("candidate tree mismatch")
 template=readcsv(PACKET/"t168-independent-review-response-template.csv")
 if len(template)!=348 or any(any(r.get(k,"").strip() for k in REVIEW_FIELDS) for r in template):raise ValueError("review template changed or reviewer fields filled")
 queue=readcsv(PACKET/"reviewer-navigation"/"source-reference-candidates-237200a-20261207"/"unmapped-zero-suite-review-queue.csv")
 ambiguous={r["usage_id"]:r for r in queue if r["reason_code"]=="multiple-unique-captured-test-source-matches"}
 if not ambiguous:raise ValueError("no ambiguous source-reference queue rows")
 manifest=json.loads((PACKET/"candidate-run"/"manifest.json").read_text(encoding="utf-8-sig"))
 suites={x["suite_name"]:x for x in manifest["suites"]}; artifacts={x["path"]:x["sha256"] for x in manifest["artifacts"]}
 sources=sr.suite_sources()
 out=[]
 for uid,u in sorted(ambiguous.items()):
  source_bytes=sr.git_blob(u["candidate_source_path"])
  if sr.sha(source_bytes)!=u["candidate_source_sha256"]:raise ValueError("candidate source hash mismatch: "+uid)
  source=source_bytes.decode("utf-8","replace")
  types=set(sr.TYPE_DECLARATION.findall(source));members=set(sr.MEMBER_DECLARATION.findall(source));decl=sorted(types|members)
  relevant=set(decl)&set(sr.IDENTIFIER.findall(u.get("canonical_usage_symbol","")))
  matches=[]
  for fq,items in sources.items():
   test_path,test_bytes=items[0];text=test_bytes.decode("utf-8","replace")
   found=sorted(n for n in relevant if sr.re.search(rf"\b{sr.re.escape(n)}\b",text))
   anchor=any((n in types or (n in members and n[:1].isupper())) and sr.re.search(rf"\b{sr.re.escape(n)}\b",text) for n in relevant)
   if found and (anchor or test_path==u["candidate_source_path"]):matches.append((fq,test_path,test_bytes,found))
  if len(matches)<2:raise ValueError(f"ambiguous row no longer has multiple matches: {uid}")
  for fq,test_path,test_bytes,found in matches:
   suite=suites[fq];rel="reports/tests/"+str(suite["suite_identity"]).split("|",1)[0];rh=artifacts.get(rel);report=PACKET/"candidate-run"/rel
   if not rh or not report.is_file() or sha(report.read_bytes())!=rh:raise ValueError("report hash mismatch: "+rel)
   xml=ET.parse(report).getroot();cases=[c for c in xml.iter("testcase") if c.get("classname")==fq]
   counts={"tests":len(cases),"failures":sum(c.find("failure") is not None for c in cases),"errors":sum(c.find("error") is not None for c in cases),"skipped":sum(c.find("skipped") is not None for c in cases)}
   if any(counts[k]!=int(suite[k]) for k in counts):raise ValueError("report counters differ: "+fq)
   out.append({"usage_id":uid,"candidate_source_path":u["candidate_source_path"],"candidate_source_sha256":u["candidate_source_sha256"],"source_declared_identifiers":json.dumps(decl,separators=(",",":")),"canonical_usage_symbol":u["canonical_usage_symbol"],"candidate_test_source_path":test_path,"candidate_test_source_sha256":sha(test_bytes),"matched_identifiers":json.dumps(found,separators=(",",":")),"suite_name":fq,"suite_identity":suite["suite_identity"],"report_path":"candidate-run/"+rel,"report_sha256":rh,"tests":str(suite["tests"]),"executed":str(suite["executed"]),"successful":str(suite["successful"]),"failures":str(suite["failures"]),"errors":str(suite["errors"]),"skipped":str(suite["skipped"]),"test_case_names":json.dumps([f"{fq}#{c.get('name','')}" for c in cases],ensure_ascii=False,separators=(",",":")),"attribution_basis":"Ambiguous exact-candidate source/test identifier co-occurrence; requires assertion-level reviewer inspection.","coverage_claim":"None; navigation only."})
 out.sort(key=lambda x:(x["usage_id"],x["suite_name"]))
 return out,ambiguous
def seal():
 names=["README.md","reviewer-reassessment-request.md",pathlib.Path(__file__).name,NAME,"evidence-manifest.json"]
 (HERE/"SHA256SUMS.txt").write_text("\n".join(f'{sha((HERE/n).read_bytes())}  {n}' for n in names)+"\n",encoding="ascii")
def run(refresh):
 rows,amb=expected();csvp=HERE/NAME
 if refresh:
  with csvp.open("w",encoding="utf-8",newline="") as f:w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator="\n");w.writeheader();w.writerows(rows)
 elif readcsv(csvp)!=rows:raise ValueError("ambiguous source/report map differs from exact-candidate recomputation")
 m={"candidate_commit":COMMIT,"candidate_tree":TREE,"capture_run_id":RUN,"ambiguous_usage_rows":len(amb),"candidate_suite_source_pairs":len(rows),"distinct_captured_suites":len({r["suite_name"] for r in rows}),"csv_file":NAME,"csv_sha256":sha(csvp.read_bytes()),"reviewer_dispositions_added":0,"coverage_claims_added":0}
 mp=HERE/"evidence-manifest.json"
 if refresh:mp.write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8")
 elif json.loads(mp.read_text(encoding="utf-8"))!=m:raise ValueError("metadata mismatch")
 readme=f"""# Ambiguous source-reference candidates — 237200aa

This aid expands {len(amb)} zero-suite rows that had multiple captured test-source matches. It lists {len(rows)} candidate row/test-source/report pairs across {len({r["suite_name"] for r in rows})} suites, bound to candidate {COMMIT}, tree {TREE}, and capture {RUN}.

The links are ambiguous navigation leads. Source/test/report hashes and JUnit counters are verified, but identifier co-occurrence does not prove that the test asserts the row's security behavior. No coverage claims or reviewer dispositions are added. Inspect each source and testcase and retain Unresolved where evidence does not directly apply.
"""
 request=f"""# Reviewer reassessment request

Review all {len(amb)} usage rows in {NAME} as part of the original 348-row independent review. Inspect every proposed source/test/report pair. The aid makes no coverage claim or disposition. Candidate {COMMIT} / tree {TREE}; capture {RUN}.
"""
 for name,content in [("README.md",readme),("reviewer-reassessment-request.md",request)]:
  f=HERE/name
  if refresh:f.write_text(content,encoding="utf-8")
  elif f.read_text(encoding="utf-8")!=content:raise ValueError(name+" differs")
 if refresh:seal()
 checks={line.split("  ",1)[1]:line.split("  ",1)[0] for line in (HERE/"SHA256SUMS.txt").read_text(encoding="ascii").splitlines()}
 if set(checks)!={x.name for x in HERE.iterdir() if x.is_file() and x.name!="SHA256SUMS.txt"}:raise ValueError("checksum set mismatch")
 for name,d in checks.items():
  if sha((HERE/name).read_bytes())!=d:raise ValueError("checksum mismatch: "+name)
 print(f"PASS candidate={COMMIT[:8]} ambiguous_rows={len(amb)} pairs={len(rows)} suites={len({r['suite_name'] for r in rows})}; no coverage claims or dispositions")
if __name__=="__main__":
 a=argparse.ArgumentParser();a.add_argument("--refresh",action="store_true");args=a.parse_args()
 try:run(args.refresh)
 except Exception as e:print("ERROR:",e,file=sys.stderr);sys.exit(1)

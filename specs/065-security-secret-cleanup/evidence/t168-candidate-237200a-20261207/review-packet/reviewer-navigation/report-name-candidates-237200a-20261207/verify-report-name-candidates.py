#!/usr/bin/env python3
"""Build/verify report-presence candidates for exact T168 candidate d16d1526."""
from __future__ import annotations
import argparse,csv,hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
EVIDENCE=HERE
ROOT=pathlib.Path(r'D:\temp\chimali-sec065-remediation-ebbfcd')
PACKET=HERE.parents[1]
COMMIT='237200aa3f4e05c346e8cb3f4be27aaff600b07a'
TREE='a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6'
RUN='8910af3d-9b5a-425b-8361-8f276f6748b6'
CSV_NAME='candidate-junit-report-name-candidates.csv'
MANIFEST_NAME='evidence-manifest.json'
SUMS_NAME='SHA256SUMS.txt'
FIELDS=['usage_id','candidate_source_path','candidate_source_sha256','candidate_suite_name','suite_identity','report_path','report_sha256','tests','executed','successful','failed','failures','errors','skipped','test_case_names','attribution_basis','coverage_claim']
def sha(data:bytes)->str:return hashlib.sha256(data).hexdigest()
def git(*args:str)->bytes:return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.DEVNULL)
def read_csv(path:pathlib.Path)->list[dict[str,str]]:
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def expected()->tuple[list[dict[str,str]],dict[str,object]]:
 if git('rev-parse',f'{COMMIT}^{{tree}}').decode().strip()!=TREE:raise ValueError('candidate tree identity mismatch')
 run=json.loads((PACKET/'candidate-run/manifest.json').read_text(encoding='utf-8'))
 if run.get('run_id')!=RUN:raise ValueError('candidate run ID mismatch')
 template_path=PACKET/'t168-independent-review-response-template.csv'; template=read_csv(template_path)
 if len(template)!=348 or any(any(r.get(c,'') for c in template[0] if c.startswith('reviewer_')) for r in template):raise ValueError('review template is not the expected blank 348-row packet')
 artifacts={x['path']:x['sha256'] for x in run['artifacts']};suite_map={}
 for suite in run['suites']:suite_map.setdefault(str(suite['suite_name']).rsplit('.',1)[-1],[]).append(suite)
 zero=[r for r in template if r.get('matching_suite_count')=='0'];out=[]
 for row in zero:
  path=row.get('candidate_source_path','');srcsha=row.get('candidate_source_sha256','')
  try: blob=git('show',f'{COMMIT}:{path}')
  except subprocess.CalledProcessError:continue
  if sha(blob)!=srcsha:continue
  stem=pathlib.PurePosixPath(path).stem; names={stem,stem+'Test',stem.removesuffix('Test')}
  candidates=[s for n in names for s in suite_map.get(n,[])]
  if len(candidates)!=1:continue
  s=candidates[0]; report='reports/tests/'+str(s['suite_identity']).split('|',1)[0]; expected_sha=artifacts.get(report); report_file=PACKET/'candidate-run'/report
  if not expected_sha or not report_file.is_file():continue
  data=report_file.read_bytes()
  if sha(data)!=expected_sha:continue
  xml=ET.fromstring(data)
  if any(xml.attrib.get(k)!=str(s.get(k)) for k in ('tests','failures','errors','skipped')):continue
  test_case_names=[f"{case.attrib.get('classname',s['suite_name'])}#{case.attrib.get('name','')}" for case in xml.iter('testcase')]
  if len(test_case_names)!=int(s['tests']):continue
  out.append({'usage_id':row['usage_id'],'candidate_source_path':path,'candidate_source_sha256':srcsha,'candidate_suite_name':s['suite_name'],'suite_identity':s['suite_identity'],'report_path':report,'report_sha256':expected_sha,'tests':str(s['tests']),'executed':str(s['executed']),'successful':str(s['successful']),'failed':str(s['failed']),'failures':str(s['failures']),'errors':str(s['errors']),'skipped':str(s['skipped']),'test_case_names':json.dumps(test_case_names,ensure_ascii=False,separators=(',',':')),'attribution_basis':'candidate source basename matches one unique captured suite class; report digest and XML counters verified','coverage_claim':'None; independent reviewer must inspect test source/report and judge relevance and scope'})
 out.sort(key=lambda r:(r['usage_id'],r['candidate_suite_name']))
 meta={'candidate_commit':COMMIT,'candidate_tree':TREE,'capture_run_id':RUN,'artifact_type':'reviewer report-presence crosswalk; no coverage conclusion','template_sha256':sha(template_path.read_bytes()),'review_template_rows':len(template),'zero_suite_rows':len(zero),'rows':len(out),'unmatched_zero_suite_rows':len(zero)-len(out),'limitations':['Basename association is only a candidate source-to-suite link.','Report presence and counters do not prove the full security assertion.','Reviewer-owned fields remain blank and unchanged.'],'artifacts':{}}
 return out,meta
def build(refresh:bool)->None:
 rows,meta=expected();csvpath=HERE/CSV_NAME
 if refresh:
  with csvpath.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n');w.writeheader();w.writerows(rows)
 else:
  actual=read_csv(csvpath)
  if actual!=rows:raise ValueError('crosswalk differs from regenerated exact-candidate results')
 request=HERE/'reviewer-reassessment-request.md';meta['artifacts']={CSV_NAME:sha(csvpath.read_bytes()),'reviewer-reassessment-request.md':sha(request.read_bytes())}
 manifest=HERE/MANIFEST_NAME
 if refresh:manifest.write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
 elif json.loads(manifest.read_text(encoding='utf-8'))!=meta:raise ValueError('crosswalk manifest differs from regenerated identity/counts/digests')
 sums=HERE/SUMS_NAME
 if refresh:
  names=['README.md','reviewer-reassessment-request.md',pathlib.Path(__file__).name,CSV_NAME,MANIFEST_NAME]
  sums.write_text('\n'.join(f'{sha((HERE/n).read_bytes())}  {n}' for n in names)+'\n',encoding='ascii')
 listed={}
 for line in sums.read_text(encoding='ascii').splitlines():
  d,n=line.split('  ',1); listed[n]=d
 expected_names={'README.md','reviewer-reassessment-request.md',pathlib.Path(__file__).name,CSV_NAME,MANIFEST_NAME}
 if set(listed)!=expected_names:raise ValueError('checksum list does not cover exact artifact set')
 for n,d in listed.items():
  if sha((HERE/n).read_bytes())!=d:raise ValueError(f'checksum mismatch: {n}')
 print(f'candidate={COMMIT[:8]} run={RUN} rows={len(rows)} report_hashes_verified={len(rows)} zero_suite_rows={meta["zero_suite_rows"]} reviewer_fields_changed=0')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--refresh',action='store_true');args=a.parse_args()
 try:build(args.refresh)
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,ET.ParseError,json.JSONDecodeError) as e:print(f'ERROR: {e}',file=sys.stderr);raise SystemExit(1)

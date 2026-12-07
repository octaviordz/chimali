from __future__ import annotations
import csv,hashlib,json,pathlib,subprocess,sys
BASE=pathlib.Path(__file__).resolve().parent
PACKET=BASE.parent/'review-packet'
EXPECTED_COMMIT='237200aa3f4e05c346e8cb3f4be27aaff600b07a'
EXPECTED_TREE='a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6'
EXPECTED_RUN='8910af3d-9b5a-425b-8361-8f276f6748b6'
def sha(p:pathlib.Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def check_sums(folder:pathlib.Path)->None:
 listed={}
 for line in (folder/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
  d,n=line.split('  ',1); listed[n]=d
 expected={p.name for p in folder.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'}
 if set(listed)!=expected:raise ValueError(f'{folder.name}: checksum set mismatch')
 for n,d in listed.items():
  if sha(folder/n)!=d:raise ValueError(f'{folder.name}: checksum mismatch: {n}')
def verify_root_sums()->None:
 listed={}
 for line in (BASE/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
  d,n=line.split('  ',1); listed[n]=d
 expected={p.relative_to(BASE).as_posix() for p in BASE.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
 if set(listed)!=expected:raise ValueError('bundle checksum set mismatch')
 for n,d in listed.items():
  if sha(BASE/n)!=d:raise ValueError(f'bundle checksum mismatch: {n}')
def main()->int:
 verify_root_sums()
 template=PACKET/'t168-independent-review-response-template.csv'
 template_sha=sha(template)
 for name,csv_name,expected_rows in [
  ('report-name-candidates-237200a-20261207','candidate-junit-report-name-candidates.csv',54),
  ('source-reference-candidates-237200a-20261207','candidate-source-reference-candidates.csv',48)]:
  folder=BASE/name; meta=json.loads((folder/'evidence-manifest.json').read_text(encoding='utf-8'))
  if (meta.get('candidate_commit'),meta.get('candidate_tree'),meta.get('capture_run_id'))!=(EXPECTED_COMMIT,EXPECTED_TREE,EXPECTED_RUN):raise ValueError(f'{name}: candidate identity mismatch')
  if meta.get('template_sha256')!=template_sha:raise ValueError(f'{name}: stale template digest')
  rows=list(csv.DictReader((folder/csv_name).open(encoding='utf-8-sig',newline='')))
  if len(rows)!=expected_rows:raise ValueError(f'{name}: unexpected row count')
  claims={r.get('coverage_claim','') for r in rows}
  if len(claims)!=1 or not next(iter(claims)).startswith('None;'):raise ValueError(f'{name}: unexpected coverage claim')
  check_sums(folder)
 report=BASE/'report-name-candidates-237200a-20261207'; source=BASE/'source-reference-candidates-237200a-20261207'
 source_meta=json.loads((source/'evidence-manifest.json').read_text(encoding='utf-8'))
 report_hash=sha(report/'candidate-junit-report-name-candidates.csv')
 if source_meta.get('prior_filename_crosswalk_sha256')!=report_hash:raise ValueError('source-reference aid is not bound to corrected report-name aid')
 if source_meta.get('reviewer_fields_changed')!=0:raise ValueError('reviewer fields were changed')
 subprocess.run([sys.executable,str(report/'verify-report-name-candidates.py')],check=True,cwd=BASE)
 subprocess.run([sys.executable,str(source/'build-source-reference-candidates.py')],check=True,cwd=BASE)
 print('PASS: candidate/run/template identities, 54 + 48 navigation rows, 165-row unmapped queue, and both regenerated verifiers verified; no coverage or reviewer disposition inferred.')
 return 0
if __name__=='__main__':
 try:sys.exit(main())
 except (OSError,ValueError,KeyError,json.JSONDecodeError,subprocess.CalledProcessError) as e:print(f'ERROR: {e}',file=sys.stderr);sys.exit(1)

#!/usr/bin/env python3
"""Verify the preserved T260 clean-compile reviewer response and candidate packet."""
import csv, hashlib, pathlib, subprocess, sys
root=pathlib.Path(__file__).resolve().parent
repo=pathlib.Path(sys.argv[1]).resolve()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
errors=[]
for line in (root/'incoming-SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip(): continue
    expected,name=line.split('  ',1)
    if not (root/name).is_file() or sha(root/name)!=expected: errors.append('incoming manifest: '+name)
with (root/'review-response.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
if len(rows)!=1: errors.append(f'expected one review row, got {len(rows)}')
else:
    row=rows[0]
    expected={'task':'T260','scope':'clean compile provenance','candidate_commit':'d882912acb6f17c1087a077d70295b99257259bc','candidate_tree':'f11f6c41f553c0c8b466cca0477d0a065eac9ad8','disposition':'Accepted with limitations'}
    for key,val in expected.items():
        if row.get(key)!=val: errors.append(f'CSV {key} mismatch')
    for key in ('reviewer','role','review_date','independence_statement','rationale','limitations','remaining_evidence','evidence_references'):
        if not (row.get(key) or '').strip(): errors.append(f'CSV empty {key}')
commit=subprocess.check_output(['git','-C',str(repo),'rev-parse','d882912acb6f17c1087a077d70295b99257259bc'],text=True).strip()
tree=subprocess.check_output(['git','-C',str(repo),'rev-parse','d882912acb6f17c1087a077d70295b99257259bc^{tree}'],text=True).strip()
if commit!='d882912acb6f17c1087a077d70295b99257259bc' or tree!='f11f6c41f553c0c8b466cca0477d0a065eac9ad8': errors.append('candidate Git identity mismatch')
if errors: raise SystemExit('FAIL: '+'; '.join(errors))
print('PASS: response manifest, one exact T260 clean-compile decision, reviewer fields, and candidate commit/tree')

from pathlib import Path
import csv,hashlib,sys,zipfile,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
errors=[]
def verify_manifest(root,name='SHA256SUMS.txt'):
    for line in (root/name).read_text(encoding='utf-8-sig').splitlines():
        if not line.strip(): continue
        expected,rel=line.split('  ',1); p=(root/rel).resolve()
        if root.resolve() not in p.parents or not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
            errors.append(f'{root.name}/{rel}: hash or path failure')
verify_manifest(ROOT)
# Verify complete sealed v7 nested-packet round and response ZIP CRCs.
roundroot=ROOT/'reviewer-input/v7-round'
roundcheck=__import__('subprocess').run([sys.executable,str(roundroot/'verify_review_round.py')],capture_output=True,text=True)
if roundcheck.returncode: errors.append('sealed v7 round verifier failed: '+roundcheck.stdout+roundcheck.stderr)
rzip=ROOT/'reviewer-input/T181-T188-v7-TA-20261216-r2.zip'
if hashlib.sha256(rzip.read_bytes()).hexdigest()!='ef79cb16f928643989f1dae31fd29ab77588787b659d4431e13b7e21b9da0db8': errors.append('reviewer response ZIP hash mismatch')
with zipfile.ZipFile(rzip) as rz:
    if rz.testzip(): errors.append('reviewer response ZIP CRC failure')
for line in (ROOT/'reviewer-input/SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip(): continue
    expected,rel=line.split('  ',1); name=Path(rel).name
    src=ROOT/'reviewer-response-files'/name
    if not src.exists(): src=ROOT/'reviewer-input'/name
    if not src.is_file() or hashlib.sha256(src.read_bytes()).hexdigest()!=expected: errors.append(f'reviewer response manifest mismatch: {rel}')
# Verify row IDs match each sealed packet template; normalize double-prefixed usage IDs.
responses=ROOT/'reviewer-response-files'; round_packets=ROOT/'reviewer-input/v7-round/nested-packets'
records=[]
for f in sorted(responses.glob('*-response.csv')):
    token=f.name.split('-')[0][:7]; matches=list(round_packets.glob(f'*{token}*.zip'))
    if len(matches)!=1: errors.append(f'{f.name}: sealed packet unavailable/ambiguous'); continue
    with f.open(encoding='utf-8-sig',newline='') as h: rr=list(csv.DictReader(h)); rh=list(rr[0]) if rr else []
    with zipfile.ZipFile(matches[0]) as z:
        csvs=[]
        for n in z.namelist():
            if not n.lower().endswith('.csv'): continue
            try:
                rows=list(csv.DictReader(__import__('io').StringIO(z.read(n).decode('utf-8-sig')))); hs=list(rows[0]) if rows else []
                if any(k in hs for k in ('review_row_id','review_item_id','usage_id')): csvs.append((n,rows,hs))
            except Exception: pass
        chosen=[x for x in csvs if 'review-response-template.csv' in x[0].lower()]
        if not chosen: chosen=[x for x in csvs if 'review-rows.csv' in x[0].lower()]
        if len(chosen)!=1: errors.append(f'{f.name}: row template ambiguous'); continue
        _,tr,th=chosen[0]
        tk=next(k for k in ('review_row_id','review_item_id','usage_id') if k in th)
        rk=next((k for k in ('review_item_id','review_row_id','usage_id') if k in rh),None)
        if not rk or {r[tk] for r in tr}!={r[rk] for r in rr}: errors.append(f'{f.name}: row ID mismatch')
        for r in rr:
            dual=[r[k].strip() for k in ('t181_disposition','t188_disposition') if k in r]
            if dual and (len(dual)!=2 or dual[0]!=dual[1]): errors.append(f'{f.name}: T181/T188 decisions disagree')
            for k,v in r.items():
                if k not in ('review_item_id','review_row_id','usage_id') and not str(v).strip(): errors.append(f'{f.name}: blank {k}')
            rid=next(r[k] for k in ('review_item_id','review_row_id','usage_id') if k in r)
            d=dual[0] if dual else r[next(k for k in ('reviewer_disposition','disposition') if k in r)].strip()
            if rid.startswith('U-'): rid='USAGE-'+rid
            records.append((rid,d))
from collections import Counter
if len(list(responses.glob('*-response.csv')))!=12 or len(records)!=14: errors.append(f'unexpected response file/row count: {len(list(responses.glob("*-response.csv")))}/{len(records)}')
if Counter(d for _,d in records)!={'Accepted with limitations':12,'Unresolved':2}: errors.append('review disposition tally mismatch')
# Verify source ledgers are additive and retain all prior fields/values.
base=ROOT/'reviewer-input/base-ledgers'
for old,new,key in [('t207-current-136id-ledger-r2.csv','t207-current-136id-ledger-r3.csv','review_item_id'),('t207-t181-83-row-current-view-r2.csv','t207-t181-83-row-current-view-r3.csv','review_item_id'),('t206-t188-review-tracking-r2.csv','t206-t188-review-tracking-r3.csv','review_item_id')]:
    with (base/old).open(encoding='utf-8-sig',newline='') as h: a=list(csv.DictReader(h)); af=list(a[0])
    with (ROOT/new).open(encoding='utf-8-sig',newline='') as h: b=list(csv.DictReader(h)); bf=list(b[0])
    if len(a)!=len(b) or {x[key] for x in a}!={x[key] for x in b}: errors.append(f'{new}: row membership changed')
    bm={x[key]:x for x in b}
    if any(any(bm[x[key]].get(c)!=x.get(c) for c in af) for x in a): errors.append(f'{new}: prior source columns altered')
    matched=sum(1 for x in b if x.get('v7r2_review_disposition'))
    if new.startswith('t207-current') or new.startswith('t207-t181'): expected=14
    else: expected=6
    if matched!=expected: errors.append(f'{new}: expected {expected} supplemental rows, got {matched}')
# Reissued follow-up packet and evidence.
follow=ROOT/'T181-T188-review-followup-r2-20261216.zip'
with zipfile.ZipFile(follow) as z:
    if z.testzip(): errors.append('follow-up ZIP CRC failure')
    entries={n:z.read(n) for n in z.namelist()}
    if not any(n.endswith('README.md') for n in entries): errors.append('follow-up README missing')
if errors:
    print('FAIL\n'+'\n'.join(errors)); sys.exit(1)
print('PASS: sealed v7 round, revised response ZIP/manifest; 14 exact rows (12 accepted/2 unresolved); 136/83/96-row additive trackers; follow-up ZIP integrity')

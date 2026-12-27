from pathlib import Path
import csv, hashlib, re, sys, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
errors=[]
for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
    expected,rel=line.split('  ',1)
    path=root/rel
    if not path.is_file(): errors.append(f'missing: {rel}'); continue
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected: errors.append(f'hash mismatch: {rel}')
with (root/'source-bindings.csv').open(encoding='utf-8-sig',newline='') as f:
    for row in csv.DictReader(f):
        p=root/'inputs'/Path(row['path']).name
        if not p.is_file(): errors.append(f'missing source input: {row["path"]}'); continue
        if hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:
            errors.append(f'source SHA mismatch: {row["path"]}')
xml=ET.parse(root/'test-result.xml').getroot()
if (xml.get('tests'),xml.get('failures'),xml.get('errors'),xml.get('skipped'))!=('1','0','0','0'):
    errors.append('JUnit result is not 1 pass / 0 fail / 0 error / 0 skip')
allowed={
 'lookup_mapping': {'event','process_session','operation_cookie','lookup_trace_cookie','accepted'},
 'coroutine_resume': {'event','process_session','operation_cookie','lookup_trace_cookie','segment_cookie','thread_id','paired'},
 'coroutine_suspend': {'event','process_session','operation_cookie','lookup_trace_cookie','segment_cookie','thread_id','paired'},
 'lookup_terminal': {'event','process_session','operation_cookie','lookup_trace_cookie','outcome','valid','complete'},
}
lines=[x for x in (root/'lookup-tag-logcat.txt').read_text(encoding='utf-8-sig').splitlines() if 'ChimaliT062:' in x]
counts={k:0 for k in allowed}
for line in lines:
    fields=line.split('ChimaliT062:',1)[1].strip().split()
    event=next((v.split('=',1)[1] for v in fields if v.startswith('event=')), '')
    if event not in allowed: errors.append(f'unexpected event: {event}'); continue
    for item in fields:
        if '=' not in item: errors.append(f'not key=value: {item}'); continue
        key,_=item.split('=',1)
        if key not in allowed[event]: errors.append(f'unexpected field {key} in {event}')
    if 'process_session=synthetic-sink-privacy-probe' not in fields: errors.append('unexpected session')
    if 'operation_cookie=840199' not in fields: errors.append('unexpected operation cookie')
    counts[event]+=1
if counts!={'lookup_mapping':1,'coroutine_resume':4,'coroutine_suspend':4,'lookup_terminal':1}:
    errors.append(f'unexpected event counts: {counts}')
trace=root/'lookup-trace.pftrace'
if not trace.is_file() or trace.stat().st_size==0: errors.append('raw Perfetto trace missing or empty')
apktext=(root/'apk-hash.txt').read_text(encoding='utf-8-sig')
if not re.search(r'(?i)\b[0-9a-f]{64}\b',apktext): errors.append('APK SHA-256 missing')
if errors:
    print('FAIL'); print('\n'.join(errors)); sys.exit(1)
print(f'PASS: packet hashes, {len(list(csv.DictReader((root/"source-bindings.csv").open(encoding="utf-8-sig"))))} source inputs, JUnit, raw trace, APK digest and {len(lines)} sink records ({counts})')

from pathlib import Path
import csv,hashlib,re,sys,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent; errors=[]
for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
    digest,rel=line.split('  ',1); f=root/rel
    if not f.is_file(): errors.append(f'missing {rel}'); continue
    if hashlib.sha256(f.read_bytes()).hexdigest()!=digest: errors.append(f'hash mismatch {rel}')
rows=list(csv.DictReader((root/'source-bindings.csv').open(encoding='utf-8-sig',newline='')))
for row in rows:
    f=root/'inputs'/Path(row['path']).name
    if not f.is_file(): errors.append(f'missing source {row["path"]}'); continue
    if hashlib.sha256(f.read_bytes()).hexdigest()!=row['sha256']: errors.append(f'source hash mismatch {row["path"]}')
x=ET.parse(root/'test-result.xml').getroot()
if (x.get('tests'),x.get('failures'),x.get('errors'),x.get('skipped'))!=('1','0','0','0'): errors.append('JUnit is not 1 pass / 0 fail / 0 error / 0 skip')
log=(root/'instrumentation-logcat.txt').read_text(encoding='utf-8-sig')
if 'TestRunner: started: credentialListRendersAndScrollsLargeDatasetOnDevice' not in log: errors.append('test start absent')
if 'TestRunner: finished: credentialListRendersAndScrollsLargeDatasetOnDevice' not in log: errors.append('test finish absent')
if not re.search(r'(?i)\b[0-9a-f]{64}\b',(root/'apk-hash.txt').read_text(encoding='utf-8-sig')): errors.append('APK digest missing')
if errors: print('FAIL\n'+'\n'.join(errors)); sys.exit(1)
print(f'PASS: manifest, {len(rows)} source hashes, JUnit, APK digest and instrumentation lifecycle')

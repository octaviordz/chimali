import argparse, csv, hashlib, json, re, subprocess, sys
from pathlib import Path

def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repository',required=True); a=ap.parse_args()
    root=Path(__file__).resolve().parent; repo=Path(a.repository).resolve(); errors=[]
    c=json.loads((root/'candidate.json').read_text(encoding='utf-8'))
    commit=c['commit']; tree=c['tree']
    if subprocess.check_output(['git','-C',str(repo),'rev-parse',commit],text=True).strip()!=commit: errors.append('candidate commit unavailable')
    if subprocess.check_output(['git','-C',str(repo),'rev-parse',f'{commit}^{{tree}}'],text=True).strip()!=tree: errors.append('candidate tree mismatch')
    if subprocess.check_output(['git','-C',str(repo),'rev-parse',f'{commit}^'],text=True).strip()!=c['parent']: errors.append('candidate parent mismatch')
    bindings=list(csv.DictReader((root/'source-bindings.csv').open(encoding='utf-8-sig',newline='')))
    if len(bindings)!=6: errors.append(f'expected 6 source bindings, got {len(bindings)}')
    for row in bindings:
        p=root/'source'/row['path']
        if not p.is_file(): errors.append('missing source snapshot '+row['path']); continue
        if sha(p)!=row['sha256'].lower(): errors.append('source snapshot SHA mismatch '+row['path'])
        blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',f"{commit}:{row['path']}"],text=True).strip()
        data=subprocess.check_output(['git','-C',str(repo),'show',f"{commit}:{row['path']}"])
        if blob!=row['git_blob']: errors.append('Git blob mismatch '+row['path'])
        if hashlib.sha256(data).hexdigest()!=row['sha256'].lower(): errors.append('candidate source differs '+row['path'])
    prov=(root/'apk-provenance.txt').read_text(encoding='utf-8').lower()
    apk=c['apk_sha256'].lower()
    if apk not in prov: errors.append('APK digest missing from provenance')
    for name in ('peer-motorola-api33.txt','scanner-nokia-api31.txt'):
        if 'OK (1 test)' not in (root/name).read_text(encoding='utf-8'): errors.append('passing one-test instrumentation result missing: '+name)
    for name in ('scanner-nokia-api31.txt','peer-motorola-api33.txt'):
        result=(root/name).read_text(encoding='utf-8')
        if 'OK (1 test)' not in result or 'FAILURES!!!' in result: errors.append('instrumentation summary is not a clean one-test pass: '+name)
    if 'cycles=50' not in (root/'nokia-stress-logcat.txt').read_text(encoding='utf-8'): errors.append('50-cycle marker missing')
    peer_log=(root/'motorola-peer-logcat.txt').read_text(encoding='utf-8')
    if 'acceptedConnections=1 disconnectCallbacks=1' not in peer_log: errors.append('peer callback discrepancy is not recorded as observed')
    if c['final_results'].get('server_callback_count_reconciled_to_client_cycles') is not False: errors.append('candidate record must retain un-reconciled peer/client cycle counts')
    for name in ('motorola-peer-logcat.txt','nokia-stress-logcat.txt'):
        data=(root/name).read_text(encoding='utf-8')
        if re.search(r'(?i)(?:[0-9a-f]{2}:){5}[0-9a-f]{2}',data): errors.append('Bluetooth MAC address present in filtered log: '+name)
    post=(root/'device-postflight.txt').read_text(encoding='utf-8')
    if post.count('test_package_path=\n')<2: errors.append('test packages not both absent postflight')
    if 'bluetooth_on=0' not in post: errors.append('Nokia Bluetooth original state not restored')
    manifest=root/'SHA256SUMS.txt'
    if not manifest.is_file(): errors.append('SHA256SUMS.txt missing')
    else:
        for line in manifest.read_text(encoding='utf-8').splitlines():
            if not line.strip(): continue
            digest,rel=line.split('  ',1); target=root/rel
            if not target.is_file(): errors.append('manifest file missing '+rel)
            elif sha(target)!=digest.lower(): errors.append('manifest hash mismatch '+rel)
    if errors:
        print('FAIL'); [print('- '+e) for e in errors]; return 1
    print(f'PASS: exact commit/tree/parent, {len(bindings)} source bindings, APK, peer/stress results, 50 cycles, sanitized logs, postflight cleanup and manifest verified')
    return 0
if __name__=='__main__': sys.exit(main())

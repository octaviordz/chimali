from pathlib import Path
import csv, hashlib, subprocess, sys, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent

def verify_manifest(root, name='SHA256SUMS.txt'):
    errors=[]
    for line in (root/name).read_text(encoding='utf-8-sig').splitlines():
        if not line.strip(): continue
        expected, rel=line.split('  ',1)
        target=(root/rel).resolve()
        if ROOT.resolve() not in target.parents and root.resolve() not in target.parents:
            errors.append(f'path escape: {rel}'); continue
        if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest()!=expected:
            errors.append(f'manifest mismatch: {rel}')
    return errors

def main():
    errors=verify_manifest(ROOT)
    cred=ROOT/'credential-id-privacy'/ 't181-t188-credential-id-privacy-review-a39d8801-20261216'
    errors += [f'credential packet: {e}' for e in verify_manifest(cred)]
    source_zip=ROOT/'credential-id-privacy'/'prior-review-archive-with-malformed-manifest.zip'
    new_zip=ROOT/'credential-id-privacy'/'t181-t188-credential-id-privacy-review-a39d8801-20261216-resubmission.zip'
    with zipfile.ZipFile(source_zip) as old, zipfile.ZipFile(new_zip) as new:
        old_items={n:old.read(n) for n in old.namelist()}
        new_items={n:new.read(n) for n in new.namelist()}
        old_manifest=next(v for n,v in old_items.items() if n.endswith('/SHA256SUMS.txt'))
        new_manifest=next(v for n,v in new_items.items() if n.endswith('/SHA256SUMS.txt'))
        if b'\\n' not in old_manifest: errors.append('prior archive did not contain expected literal \\n defect')
        if b'\\n' in new_manifest: errors.append('resubmission manifest still contains literal \\n')
        if set(old_items)!=set(new_items): errors.append('archive member set changed')
        for name in old_items.keys() & new_items.keys():
            if name.endswith('/SHA256SUMS.txt'): continue
            if old_items[name]!=new_items[name]: errors.append(f'non-manifest archive member changed: {name}')
        if new.testzip(): errors.append('resubmission ZIP CRC failure')
    # Execute the sealed packet verifier on the corrected copy.
    proc=subprocess.run([sys.executable,str(cred/'verify_packet.py')],capture_output=True,text=True)
    if proc.returncode: errors.append('credential verifier failed: '+proc.stdout+proc.stderr)
    testdir=ROOT/'simulated-assessment'
    xml=ET.parse(testdir/'TEST-com.chimali.fido2.performance.SimulatedAssessmentFixtureDisposeOwnershipTest.xml').getroot()
    counts={k:int(xml.attrib.get(k,'0')) for k in ('tests','failures','errors','skipped')}
    if counts!={'tests':1,'failures':0,'errors':0,'skipped':0}: errors.append(f'unexpected JUnit counts: {counts}')
    if errors:
        print('FAIL\n'+'\n'.join(errors)); return 1
    print('PASS: manifests, corrected credential archive, unchanged non-manifest members, packet verifier, and 1/1 host test')
    return 0
if __name__=='__main__': raise SystemExit(main())

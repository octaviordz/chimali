#!/usr/bin/env python3
import csv, hashlib, json, pathlib, sys
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    m=json.loads((P/'clipboard-evidence-manifest.json').read_text(encoding='utf-8'))
    s=json.loads((ROOT/'packet-summary.json').read_text(encoding='utf-8'))
    cap=json.loads((ROOT/'candidate-run'/'manifest.json').read_text(encoding='utf-8'))
    inv=json.loads((ROOT/'t168-candidate-source-inventory.json').read_text(encoding='utf-8'))
    errors=[]
    if m.get('candidate')!={'commit':s['candidate_commit'],'tree':s['candidate_tree']}: errors.append('candidate binding mismatch')
    if m.get('canonicalCapture',{}).get('runId')!=s['capture_run_id'] or m.get('canonicalCapture',{}).get('manifestSha256')!=sha(ROOT/'candidate-run'/'manifest.json'): errors.append('capture binding mismatch')
    if cap.get('run_id')!=s['capture_run_id']: errors.append('capture manifest/run mismatch')
    inventory={x['path']:x.get('sha256') for x in inv.get('files',[])}
    for b in m.get('sourceBindings',[]):
        if b['path'] in inventory and inventory[b['path']]!=b['sha256']: errors.append('candidate inventory source mismatch: '+b['path'])
    expected={('api29','process-termination'),('api35','process-termination'),('api29','process-death'),('api35','process-death'),('api29','scheduled-attempt'),('api35','scheduled-attempt')}
    found=set()
    for r in m.get('runs',[]):
        label='api29' if r.get('apiLevel')==29 else 'api35' if r.get('apiLevel')==35 else 'unknown'
        found.add((label,r.get('case')))
        p=P/r['record']
        if not p.is_file() or sha(p)!=r['recordSha256']: errors.append('run record missing/hash mismatch: '+r.get('runId','?')); continue
        x=json.loads(p.read_text(encoding='utf-8'))
        if x.get('runId')!=r.get('runId') or x.get('case')!=r.get('case') or x.get('executionMode')!='physical-device': errors.append('run identity/mode mismatch: '+r['runId'])
        if x.get('cleanupSucceeded') is not True: errors.append('harness cleanup failed: '+r['runId'])
        obs=x.get('observation') or {}
        expected_class='absent' if r['case']=='scheduled-attempt' else 'marker-match'
        if obs.get('classification')!=expected_class: errors.append('observation mismatch: '+r['runId'])
        if r['case']=='scheduled-attempt' and (x.get('status','').startswith('Passed') is False or x.get('terminalOutcomeStatus')!='Observed'): errors.append('scheduled outcome not observed: '+r['runId'])
        if r['case']=='process-termination' and (not x.get('status','').startswith('Observed (ordinary process terminated') or x.get('terminalOutcomeStatus')!='NoTerminalOutcomeObserved' or x.get('scheduledDeadlineObserved') is not True): errors.append('process-termination disposition mismatch: '+r['runId'])
        if r['case']=='process-death' and (not x.get('status','').startswith('Unverified (force-stop;') or x.get('terminalOutcomeStatus')!='NoTerminalOutcomeObserved' or x.get('scheduledDeadlineObserved') is not True): errors.append('force-stop disposition mismatch: '+r['runId'])
        if r['case']!='scheduled-attempt' and x.get('syntheticMarkerCleanupStatus')!='verified-absent-after-clear-request': errors.append('ownership-checked test cleanup mismatch: '+r['runId'])
    if found!=expected: errors.append('run matrix incomplete/extra: '+repr(found))
    exc=m.get('excludedAttempt',{}); ep=P/exc.get('record','')
    if not ep.is_file() or sha(ep)!=exc.get('sha256'): errors.append('excluded preflight attempt missing/hash mismatch')
    else:
        x=json.loads(ep.read_text(encoding='utf-8'))
        if x.get('failedAt')!='device-preflight' or x.get('targetReady') is not None or x.get('observation') is not None: errors.append('excluded attempt is not preflight-only')
    rows=list(csv.DictReader((ROOT/'t168-independent-review-response-template.csv').open(encoding='utf-8-sig',newline='')))
    ids={'U-CLIP-OBS-HOST-CTRL-027','U-CLIP-OBSERVER-ACTIVITY-001','U-CLIP-OBSERVER-ISOLATION-TEST-001','U-CLIP-TARGET-AUDIT-ACTIVITY-001'}
    if not ids.issubset({x['usage_id'] for x in rows}): errors.append('clipboard owner rows missing from template')
    if errors: print('\n'.join(errors)); return 1
    print('PASS: exact-candidate clipboard supplement verifies 6 runs (2 scheduled cleanup, 2 ordinary termination, 2 force-stop), candidate/capture binding, observed outcomes, cleanup, and excluded preflight attempt.')
    return 0
if __name__=='__main__': sys.exit(main())

#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, pathlib, subprocess

P = pathlib.Path(__file__).resolve().parent
ROOT = P.parents[4]
CANDIDATE = '43aa3a965b52057f4b89d10d092785c314a3c180'
TREE = '285b69ea6f8b88d1d412057e5ca4cb12207ce085'
RUN = 't168-43aa-api29-process-term-20261209'

def fail(msg: str) -> None:
    raise SystemExit('FAIL: ' + msg)

def req(ok: bool, msg: str) -> None:
    if not ok:
        fail(msg)

def sha(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def git(*args: str) -> bytes:
    return subprocess.run(['git', '-C', str(ROOT), *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout

m = json.loads((P / 'evidence-manifest.json').read_text(encoding='utf-8'))
req(m['schema'] == 'ChimaliT168ClipboardProcessTerminationSupplementV1', 'schema mismatch')
req(m['candidate_commit'] == CANDIDATE and m['candidate_tree'] == TREE and m['run_id'] == RUN, 'candidate/run binding mismatch')
req(git('rev-parse', f'{CANDIDATE}^{{tree}}').decode().strip() == TREE, 'candidate tree does not resolve')
req(m['device']['model'] == 'Mi A2' and m['device']['api'] == 29 and m['device']['release'] == '10', 'device binding mismatch')
req(m['synthetic_data_only'] is True, 'fixture must be synthetic')
for rel, expected in m['candidate_source_sha256'].items():
    raw = git('show', f'{CANDIDATE}:{rel}')
    req(hashlib.sha256(raw).hexdigest() == expected, 'candidate source digest mismatch: ' + rel)
for rel, expected in m['artifacts_sha256'].items():
    p = P / rel
    req(p.is_file() and sha(p) == expected, 'artifact digest mismatch: ' + rel)

obs_path = P / m['observation_json']
o = json.loads(obs_path.read_text(encoding='utf-8'))
req(o['runId'] == RUN and o['case'] == 'process-termination', 'observation identity mismatch')
req(o['targetTerminationMethod'] == 'AmKillBackgroundProcess' and o['targetProcessKilled'] and o['targetBackgroundConfirmed'], 'ordinary process termination not confirmed')
req(o['waitPastScheduledDeadline'] and o['scheduledDeadlineObserved'] and o['timingVerification'] == 'Verified', 'scheduled deadline observation not verified')
req(o['terminalOutcomeStatus'] == 'NoTerminalOutcomeObserved', 'terminal outcome must remain unobserved')
req(o['observation']['classification'] == 'marker-match' and o['observation']['sensitiveFlag'] is True, 'marker persistence was not observed')
req(o['observation']['deviceLocked'] is False, 'observer device was locked')
req(o['testCleanup']['classification'] == 'absent' and o['testCleanup']['cleanupOutcome'] == 'clear-request-submitted', 'observer cleanup was not verified')
req(o['syntheticMarkerCleanupStatus'] == 'verified-absent-after-clear-request' and o['cleanupSucceeded'] is True, 'synthetic marker cleanup confirmation missing')
req(o['targetForceStopped'] is False and o['behaviorFailure'] is False, 'run outcome differs from recorded observation')

extra = m['additional_device_observation']
req(extra['run_id'] == 't168-43aa-api35-process-term-20261209' and extra['serial'] == 'emulator-5554', 'API 35 observation identity mismatch')
req(extra['model'] == 'Android ATD built for x86_64' and extra['api'] == 35 and extra['release'] == '15', 'API 35 emulator identity mismatch')
o35path = P / extra['observation_json']
o35 = json.loads(o35path.read_text(encoding='utf-8'))
req(o35['runId'] == extra['run_id'] and o35['case'] == 'process-termination', 'API 35 observation run mismatch')
req(o35['targetTerminationMethod'] == 'AmKillBackgroundProcess' and o35['targetProcessKilled'] and o35['targetBackgroundConfirmed'], 'API 35 process termination not confirmed')
req(o35['waitPastScheduledDeadline'] and o35['scheduledDeadlineObserved'] and o35['timingVerification'] == 'Verified', 'API 35 scheduled deadline not verified')
req(o35['terminalOutcomeStatus'] == 'NoTerminalOutcomeObserved', 'API 35 target terminal outcome must remain unobserved')
req(o35['observation']['classification'] == 'marker-match' and o35['observation']['sensitiveFlag'] is True and o35['observation']['deviceLocked'] is False, 'API 35 marker persistence not observed')
req(o35['testCleanup']['classification'] == 'absent' and o35['testCleanup']['cleanupOutcome'] == 'clear-request-submitted', 'API 35 observer cleanup not verified')
req(o35['syntheticMarkerCleanupStatus'] == 'verified-absent-after-clear-request' and o35['cleanupSucceeded'] is True, 'API 35 marker cleanup confirmation missing')
for rel, expected in extra['device_identity_artifacts_sha256'].items():
    p = P / rel
    req(p.is_file() and sha(p) == expected, 'API 35 device identity digest mismatch: ' + rel)
for rel, expected in extra['receipt_artifacts_sha256'].items():
    p = P / rel
    req(p.is_file() and sha(p) == expected, 'API 35 receipt digest mismatch: ' + rel)

install = (P / 'install-output.txt').read_text(encoding='utf-8')
req(m['target_apk_sha256'] in install and m['observer_apk_sha256'] in install, 'installed APK hashes not bound to install receipt')
cleanup = (P / 'package-cleanup.txt').read_text(encoding='utf-8')
req('Success' in cleanup and 'Verified absent' in cleanup, 'audit package cleanup not recorded')
controller = (P / 'controller-output.txt').read_text(encoding='utf-8')
req(o['status'] in controller and sha(obs_path) in controller, 'controller result receipt mismatch')

expected_files = {p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file() and p.name != 'SHA256SUMS.txt'}
records: dict[str, str] = {}
for line in (P / 'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip():
        continue
    h, name = line.split(' *', 1)
    req(name not in records, 'duplicate checksum entry')
    records[name] = h
req(set(records) == expected_files, 'checksum manifest file set mismatch')
for name, expected in records.items():
    req(sha(P / name) == expected, 'checksum mismatch: ' + name)
print('PASS: exact 43aa source/tree; API 29 Mi A2 and API 35 ATD process-termination observations; synthetic marker persistence, observer cleanup, APK/device bindings and checksums verified')

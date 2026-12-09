from pathlib import Path
import hashlib, json, re, subprocess
import xml.etree.ElementTree as ET
HERE = Path(__file__).resolve().parent
ANDROID = '{http://schemas.android.com/apk/res/android}'

def fail(message):
    raise SystemExit('FAIL: ' + message)

def permissions(name):
    root = ET.parse(HERE / name).getroot()
    found = {}
    for tag in ('uses-permission', 'uses-permission-sdk-23'):
        for node in root.findall(tag):
            permission = node.get(ANDROID + 'name')
            if permission:
                found[permission] = {
                    'maxSdkVersion': node.get(ANDROID + 'maxSdkVersion'),
                    'usesPermissionFlags': node.get(ANDROID + 'usesPermissionFlags'),
                }
    return found

def main():
    binding = json.loads((HERE / 'evidence-binding.json').read_text(encoding='utf-8-sig'))
    repo = Path(r'D:\temp\chimali-sec065-remediation-ebbfcd')
    tree = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', binding['candidate_commit'] + '^{tree}'], text=True).strip()
    if tree != binding['candidate_tree']:
        fail('candidate tree mismatch')
    for name, expected in binding['output_sha256'].items():
        path = HERE / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            fail('merged output digest mismatch: ' + name)
    for name in ('app-debug.xml', 'app-release.xml', 'fido2-androidMain.xml'):
        merged = permissions(name)
        for permission in ('android.permission.BLUETOOTH', 'android.permission.BLUETOOTH_ADMIN', 'android.permission.ACCESS_FINE_LOCATION'):
            if merged.get(permission, {}).get('maxSdkVersion') != '30':
                fail(name + ' missing API 30 cap for ' + permission)
        flags = merged.get('android.permission.BLUETOOTH_SCAN', {}).get('usesPermissionFlags') or ''
        if 'neverForLocation' not in flags:
            fail(name + ' missing neverForLocation')
    for name in ('app-debug.xml', 'app-release.xml'):
        if permissions(name).get('android.permission.ACCESS_COARSE_LOCATION', {}).get('maxSdkVersion') != '30':
            fail(name + ' coarse-location permission is not capped')
    for name in ('app-debug-blame.txt', 'app-release-blame.txt'):
        text = (HERE / name).read_text(encoding='utf-8-sig', errors='replace')
        dependency = '-->[no.nordicsemi.android.kotlin.ble:advertiser:1.3.1]'
        blocks = []
        lines = text.splitlines()
        for index, line in enumerate(lines):
            if '<uses-permission' not in line:
                continue
            block = [line]
            for following in lines[index + 1:]:
                block.append(following)
                if '/>' in following:
                    break
            blocks.append('\n'.join(block))
        if not any(
            'android.permission.ACCESS_COARSE_LOCATION' in block
            and 'android:maxSdkVersion="30"' in block
            and block.count(dependency) >= 2
            for block in blocks
        ):
            fail(name + ' does not bind the capped coarse-location declaration to the Nordic dependency')
    if 'android.permission.ACCESS_COARSE_LOCATION' in permissions('fido2-androidMain.xml'):
        fail('coarse-location permission unexpectedly present in FIDO merged module')
    print('PASS: candidate tree; app debug/release and FIDO caps/flags; Nordic coarse-location origin; six output hashes')

if __name__ == '__main__':
    main()

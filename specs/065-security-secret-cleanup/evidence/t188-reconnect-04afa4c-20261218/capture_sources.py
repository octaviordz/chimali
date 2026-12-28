import csv, hashlib, subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
commit='04afa4ca0975e0b218744989d800b4b2d386498a'
repo=Path(r'D:\temp\t188-reconnect-run-04afa4c')
paths=[
 'feature/fido2/src/androidDeviceTest/AndroidManifest.xml',
 'feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectPeerDeviceTest.kt',
 'feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectStressDeviceTest.kt',
 'feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt',
 'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt',
 'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt',
]
rows=[]
for rel in paths:
    data=subprocess.check_output(['git','-C',str(repo),'show',f'{commit}:{rel}'])
    blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',f'{commit}:{rel}'],text=True).strip()
    dest=root/'source'/rel
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(data)
    rows.append((rel,blob,hashlib.sha256(data).hexdigest()))
with (root/'source-bindings.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['path','git_blob','sha256']); w.writerows(rows)
print(f'Wrote {len(rows)} candidate source snapshots and bindings')

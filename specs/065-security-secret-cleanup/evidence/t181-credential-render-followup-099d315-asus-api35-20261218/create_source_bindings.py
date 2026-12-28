from pathlib import Path
import csv, hashlib, subprocess
root=Path(__file__).resolve().parent
repo=root.parents[3]
paths=[
'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialComponents.kt',
'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt',
'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt',
'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PasskeyCredential.kt',
'core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/SensitiveText.kt',
'feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListRenderBoundaryDeviceTest.kt',
'feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LookupTraceSinkPrivacyDeviceTest.kt',
'feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportPairedEventDeviceTest.kt',
]
rows=[]
for path in paths:
 data=(root/'inputs'/Path(path).name).read_bytes(); sha=hashlib.sha256(data).hexdigest()
 out=subprocess.check_output(['git','ls-tree','-z','HEAD','--',path],cwd=repo)
 if out:
  meta,found=out.rstrip(b'\0').split(b'\t',1); mode,typ,blob=meta.decode().split(' ')
  assert found.decode()==path
  assert hashlib.sha256(subprocess.check_output(['git','cat-file','blob',blob],cwd=repo)).hexdigest()==sha,(path,'HEAD content mismatch')
  state='tracked'; blob=blob
 else:
  state='untracked build input'; blob=''
 rows.append({'path':path,'worktree_state':state,'git_blob_at_HEAD':blob,'sha256':sha})
with (root/'source-bindings.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['path','worktree_state','git_blob_at_HEAD','sha256']);w.writeheader();w.writerows(rows)
print('source binding rows',len(rows),'tracked',sum(r['worktree_state']=='tracked' for r in rows),'untracked build inputs',sum(r['worktree_state']!='tracked' for r in rows))



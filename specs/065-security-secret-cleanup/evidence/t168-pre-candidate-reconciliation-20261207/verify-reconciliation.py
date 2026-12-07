from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((HERE/'source-reconciliation.json').read_text(encoding='utf8'))
p=ROOT/m['inventoryPath'];assert digest(p)==m['inventorySha256']
i=json.loads(p.read_text(encoding='utf8'))
assert i['commit']==m['baseCommit'] and i['tree']==m['baseTree']
assert m['baseCommit']=='237200aa3f4e05c346e8cb3f4be27aaff600b07a'
changed=[]
for f in i['files']:
    p=ROOT/f['path'];assert p.is_file(),f['path']
    h=digest(p)
    if h!=f['sha256']:changed.append({'path':f['path'],'candidateSha256':f['sha256'],'workingSha256':h,'usageIds':f['usage_ids']})
assert changed==m['changes']
assert len(i['files'])==m['fileCount']==731
assert len(changed)==2 and m['unchangedCount']==729 and m['missingCount']==0
assert {c['path'] for c in changed}=={'core/common/src/main/proto/user_preferences.proto','feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt'}
for line in (HERE/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
    h,rel=line.split('  ',1);assert digest(HERE/rel)==h,rel
print('PASS: 731 inventory files present, 729 unchanged, exactly two recorded working-source differences; pre-candidate only.')

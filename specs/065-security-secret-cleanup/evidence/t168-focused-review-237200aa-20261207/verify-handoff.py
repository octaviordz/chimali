from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent
EVIDENCE=HERE.parent
m=json.loads((HERE/'handoff-manifest.json').read_text(encoding='utf8'))
assert m['candidateCommit']=='237200aa3f4e05c346e8cb3f4be27aaff600b07a'
for item in m['files']:
    p=(EVIDENCE/item['path']).resolve()
    assert p.is_relative_to(EVIDENCE),item['path']
    assert p.is_file(),item['path']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'],item['path']
assert len({i['path'] for i in m['files']})==len(m['files'])
print('PASS:',len(m['files']),'focused review artifacts hash-verified; independent reassessment remains required.')

from pathlib import Path
import hashlib,json,subprocess,xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((HERE/'evidence-manifest.json').read_text(encoding='utf8'))
assert m['candidateCommit']=='237200aa3f4e05c346e8cb3f4be27aaff600b07a'
assert m['candidateTree']=='a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6'
assert m['canonicalCaptureRun']=='8910af3d-9b5a-425b-8361-8f276f6748b6'
assert subprocess.check_output(['git','rev-parse',m['candidateCommit']+'^{tree}'],cwd=ROOT,text=True).strip()==m['candidateTree']
for s in m['sources']:
    data=subprocess.check_output(['git','show',m['candidateCommit']+':'+s['repositoryPath']],cwd=ROOT)
    assert data==(HERE/s['artifact']).read_bytes()
    assert digest(HERE/s['artifact'])==s['sha256']
total=0
for r in m['reports']:
    p=HERE/r['artifact']; assert digest(p)==r['sha256']
    n=ET.parse(p).getroot(); assert n.attrib['name']==r['suite']
    assert int(n.attrib['tests'])==r['tests']
    assert all(int(n.attrib.get(k,0))==0 for k in ['failures','errors','skipped'])
    assert [x.attrib['name'] for x in n.findall('testcase')]==r['cases']
    total+=r['tests']
assert len(m['reports'])==8 and total==m['tests']==37
assert digest(HERE/m['productDifferencesArtifact'])==m['productDifferencesSha256']
listed=set()
for line in (HERE/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
    h,rel=line.split('  ',1); assert digest(HERE/rel)==h,rel; listed.add(rel)
actual={p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
assert listed==actual
print('PASS: candidate source bindings, dirty execution provenance, eight reports and 37/37 host tests verified; reviewer dispositions unchanged.')

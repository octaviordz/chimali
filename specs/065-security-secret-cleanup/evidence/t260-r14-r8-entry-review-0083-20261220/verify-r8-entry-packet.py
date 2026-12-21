import argparse, csv, hashlib, io, pathlib, zipfile
ROOT = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--apk-archive', required=True, help='separate release-test-signed APK archive')
APK_ARCHIVE = pathlib.Path(parser.parse_args().apk_archive).resolve()
EXPECTED_COMMIT = '0083f39dbed8e97ce46216a518c3b9829a1fa10d'
EXPECTED_TREE = '8c2c7f96c1785a25970fbe778199ecb56476cfd0'
EXPECTED_CERT = '247b6c8fc4f46a7f7a04ff2c5b36d298d642efe12522ccb6096fb8634cedd87b'
EXPECTED_APKS = {'app-release.apk':'dd4a56aace802278f2c8a01a92c729fabcbef93e51fe6f600d5fa7364aeb0b91','app-release-androidTest.apk':'97eedd1b2f5bfcfa12f85b483d2ba15db1b11fb461e35c57e4eebf094c3da4db'}
def sha(data): return hashlib.sha256(data).hexdigest()
def manifest(data):
    out={}
    for line in data.decode('ascii').splitlines():
        digest,name=line.split(' *',1); out[name]=digest
    return out
def verify_zip(path,prefix):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, f'CRC failed: {path}'
        names=set(z.namelist())
        mn=next((n for n in names if n.endswith(('R8-OUTPUT-SHA256SUMS.txt','APK-SHA256SUMS.txt','INPUT-SHA256SUMS.txt'))),None)
        assert mn, f'missing inner manifest: {path}'
        for name,digest in manifest(z.read(mn)).items():
            key=prefix+name
            assert key in names and sha(z.read(key))==digest, f'inner hash mismatch: {key}'
for name,digest in manifest((ROOT/'SHA256SUMS.txt').read_bytes()).items():
    f=ROOT/name; assert f.is_file() and sha(f.read_bytes())==digest, f'top hash mismatch: {name}'
for name,prefix in [('r8-outputs.zip','r8-outputs/'),('r8-class-inputs.zip','inputs/')]: verify_zip(ROOT/name,prefix)
verify_zip(APK_ARCHIVE,'release-test-signed-apks/')
identity=(ROOT/'candidate-git-identity.txt').read_text(); assert EXPECTED_COMMIT in identity and EXPECTED_TREE in identity
with zipfile.ZipFile(APK_ARCHIVE) as z:
    for name,digest in EXPECTED_APKS.items(): assert sha(z.read('release-test-signed-apks/'+name))==digest, name
for name in ['app-apk-signature.txt','test-apk-signature.txt']: assert EXPECTED_CERT in (ROOT/name).read_text().lower(),name
with zipfile.ZipFile(ROOT/'r8-class-inputs.zip') as jz, zipfile.ZipFile(ROOT/'r8-outputs.zip') as rz:
    with zipfile.ZipFile(io.BytesIO(jz.read('inputs/bcprov-jdk18on-1.83.jar'))) as jar:
        config=rz.read('r8-outputs/release/configuration.txt').decode('utf-8','replace')
        mapping=rz.read('r8-outputs/release/mapping.txt').decode('utf-8','replace')
        seeds=rz.read('r8-outputs/release/seeds.txt').decode('utf-8','replace')
        usage=rz.read('r8-outputs/release/usage.txt').decode('utf-8','replace')
        rows=list(csv.DictReader((ROOT/'r8-entry-applicability.csv').open(encoding='utf-8')))
        bc=[r for r in rows if r['scope']=='BC keep entry']; assert len(bc)==17
        for r in bc:
            c=r['configured_rule_class']; entry=c.replace('.','/')+'.class'
            assert entry in jar.namelist() and sha(jar.read(entry))==r['input_class_sha256'],c
            assert c in config and c in seeds,c
            assert any(x.startswith(c+' -> '+c+':') for x in mapping.splitlines()),c
            assert not any(x.strip()==c or x.strip().startswith(c+'$') for x in usage.splitlines()),c
        rule='-keep class com.chimali.fido2.**.**$serializer { *; }'; assert rule in config
        serializer=next(r for r in rows if r['scope']=='serializer keep rule')
        paths=serializer['input_class_path'].split(';'); digests=serializer['input_class_sha256'].split(';')
        # The two recorded SHA values are ordered runtime then compile in the matrix.
        runtime_hash,compile_hash=digests
        runtime_bytes=jz.read('inputs/fido2-runtime-classes.jar'); compile_bytes=jz.read('inputs/fido2-compile-classes.jar')
        assert sha(runtime_bytes)==runtime_hash and sha(compile_bytes)==compile_hash, 'FIDO2 class-JAR input hash mismatch'
        for data in (runtime_bytes,compile_bytes):
            with zipfile.ZipFile(io.BytesIO(data)) as modulejar:
                assert not any(n.startswith('com/chimali/fido2/') and '$serializer.class' in n for n in modulejar.namelist()), 'unexpected FIDO2 serializer class input'
        audit=(ROOT/'serializer-source-audit.txt').read_text(encoding='utf-8')
        assert 'no matching serializable declarations' in audit
        for text in (seeds,mapping,usage): assert not any(x.startswith('com.chimali.fido2.') and '$serializer' in x for x in text.splitlines())
print('PASS: top manifest, separate APK archive, R8/input ZIPs, candidate binding, APK hashes/signatures, 17 BC entries, exact FIDO2 class-JAR hashes, serializer rule applicability. No DEX/APK contents inspected.')

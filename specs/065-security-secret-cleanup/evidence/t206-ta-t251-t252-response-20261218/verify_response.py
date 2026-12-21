from pathlib import Path
import hashlib, sys, zipfile, csv, io
root=Path(__file__).resolve().parent
expect={
 'TA-T251-T252-20261218.zip':'9055ea5688848b25f69e08ddd2deba6947f20c109a88823dd2a347a53a767652',
 'T251.zip':'8552b41df62ad4c222e3216d26a33e498f127c8a3b4127ee4e48421e6e9a55ad',
 'T252.zip':'4fcceb073e99424592373376567169b809f2334654684572e5fe29d2f6262cf2',
}
for name,digest in expect.items():
 p=root/name; assert hashlib.sha256(p.read_bytes()).hexdigest()==digest, name
 with zipfile.ZipFile(p) as z: assert z.testzip() is None, name
outer=root/'TA-T251-T252-20261218.zip'
with zipfile.ZipFile(outer) as z:
 outer_manifest=z.read('SHA256SUMS.txt')
 assert hashlib.sha256(outer_manifest).hexdigest()=='8931238766e8fe0fd65e6595a64efbac4bb8f43dba63531d90a0289986a4bedc'
 for line in outer_manifest.decode('utf-8-sig').splitlines():
  h,n=line.split('  ',1); assert hashlib.sha256(z.read(n)).hexdigest()==h,(n,'outer payload')

spec=root.parents[0]
packets={
 'T251':('T251.zip','t181-lookup-trace-sink-asus-api35-67d2e5a5-20261218','USAGE-U-FIDO-LOOKUP-TRACE-SINK-001',{'technical':'Accepted with limitations','evidence_mapping':'Accepted with limitations'}),
 'T252':('T252.zip','t181-credential-component-render-asus-api35-67d2e5a5-20261218','USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001',{'technical':'Unresolved','evidence_mapping':'Accepted with limitations'}),
}
for label,(archive,folder,row_id,expected_dispositions) in packets.items():
 with zipfile.ZipFile(root/archive) as z:
  manifest={}
  for line in z.read('SHA256SUMS.txt').decode('utf-8-sig').splitlines():
   h,n=line.split('  ',1); manifest[n]=h; assert hashlib.sha256(z.read(n)).hexdigest()==h,(label,n)
  rows=list(csv.DictReader(io.StringIO(z.read('review-response.csv').decode('utf-8-sig'))))
  disposition=z.read('disposition.md').decode('utf-8-sig')
 template=list(csv.DictReader((spec/folder/'review-response-template.csv').open(encoding='utf-8-sig',newline='')))
 assert len(rows)==len(template)==2,label
 for r,t in zip(rows,template):
  assert {k:r[k] for k in ('review_scope','register','row_id','candidate_commit','candidate_tree')}=={k:t[k] for k in ('review_scope','register','row_id','candidate_commit','candidate_tree')},label
  scope=r['review_scope']; assert scope in expected_dispositions,label
  assert r['row_id']==row_id and r['register']==('T181' if scope=='technical' else 'T207'),label
  assert r['candidate_commit']=='67d2e5a5715bb80428eff323efe4e35eacfb5057' and r['candidate_tree']=='d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1',label
  assert r['review_disposition']==expected_dispositions[scope] and r['reviewer_rationale'] and r['accepted_limitations'],label
 assert 'T. A.' in disposition and 'neither authored' in disposition and 'materially' in disposition,label
 print(f'{label}: internal manifest {len(manifest)} payloads; exact IDs, candidate, immutable fields, reviewer fields and dispositions PASS')
print('Outer package digest/CRC, nested archive digests/CRCs, and outer manifest PASS')





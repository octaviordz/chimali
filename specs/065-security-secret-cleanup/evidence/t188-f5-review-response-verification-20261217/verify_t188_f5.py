from __future__ import annotations
import argparse, csv, hashlib, json, subprocess, zipfile
from pathlib import Path

def digest(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def rows(path: Path):
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
def write_csv(path: Path, records):
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(records[0]), lineterminator='\n'); w.writeheader(); w.writerows(records)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repository', type=Path, required=True)
    ap.add_argument('--refresh', action='store_true', help='Regenerate crosswalk outputs and local manifest after intentional edits')
    args=ap.parse_args(); repo=args.repository.resolve(); here=Path(__file__).resolve().parent
    zip_path=here/'T188-f5-TA.zip'; manifest=here/'SHA256SUMS.txt'
    assert digest(zip_path.read_bytes())=='c2ab1578112671ad4a5f9d86e7d77a11a14ed403fb41d7760e5bdfb6175bf962'
    with zipfile.ZipFile(zip_path) as z:
        assert z.testzip() is None
        members={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
    parsed=[]
    for line in members['SHA256SUMS.txt'].decode('utf-8-sig').splitlines():
        h,n=line.split(None,1); n=n.strip().lstrip('*'); assert digest(members[n])==h, n; parsed.append(n)
    for n,b in members.items():
        if n!='SHA256SUMS.txt': assert (here/n).read_bytes()==b, f'extracted mismatch: {n}'
    response=rows(here/'review-response-completed.csv'); template=rows(here/'sealed-review-response-template.csv')
    bindings=rows(here/'f5-bindings.csv'); ledger=rows(here/'prior-t188-ledger-r10.csv')
    assert len(response)==len(template)==len(bindings)==96
    assert [r['review_item_id'] for r in response]==[r['review_item_id'] for r in template]==[r['review_item_id'] for r in bindings]
    assert list(response[0])==list(template[0])
    cols=['reviewer_disposition','reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_limitations','reviewer_rationale']
    immutable=[c for c in template[0] if c not in cols]
    assert all(all(r[c].strip() for c in cols) for r in response)
    assert all(a[c]==b[c] for a,b in zip(response,template) for c in immutable)
    counts={d:sum(r['reviewer_disposition']==d for r in response) for d in ['Accepted with limitations','Unresolved','Rejected']}
    assert counts=={'Accepted with limitations':59,'Unresolved':37,'Rejected':0}
    bm={r['review_item_id']:r for r in bindings}
    assert all(r['reviewed_commit']=='f5c86b1db57df8926b6a335992ea84c9892f01bf' and r['reviewed_tree']=='303f346161f123c3e049d6f963188371db17a76b' for r in bindings)
    assert subprocess.check_output(['git','rev-parse','f5c86b1db57df8926b6a335992ea84c9892f01bf^{tree}'],cwd=repo,text=True).strip()=='303f346161f123c3e049d6f963188371db17a76b'
    for b in bindings:
        p=b['source_path']; expected=b['reviewed_source_sha256']
        if not p: continue
        cp=subprocess.run(['git','show',f"f5c86b1db57df8926b6a335992ea84c9892f01bf:{p}"],cwd=repo,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if cp.returncode==0: assert digest(cp.stdout)==expected, b['review_item_id']
        else: assert expected=='absent' or b['delta_from_c90'] in ('removed','absent in both'), b['review_item_id']
    prior={r['review_item_id']:r for r in ledger}; answer={r['review_item_id']:r for r in response}
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip(); allrows=[]; conflicts=[]
    for item,a in answer.items():
        old=prior[item]; b=bm[item]; path=b['source_path']; expected=b['reviewed_source_sha256']; headsha=''; worksha=''; state='no source path'
        if path:
            cp=subprocess.run(['git','show',f'HEAD:{path}'],cwd=repo,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            if cp.returncode==0: headsha=digest(cp.stdout)
            fp=repo/path
            if fp.is_file(): worksha=digest(fp.read_bytes())
            state='same as f5' if headsha==expected and worksha==expected else ('HEAD changed since f5' if headsha and headsha!=expected else ('working copy differs from HEAD' if worksha and headsha!=worksha else 'absent / removal'))
        f5=a['reviewer_disposition']; r10=old.get('effective_disposition_after_r10','')
        later=[old[k] for k in ['r10_candidate_commit','r9_candidate_commit','r8_candidate_commit','r6_candidate_commit','r5_followup_candidate_commit','v7r2_candidate_commit','candidate_overlay_commit'] if old.get(k)]
        if f5==r10: disposition='Concordant; retain both candidate-scoped records'
        elif r10=='Accepted with limitations' and f5=='Unresolved':
            disposition='Retain later candidate-scoped R10 acceptance; preserve f5 unresolved finding' if later else ('Use f5 unresolved for current unchanged source, absent evidence of a later review' if state=='same as f5' else 'Unresolved: later/current source review needed')
        elif r10=='Unresolved' and f5=='Accepted with limitations':
            disposition='Apply bounded f5 acceptance to unchanged current source; retain stated limits' if state=='same as f5' else 'Unresolved: source changed or is not proven identical'
        else: disposition='Preserve both; manual resolution required'
        out={'review_item_id':item,'f5_disposition':f5,'f5_source_path':path,'f5_source_sha256':expected,'current_head':head,'head_source_sha256':headsha,'working_source_sha256':worksha,'source_state':state,'r10_effective_disposition':r10,'r10_later_candidate_commits':';'.join(later),'provisional_reconciled_disposition':disposition}
        allrows.append(out)
        if f5!=r10: conflicts.append(out)
    if args.refresh:
        write_csv(here/'t188-f5-current-source-crosswalk-r11.csv',allrows)
        write_csv(here/'t188-f5-r10-crosswalk-r11.csv',conflicts)
        # Candidate-aware view starts from R10, applies f5 only to unchanged sources,
        # then applies later verified T188 candidate overlays. The captured-diagnostics
        # overlay is explicitly reverified because R10 kept its effective field stale.
        effective=[]
        diagnostics_packet=repo/'specs/065-security-secret-cleanup/evidence/t181-captured-diagnostics-helper-review-eaef314-20261216'
        diag_ver=subprocess.run([__import__('sys').executable,str(diagnostics_packet/'verify_packet.py'),'--repository',str(repo)],cwd=repo,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        assert diag_ver.returncode==0 and 'PASS:' in diag_ver.stdout, diag_ver.stdout
        for out in allrows:
            d=out['r10_effective_disposition']; chosen=d; basis='R10 effective view'
            if d=='Unresolved' and out['f5_disposition']=='Accepted with limitations' and out['source_state']=='same as f5':
                chosen='Accepted with limitations'; basis='later f5 bounded acceptance; source unchanged'
            if out['review_item_id']=='USAGE-U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001':
                oldrow=prior[out['review_item_id']]
                assert oldrow['v7r2_review_disposition']=='Accepted with limitations'
                commit=oldrow['v7r2_candidate_commit']; tree=oldrow['v7r2_candidate_tree']
                assert subprocess.check_output(['git','rev-parse',f'{commit}^{{tree}}'],cwd=repo,text=True).strip()==tree
                subprocess.run(['git','merge-base','--is-ancestor',commit,head],cwd=repo,check=True)
                chosen='Accepted with limitations'; basis='verified later T188 v7r2 review at 36a1b0d9; exact packet verifier passed; candidate is ancestor and reviewed helper/test source are retained'
            if d=='Accepted with limitations' and out['f5_disposition']=='Unresolved' and out['r10_later_candidate_commits']:
                chosen='Accepted with limitations'; basis='later candidate-specific acceptance retained; contrary f5 unresolved remains preserved'
            elif d=='Accepted with limitations' and out['f5_disposition']=='Unresolved' and not out['r10_later_candidate_commits'] and out['source_state']=='same as f5':
                chosen='Unresolved'; basis='f5 unresolved supersedes older acceptance; no later row disposition found'
            elif out['source_state'] not in ('same as f5','absent / removal') and out['f5_disposition']=='Accepted with limitations' and d=='Unresolved':
                chosen='Unresolved'; basis='source changed since f5; retain unresolved pending current-candidate review'
            effective.append({**out,'candidate_aware_current_disposition':chosen,'disposition_basis':basis})
        write_csv(here/'t188-candidate-aware-effective-r11.csv',effective)
        effective_counts={x:sum(r['candidate_aware_current_disposition']==x for r in effective) for x in ['Accepted with limitations','Unresolved','Rejected']}
        (here/'verification-results.json').write_text(json.dumps({'candidate':'f5c86b1db57df8926b6a335992ea84c9892f01bf','tree':'303f346161f123c3e049d6f963188371db17a76b','review_count':len(response),'review_tally':counts,'candidate_aware_current_tally':effective_counts,'disagreement_count':len(conflicts),'source_state_counts':{s:sum(x['source_state']==s for x in allrows) for s in sorted(set(x['source_state'] for x in allrows))},'current_checkout_head':head,'captured_diagnostics_packet_verification':diag_ver.stdout.strip()},indent=2)+'\n',encoding='utf-8')
        files=sorted(p for p in here.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt')
        manifest.write_text(''.join(f'{digest(p.read_bytes())}  {p.name}\n' for p in files),encoding='utf-8')
    else:
        for line in manifest.read_text(encoding='utf-8-sig').splitlines():
            h,n=line.split(None,1); assert digest((here/n.strip()).read_bytes())==h, n
    print(json.dumps({'PASS':True,'reviewer_archive_members':len(members),'rows':len(response),'counts':counts,'immutable_columns':len(immutable),'disagreements':len(conflicts),'head':head},indent=2))
if __name__=='__main__': main()


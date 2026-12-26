#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,sys
H=Path(__file__).resolve().parent; R=Path(sys.argv[1]) if len(sys.argv)>1 else H.parents[3]; sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest(); expected="1887674bc145c0963bfe4660d80786af52fe61d881c2e4aab11c0b6ab94441b8"
assert sha(H/"T237-TA.txt")==expected and (H/"SHA256SUMS.txt").read_text(encoding="ascii")==f"{expected}  T237-TA.txt\n"
for rid,name,total,yes,no in [("USAGE-U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001","t181-83-row-current-view-r9.csv",83,55,28),("USAGE-U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001","t188-96-row-current-view-r9.csv",96,52,44)]:
 rows=list(csv.DictReader((H/name).open(encoding="utf-8-sig",newline=""))); assert len(rows)==total; assert sum(x["effective_disposition_after_r9"]=="Accepted with limitations" for x in rows)==yes; assert sum(x["effective_disposition_after_r9"]=="Unresolved" for x in rows)==no; m=[x for x in rows if x["review_item_id"]==rid]; assert len(m)==1 and m[0]["r9_followup_disposition"]=="Accepted with limitations" and m[0]["r9_candidate_commit"]=="5e507937a283201fee633315f16d2c404b560532" and m[0]["r9_candidate_tree"]=="0fc587b4a1ce6de7786d2c006e65fd9486d57307" and m[0]["r9_response_sha256"]==expected
r8=R/"specs/065-security-secret-cleanup/evidence/t181-t188-make-credential-result-review-response-r8-20261216"
for old,new in [("t181-83-row-current-view-r8.csv","t181-83-row-current-view-r9.csv"),("t188-96-row-current-view-r8.csv","t188-96-row-current-view-r9.csv")]:
 a=list(csv.DictReader((r8/old).open(encoding="utf-8-sig",newline=""))); b=list(csv.DictReader((H/new).open(encoding="utf-8-sig",newline=""))); assert [x["review_item_id"] for x in a]==[x["review_item_id"] for x in b]
 for x,y in zip(a,b):
  for k in a[0]: assert x[k]==y[k],(old,x["review_item_id"],k)
assert sha(H/"t207-136id-ledger-r9-unchanged.csv")==sha(r8/"t207-136id-ledger-r8.csv")
print("PASS: canonical response digest; unchanged R8 historical columns; exact T181/T188 overlays and counts; T207 unchanged")
print("COUNTS: T181 55/28; T188 52/44; T207 89/47 unchanged")

# T121 current candidate classification and boundary usage crosswalk

- Date: 2026-11-24.
- Candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Source inventory SHA-256: 337AA951ACC6D0037F81BF252CCABA608DB9BDC04750E6740D9BF5F9B3512A4A; 736 files; 640 usages; 23 canonical classifications; 18 platform/system boundaries.
- This structural/text-triage refresh replaces only the counts in the 2026-11-22 clipboard owner crosswalk; it does not replace outcome evidence or assert semantic completeness.

Open-language counts statuses containing open/remain/unverified/unresolved. Test-reference counts evidence-ID text containing test/regression/assertion/instrumentation. These are search cues only, not proof that assertions are independent, candidate-bound, applicable, or sufficient.

## Classifications

| Classification | Active usage rows | Open-language rows | Test-reference rows |
|---|---:|---:|---:|
| CLS-VAULT-001 | 125 | 112 | 64 |
| CLS-VAULT-002 | 31 | 26 | 21 |
| CLS-VAULT-003 | 64 | 55 | 41 |
| CLS-VAULT-004 | 0 | 0 | 0 |
| CLS-KEY-001 | 48 | 40 | 17 |
| CLS-KEY-002 | 19 | 17 | 11 |
| CLS-KEY-003 | 52 | 50 | 33 |
| CLS-KEY-004 | 19 | 18 | 11 |
| CLS-KEY-005 | 11 | 10 | 7 |
| CLS-FIDO-001 | 189 | 174 | 133 |
| CLS-FIDO-002 | 205 | 185 | 138 |
| CLS-FIDO-003 | 4 | 4 | 2 |
| CLS-FIDO-004 | 62 | 56 | 32 |
| CLS-FIDO-005 | 15 | 15 | 15 |
| CLS-FIDO-006 | 27 | 19 | 6 |
| CLS-FIDO-007 | 11 | 11 | 9 |
| CLS-FIDO-008 | 38 | 33 | 33 |
| CLS-FIDO-010 | 2 | 2 | 1 |
| CLS-FIDO-009 | 17 | 15 | 5 |
| CLS-ERR-001 | 98 | 81 | 72 |
| CLS-PLATFORM-001 | 7 | 3 | 3 |
| CLS-PLATFORM-002 | 7 | 6 | 3 |
| CLS-KEY-006 | 5 | 3 | 4 |

## Boundaries

| Boundary | Active usage rows | Open-language rows | Test-reference rows |
|---|---:|---:|---:|
| BND-UI-001 | 21 | 17 | 7 |
| BND-UI-002 | 18 | 16 | 1 |
| BND-UI-003 | 4 | 4 | 1 |
| BND-UI-004 | 0 | 0 | 0 |
| BND-UI-005 | 13 | 9 | 2 |
| BND-UI-006 | 4 | 3 | 1 |
| BND-UI-007 | 4 | 4 | 1 |
| BND-UI-008 | 9 | 8 | 3 |
| BND-UI-009 | 11 | 11 | 5 |
| BND-UI-010 | 4 | 1 | 1 |
| BND-UI-011 | 4 | 4 | 2 |
| BND-UI-012 | 3 | 3 | 2 |
| BND-UI-013 | 1 | 1 | 0 |
| BND-UI-014 | 3 | 3 | 2 |
| BND-SYS-001 | 1 | 1 | 0 |
| BND-SYS-002 | 1 | 1 | 1 |
| BND-SYS-003 | 2 | 2 | 2 |
| BND-ERR-001 | 42 | 35 | 31 |

## Reconciliation note

CLS-VAULT-004 has zero active usages and is retained as dormant prospective policy. BND-UI-004 has zero active usages after U-FIDO-MNEMONIC-DEVTOOLS-UI-001 was corrected to BND-UI-003; its prior inventory version is preserved and the historical renderer boundary remains documented. Every other count is a triage measure; owner terminal-outcome and retention review is still required.

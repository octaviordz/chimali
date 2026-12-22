#!/usr/bin/env python3
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('--repository', required=True, type=Path)
a = p.parse_args()
base = Path(__file__).resolve().parent
repo = a.repository.resolve()
for line in (base / 'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
    digest, name = line.split('  ', 1)
    assert hashlib.sha256((base / name).read_bytes()).hexdigest() == digest, name
summary = json.loads((base / 'audit-summary.json').read_text(encoding='utf-8'))
source = repo / 'specs/065-security-secret-cleanup/evidence/t206-t207-v7-review-verification-r4-20261216/t207-t181-83-row-current-view-r4.csv'
assert hashlib.sha256(source.read_bytes()).hexdigest() == summary['source_sha256']
with source.open(encoding='utf-8-sig', newline='') as f:
    original = list(csv.DictReader(f))
with (base / 't181-open-rows-r4.csv').open(encoding='utf-8-sig', newline='') as f:
    extracted = list(csv.DictReader(f))
expected = [r for r in original if r['effective_disposition_after_overlay'] == 'Unresolved']
assert extracted == expected
assert len(original) == summary['total_rows'] == 83
assert len(extracted) == summary['effective_unresolved_rows'] == 36
assert Counter(r['gap_category'] for r in extracted) == Counter(summary['gap_category_counts'])
print('PASS: manifest, exact R4 source digest, full-row-preserving 36-row extract and gap-category counts')

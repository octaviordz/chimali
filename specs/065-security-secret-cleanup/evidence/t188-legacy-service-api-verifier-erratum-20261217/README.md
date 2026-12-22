# T238 verifier erratum

The sealed T188 service API packet is preserved unchanged at
`../t188-legacy-service-api-followup-20261217.zip` (SHA-256
`f597cff142423c7c07f6a76d53bd08cf9c59962e08e5c973ba1b5ffce2e6f869`).

Its original `verify.py` hard-codes `HEAD`, `HEAD^`, and `HEAD^{tree}`. It
therefore fails when run from the current descendant checkout, even though the
packet binds to commit `440009e7017e68c83875e20f07355ad34b4d4b1b`. This erratum
does not change or replace the sealed packet. Use `verify_candidate_bound.py`
to verify the packet against its explicit immutable candidate commit, without
checking out that commit or changing the shared worktree.

Run:

```powershell
python verify_candidate_bound.py --repository <repository-root>
```

The candidate-bound verifier checks the packet ZIP hash and CRC, packet
manifest, candidate commit/tree/parent, every source Git blob and snapshot,
and the exact 1/1 JUnit report and digest. It does not upgrade the host-only
test evidence or imply production, release, Android runtime, T188 closure, or
integration acceptance.

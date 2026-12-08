# T168 reviewer follow-up — VaultViewModel deletion heap evidence

Candidate under review: `0de10891578078bb1f527f825dcfa5c97d3b78af` / tree `1a6f7faf618622be1eddb57a4f1a0a307ff0ef37`.

Please inspect the candidate-bound supplement in this directory and record a separate reviewer response for the applicable row(s), especially `U-VAULT-ITEM-MUTABLE-OWNER-001`. State whether the Mi A2/API 29 and Android ATD/API 35 heap evidence is adequate for the tested `VaultViewModel` deletion owner path, and state accepted limitations. Do not change the sealed candidate packet or its blank response CSV.

The narrow observation is that all three synthetic target markers were strongly rooted at the active checkpoint, while deleted and terminal checkpoints had zero strongly rooted matches on both devices; the positive control remained rooted. Unrooted target marker matches remain and have unknown origin. This does not prove byte-level zeroization, heap absence, production R8/signing, OS/native/provider erasure, process-death cleanup, WAL/physical-media erasure, or behavior for real user secrets.

This supplement does not authorize integration/release and does not close T168. The overall disposition remains pending until the full candidate security review and other release gates are resolved.

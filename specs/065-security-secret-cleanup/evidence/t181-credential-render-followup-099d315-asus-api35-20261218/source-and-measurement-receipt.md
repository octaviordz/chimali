# T181 credential-render evidence receipt

Candidate `099d315f36e85ce55b224a3b1ffa3fe527c065b9`, tree `5c0af14c44650e96a485fffaed195b3f8bb08163`. All six tracked entries in `source-bindings.csv` match the candidate path, blob ID and SHA-256. The manifest-backed test patch matches the Git diff from `67d2e5a5715bb80428eff323efe4e35eacfb5057` after line-ending normalization. The two other source entries were untracked build inputs and this check does not establish a clean build.

The manifest-verified source log has one `T252_RENDER` measure matching the retained `frame-count.txt`: 312 initial=credential-username-000|rp-000.render.example scrolled=credential-username-060|rp-060.render.example. This is a count from the scripted synthetic traversal, with no performance threshold. The receipt retains the focused marker fields and omits unrelated system output. There was no new execution.

The original archive passed its enclosed verifier when extracted into an empty directory. The verifier checked all manifest entries, the eight source bindings, the candidate identity, the API 35 JUnit result and the 312-frame observation. The local evidence directory contains additive redacted files and this receipt, so the original strict manifest-membership check must be run against the extracted archive.

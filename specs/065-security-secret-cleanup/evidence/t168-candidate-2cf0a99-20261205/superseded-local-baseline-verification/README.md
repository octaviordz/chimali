# Superseded comparison attempt

The first verifier attempt used the retained working copy at `t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae`. That local copy lacked 206 of the manifest's 3,349 artifacts. The trusted verifier correctly rejected its digest and reported incompatible comparison/regression. The failed decision is retained here for auditability.

The final passing decision uses the complete run and current baseline index restored from publication archive commit `f882791344e10b2d378ce2cc0abcb615b4ad94d2`; all 3,349 manifest artifacts are present there. See `canonical-comparison/decision.json` and `published-target-readback/`.

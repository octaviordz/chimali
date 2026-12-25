# Independent reviewer instructions

Please review this exact-candidate supplement for T188 row `USAGE-U-FIDO-BLE-RECONNECT-STRESS-DEVICE-TEST-OWNER-001`.

1. Verify `SHA256SUMS.txt` and ZIP CRC before relying on packet contents.
2. Verify the candidate commit, tree, parent, six source snapshots and Git blob IDs using `verify_packet.py --repository <Chimali checkout>`.
3. Confirm the built APK hash matches the installed APK hash recorded for both devices and assess the device identity/preflight/postflight records.
4. Assess whether the client-side test's 50 successful connect/discover/disconnect cycles and the explicit disconnect-callback failure assertion are sufficient for the bounded row despite the peer recording only one successful connection callback and one disconnect callback.
5. If the discrepancy prevents acceptance, state the minimum synchronized peer-side assertion or evidence needed. Do not infer additional cycles from the client's pass count.
6. Return the completed response template, row-specific rationale and limitations, reviewer eligibility/authorship disclosure, and a response SHA-256 manifest.

Keep this disposition bound to candidate `0b139441ec979d312f070d50bc5c48bc1b2038aa` / tree `99852c63a4aacb6b9f6d125a8f028a2142a23471`. Preserve the earlier `04afa4c` packet and its results. This review grants no T188 overall closure, production/release acceptance, hosted integration, publication or promotion.

# Diagnostic attempt history

These attempts are retained for context and are not included in the final passing test count.

1. **Nokia advertiser / Motorola scanner while Nokia Bluetooth was off:** the advertiser test reported `OK (1 test)`, but the Motorola scanner observed zero BLE results. Nokia had `bluetooth_on=0` and adapter state `BLE_ON`; no product failure is inferred from that precondition.
2. **Motorola advertiser / Nokia scanner while Nokia Bluetooth was off:** the scanner observed zero BLE results. This also did not meet the scanner's radio precondition.
3. **Motorola advertiser / Nokia scanner with Nokia Bluetooth enabled:** one diagnostic scanner was started at 05:32:44, after the peer's 20-second advertising interval ended at 05:32:36, so it observed zero results. This was a coordination timing failure.
4. **Final controlled run:** Motorola advertised from 05:34:01.136 to 05:34:21.138. Nokia scanner started at 05:34:06.628 and finished at 05:34:07.563. Both instrumented tests reported `OK (1 test)`; only this run is counted in the final result.

The Nokia's original Bluetooth setting was restored after the final run; see `device-postflight.txt` and `restore-and-cleanup.txt`.

# Feature 065 evidence-index validation

- Date: 2026-11-23
- Candidate: dirty exploratory worktree; no frozen product candidate supplied.
- Validator SHA-256: `6c61f4c042764e9f5eb2c6e97452b2860c3b0ba2e3d69556e31ad1cde4b8552a`
- Records parsed: 655
- Artifact file hashes recorded: 1868
- Real-record errors: 212
- Synthetic invalid-record examples rejected: 19/19
- Candidate commit/declaration self-checks: existing repository HEAD accepted; fabricated full-length commit rejected; explicit candidate declaration accepted; historical mention and exploratory declaration excluded.

## Status counts

| Status | Count |
|---|---:|
| Failed | 2 |
| Needs correction | 13 |
| Passed | 494 |
| Satisfied | 35 |
| Unverified | 111 |

## Synthetic negative examples

| Invalid record | Rejected | Reason |
|---|---|---|
| missing required field | Yes | expected 10 fields, received 9 |
| non-taxonomy status | Yes | status 'Passed (test)' is outside the TRD taxonomy |
| empty workload marked Passed | Yes | empty workload cannot pass |
| documentary status on runtime procedure | Yes | documentary Satisfied status cannot certify a runtime procedure |
| stale candidate identity | Yes | revision is exploratory or does not identify the exact required frozen candidate; candidate Passed/Satisfied record has no retained expected artifact digest; candidate artifact has no retained expected digest: D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\index.md; candidate artifact purpose is missing, ambiguous, or not bound to this exact path: evidence/index.md |
| changed artifact at the same declared path | Yes | artifact digest mismatch at the declared path: D:\temp\feature-065-evidence-cd8cb03fb03e48c7ac1ca861197af9e5.txt |
| candidate Passed record without expected digest | Yes | candidate Passed/Satisfied record has no retained expected artifact digest; candidate artifact has no retained expected digest: D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\index.md; candidate artifact purpose is missing, ambiguous, or not bound to this exact path: evidence/index.md |
| exploratory record offered as candidate proof | Yes | revision is exploratory or does not identify the exact required frozen candidate; candidate Passed/Satisfied record has no retained expected artifact digest; candidate artifact has no retained expected digest: D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\index.md; candidate artifact purpose is missing, ambiguous, or not bound to this exact path: evidence/index.md |
| renamed simulated controller content cannot pass without device claim wording | Yes | clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: D:\temp\renamed-controller-582d5aadcbda4d538ba6807b66885d8d.txt |
| legacy controller content with unknown mode cannot pass | Yes | clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: D:\temp\renamed-controller-582d5aadcbda4d538ba6807b66885d8d.txt |
| candidate oversized simulation with late schema markers | Yes | oversized clipboard controller artifact cannot support an accepted device-result record: D:\temp\oversized-controller-13a1d5abe0dc44808807c5f8c82e7d5d.bin |
| candidate unlabeled oversized controller | Yes | candidate artifact purpose is missing, ambiguous, or not bound to this exact path: D:\temp\oversized-controller-13a1d5abe0dc44808807c5f8c82e7d5d.bin |
| candidate malformed declared controller | Yes | malformed clipboard controller artifact has unknown provenance and cannot support an accepted device-result record: D:\temp\malformed-controller-a90f95f8e65c45a3a150bfbdeaeea5da.dat |
| candidate declared controller without schema | Yes | declared clipboard controller artifact is missing required schema fields and has unknown provenance: D:\temp\declared-controller-no-schema-ee22c2563dd34bba8f57fcbaedbb0c01.json |
| candidate malformed declared controller without markers | Yes | malformed clipboard controller artifact has unknown provenance and cannot support an accepted device-result record: D:\temp\declared-malformed-no-markers-8bfefc7162db47608fdd05f6e50cf524.json |
| candidate unlabeled controller fields after 64 KiB | Yes | candidate artifact purpose is missing, ambiguous, or not bound to this exact path: D:\temp\late-controller-334a6e18ba4b4b85b5bbfd954d3e3724.json |
| candidate unlabeled malformed report | Yes | candidate artifact purpose is missing, ambiguous, or not bound to this exact path: D:\temp\unlabeled-malformed-controller-3fccb09dd6f548359835ff7c93078f70.dat |
| candidate artifact with conflicting purposes | Yes | candidate artifact purpose is missing, ambiguous, or not bound to this exact path: D:\temp\physical-controller-5cdcceb983444078bcb14d6bb5727184.json |
| candidate artifact with duplicate purpose declarations | Yes | candidate artifact purpose is missing, ambiguous, or not bound to this exact path: D:\temp\physical-controller-5cdcceb983444078bcb14d6bb5727184.json; candidate artifact purpose is missing, ambiguous, or not bound to this exact path: D:\temp\physical-controller-5cdcceb983444078bcb14d6bb5727184.json |

## Artifact hash manifest

| Repository artifact | SHA-256 |
|---|---|
| app/build.gradle.kts | 4f15deeaa78c299f0031e4e458ef9f7413d4549b188043a84b909469dfab017f |
| app/build/outputs/apk/androidTest/clipboardAudit/app-clipboardAudit-androidTest.apk | 814539c631a452c451a81834323d33f9a6e45ea911ebf33c82360b187caebd69 |
| app/build/outputs/apk/androidTest/diagnosticDebug/app-diagnosticDebug-androidTest.apk | a7315f9ca26fe1dd72ed4d14a9bc4409d83f20c7ace5b924b09d27c7d059c3bd |
| app/build/outputs/apk/androidTest/diagnosticRelease/app-diagnosticRelease-androidTest.apk | 6e06feea3f44b7c4d08aaba831f6d7e05790be03296199fff88064e4ff3f3360 |
| app/build/outputs/apk/androidTest/release/app-release-androidTest.apk | c2a0f061aec4733b97c77ba35162de8c811fa959868dfa126fcef80e5aba983e |
| app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk | bb730de2501e48a35807f4bc8f68fbf214573a8bc5e12b078046757c01c1daea |
| app/build/outputs/apk/clipboardAudit/app-clipboardAudit.apk | b19b50fccb74671131729f3e5758ad82b856ed7744c9157445e10a345cf0d8ed |
| app/build/outputs/apk/diagnosticDebug/app-diagnosticDebug.apk | 531e83c7ccf93313f9785f189fd675f626590cb01d3b3bd844b9b3ed8806b30b |
| app/build/outputs/apk/diagnosticRelease/app-diagnosticRelease.apk | 9b8c7ff17cfec6bc5fb8ba0c8582d3c661ae3e2c17996cdce48995f6fdf349bd |
| app/build/outputs/apk/release/app-release.apk | 564402340324bf0c3ea9df132a7b4289e14557f3c32a9792013dd413dfbcb58b |
| app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk | 35f88e1df817ad606c89f28dfe0fa1fd069330b80003daaaaf0de739cd9301db |
| app/build/reports/tests/testShrunkDebugUnitTest/index.html | d9d7c9ac1dec7f0b0962d63d2d87f3316958696354ade169bfa7a1325782e9db |
| app/build/test-results/testShrunkDebugUnitTest/TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml | 39623f3f0dc1d82b22729269bf82a1272270e2c8ca32472711b68f3aba1051fd |
| app/build/test-results/testShrunkDebugUnitTest/TEST-com.chimali.WalletSessionMemoryPressureTest.xml | f167697b0d1376dc16a1d8fb9e28a81575322a7154f8eea40bee7a9c592d034c |
| app/proguard-rules-diagnostic-probe.pro | a9c65913a980f263ceb835da89563402c0ddba85675bcbdc5a2c660d171d2721 |
| app/proguard-rules.pro | aeca9d7ce6763909e5ae0002f8c1da7ad0711ba38702cf1e50edd95d86cc452d |
| app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java | a0818fc7dc86eb07107289c60acffc8e4fb1ef756206aadc86f44a74bd2cf7a6 |
| app/src/androidTest/kotlin/com/chimali/CredentialCryptoProviderTest.kt | 5199d3b5a576a8ef56266d31848a24a83f6c5a52853321d0d61f5596b0e0ce96 |
| app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt | 177e4545050138c606f7a0502ca7dde99e6dafd335517035062b809a539cd5d7 |
| app/src/androidTest/kotlin/com/chimali/navigation/AppShellWithOverlayTest.kt | 02ff13057c6b689e477d4e7c7cb4512af6d76a965b78905072e8874172e5d3b6 |
| app/src/androidTest/kotlin/com/chimali/ProductionAppProcessRestartTest.kt | efa42f036f027a93da34097c25054bfb7eb6d64220caef6dfa59d1debe061781 |
| app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt | 7e4704c37e2173a861613f8ffbd1de2d37c87ce803aafdfc54f90e857f94bf67 |
| app/src/androidTest/kotlin/com/chimali/security/MainActivityPermissionDiagnosticInstrumentedTest.kt | 624845a7c5933183aeb142d14662864a4928e63792f520f479463b584a3f95f9 |
| app/src/clipboardAudit/java/com/chimali/security/ClipboardAuditApplication.kt | 218598e07a80bfedf77eabd0db0f31537ae1efa73c3ae052e04e990f661a7cbe |
| app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt | 069d80cabe960d3d7c5db795bfd74e4138291169eb0231899c562ddb25d0ee66 |
| app/src/debug/AndroidManifest.xml | 62f1852626000d6fd41393fdf39ea368332a6a44200faf1f22b6945d66362fc9 |
| app/src/main/AndroidManifest.xml | fd8eaa55e0bf2ebcc99a53029fb8b57212c8cd7d7398440db4a3c47c91ce6eac |
| app/src/main/kotlin/com/chimali/ChimaliApplication.kt | be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5 |
| app/src/main/kotlin/com/chimali/MainActivity.kt | 62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e |
| app/src/main/kotlin/com/chimali/navigation/AppNavGraph.kt | 70c274881749a23183c85d9cc51fb3ad4df5448b7beb74b5ff41dd1511957404 |
| app/src/main/kotlin/com/chimali/navigation/AppRoutingState.kt | 7e91342b71d94793781c4f48636efc3baea061bab5b4a223ceea9f0e5f3ec3b8 |
| app/src/main/kotlin/com/chimali/navigation/AppShellWithOverlay.kt | a424e32af2bfac9a6e68cce7649a21bd68a5cddd6c866e209144933f4eb1de4d |
| app/src/main/res/xml/backup_rules.xml | 865cae97840e81b9950d70457a05c5c1125a68364b0a83f44cd3daa030bc7e96 |
| app/src/main/res/xml/data_extraction_rules.xml | cb029b35db0e976c087100424e16e14a6256b46962398887520e51508c3b5842 |
| app/src/test/kotlin/com/chimali/MainActivityPermissionDiagnosticTest.kt | 4724d09b6a9f6a63f209819e12051778d0f52d4e9857c24508c4d236ee4cf692 |
| build/security/clipboard-observation-mia2scheduled20261116.json | c76fe795edefe821ccb8989b298ff9b502f744f25fe128a3d16704858a678213 |
| build/security/clipboard-observation/clipboard-observation-asus35_sched01.json | 9a051e43109d657d669af55bc2c87662fcf093bb1159223fe3a3d7a9c83748e1 |
| build/security/clipboard-observation/clipboard-observation-codex20261114_appsw08.json | c0a3d9000be5f8f5cb76b82c63dff7b14e35397a62c975af88903990d011aa52 |
| build/security/clipboard-observation/clipboard-observation-codex20261114_sched01.json | b3c55035fb60ad24f7a5bd1bb860c8d27d90a029dc74d13bc8584ef28f9b6bbc |
| build/security/clipboard-observation/clipboard-observation-codex20261115_appswitchfresh01.json | 6eb0cd67a71fdfe6359f9ea0a1e518000b6b13a57b0f9ec585c95c78f8154aa6 |
| build/security/clipboard-observation/clipboard-observation-codex20261115_appswitchguard02.json | 0a455cf5cc510e6ae224671ef6cd4f23f922e2fe2e3a97cc73782adc97be217f |
| build/security/clipboard-observation/clipboard-observation-codex20261115_mia2_appswitch01.json | f23a4ef75034480a09141d09f76aa8b28a8335847d46d96026951ac497019d69 |
| build/security/clipboard-observation/clipboard-observation-codex20261115_mia2_death01.json | b19144992993523a200666431a44cd3d9f448ca8986011abcc1a433a124c6b2e |
| build/security/clipboard-observation/clipboard-observation-codex20261115_mia2_sched02.json | b855602d3aca7e935d53610332a4fbad5cf12507cfa5063292d59eb258442bd8 |
| build/security/clipboard-observation/clipboard-observation-codex20261115_sched_fresh01.json | 69c364e5c5c9804d579ade36f98abe49a09638b1e532c5aa0a04417bdfc544f1 |
| build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_approved02.json | 843f697241db6c2d1311ff8f2cd497f24a5045922630f03a6d7bc55eebe0836d |
| build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_sched01.json | 0c9bdf1efe18834a8aa7e8855468d9c06ccfcc2e97f95e4a8b4c28479967be5b |
| build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_sched02.json | 0bc3ad8ea0dba3a62eea3ccf908ea11bb3164975d4d0494f5a62ebde23a6097e |
| build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_userapproved01.json | 153d67a531e8c4afa2abc1f095d329622581b8181476b116825cb48a381572f4 |
| build/security/clipboard-observation/clipboard-observation-codex20261117_api35_postisolation01.json | 04dc7980e1312bca11fb0c3ffb33c8fd7e3f9d97a869a9ebe725178624f140c6 |
| build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_approved01.json | 2d47dbe017dd3b9c548da8b0765eb0fb3397bc207ddac8f2e86cd87c35645b85 |
| build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_appswitch01.json | 24a4490547f19c518d5e17eabda625233e1c1ccb7c0744aebaaaa0631b65d99b |
| build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_procdeath01.json | 3cf3514bb27b8de70632689a8b6f5185ad580333efea5e6ba794a89edb0702ce |
| build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_userreply02.json | 370c936d78b89043e1740ad3d02a2db3222a8ba47a97b2923199a4ff7bf35548 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emu_copyreject01.json | 8b2e9bc63c1811d5be2011afc008cd19cd6717b33135e944b43111d0b2d62f9a |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emu_doze01.json | 0bf1d74c9143ba69c785f620599d9838166e6c73f8da1ceb77ad43c6e90cd63d |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emu_repeatcopy02.json | fb4940493789285fef9afbe1394b00369e272b97ccce98018e62f929eec6a0fc |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_appswitch01.json | 12613717d7565856deabb649bdd942cebc22adf77955f64b73efdd70fea46fea |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_clipreplaced02.json | 381ae748a02f404641dc40054be90820d2c62e6fd76775da64a55e0d8f9b1949 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_clipreplaced03.json | 3f309099338172c90e48fc060d7f016288e728a49f55c4edb7398e3bb61a4100 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_death01.json | 21fae6712929dca20d86a799d0d17a84cb0e2212c4690bfb74174f7dd31875fd |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_locksleep01.json | 751d7ecf8f39d0533cced2289bd1b84dbd4753b7535f3bcf2b207bec2bb99799 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_locksleep02.json | e44833f2bd7bb6384cb63a6fd75e88b03cc7736c1fcb87794f7527dc91ebcac5 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_manualclear07.json | 5c2ad822f4246a9a5f54e8f37dae2919ddd672cf3cc611b5201318adc86c1768 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_sched01.json | e74a994ff801fb0d95ed248bb9cda12a46d1c57a2628b873ed369c6588cf7d69 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_clipreplaced01.json | 7e10686a364fd5b9cec013a7204c6a0d12f02ffbe4d5b6c3d6c2c5df715161ba |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_copyreject01.json | 140812e76d41e34921ebbb49dde34552f23b0bac5e6d38b70817f8e590d52f08 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_doze01.json | a50c3ff030ffc5558ac917b6e23b2b468248fcd778b04717a114882e7f84b8c2 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_locksleep01.json | de82326e23467d3f794661b411198c23e1131daa63fd54b85884ec7851b00598 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_locksleep02.json | 4c73577200b4028c17f74b11fcb09e4956e213279d4ba39cad6fb82715693a30 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_manualclear01.json | 0e73af17e12cf99e55463c70bc565144b12c5e9a8a293dfb4d55bff2c6c7879c |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_appswitch01.json | 798d3f52c2ce6091e9a4e7702d985af8f6f9abe7642400e782634b44da3f51d7 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_clipreplaced02.json | 975bed563e5998bf8fc4de97e5c70e51589de81a14acee191d307ab83b1dd1d1 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_death01.json | 8f578213bff4c07be839963fe63e57a0f75650e1b5c518776b07915978048bfd |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_manualclear02.json | 688e5baba1df27a58e11834f3d43f17672d14d6e9a7ae8d4d70d42b3d1319e79 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_sched01.json | b4a6dff587ae7426ff64c019fb2567d679679d1ad5179d0cd78e40d0497c561b |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_repeatcopy01.json | dce51b555f0b06ba4a16d4cf778efaf5b148977bceb436ca3d354b6994dae0e3 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_sensitiveflag01.json | 99cea3ea27e0b5086388cdb40ae490bf55ec968c8595dd4f701825330ed16d3a |
| build/security/clipboard-observation/clipboard-observation-codex20261119_moto33_sched01.json | 7fccd37a54228863aef4cda285bcf2c7e549db53d0b59217f0b577a3f6ff2807 |
| build/security/clipboard-observation/clipboard-observation-codex20261119_moto33_sched02.json | da57240c996154206bd77896a1d223e213f0be44c37c74cffab6146badf6fce0 |
| build/security/clipboard-observation/clipboard-observation-miA2_api29_appswitch01.json | 437638004a8f4057b80dab6e25969cd4323df7a09b2b3018dc6c4aef295f6475 |
| build/security/clipboard-observation/clipboard-observation-miA2_api29_appswitch02.json | e017c230b2c231295474cc19a4c74e1fedb8c3eda3afaa09c9d63506fa3bfdaf |
| build/security/clipboard-observation/clipboard-observation-miA2_api29_appswitch03.json | 08a1d3533588cc02cc5a05a0c68c709fa3adf2eb5ded7b2f288e2578c8be8820 |
| build/security/clipboard-observation/clipboard-observation-miA2_api29_death01.json | 7dd6bc8b3a69a8559883719563a0441c92088598c533036e86e15c552ef149b5 |
| build/security/clipboard-observation/clipboard-observation-miA2_api29_sched01.json | b5e51bce0dcfcae9e9ae30186e5d93528f1680db0530ec5c5c0686b9d0f7b493 |
| build/security/clipboard-observation/clipboard-observation-miA2_api29_sched02.json | 017155a39b4e23df6b650c5b80f2d0e63a5ef2e6a48a9f1698124260bbddd50c |
| build/security/clipboard-observation/clipboard-observation-observer-preflight-20261114t.json | 37cbfe44d54f3b31e83b137f73a47ecdf212e43721ce5486f503877ce44975bd |
| build/security/clipboard-observation/clipboard-observation-observer-scheduled-20261114c.json | c70718598d294c71c40d11923a126ccfedb7fcad2d72da9e9be619e59dea0d3b |
| build/security/clipboard-observation/clipboard-observation-sec065emu_lockedsleep02.json | 1f5b9f4e1392592aa5fc1d07af115a72fabb01bf505d20c76877ee9bc7219ce9 |
| build/security/clipboard-observation/configured-diagnostics-diagnosticrelease-asus-api35-20261120-candidate.txt | 4569b921c23daedb3bbe894a05d3e00dda9d8d4e53362115d616d5408dbfbc08 |
| build/security/clipboard-observation/configured-diagnostics-diagnosticrelease-emulator5554-api35-20261120-candidate.txt | 330a853869aac5db73dfab921bb075b3e8db1aa2e4cf7a790d632aba9947b25e |
| build/security/clipboard-observation/configured-diagnostics-diagnosticrelease-mia2-api29-20261120-candidate.txt | 3a9b87715cbae7e58027b9dc5368dba5163051e9ef20c3dbf3570ecd667feb84 |
| build/security/clipboard-observation/configured-diagnostics-release-asus-ai2302-api35-20261119.txt | 5edddf4142ddca63943ea00a734ec4e3d9a117fb4653a12bd71d4e277030f904 |
| build/security/clipboard-observation/configured-diagnostics-release-asus-ai2302-api35-20261120-candidate.txt | 34e788d1064df9841e1ca3d7fce454d59f4a54b8d1fd14c433b0d5b61e0ec157 |
| build/security/clipboard-observation/configured-diagnostics-release-emulator5554-api35-20261120-candidate.txt | f8193fd6f57b00ecd7886d5dbbd3a924c35a8cc6ae3c91440a99f7bb4d5c46f3 |
| build/security/clipboard-observation/configured-diagnostics-release-mia2-api29-20261119.txt | 8419d711229e5c26b848ebabd4ba110312a792c63fdeaed7fe82b2c4bb534025 |
| build/security/clipboard-observation/configured-diagnostics-release-mia2-api29-20261120-candidate.txt | d89eaddb593badeab49815f254bf894b846016f977d3993f805b03558c2352fb |
| build/security/clipboard-observation/configured-diagnostics-release-mia2-api29-20261120.txt | 453d0fd32fa531bff69460b772664bfcc3441fac44e3ec9242413bef514078bd |
| build/security/clipboard-observation/configured-rotation-fallback-api35-20261117.txt | 33f2236d3e7f831b93cdc5c6b0e3cb0627fa7fe5ad0a0a206658244e2683d849 |
| build/security/clipboard-observation/configured-rotation-fallback-minified-api35-20261117.txt | 03e102aadbf68b1110e8e5324ea2008b4d6fd80b8fddc78f52c33de03eea3b2a |
| build/security/clipboard-observation/diagnostic-logcat-debug-api35-20261118.txt | a53baafefaf9b61a8f0c66cd94fbbc35047a128ab1d331b3de82ff7d07c9e424 |
| build/security/clipboard-observation/diagnostic-logcat-release-api35-20261118.txt | e2bbc1ad8eda292401e80da4facab80ff7ad429d9544caeafbeced4df5f1fdde |
| build/security/clipboard-observation/diagnostic-scrubber-debug-api35-20261118.txt | ae951fa0bd9b8e7106de2191e36e4978ef0d6d21bfd78ff92a3663139fb301b5 |
| build/security/clipboard-observation/diagnostic-scrubber-failure-api35-20261118.txt | 0be48c194419e7d933d86b2ef777a7d6ddb4dbb7ac64a94ae462edd857997381 |
| build/security/clipboard-observation/diagnostic-scrubber-multiline-api35-20261118.txt | b204577614d610520e4102f338031159473880f072a1268139b7e450237aa7bd |
| build/security/clipboard-observation/diagnostic-scrubber-release-updated-api35-20261118.txt | 33f7363e96d1260df72c85f5f6fb1227d80e4f875973c74f8e39351458f52267 |
| build/security/clipboard-observation/direct-performance-logcat-debug-api35-20261118.txt | f6ced4dfdb443034e1d80f2a8b548036ea051aa826570604fa917b94b5f1d75b |
| build/security/clipboard-observation/direct-performance-logcat-debug-disconnect-api35-20261118.txt | 0fffd59490b8f1070cb1816b4f1f1a344180e709f40b663743bf387280029a2d |
| build/security/clipboard-observation/direct-performance-logcat-release-api35-20261118.txt | bb9f27f23697b5e2274f0c3d70f3e7a4a8a5bfc3ea9c29d60c6ba7a0ad4b0810 |
| build/security/clipboard-observation/direct-performance-logcat-release-asus-ai2302-api35-20261119.txt | 4f85fcc8984645740872a139a03c19cbdbdc584e6e99184bd729baeda734e16d |
| build/security/clipboard-observation/direct-performance-logcat-release-emulator5554-api35-20261120.txt | 7bec436c4e0500ee3cb021be2b18f485b17433ea12cc09e23e20350ae58932ca |
| build/security/clipboard-observation/direct-performance-logcat-release-harness-failure-api35-20261118.txt | 7b47b18bc5890bb4d20e66934249c18d5f78bb5fc5e42f34b71be9d1f931cd69 |
| build/security/clipboard-observation/direct-performance-logcat-release-mia2-api29-20261119.txt | 5862bfdd8d73ba0f1ab1c773ffca5d99c0dc27d5b5483280cb39b39135d7d326 |
| build/security/clipboard-observation/direct-performance-logcat-release-mia2-api29-20261120.txt | 37a18dd4372fd1284937fba10bcb45d0b33eccfacdaf807be2938b0331a7b2f3 |
| build/security/clipboard-observation/direct-performance-logcat-release-stale-target-failure-api35-20261118.txt | 1194d397cfaaa43a95cf053175d0576d66ac908eb28ad7f595ab83b341139ac8 |
| build/security/clipboard-observation/direct-sink-diagnosticrelease-asus-20261120-candidate.txt | dcbac79f5dfa9ea319491f46dd65245ab0d9fce2807ae7dd89b72bf601ede7f8 |
| build/security/clipboard-observation/direct-sink-diagnosticrelease-mia2-20261120-candidate.txt | 43226453b9b291a0534e8e829964af0c6146d253ba060b4be2fc8a3db5749524 |
| build/security/clipboard-observation/permission-diagnostic-release-asus-20261120-candidate.txt | fec9725de2a89bca46bf9a503cfbf3fe864e11bbb220c56133e73e3a3f695212 |
| build/security/clipboard-observation/permission-diagnostic-release-mia2-20261120-candidate.txt | 51ee9fd7b59e5c71418714d0b7656456de28539f588f0d4da0316c0bd533ccb9 |
| build/security/clipboard-observation/preview-mia2/p2_7.png | 7244b211240d6ddd64e81b68b60789292255e3a37fa7451950482aba2f502f50 |
| build/security/clipboard-observation/preview-mia2/scr_3.png | 5ec0c4dc88d3f41c0b947832fc0030e956384c354c2e43f63bc64336ee3908e0 |
| build/security/clipboard-observation/preview-mia2/ui_1.xml | 6d79ef9373739eaa8f69fd2f584f249f52b6d37034a77a7165a6b90aa09b0014 |
| build/security/clipboard-observation/preview-mia2/ui_talkback.xml | 6d79ef9373739eaa8f69fd2f584f249f52b6d37034a77a7165a6b90aa09b0014 |
| build/security/clipboard-observation/run-controller-before-guard-codex20261115_appswitchfresh01.ps1 | fa58bb95c7667f6ee332183539dbe3a33b1db404c15f3b28f27b1a223e042e37 |
| build/security/clipboard-observation/run-controller-codex20261115_appswitchguard02.ps1 | 0019751e1a1a24d4c210c23901ed47b201e6e2ad96ced6430aa88dad2d1a4417 |
| build/security/clipboard-observation/vault-connected-interrupted-20261114.json | 70bbeb42498420a78c8c3ae6be7cc21e26555363f2dc936381d5b0f699b42bd7 |
| build/security/clipboard-observation/vault-ui-api35-codex20261114.json | 0d30f7281aa0e65935ae1b40fab1f75f56692724a14fb6d4ef9eae245c2942e7 |
| build/security/vault-editor-background-api35-20261116.json | 279a9defe89ecd1b2518939657bb6341477f97402b141544fe93bcca6fedb984 |
| build/security/vault-list-lifecycle-api35-20261116.json | c9fa9a585bab3b4d6a1f1b7e0918d5c373c5365ba5f28cd13c420713b1d17090 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_active.analysis.txt | d43314319ed21fc1080aea72ae6a8223974cc36cc0a0809fff79a0bac43381dc |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_active.hprof | b8472c9a0dd0a31c7e091fe87ccd1e9958c0481815bac7ae9719fdad5a6069f9 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_baseline.analysis.txt | 48a68cd9c9599ef7e3794e3b972ca7106d7a4f414237c370ac413dc6ec054d50 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_baseline.hprof | 875590e150f51a0fa4974cf47d995a4fd4b3e02d8fa86f3db4382ff73cda4a14 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_capture-summary.json | d9fced2920b4307cc69ab3eb0a5ae08c5217aca82cad851feaeb3ac22e3dc2e8 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_expected-markers.txt | 37ae67b2c74173c2db70e704e4f902c4ccb5f6d5a85e81c37278c5b09299e6f7 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_instrumentation.txt | 8625234ff0c6df12524467f45ebe2c7132c8c1a4d36c98104d5e4f26e304ee73 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_terminal.analysis.txt | 74148c07b92a9286f39e4154402f294fc4f7a4a565ced426dd9d44d4b467dd0b |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/sec065heap20261122candidatea_terminal.hprof | 68a232e8bd6b640f38cb8e00fb3a7547442573c627d16a32043dc609877c0c46 |
| C:/Users/octav/AppData/Local/Chimali/SEC065-heap/tools/HeapMarkerInspector.java | c51b91c054b50cc0fac8bce7180cdd99d2c288057432d657458caee630cede49 |
| core/bluetooth/build/reports/tests/testDebugUnitTest/index.html | 724c435dac1adf713695845e496d3c56691e56b175864e642a2541fae8f4d080 |
| core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/api/BluetoothHidAuthenticator.kt | 656d5c8daa1c9ea40a173e24527ba1b6b2a6eea49cda5527c0172a560a47d5ac |
| core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/di/BluetoothModule.kt | 0f6763ca99fec0a6fa4a8a32e147e3fa84ef3cb65fd5f9b48f5fc84672009297 |
| core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt | 2d9724bd70da9c924177edbb46cf1cc9eb771ebb0f791af78b0bff85a220add9 |
| core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/util/BluetoothHidConstants.kt | 6d816900a2115b6ee5512751c96be22bf0e1b70d243599aafa0010f60c443fb4 |
| core/bluetooth/src/test/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImplTest.kt | 0bb3708ef9054b8c4d3b5a83c551118f917e87711944bd500f8f540b65f6f9a5 |
| core/common/build/outputs/apk/androidTest/common-androidTest.apk | b6ef64d654b635530145f77c06b7786d75ffd9fa9bd51cea8384cc626ac87b66 |
| core/common/build/reports/tests/testAndroidHostTest/index.html | 5c2d61d4c89532464f2ef93c2242479d1f51c1cd7b34beb5af983a981e83366e |
| core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml | f15e6a2652f90a798ad9d57c32c69a506c4d1ab650c8d042c48fbd93de6a970a |
| core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.common.datastore.EncryptionWrapperOwnershipTest.xml | 6485e1279ce6bdaa39c4a92827e2257f92b47da625b27b3dadfb4ffb9b70c205 |
| core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.common.result.FunctionalCatchingPrivacyTest.xml | 12f861e4a9cf54f1b4bf21a801e6c5cc20bbe2e4f9bead3ea26ca581c0b510d3 |
| core/common/src/androidDeviceTest/kotlin/com/chimali/core/common/datastore/EncryptionWrapperTest.kt | 5926b464c542b7fbc05c329194144518a3e32e3f96f02909906cb25edfdf3318 |
| core/common/src/androidHostTest/kotlin/com/chimali/core/common/datastore/EncryptionWrapperOwnershipTest.kt | 5b1e10357f10d4959706bfa328e5d133c87f32a919de65b10e67583ca397baba |
| core/common/src/androidMain/kotlin/com/chimali/core/common/datastore/EncryptionWrapper.kt | 992d82738640a6b7090664c90dc99a9231318e0b604a487e4bf487c013b923fb |
| core/common/src/commonMain/kotlin/com/chimali/core/clipboard/ClipboardError.kt | 2ab3f35db9d0c1d9218d42a6415445a42d4947ade4452a9da7ccc7d42fe08433 |
| core/common/src/commonMain/kotlin/com/chimali/core/events/Fido2EventBus.kt | dd4cf71f2b648c25e5db3896b3d9105424f375da8b102fa08e93f15c1f44b60f |
| core/common/src/iosMain/kotlin/com/chimali/core/clipboard/IosClipboardManagerService.kt | f045e0619abe0a4249da322270fdf83af5e38374a38db0387449217a25a05474 |
| core/data/build/reports/ktlint/ktlintMainSourceSetCheck/ktlintMainSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/data/build/reports/ktlint/ktlintTestSourceSetCheck/ktlintTestSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/data/build/reports/tests/testDebugUnitTest/index.html | 3db472d1d8153c1bd1a03843a5929575dc03eb19f806a1e564957edbeed32b86 |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest.xml | 97f6d34272186091c6c92b09e7fe95c8da5186282adf7e4935795ef746b911d8 |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml | 04ef3904ca7d4a254bd7cfcb8b5a2ddeb3d705d7c1a476f509a5478db5f3ae1e |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.SnapshotRepositoryImplTest.xml | 8b1fc0dbfab8cb71315dcee6b8973e17f7dcfb91121ae64c8c3e265357c8aabf |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplIntegrationTest.xml | 20aecf487a3531c2d67f7b66b49c30346fd5de967bc1e4485334be3292706027 |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest.xml | ecc4bd6edea2d6e2dcc063ae9d5e9471fb427cea50b1708f921903636310b961 |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest.xml | fb22c60b970d9d111fc13ec675b78eecd3ece714bc893364fca7fa6adc37f63c |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultMetadataBufferOwnershipTest.xml | 0c72c3bcb5785f1d2d6b589db90755174a3881bc7c468633dde7bdc4ea6de5ff |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultMetadataLegacyCompatibilityTest.xml | aa4201a114c611e27cc923f491c4f72b67a3ea6cdeb1d1283b584f711e9e55bd |
| core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultMutableJsonCodecTest.xml | 451e19e6af254e29ec2ecb4497d13e9762aa26958c476dc98b9ebf7239928ac5 |
| core/data/src/main/kotlin/com/chimali/core/data/di/DataModule.kt | 3673923f3688e66671fb05f77d4f697423bd96a14067fe65d132e3afe72387a5 |
| core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImpl.kt | 4a4d9c673347782081ebe9d1450b181189b09e31e5747bdfb9073bd4e3863642 |
| core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImpl.kt | 3d6e6088b01dacc9a14d87c908605a32e118ea618e2a4ad01b2f762c305c00a8 |
| core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImpl.kt | 18d0a23726eb0792b1a951dc473db9411a1d16b55063605ecb359b28712b60ed |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImplTest.kt | dfd59f1f12c88e2f0cfa7dcee56ab3ebe83a76c416742ee8cea83808b5fc0c7e |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt | 46948288e41cd4775a4272dffd6b7f7c2988a5907f06f7dae9f8a70bf1a47f19 |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplIntegrationTest.kt | 44a02c80d5919e5340962fba0a3a4958e1e786e946239bfb5526d5a3ddd5085d |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplTest.kt | 2fc82001e1432eb63be7d1b7536b3f08fc4aa2c54ee67e17a7b8010c94fe7358 |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateSnapshotReplayOwnershipTest.kt | 8ef99f781bbc303bd04dc5830c57f1727f7f0e12188b63b6c41db04328a60fab |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMetadataBufferOwnershipTest.kt | 0bc568d299d6db0162ec0765b29e046fccdbd91ad7066f150d0188c33c12ede5 |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMetadataLegacyCompatibilityTest.kt | f80f4402f22412be587b252e2bbb2f107585950f0b181c23d867db8ec99f3f4d |
| core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMutableJsonCodecTest.kt | dd3354fe52ae4cf65214b806a9c31e8a5e30136db06c1166c09b5ad85ea6f7c6 |
| core/database/build/test-results/testDebugUnitTest/TEST-com.chimali.core.database.EncryptedDriverFactoryTest.xml | 8e326bfe9326ea112d866c2b45ae00d8efd6bc819746924bec0e457a81c9fb12 |
| core/database/src/main/java/com/chimali/core/database/di/DatabaseModule.kt | 848c7a1c2f2e84d6f35759f2c207611dbd78e845fafb7c402776378811fd1307 |
| core/domain/build/generated/ksp/android/androidMain/kotlin/org/koin/ksp/generated/DomainModuleGencom$chimali$core$domain$di.kt | 0fd754307e758b3209d091e0f6f4bd4501d81c810858e96add0ddfe52be925ac |
| core/domain/build/reports/ktlint/ktlintAndroidHostTestSourceSetCheck/ktlintAndroidHostTestSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/domain/build/reports/ktlint/ktlintCommonMainSourceSetCheck/ktlintCommonMainSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/domain/build/reports/ktlint/ktlintCommonTestSourceSetCheck/ktlintCommonTestSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/domain/build/reports/tests/testAndroidHostTest/index.html | a6c2d2671e0852e1a1c57da30e8255fc2bf11a6c57fe871d2f9641c787d32d51 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.OptimisticConcurrencyExceptionPrivacyTest.xml | 1fd1628ae9670e80963cf0dd79377d190aca3067f3d75d05c89648fb349ba371 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyDeciderTest.xml | 348c794a97a089249eb8aef64c989cd943388e04a4a4a06a892a01c872f8bb87 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyEventPrivacyTest.xml | 014d432351297f117476bf045fdc9cdddd3e0bc0abd70cca5663faa6e4129386 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.SnapshotPrivacyTest.xml | ffd78fea8c27ce521d4ae671eb2f39a3c9dc17c90cab672db4d36a0318ed5330 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.TraceEntryPrivacyTest.xml | 8e1a9834de7809e378083dc5bf260c3bceec52e5cfd93d95d9294968b38039fc |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.vault.VaultDeciderTest.xml | 5f9185c5096b4caa8953c63964304b02a6e8b82de8cbadcbc638e7604fe6475b |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.eventsourcing.vault.VaultEventPrivacyTest.xml | 1d6132506b47ebdf06b59e80520306378729e710ef12b0bd048a57e1d12f6097 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.exception.DomainExceptionPrivacyTest.xml | e8f3b0f627700cbb8432ec61779bda7122039e1190e61cf74df173b4f6d7916f |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.ConsentSummaryOwnershipTest.xml | bc928ad83eff80bff2c2b7117f2c1365203ebe0ff72971a77d17332a87408441 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.CredentialDiagnosticPrivacyTest.xml | cf461fd309d0e0e1421066bba428f88f16734be507d83e55fdcdce681f2ab289 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.CredentialKeyDescriptorTest.xml | 2382e282b33e787f222d87f46a36bb0a796b70a0c0b9351fead9b49d338a728f |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.CredentialProtectionPolicyTest.xml | 62712b07af020030ad9dc7465e209beaaad66dd0d7d452bb81e6751eadb25a8c |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.CredentialSummaryApiPrivacyTest.xml | e5130c5d58a0fd2b008fa0b15a4d04ac86e9176e6dc9156dcd8fc238f66fc2bc |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.PasskeyTest.xml | 87e8f58b787e36838794bd32a1b823078527f9e4d9757e1b0059e6e8a9670aad |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.RelyingPartyOwnershipTest.xml | ae631d603f995a226056b5aa0a4de8321635c2ae80a1c91a87494d2f176fc8ec |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.RelyingPartyTest.xml | 4ed1f6abb3696877a431a63c1dd34139289e17a3be30cda02ec32fa182539fc1 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.SensitiveTextTest.xml | 12efb8129bbe7d10b78f07600afcfae2140396260c55fda59e2b076cc3dee9c5 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.model.UserConsentRecordBehaviorTest.xml | 66416848768a2821442516d9de88f214696853ca6fe416c617a419abfefdfa0d |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.repository.CredentialRepositoryTest.xml | 0a6751689606bedb21586a7ac2de777f4b8c15c17b3fb203c4f27a8779787f93 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.valueobject.CredentialIdTest.xml | 8715f7ee4e987a7b48e8f8a68cce01ccbe5d62a24ebbf8f0376b9060c4d95222 |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.valueobject.RpIdPrivacyTest.xml | 6d3f62d76db1a7a253d3ac9341f12e5d61d2c6d1d4113b90f2bcb21c6df19d6a |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.valueobject.SecureRandomStatusTest.xml | 056cece8a31ba797307b58e502edcc32287e08cc9a576dac5ebc2e4f7ef919fb |
| core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.valueobject.UserIdPrivacyTest.xml | 8acd21080444050244edb55c6f6197aaeef31288f2b9bb3585fc113e788f5889 |
| core/domain/src/androidMain/kotlin/com/chimali/core/domain/valueobject/SecureRandom.android.kt | 5b5bff112daa01d24290c9b9e47e6b0250bf1a474cdfd0b3a6c5f435068a96e2 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/AggregateService.kt | e52c8df7a79aca5ada50652de3d492aa80bda9e7dd3a84a12da74f216564bfba |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/DomainEvent.kt | a444b08fd4efe78f43e404617b5af635f096cde6d331aa22003f69bf48ef80b1 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/OptimisticConcurrencyException.kt | 94aa97b41a3d9aa45665de59fef1a36eb949d6869da4a85f8cab13623a66fe65 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyEvent.kt | 38fc517506c802a0844c7b6d35bffd9779a050208921b8c6c7a65c523d945324 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/Snapshot.kt | b4e310c65a41f0a38c639aac1a1ea2e347f6bdccc83fe78087b90267f650e211 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/TraceEntry.kt | f293b78c66b6608720f6ec7758b3b07b61351f23f02da163d5a467856b7a21a9 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/vault/VaultEvent.kt | 8206205f7b1b9ebb9c1187d4d280d3bc5e94d942fa2e27e431926d5066e97fa9 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/exception/DomainException.kt | a7ffad679fa6e52871f739fb08d904b320f57e9298bfb76a872cea803a718724 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/CredentialKeyDescriptor.kt | 45159797b5063d31e3b4b7e99d6e529c7bd6653ca94ab74367ab1053145a6bf4 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/CredentialSummary.kt | a972ac4299f60e7480ac1ab6442b0aeaaad15e174eb5d8aaeb9cec99083f9a28 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/RelyingParty.kt | df1494b85acab0862b6485911880cd8bcaec16fb622f0d41cab0ad219cf9cb76 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/SensitiveText.kt | 1866fc402119e6cdceec600cb35ab3906f04efa733db69c43f3f7d95b8b8739f |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/UserConsentRecord.kt | 373c094b1c13134687bb9fc26d15ec7c05185137f4136b9b4279aa65a40e7f8a |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/EventStoreRepository.kt | 7404ac53611d9427595674d8ba2c03bad1889208fd870c05d41f7501a372b96d |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/SnapshotRepository.kt | 4ba326f0b8f9683a047c63616667995c09d03bb11be11921d25abf6ff7edf225 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/CredentialId.kt | 28104c28cec6419127abc9757afd54af9105b9adb502d1c68ce9ff37b5966108 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/RpId.kt | caa48f45e38eeda28cbb91adda6a9d5e72836ec6bc85a2c12ff5ddd6815512ab |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/SecureRandomStatus.kt | 8b36345ed77de4db9967a8e137fc68a52f2cc472ccf542b7835077799340dda8 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/UserId.kt | 23da78b17d72089684df8933ee1e42cbb91f2796157d4b51b1901e28f22a58be |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/OptimisticConcurrencyExceptionPrivacyTest.kt | 5252a071632d7cd987f1d45912283fb3a38c3e81d58e3bc086c43cd6bc035195 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyEventPrivacyTest.kt | 4047bd77e592f728b3858deea176a8ef30f265731c4ebb69f0248f682aabbbde |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/SnapshotPrivacyTest.kt | 070b546d46d9df98016e0c36b8b47dae765dca305cfea6b930dfb11fe67684f4 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/TraceEntryPrivacyTest.kt | 0d5ba1cb2878c1c6369830a4a5640bb3ce799c70a17ef1f51ecfeda57862f26f |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/vault/VaultEventPrivacyTest.kt | d2f5c0ec5f7ceb589efa045e3e872d7358494ce7fbd39e1a2609b23ff7c71a40 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/exception/DomainExceptionPrivacyTest.kt | 6a1ba18ece886a1872af42332cc36bd993d14f701294cde4b7750c5a258233cf |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/CredentialKeyDescriptorTest.kt | 8e1e73ea0485b7f89e23b63b7c35771300c37bdf8598b2fb4f3acda0013c7627 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/CredentialProtectionPolicyTest.kt | fdfdff0aa1ea7bf2df6358fca90a994f788271e874e38ba6800932ead0881a81 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/SensitiveTextTest.kt | e53a4d99ed59e9a3b19cfdfc088310cd78a60217c8c02a68bde92638f422f189 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/repository/CredentialRepositoryTest.kt | d36e22f983ae09dcad42c1e80887d12f9eea542c5823bed1f4310d269cb66faa |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/repository/FakeCredentialRepository.kt | e7025af43a3d28146ed16779056b4d247101f5defb47115e343653b2a87630e5 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/valueobject/CredentialIdTest.kt | 98c747a1cc199271a3a3d563c1e0fdd731af8e2296f039316041fcf70fcf352d |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/valueobject/RpIdPrivacyTest.kt | d70577185bff357cb5e9c0c709b3e35fefb97110c8a7f478ce151e3913daed2e |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/valueobject/SecureRandomStatusTest.kt | a0add0f1be634f9b2cade574b4313802dd4703a32dc850d30c8b2c29cf8e5f0c |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/valueobject/UserIdPrivacyTest.kt | 211c166a09f2deb482deff81df569ab6ce1dcbee5b7c34150512f1055c42c913 |
| core/domain/src/iosMain/kotlin/com/chimali/core/domain/valueobject/SecureRandom.ios.kt | 3dcaa65e8a6ce57a87e8b312f56f39e5bfa540f459906336c0c40fb4fbd200e3 |
| core/security/build/reports/ktlint/ktlintAndroidHostTestSourceSetCheck/ktlintAndroidHostTestSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/security/build/reports/ktlint/ktlintAndroidMainSourceSetCheck/ktlintAndroidMainSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/security/build/reports/ktlint/ktlintCommonMainSourceSetCheck/ktlintCommonMainSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| core/security/build/reports/tests/testAndroidHostTest/index.html | b9624a1cc0b493cc6ac9e01185b6363e7cd747fd566bdfd9c72509b3a459e1f3 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.biometrics.UnusedPlatformUserVerificationApiTest.xml | 0ef4e4cd7457b84a5e28eb37cc2c6a0be2ca62702612356d9e1651386ec19048 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.hdkeys.HdkP256Test.xml | 23ccdfa6cbbbda7742ef191b5760b44dd076ee5f45cc1e419dff5e0edd2df366 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.hdkeys.HkdfSha256Test.xml | 911f58cc73a3cfdd4994d0490756a5ac4bd27cd4a903e49c5e4c7cdf5b3a7677 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.hdkeys.P256GroupTest.xml | 85511c4574462a901aae386c3b3adadb1cf74ce439436c8f34536a0d24d8beda |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.AesEncryptionManagerTest.xml | 77e333e554a0c16180bc109e9ac62e2ace6b0be228a32d3940febfa3c646ca78 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.AesGcmEncryptedMetadataServiceTest.xml | 306ce1c3ee8c16b69c2273560af5c3de856c55ee80369ac947b389b07fffbec8 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.EventStoreKeyProviderImplTest.xml | 0b15ce4ab98c0a70b4cf61914544f4e1ab9d4a8abb746e9c11df13b50164fbf1 |
| core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.HmacMetadataLookupTokenServiceTest.xml | 59ec857105161392d53cfd2e641ddb1f522276d7196e4ab6b1237401384d3d62 |
| core/security/src/androidHostTest/kotlin/com/chimali/core/security/biometrics/UnusedPlatformUserVerificationApiTest.kt | 2730a7b6337a7563c46ed1eb56b9919c12e4598bda90ccd2cc07a05b3483b365 |
| core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/EventStoreKeyProviderImplTest.kt | 159c4dfe15bcc96c93cb76c72d03108c60f3721a4126a596ae170e8cc4dace96 |
| core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/HmacMetadataLookupTokenServiceTest.kt | 6ba7956ef53b8877ad5b7cc55d8697b721fde460cebe784335c25849087631a1 |
| core/security/src/androidMain/kotlin/com/chimali/core/security/impl/AesEncryptionManager.kt | 0660c2dda3aa1cac8f5d044ddb10f1c19c93029a3850eb266230dffd4234eb79 |
| core/security/src/androidMain/kotlin/com/chimali/core/security/impl/AesGcmEncryptedMetadataService.kt | 93e5cc81c9575f8f31ada6e7558520389b8b4d35f0d293da7e73c53b687f2cec |
| core/security/src/androidMain/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGenerator.kt | 467bd0a73becf0b1ba3db20a238dc3a7800f71ad05be7d311ef2f942e5e4ef8b |
| core/security/src/androidMain/kotlin/com/chimali/core/security/impl/EventStoreKeyProviderImpl.kt | d2e3bcde46e7f251d3beef2d404d4ab98e5fcecde2a995f784326f96734603fa |
| core/security/src/androidMain/kotlin/com/chimali/core/security/impl/HmacMetadataLookupTokenService.kt | f777061484f8873e6dbc8c083521ed7cd335390f08faa78cf818a30a7a17c613 |
| core/security/src/androidMain/kotlin/com/chimali/core/security/memory/ErasableCharBuffer.kt | e3a455624f3f04bdd1b7d125121570cd4a6cc1dee5778d323bb0903696e0c99c |
| core/security/src/commonMain/kotlin/com/chimali/core/security/api/EncryptedMetadataService.kt | 43120c3e8c8ecfaeae2d1118c56b7dbfabccfe198dfe3cd61fe1b9044bd8f537 |
| core/security/src/commonMain/kotlin/com/chimali/core/security/api/EncryptionManager.kt | 0fc5a56779fa18877573150e93e9dbd54dcd388160e345a8a30915472a2844e7 |
| core/security/src/commonMain/kotlin/com/chimali/core/security/api/EventStoreKeyProvider.kt | 3ee6a0925b3c304e056277928d6e394e673576446a16c0fc36cc138e02e8d2fe |
| core/security/src/commonMain/kotlin/com/chimali/core/security/api/MetadataLookupTokenService.kt | 4368211b9b920c0f5cf927891b32ffaab8bbae3629c4b39d425f27532a155ea4 |
| core/security/src/test/kotlin/com/chimali/core/security/impl/AesEncryptionManagerTest.kt | c3af6ae648c4feb0a989efd0cf234528995000fa3f85812568ef5b8de169d034 |
| core/security/src/test/kotlin/com/chimali/core/security/impl/AesGcmEncryptedMetadataServiceTest.kt | 6ee6eac0e3cfe23264829f7e565a4f5c53f8ab75a0f3282fb57efcc0d6bc5b0c |
| docs/security/data-classification.md | b7d8f2df8c6e37b040a2dc973af05d1a81910c2ef458db3033fb76fb1c90fb36 |
| docs/security/platform-text-boundaries.md | e98520e07b5d3a588fa7ed1ca60fa52af5b98963952ed5b32911af7d807f3f4e |
| feature/fido2/build.gradle.kts | 4ae8e19d1b8e9d38dff81a134660513700d4d892502ebc216ef9ca26a7245eef |
| feature/fido2/build/generated/sqldelight/code/Fido2Database/commonMain/com/chimali/fido2/data/database/Passkey_credential.kt | 713d1e80b5837028a3a6d05a63bcc16c858b507a70577624fd5ccf2c359f51f2 |
| feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk | b74248c8751b474cb69405ec08341677b703e4780bc7cc264d1e42f3a04ee86c |
| feature/fido2/build/reports/ktlint/ktlintAndroidHostTestSourceSetCheck/ktlintAndroidHostTestSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| feature/fido2/build/reports/ktlint/ktlintAndroidMainSourceSetCheck/ktlintAndroidMainSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| feature/fido2/build/reports/ktlint/ktlintCommonMainSourceSetCheck/ktlintCommonMainSourceSetCheck.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| feature/fido2/build/reports/tests/testAndroidHostTest/index.html | 21dd4e60c306e982abd337be190004a93e9c0f7bc501aa0eef9e63b65cc0eb32 |
| feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml | 673b7e9ed5fea7633fd24dc188d21f9914957c07f91741b9a3f730669d3064d2 |
| feature/fido2/src/androidDeviceTest/AndroidManifest.xml | 45f41bd928139472af5a3a8e8ed5c289cca49a829ba08f259a0c4256b6850b1d |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/CredentialPersistenceCeremonyTest.kt | bbfd746096a37fdff7b9f1fea39828cd2140b2042e1ab600f41578952336beba |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/CredentialProcessRestartTest.kt | 11281a17f514ce1bf5fef398e39adcc374b54c48f09f0b251b658e30c4944a18 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt | cd1d41899bf83e34283c9b4238e4ee69b1cb89cac0bf5b3dcece38d8e0533b28 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryTest.kt | 65e599dfa0cfc3a76e9c734e1cc6c5da5b3b1eacce1ec7e1a667116242387623 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportDisconnectDeviceTest.kt | 47968601f4230f53cbda0c00e66641fbdca0849bb09329bf069936d6592966a1 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt | fe8c163f9497bc3529abeb8eddc63cf50d8181346d89c6abea5175a21eb50e77 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBlePhysicalCorpusClientDeviceTest.kt | 93d1e45e13700ebeb11b251421b745312d8f439355fa4986b0b7965a0f7487c5 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectStressDeviceTest.kt | 37fde767542fd4cd082881c3c64d855fd9fc2a797bda129cd5a4b5b4eed1b605 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleSecurityDeviceTest.kt | b1f57a1827deb7d5c9232da61310f84bafa8da854daca8bed26f7a44ab4f1652 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/NordicBleLegacyAdvertisingDeviceTest.kt | d8a359ec9fc286b5d79393f68ff507fe3476a96d6adaf873910d6b86d06d7348 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticatorDashboardComponentsTest.kt | 0464fc99652092c6241d9958af47d8deb6b7c7058460efb8070b3400c22716e1 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/DevelopmentToolsScreenTest.kt | e32a5b262c42bea7ec865db0b24367448227d01c838ce2b839273555a99ae919 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/EditPairedDeviceScreenLifecycleTest.kt | dfadb0f56fd5f0f5b4e80c59f92326ec6a036fc467492c17bc70d872df5c203d |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/LifecycleClearedStateTest.kt | d00e8540be3f54e4ce3320cfe87f18d6a1b54a826473d493d5c11cf58e32633e |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/PairedDevicesSectionLifecycleTest.kt | 5f8d480577bddd17a40d3910d36288b0de3d33d0f96e5abae31f833fdacf5bca |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/TransportSettingsDuringCeremonyTest.kt | 3f47b95a7cad082f8506f2965af09f273af7ebdf690adb5c1f11faee0fe4b214 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt | 5b700e3481f615c4c8693485edc2bec5d817509c15445f5650d15de1c6e27706 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/FidoBleLifecycleDeviceTest.kt | d0b2fb74bb717d498b1116d8789ebb89bc79862f6cf60e8cdf1cd09c43f34bd0 |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/test/Fido2DeviceTestApplication.kt | 9b9c45a647249cdfe389374ff48f4a3d089928f1cb4842d020b9cbafd1f3729d |
| feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/PerformanceTraceDeviceTest.kt | 1a0bf8a1b82008f7975679db0a386781494ee761898f745fa7f450c23d914a79 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinatorTest.kt | 40354f59041e6dfc0dbad13619de05e196e2f16a68a294589fcd53f0778e3d6c |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapperIncomingReportTest.kt | 2bc25521efb98691f3348a6b646dbb670dc484d32cefa29fe6151de458079696 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidWarmRegistrationStressTest.kt | 184a5a9a765b54e8dadede4ae2387eb0ac2bb6d83872b4bcdded86b71d3a2cef |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/HidReportParserTest.kt | f3da1c222fe14ee3659d6a71ba7d6cca3c93800e6dcaab217750773847335b42 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2AttestationStatementTest.kt | a5abc36d431a181d6de77c3c90c14438e672f5a1ea01447532154181e18d881d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2Fido21FlagsTest.kt | a26b89f81ae4051f68eabc386e3939f64c5b268aaddb3259ff8d155b8dcf86af |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerTest.kt | 458aef8129403b471d3261906d0ffdfb6abe0acd0db5fc108b1aaa4f0aa68ebe |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHeadlessTest.kt | 13378f275ec8925cff354f1ee56ecf34343de71925b5ef948efa0d13579b156d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionLockTest.kt | ac9b565c6a6a5cd6797685a8b60effebc5681288f703d1dbf5834f0a329bb6b9 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionMalformedSelectorTest.kt | c82c781e9aeb96255f9ae95fad95004b405ac3bc81d46e0755a4171d911439e9 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandlerAlgorithmTest.kt | 8f9e2db83706edbafd6946b78ecb738a2c311d515497941d9460cf7df130465f |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandlerValidationTest.kt | 665e7b1c0d8f6db4427b733b5bae5939a1ae93571760830e4e15e277b644903f |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2ProtocolTest.kt | 6330c7804be1e523112c61ff666182ce9186b2a19405438da86e0eca01057e9e |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2TimeoutPropagationTest.kt | 549fab741eb7d2652afa4d774a03aea8e33fe1cb2af0a2ecaf9bfd2e73111a0e |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2WindowsCompatibilityTest.kt | d0790386a2e9ff0e77c84ea2b41b97eac0b8e922f7d603629fb574a767eeb70e |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CborCodecTest.kt | 3b12a7fabd811478add00f2269f4ee9eee02d79b72babcd171bb762090e9de24 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CryptoUtilsTest.kt | b87f3cd0005ba66233343ead4dde6deebe1c51a7b9cea420e7cdc943a67d070f |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoServiceTest.kt | 545819327c969e6cb44e31ff7417be479912ff6ec84b61debadcab16d95050c3 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HdkKeyPairCopyOwnershipTest.kt | b48618874860ab104e497bcabbb55f6752af74ffa470ac12a3fc28309e1c5a56 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt | 40adecdfaf1968cdfee9c9bdd824ea4084fed705b6e3cb895410e623b3c5033a |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PostQuantumCryptoTest.kt | 5caee30101fd9a27ed8e1e5bd15de444088e1d5d74cb05d7f96e3382313fa2f8 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PqcSigningTest.kt | 80d7de4f08468ccce9242d79f8ec4806dc4e351c5116ae52a050347f17abb45d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivationTest.kt | d9cc9d70aedeef4c08e3aa9bce9f9875d1ebae665649edbe12dc0aeb8bd8f055 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PublicKeyDecoderTest.kt | 9de44d3f00e89baef4df453689b6b59f4d36b948f3655e7944c4746ba111f032 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/dao/PasskeyCredentialDaoTest.kt | c41e467adc4d0f2cdcb4b70efa0d89ec0b4ccf47e9e3519deaa45d288c15afd1 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/dao/RelyingPartyConsentOwnershipTest.kt | c5f678e94a0b6aa3b770d2cc44a6f06e1dc048fa0570a1cc59a058b37d055616 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/dao/SearchableMetadataDaoTest.kt | cb624134c71114885c48da45939395ff914eb07c1e7068c0800acc6a517e3476 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/database/Fido2DatabaseCredentialMigrationTest.kt | 9a90bf30fee91afec149e6d774c60b0f8d36601eae2683ccc3e713529d4389f4 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/database/RelyingPartyTimestampInvariantTest.kt | 563f789352d87ca7892b6db4db36b8a8cd3c739130bdf66787a896efe073b193 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImplTest.kt | 6827eef875437646957d039c48d49cabdbfed9e75014b60bf5af29bfcc10e5c3 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceLifecycleTest.kt | d57c86c38e249b2406205e0858bb9058e99795a377131e1c02569fd5f4582676 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateSnapshotValidationTest.kt | df8901e9ba210870ed039b3365cde1f9ae68eb17c81c80edb2b0db08b9693eb1 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt | f391ad84acbb7ca4022ca1bcf0fd537688f89e9f5a32b399dca9a64022f26e48 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/mapper/AuditTimestampMappingTest.kt | 2471cbb3c27c709a4cade31e0a38af2d5bd9ee9f7b9c757196f03d4d9e923e88 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/mapper/EntityMappersTest.kt | b575bb62c072a65ebea65ef346f8eac2bb644798f2393fa64e7753374dff1f92 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryDestructiveBatchTest.kt | 4b39256fa24eac30bde73b95d6246410a6ecddd20d34b62393a50be6f94d0a11 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImplTest.kt | 5156ee70379b699cedc354f654e355e6834f95a1ad2f60fd2c50268166f18220 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/RelyingPartyRepositoryFlowOwnershipTest.kt | 5786d0f757481ade5c144115cda6c558e7be9ddd3e6b8b912ad710d97bdbc255 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHostPrivacyTest.kt | 3afe9496ba6040e1351d6ad7d79af98bcb7553ee2ae77fecc328c80051302961 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BleNotificationWriterTest.kt | a37c5b7b8d6c07b8bf91af953b875d9622474fbaeafe57740ecdc11865be611d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BleSessionOwnerTest.kt | f105d34d2c61777a360723c128d93af2d8a4876c7f2c1d51b17cf85aebf319f3 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleAssertionTest.kt | 8916093ab5e4678a3f23e8fb739b75ef468c66908f6299a1e7b24d613a4366a4 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleCancellationTest.kt | 91721fa16e3568bb6a2fdba06ebfa191d5e6ca460f4ca24be62924097b990851 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleFramingTest.kt | 810c831be67be8f7906241b78306a7629f961089537c65610c58332080701252 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleGattContractTest.kt | 3ce541c142a2d88f8b87802464e42d9555e3f2d31eaf6421157479af0b4e0633 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleLifecycleTest.kt | 4c823c3dd0d848f99c23852b7dff72ca5adddfa32a41cf62a63b623c5cdb109e |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleRecoveryTest.kt | 3b41dae5a23185756f6c299ff3e4df03e501043200ebf7dfa4a81d4687e02bbc |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/NeutralTransportContractTest.kt | 29bedf5ffdf576d5561ba15c16c7e232eebbb113282db604c3658efbf50f4cff |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserControllerTest.kt | 57d9d7308d09ee57a15474f903a72d3bfb05dd1f65389f89cb9395141d75ef47 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelectionTest.kt | e96d7586777fdc273405952e741e4d23de41917c12ed4e8120b8d8a99626b069 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/RawCtapOperationTest.kt | 237965158449be6b8ca3c8f7205aa592ceed5d0feeadc52993c3f3418899c450 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/TransportSelectionCeremonyTest.kt | efc356c0823fd5a6e67f6ac628bd3e7ecc7f62c59a4c62f405a3d371d529a35b |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/exception/Fido2ExceptionPrivacyTest.kt | 4126fdeedc7bb9b523c34bca1480198c5876cb337142301b0e0b9efec0f8d49d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/AttestationObjectTest.kt | c367e23fbbe92008bc69541de2bc10fd8f7ecd99243f96796b9ad3f4b517b22f |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/AttestationStatementTest.kt | 48ad27638d9ddf91a24dc6ceb494df16409c96241b012c8c69af469fa1d57d5f |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/Fido2DomainModelsTest.kt | 008a6c93a4e0a4807166c36adddcb512292781ec7469381719a4f1f67ac414e4 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PublicKeyCredentialParametersTest.kt | c859f8414f429e5088f5284b98f2b8a704dc28351dd6f3b7d13bf875c1ce7492 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/RequestEntityOwnershipFailureTest.kt | 7a33fb13805a0f030e65c1143ca9c54b54edc760c4041e2f643097064f329bd0 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/SensitiveCredentialTextTest.kt | 9e389ffa5add27084205f49534726d583b9870c47d93e8a427e1aaac7b6c8b2c |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/UserConsentRecordTest.kt | cd1727e06a3db37514dcd615256fe0af88770c92c6f5bfccef85b4828a97458c |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/service/impl/UserVerificationServiceCacheTest.kt | ccaff9a0fd4eb9d537bdf2a4a66edb70a0c8a8822cc81a1580483c7a574dd9a5 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/service/UserVerificationUnusedResultApiTest.kt | 3329a90beb23c599308d91f572669cc1c9e8498577aeeb1c678defef61d15722 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAllCredentialsUseCaseTest.kt | 94d49fdacd840de027582ed92320f8fc5e7d8fc971dde9dc3c322657a7c432d8 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAssertionCandidateOwnershipTest.kt | b264d62c4d5c0dfcc26c15ac594d9ec4bd0199242dbe1e1cc0ecf5c931a935b9 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAssertionCredentialMatchingTest.kt | 854cf465f75fafa34476dbb99794df812796c342284592b43089d37de2f024cb |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAssertionUseCaseTest.kt | caccfff44493c49583620bcccbcc64164bf8689737c455979c841c2f6367b559 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCaseTest.kt | 60d47940c75b6587d22c60b381a6896a6a912dc22783d5dfa4c6d4fdf34392a4 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/RegisterCredentialUseCaseTest.kt | a2ca3a39bf182b351aa941ab87fbd4a18d0a6c13805f3e34e18d6dc4d2f20018 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/ResetAuthenticatorUseCaseTest.kt | 8b21530e3b6c00933ad00e0b15c97b142f4a6549416ed6bf1908019222f38cde |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/MultiAlgorithmIntegrationTest.kt | 06b37d902a3b9e389a33bad5d5c282bebfde56431b3a79199ef8da877ee38618 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/RegistrationAuthenticationDataIntegrationTest.kt | fd4e66a033192866ad667a063f4c70880443fd8ba52685f79ace2cdca6a0d4d5 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/RegistrationOwnerIntegrationTest.kt | 895032054b30285894f33d7b97d00843f1af2e6d905bffc79004740213431252 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/SearchableMetadataPerformanceTest.kt | a0e517e2db5dc034118cd36346a85acf1de01da6486c7296a206b2e895cb0c32 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/GetInfoResponseValidationTest.kt | 34dc6067359cc9804259223f1b6de9b095dae8c334f12b77174b9023d95c356e |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/MeasurementReportTest.kt | 978f9e7ab3415f2311c4b6b449de94f1243d9d92bfc35d4857293eaa5ec35660 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/MonotonicMeasurement.kt | 9b9f6857345f98034ccc47e3386ac91b34d11d1c8d16134f895819970cef1eac |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/SimulatedCeremonyTest.kt | 69c9db62d2a45b048558ee389e673e052e3744f533f04cbc4edead613e8b3377 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/SimulatedLatencyAssessmentTest.kt | d0247f2d8c26567fe594a405a591ff6f8e025dbe8f5d57cd554ebdc5fd0de47b |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/SimulatedRegistrationIntegrationTest.kt | ff5972f6197af983c8171e512cbf887e7a893163e02bab190f9808f5860b9cd2 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/TimingAssessmentTest.kt | 8ef0fbef61242edec44a0bc071c1ecfa8dab3e710664f9cb394c3949cc23a60d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModelTest.kt | 4bd111a27882e4c7ef67d124db0b1a0d6d14a183f1a00ba3188317e02c8a78af |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/ui/MnemonicFrameLifecycleTest.kt | 93d79d6110b19f1bc5092f85d9ebb57dad7dfa1ff1b9522247b90dbfea88f00d |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/viewmodel/DevToolsViewModelTest.kt | 750df093475a8cc18c92f72a4300cdb84474d476ed451c75df84e29797e50224 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/viewmodel/PairedDevicesViewModelOwnershipTest.kt | f9766c789944c87f3b91160f197227a7178bb57b0fbb380076cef930b25c7f0b |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModelTest.kt | 6129c526025232a27eaa77cdc8db53f313b7209ca071f0c7f1ece713c5c6ca24 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/service/Fido2TransportServiceNotificationPrivacyTest.kt | 4785fea0059953a0adffda39ad2483845d19f2698e83886e4fe81c16f5ad68d3 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/testing/SensitiveCborCodecMock.kt | be1cd83d43eca66993ac99768694e0a750d15566f241651b5eb19d4ea99688a0 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/testing/SensitiveCborCodecMockTest.kt | 8f35d4f286282acb4ee012bbe999363066f3d7843a2251f77c26cd18982bc67a |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/testing/TestCredentialIds.kt | df7f0ca76a99f75537456f7891a9eb8ee709d3da84a4e255fb02535d54801452 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/logging/PrivacyLogScrubberTest.kt | 108c6cf53a5b89eedc805bbf9c91e4c27f2872dd0073478a3c3a53238977c548 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/CoroutineTraceLifecycleTest.kt | b9b7898baa783394db903d4d7e60ecc0d730ee71213a949209a206b95c26b529 |
| feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/LatencyProfilerUserWindowTest.kt | da0f237e7bdcae0107f40b9554ab7dbc629e7684a236b8e893f92b1a688d1a72 |
| feature/fido2/src/androidHostTest/resources/hdk/mldsa65-cross-engine-v1.json | 0c9b0a202ac28f0253abacbeedcabcabd54fc264d907e0f3d89ccef8354ae044 |
| feature/fido2/src/androidMain/AndroidManifest.xml | 907014c973f319189e4550af09c6a320139d974daaf5695fb8e11ace16f250cf |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt | 8bff2fc5eeb65ccd8a801714dc2c46a5bf427fc29af88a077802062cb179ba1a |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt | 0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfig.kt | e9e03821c77bf07d5862330844d32c0d458440842f9ada99b05bac275f472d70 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt | 8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/HidReportParser.kt | 50e88e3f80dc00fd5c960fa522ad0814de220d07f50d0c22c13439240598eec0 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt | 380d96c0f38bf60375b5c34bb0a88d6d9627b479b32016610540a66786c5ebd9 |
| feature/fido2/src/androidmain/kotlin/com/chimali/fido2/ctap2/ctap2makecredentialhandler.kt | c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt | e28f5881b3b4feaff7eba24a7f2aff60e6823f16c391f1b3bb6691961c2b0b30 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CborCodec.kt | 8d898485bec70351bbcc10c0de15a65f9e4193d4b7d8cfa90a74439679326e5a |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CborEncodingEngine.kt | bcf3e8595389ebbff5ef3894557292ed8ef2df1c50e298b113ded24757e16e33 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt | d1f09052e5c72732d5ef46be7a9f148fdafd5d9262ea67fa020928d40bf3153d |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt | c7f2a3eeaa03d57a0d895c20bf0a098a07ad9d5be4eb9e490e5bea81ed966982 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PostQuantumCrypto.kt | 2654792e9a564e84a4dd97b0208538b9d45981170959b56a8f0fb3de1b7dd1a2 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PublicKeyDecoder.kt | 359f75ff93208d0ca4af060c70c072df4e0fb69f5d52310c3652de56c3e32dee |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt | 987ee0baa4ff9d2ade6285dd6e4152507bae1835ee55e0e3221fd72d4434f57e |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/dao/PasskeyCredentialDao.kt | 1b563f4b204595d07488999ead358cf4a3b538bba48704ba8b40d0f81d094183 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/dao/RelyingPartyDao.kt | ccea72f52f4ca05fc3e18ee38c8d4afbbc8de0d9bb7d51e80471eebfa0529152 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/dao/UserConsentRecordDao.kt | 6f32fa8ae89f5aa2c6e75cf018975bb5ebb9cc924ede848d12d94597464dd20b |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/ErasableJsonBuffer.kt | 0995677ca26eec517fa0a63d36f5d3e27cf7dd88eec98ea1d47fdd756621c354 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStoreRepositoryImpl.kt | f091b88c19fa168f5af4a389e0257c5d37c97be481a88a3003c1dd95e5a2ec10 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/SensitiveJsonFields.kt | 79761acc1483f46d60733f42b0d03bfac9c77529176b91583f21eda3fe318446 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/mapper/EntityMappers.kt | 98452edac95774545a001a768ef9b29da5e7b541483bc24682472f4133b6673c |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt | 789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryReadOperations.kt | d4f240225514dd089943e1576431b54f824eae9a566f720b21e011d489d2553b |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/RelyingPartyRepositoryImpl.kt | 9746648b9bdb60496ed250cd4b11ca6284a615d82909495fe06954420e4ab7e0 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/UserConsentRepositoryImpl.kt | 4de4993864066c52c507dfb540422df93ac18e8b963229d8c9d58be8e2860a7e |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt | 82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt | ca80fd7ed6499831a90c44a4c9f50209766db7746fe533bdcfe77784a445e488 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt | 359f5f18c3b22906d39b993a8bcfd5569b112229558e2c1f15a111ad5ef56bbd |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleGattServer.kt | d001f88c68f0e4c2e8db0398e18958557110a4ba7ac4dada2c6cbecc0c96b286 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt | ae699a169b7a474d3b3e111bff898f7127e7c140d8473d8f75cc9c3c0e3f4377 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelection.kt | aa75d75f3463e4b795e2162b7a4df305f0174d0fcb58deec6c99a837b3a574e5 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/coordinator/PairedDeviceEventCoordinator.kt | 46109e5fc12160367f980860b8b1da37c97ad0d03cde1a3afa98a9f44eb72d81 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/exception/Fido2Exception.kt | 80d0b78abde931233dc89821ef92f8dac953bb918e02fbd4f31650b99f791f8c |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PublicKeyCredentialDescriptor.kt | 79292922986d1263cdd48ea40860070721e03b827cb4f0e70970cd50b7f33a96 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PublicKeyCredentialUserEntity.kt | b9e23bce8ac90be57d561271f86ee20f7860d6efea31f83e5c228c5682341b9d |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/SensitiveCredentialText.kt | e9971e192c8e004b6ed67cccda96742043d28e2a045c60cb92442a09323a714d |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/CredentialRepository.kt | b677c6952929a495ba91f514f76e0248f27c769485d149be53cbfac6109d3e73 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/PairedDeviceRepository.kt | 9b6a67de280ebf80f4bbe4b695717bfcc9799f9e0c84502d6733399f946bb1c2 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/RelyingPartyRepository.kt | e68576cff3149cdc5b99bd0c8fd1088d4f5cbd9fe427d188e638532ac86ea9ed |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/UserConsentRepository.kt | d5dc1325f2103679a6cbf819d34a90e5146612fabc0a7d851fd5e1fe1c2c1614 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/CeremonyLock.kt | 520f6ffe4613b5946cdcb3ba413cdac1af86356c3f653cc4157ebcc84b181e23 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/impl/UserVerificationServiceImpl.kt | ebc4ea4c72ef7e351ff2e6faae07f95e18fdc8b725828fc5b55bf31f49e68d86 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/UserVerificationTypes.kt | ad563e34b90d40a56518409beebb1a73c7d5074012c6b5b9db271af8ded860b0 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetAllCredentialsUseCase.kt | f16faff39c8e26d97997722c485533562782710418fe20f97dfaa32ee95414f3 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetAssertionUseCase.kt | caf867734e05103e508e1bb1d380ed56abdca8cfe8328eea9ebd35b07c293d7d |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt | 6141769e825ed0bcbb5479872bb8edd099d6483f7161be58b1eb92361a19b273 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/ResetAuthenticatorUseCase.kt | d5db040487672239bd1dee925906f9748d93eaaab6d35c034b7fad09705b30b9 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/UpdateDeviceAliasUseCase.kt | c484bb2431ef59f9211d3ca5287b6c1e3513830a89974c185b49e5d6ade5fd54 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt | 8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialComponents.kt | 4c4dd1fe9bc5ffe56021c567db2db9adaedd2c9c166f23967a8770b1c8845249 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt | 2d495c79c04ca5dead70afcbced0178b8c93cc2d8fc03d187419c1514695475b |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt | 819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/components/StandardButtons.kt | 7495bc92e0d282a5a379070fa97cc4477504202d8b64e81c07c75a0c597eb4d9 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/DevelopmentToolsScreen.kt | f183db7b0144bbb6d70d775afaf824f597add6fc3098d9fe336dd4869a67cf74 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/EditPairedDeviceScreen.kt | d5abe09a1b3d22024a539ca6f42d376b275bbcfb881a2f0a63b670c40bc2db6b |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeScreen.kt | a04885c00e2158b839fedd7d0c477088bbae08040d5cea4fe6593ca95089f915 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/LifecycleClearedState.kt | 8b57a71a9d30361f1113f83ae517f321a9bfb5bd85327ac21e668e9cdf68cafb |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicFrameLifecycle.kt | 2d502a486871747a663b59af4c81204ffb617e62deb5d36d08018e93ce30eae5 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt | 48dfd10d40cc0f23493e6229d3f3c5a0e3618d01060f29b8c02cd52067e07b3a |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/PairedDevicesSection.kt | 50f1730516dd82b34c9e351239de2f0293d71347635c2ad7f3f49c9f606030ad |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/RegistrationProgressIndicator.kt | a59d155eae0845ff9fb09990047d8c4241dc2927b7ec822f2e79b4701a4288da |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreen.kt | f96efa528e2ba062f82623782b200c51e50ccb89ebb67ce5010d89b19bc9be75 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/SensitiveMnemonicInputPolicy.kt | c686f889ef5881f3ca3c3a0bb9db18708dc5c6d6b8f80225f59cd29f175083d4 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt | caca42b81dbf662cc570095d24d9e4622af7e7cff54eac5842d39bbc5f7d3d7a |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/PairedDevicesViewModel.kt | 8994b5b3465713fc751a79e7ab08966dfa849c02feb7ca32babf719de4dd8dbe |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/RegistrationPromptViewModel.kt | bbd9fb5c7b7918d7bb51386101826cc0803ea9036a05900753cfd44bc8404d4d |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModel.kt | 76d06ad872a9f20578905a2d92ac7bbd97cd99d56c77b9b8ff0ae3664f086b30 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt | 49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt | 99bf70df98749d97c19d707c171f5d6cdb258ddd991e33c0eb6d75a39b0f6d76 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/AndroidLogDirectoryProvider.kt | a6f3df2a9b09570aee889f69279d120aa497ec2b726b7a1ed14e14244d420977 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/AndroidPlatformLock.kt | 4cff8f59b134afed9dc18b9f12da08cbd6771360ca7d3ea9fb8f7022baf4dac7 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriter.kt | ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt | 3c60b71de8a090fa92c2e2e79f583dbdc36400df126332fc95ec17a8c311c0b4 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/CoroutineTraceLifecycle.kt | e226b832b060e28e8fe281ff140d479408863ff2861edcb6a94a7e6ba4281249 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/Fido2OperationTraceContext.kt | 01294f1d8091c59545bda6cae6efde5ae107f79ee455c62c81eae29197320227 |
| feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/PerformanceTrace.kt | 8965d7d712ca1de17336ec1448939719c0a0627c91cf986e312de657afbd6e26 |
| feature/fido2/src/androidMain/res/values/strings.xml | 83e0e565a744d3c1f279a5bb307164a8d45fbddbeec088da1be94278720674bf |
| feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/MeasurementReportJson.kt | daeb2428786ee5983cd602267b66f0392d433306b61492a17bbf31f2a2e9aa88 |
| feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/SimulatedAssessmentFixture.kt | f13e9dc38050509376a57d64e58dc2badd9aa2b16f592ab5ccd3e008919f1ac7 |
| feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/integration/RegistrationFlowIntegrationTest.kt | 1afff37a60cce891af7987ec9cb3c5abdc7a646bf1da8840aa865a2e2c23edb6 |
| feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListScreenTest.kt | 637f148d37b93125c21262eec64be66246e8888ca5a8cb7bcbccc830aca18a0e |
| feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreenTest.kt | f19434b5c42354014605b6138ae2afcd917bee96fda90e404922b159f263757d |
| feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/CredentialDisplayNameTest.kt | 98e85811a320cfebe990c5e1ddaf85462124daf826a5a79b31fa1c01e694d9ed |
| feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreenTest.kt | 088ac6849d3f23d3a2452481c33f9eddb067b7c946b584a7f8a30d09e3dbf696 |
| feature/fido2/src/commonMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImpl.kt | 9ad56d3db5ccec1ce73d9214b71910841ad459d1ca4e4a3c80f29b9fe5a93fdf |
| feature/fido2/src/commonMain/kotlin/com/chimali/fido2/platform/PlatformBluetoothHid.kt | 0b8cffb05e374054912af8e472154336701458c64c21429780250fc9a9978ea8 |
| feature/fido2/src/commonMain/kotlin/com/chimali/fido2/util/logging/LogDirectoryProvider.kt | b50c9158973fe569473d2801b551c7c0405627bb12d28c9031320aba13cccfc0 |
| feature/fido2/src/commonMain/kotlin/com/chimali/fido2/util/logging/PlatformLock.kt | 23330700ebdf6db00d07834d46026bc889f46150f25abb5d63a6161cd7ff1009 |
| feature/fido2/src/commonMain/kotlin/com/chimali/fido2/util/logging/PrivacyLogScrubber.kt | b5105885eca0fcde0109fe8cfdc44f118837a25a888ca2f6720a5ef6059f7e48 |
| feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/Fido2Database.sq | df6a7035a8748f76f93b88212e76481752a51d91dc7c78961e493c4c2d3ddeff |
| feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/PairedDevice.sq | d9a3448abf4d496bf7ed10624b658e3a681316ba878cbab26ca8961d29b1fb85 |
| feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/PasskeyCredential.sq | fd7c7ff6fd359a3f25a7169a76e6946787111b987a1f3f3f2b304dd252f6b328 |
| feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/RelyingParty.sq | beda0d47cece3d3e6478dd6876cb1547a99b911b68ebc3ba616e79d002ef27a0 |
| feature/fido2/src/iosMain/kotlin/com/chimali/fido2/platform/IosPlatformBluetoothHid.kt | a23b2a1438b3517bf1c5d0c8855ce14d5756b92bc004da435bfd6573a17e470c |
| feature/fido2/src/iosMain/kotlin/com/chimali/fido2/util/logging/IosLogDirectoryProvider.kt | 35975bf8e133e50d565d707156d1c8d94ca04fb33038f464b197db9e794bd776 |
| feature/fido2/src/iosMain/kotlin/com/chimali/fido2/util/logging/IosPlatformLock.kt | 6e055e3860b15da8ccf1e8e7acb83587609092c1f7105fd37000ee74e627c099 |
| feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt | 1953e01c57c6a2d1e1a816eab29ad85b0836e5690253e84f36e85f542108b0bb |
| feature/onboarding/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.onboarding.presentation.viewmodel.OnboardingViewModelTest.xml | 7791e8ce0b808b69a23ce85cf41f30bfe51c5180bc7ae1ece0bcc281fd3d5465 |
| feature/settings/src/androidTest/kotlin/com/chimali/feature/settings/ui/SettingsScreenTest.kt | fc92cd00b6df7fbed8c9488b67abd16caecf16cff4ecd3785a95f568a8e2884f |
| feature/settings/src/main/AndroidManifest.xml | 5806fe5c9f764566d8482b8e59ce328d5e4f491dc7ee2fe57e3bc4d0bcf66ae9 |
| feature/settings/src/main/kotlin/com/chimali/feature/settings/di/SettingsModule.kt | 0884e5c362605bd9c61c46722d63f14ebdef137f96999fbc52bdbe99b3b7e6d2 |
| feature/settings/src/main/kotlin/com/chimali/feature/settings/ui/BluetoothTransportSettingsUiState.kt | 3998e522b823d8206e4fd2ee1f79c7bb13c89142ccc99b7a8a941beb4ff78b11 |
| feature/settings/src/main/kotlin/com/chimali/feature/settings/ui/SettingsSelectionLabels.kt | cd8448536e22522d9292d476097d675fc4a6e794e5db4ce377b06a38dffb28a2 |
| feature/settings/src/test/kotlin/com/chimali/feature/settings/ui/SettingsSelectionLabelsTest.kt | c2e5f4f8367e60de96aca482a5f6e099d6ad2edff8cb98d324c11ece7c3027e5 |
| feature/vault/build/outputs/apk/androidTest/debug/vault-debug-androidTest.apk | 2091956ed24bba0df1edbe3f8170fb7967889776e193afbc6c96ed962c58204f |
| feature/vault/build/reports/tests/testDebugUnitTest/index.html | 9a8c7e395abb96822189833dc3172c582e2189075ace6e14095bf8325a1959da |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.crypto.VaultCancellationCleanupTest.xml | 944045e8390728e7f561e93c6978b7b3bef5251e26f60615f861a7554c729d0a |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.crypto.VaultCryptoOwnershipTest.xml | 64b42a463d352c268feef5675e5d4977f76724084848a8af92dee39cb5c4b08a |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.crypto.VaultCryptoServiceTest.xml | b042e2d7890663cf49c9be720810fe134f0b71a53b0deca4eefad6a285844793 |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml | d11ea752a967ab379a73a903cb4f2201d89a1e3a6814fc00846222d69000bfac |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultDetailOwnershipTest.xml | 7f2ebae761d01ebe93a82be8c6f54f028ba17aff6059d07974ce976e7fd40c62 |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml | 8ea7af326f33f89b2733bbb49e43e6e86f9cb94d7d9533abea657a07157cae64 |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultSubmissionOwnershipTest.xml | fc3619c96f0bfbbcc9f929d977ff85cbcb33876e083af58784a9936b2c2ecf07 |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml | 92eb0b60e212a353f06cea7d23a4f07060cc463b3257b623a46f5bf701f3941f |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.model.CustomFieldPrivacyTest.xml | 337d3f10244959d48df4e5c50b0d4f5d18a2702aad881a9e3a4c28fc580f3e61 |
| feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.ui.navigation.VaultEditingPayloadCleanupTest.xml | c2ea34ecb598f1f8e4e9990bc073c0f4b4086c812ac6216f0434cfe7e2a61c18 |
| feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/LabelManagerLifecycleCleanupTest.kt | c3d8ad47f83f49ac25b9fb9e821397ac74e46cddaac709073c9507c04e47b4fa |
| feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/navigation/VaultNavigationInstrumentationTest.kt | b79d11f7d01d522b3f604659d0de769201d02115e82ff459b17365aafe2a159a |
| feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultInputPolicyInstrumentationTest.kt | 5a69c529fa48e701a23c891f90ac8d7296ad72bb126bf41ccd73383a05aa6087 |
| feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultListScreenTest.kt | 0dffdf7abe7f877fd5c51e0b688d00a771517cd30f357b1855b56562f1e634d4 |
| feature/vault/src/debug/AndroidManifest.xml | fe5a2f063a6a67ddc9fb64b035c0d6336caff885c7efff2cac5f7b05e03348cb |
| feature/vault/src/main/AndroidManifest.xml | 3fece6f1d33d82f5b8d56e4ae92591645978130f500caf854fe83c42449fdd82 |
| feature/vault/src/main/java/com/chimali/feature/vault/api/VaultService.kt | 7a54290a54de1ba4a2cefbe86b933b9a71f94a5139c0560cfdea85fc56c842c2 |
| feature/vault/src/main/java/com/chimali/feature/vault/internal/crypto/VaultCryptoService.kt | 1e46fd5e2c68ce18eeb6905c95d750b2cb5334258dea901b3a54fa49cbab9c8c |
| feature/vault/src/main/java/com/chimali/feature/vault/internal/crypto/VaultCryptoServiceImpl.kt | 82725ca4faf65e113e584b30b7eba6f5daf9296af3f2dfa4f5e055eba1f2782d |
| feature/vault/src/main/java/com/chimali/feature/vault/internal/crypto/VaultPayloadCodec.kt | 9913c7503dc5f02e8f7152fd3e1399a77b6295870fc7ad7701af032b2697f78e |
| feature/vault/src/main/java/com/chimali/feature/vault/internal/payload/SensitivePayload.kt | e1b31ae045746ea6e08288e61cd74d9cfa03a8d459b7067ca36f333b02aeb9a8 |
| feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultModule.kt | fb3b1ee5df17560f836bf0fcc3b85195d4194969adb976f83a1ea9939e9eef16 |
| feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt | e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d |
| feature/vault/src/main/java/com/chimali/feature/vault/model/CustomField.kt | d227170273c51dcb2d30b25a5853c0108ad9208692a39da58a97e4ebe099320c |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/components/LegibleSecretText.kt | 396c90ffbbf039c276647b3e5132ac9a1c519ba6a86686234a99f2c4f31d1ff8 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/CreditCardDetailScreen.kt | 6d1c2dab11a240075962ac8d5cad1e8fde185e65d823d8c13c44af119d874a4f |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/CreditCardDraft.kt | e3eef40cce40d620bfee36581f93a0101b1d0eafefcc2d839c91cd3da9c2af52 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/CreditCardEntryScreen.kt | f566ecd5b59566f9b55c7175ae1e01acbf9c59f88f42f07f934bf9dde32678f6 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/EntrySaveError.kt | 0dac94e4f75b17e3a50976b8bc32ba4f0a789e4d5c3db9615d6b5be3a46442cf |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/LabelManagerScreen.kt | 403cc2c008fef320e6a31376fb075a1700a0c0d7d31894869725f990e5e704ba |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/LabelSelection.kt | 78c52945781cc4d986bf9f3df9aad666d5cb3cf5e88ad9408e97803130c3577d |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/model/LabelUiModel.kt | b3a3bdef607e500fc4457957d233caf2ad542429901c4078db2cdae246e02af5 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/MutableDraftField.kt | 7345ea6214a50d1b907e1f08f7ee6046f42bf9138194470a1b553e87dce154c9 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/navigation/VaultDestinations.kt | 090b08bac25daa3e32f7368d3338a8b9159966830a9d2ba55bf8a8f028c91658 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/PasswordDetailScreen.kt | 737df7def385684ed3e64b5cbe9545c1830791f54b39c0a4404d152b475dfe69 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/PasswordDraft.kt | cc2ebe288465480478ba5c0ae9539c0ed76ffbf2112577323c10a2491693623d |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/PasswordEntryScreen.kt | a5e933e880b21a67e4caed9831b64f66d5432abc3e8d809d228b05b6600ab8be |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/SecureNoteDetailScreen.kt | d18f17161c7bde38300db897cf1d5da42aeac5fff8c1b1f85bedc63b09299887 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/SecureNoteDraft.kt | d1744947be2bebb279302cbe698b415dc2be800b3fbeff98d58669e739d34113 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/SecureNoteEntryScreen.kt | 946ea377d01889d8a8c6f9ae6504d5c7260638d02895306a8eacb6a102297511 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/SubmissionOwnership.kt | 3fb80dffcba6385a06ff98ed3de077eab39b3f97ac03105480a36a70d43e8817 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/VaultInputPolicy.kt | b54adabf1badbdb7c96af84562922488ea7c61e2adb6e9e7ded02ad98a5d63d4 |
| feature/vault/src/main/java/com/chimali/feature/vault/ui/VaultListScreen.kt | 40912283b8d701c5c082a0fd0900636fcbc364a52c2e34aed4f952908664e136 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/crypto/CreditCardCryptoTest.kt | 0047dfaa2a65d68983119d3687ca60db56b1f21c8dcad2eac0835b268269e198 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/crypto/PasswordCryptoTest.kt | d9bffedc5b92b5523b4339753262b64f2dbfc90d2c1864a0c34ff99bc13a2e69 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/crypto/SecureNoteCryptoTest.kt | 8c44d69e56cf24f6a1b351a421c2bcc402af5d352caaa94ce78280f84482d903 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/crypto/VaultCancellationCleanupTest.kt | c80ab12641b884202dd1c9ec3237c30e4e0161c3da168e80c7a917d5f78401ee |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/crypto/VaultCryptoOwnershipTest.kt | 5df6e09fcd7cadaebf924663da4b1ba5b032ce33a0456bd48b5be315e2d354b5 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/crypto/VaultCryptoServiceTest.kt | 25a0cdc69d2544ae4f6ae6caafa15bc6f9b9c7e6e2fc0c268e82232ecd673955 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/payload/PayloadCopyOwnershipTest.kt | 76843067a13e494b641df2faa453e4dcc943143a8a9ab17f1f80471e87f9f485 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultClipboardOwnershipTest.kt | dda657323cf4c48b4ae70936330493f43a0d0e51c00a55d374def9e978336b17 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultDetailOwnershipTest.kt | e4875936af00b5b4a66cd4be717f12fdf84fdb9e8e8e76295e25ecab2e2632b4 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryImplIntegrationTest.kt | 7398c07b3a857cff5bb7b63dd6988b11d9a343e7b6adedebcc29b0fb5db57766 |
| feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultSubmissionOwnershipTest.kt | c47a8e5ef67d5bf578d46bedf93a584b1e7fdb4f8fad7eed57eb9ba2b8eb3deb |
| feature/vault/src/test/java/com/chimali/feature/vault/model/CustomFieldPrivacyTest.kt | 62c57178938cd1b1dfeda2940c71250e9f0aa8f66a6a29ae87fe6a5455e0be3c |
| feature/vault/src/test/java/com/chimali/feature/vault/ui/ComposeSecretRetentionTest.kt | c84e2a543cbe31cd18c789c03cdcaa7d98e5776e1ea2ac47f390183f9d3d7067 |
| feature/vault/src/test/java/com/chimali/feature/vault/ui/DraftOwnershipTest.kt | 2b0480ca1853e4f6d744b8192529552849080f166b9a3f80ddfae65d44ee1bf9 |
| feature/vault/src/test/java/com/chimali/feature/vault/ui/MutableDraftFieldTest.kt | 52cda40d25d0d9158f9877e885e61b71b0d2477a06571f112da669eb8e35fd0e |
| feature/vault/src/test/java/com/chimali/feature/vault/ui/SecretRenderingAdapterTest.kt | 26bd9ef550396c35a99656682a4cfceb4770375f94fbf6e74ced1ef4dbf2a0a8 |
| feature/vault/src/test/java/com/chimali/feature/vault/ui/VaultInputPolicyTest.kt | cfb682a4598b08dfc973d74ee6d1f95bf18b2df085d0a246c484f61f20a8170f |
| feature/vault/src/test/resources/vault-legacy-v1/card.json | 0fffa5b7eef97a0d6ab17e45021f2af5984d4f2f2644f9edad15298db316054d |
| feature/vault/src/test/resources/vault-legacy-v1/note.json | c72a66d56efdf3b0f6ced8771355a6a2fa96c6689ec887c0256750550016118d |
| feature/vault/src/test/resources/vault-legacy-v1/password.json | 3b6be5681780f9ccd23589fc394f2f4404f74b7abd61177e8765e386b6f48dc8 |
| gradle/libs.versions.toml | 859aa8e483bc3bc596772ef900c435738f95b63d52dc40fcd2f9b7e33ce6b8ec |
| specs/065-security-secret-cleanup/assessment.md | 859fde95ec5db41cb4dc6d854ff26356b1514fb9db5772dc1dfa89772d0753f5 |
| specs/065-security-secret-cleanup/evidence/aes-encryption-manager-buffer-cleanup.md | b5a074b5e0ec2f5bc89797a30168e78b745c86e060d0cbeec26dcafe7cc3dc59 |
| specs/065-security-secret-cleanup/evidence/aes-gcm-owned-buffer-cleanup.md | 1dd089ee63776d282616f695018657b459f8deddcf808c9ed32d010edb3760d9 |
| specs/065-security-secret-cleanup/evidence/aggregate-service-ownership-contract.md | 424b72c1eeb6a863271372c453c548ad1695f0b8463538a22e08873ff46a9f91 |
| specs/065-security-secret-cleanup/evidence/android-app-security-test-owners.md | 2fefe5e78dbbee19d4498a1ba5967582f51b64e197c3961848842a9de63df4ac |
| specs/065-security-secret-cleanup/evidence/android-fido-diagnostic-destination-owner-map.md | a4055faf5384ca04e47275bd7036e2f8b25bd5ab9360ed0d69bf2415e13fc926 |
| specs/065-security-secret-cleanup/evidence/android-keystore-wrapper-buffer-cleanup.md | c972186ed227dcdf4ba02807794d0a476787ee14a2425d0ee35c515354c8dc63 |
| specs/065-security-secret-cleanup/evidence/android-platform-hid-preflight-no-use.md | f7a8976423db76f26aa6657208e291dff1776e684f59b9658e4a1dce1bd58a80 |
| specs/065-security-secret-cleanup/evidence/android-startup-permission-logcat-current-api35.txt | 349acd5573dac75f0de291c13fab566f40a4586ec64b389c5656f4178c439887 |
| specs/065-security-secret-cleanup/evidence/app-host-candidate-3b349c-20261122.md | 61c8e014d5c9b894a50ae1421792b5e9b1f933a589dec275122f632d82e06418 |
| specs/065-security-secret-cleanup/evidence/assertion-response-account-owner-cleanup.md | 5a34777b33eb255f986ff42e31885e590efdf8e62fb6f31cf70d38b5029e05dd |
| specs/065-security-secret-cleanup/evidence/assertion-rp-hash-observer-cleanup.md | 7d5e32a0194f3a5100261703b6186c580de1708a142d2c7512cb99c8469d8925 |
| specs/065-security-secret-cleanup/evidence/attestation-object-test-fixture-cleanup.md | 95c8b275ff68bc08c6545a06b08c5a003fab03ec3a3bbc42878426a2325e5f6d |
| specs/065-security-secret-cleanup/evidence/attestation-statement-test-fixture-cleanup.md | 1e69cdf990adb29c84fc379d2514964da9616c31ce667c29a81bc351e4e76a89 |
| specs/065-security-secret-cleanup/evidence/authentication-success-effect-identifier-removal.md | dd3f5f6aa7dea79eb1429714554c20ce991b10f6940bce60d7cc5392316c62b0 |
| specs/065-security-secret-cleanup/evidence/authenticator-reset-scope-review.md | 20152e427d3ee13110c64ead3e1f2a36c4adcfc33bc48fd5e41342fc83799307 |
| specs/065-security-secret-cleanup/evidence/backup-policy-owner-review-candidate-3b349c-20261123.md | 8df793ffa80ada191e2d4493075a9d43f6a0476972fecc0a35d73339f1e71d7a |
| specs/065-security-secret-cleanup/evidence/bip39-mnemonic-construction-failure-cleanup.md | 2c6c144fca11467ce3f5cebd8aa2dba46e385dbc98843956ec78333db7ca5a14 |
| specs/065-security-secret-cleanup/evidence/ble-notification-send-buffer-erasure.md | b25f0d341f865e9ecbb1cb15daab9a0df8b686f86e8ff680bde93a19a8abb54d |
| specs/065-security-secret-cleanup/evidence/ble-session-owner-test-fixture-cleanup.md | cf99fd474c6a930cf4e07afffd507b5b29b93a6515cb6792947dbc1b7ec3a736 |
| specs/065-security-secret-cleanup/evidence/bluetooth-adapter-state-waiter.md | 421e02aa2a572df7416bd1c5272af550fba420b1b72cb12b0542b270039aeeb2 |
| specs/065-security-secret-cleanup/evidence/bluetooth-hid-authenticator-owner-map.md | b322ca47ac3f4653a7ba4928af121943296062adaf5be4217b3d8fa816399427 |
| specs/065-security-secret-cleanup/evidence/bluetooth-hid-config-no-sensitive-usage.md | cf55c609450cc17374ac40cf16c3d335bea7b3209bafb21b719112bad88dd70b |
| specs/065-security-secret-cleanup/evidence/bluetooth-hid-warm-registration-stress-test-no-use.md | b75669bc6a0607e5a2bcfe11002391f50d09f317aac235b46d924b407d0fa63b |
| specs/065-security-secret-cleanup/evidence/bluetooth-onboarding-host-candidate-3b349c-20261123.md | a5e72f1d9d8fe36473991627669d87fc4722ccf47077a88ab655379053a14392 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-app-results-20261122/TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml | 96849b62643862a338fbfe0a822e225b45174c97604b3c095101ac3b6d602ab2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-app-results-20261122/TEST-com.chimali.navigation.AppRoutingTest.xml | 0e5cef0ce5dc5e5f557c4466a5806798239186f7e50d9790dfdc125e892f3e34 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-app-results-20261122/TEST-com.chimali.WalletSessionMemoryPressureTest.xml | 30f9b6c216268c036eeab0dd4e2d86504204c08e23aa5a6513ded5e2b95505b1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-app-wiring-api35-results-20261123/vault-passkey-wiring-api35-instrumentation.txt | f5cf95f7270bfee90f61d8ba2a147951b0b304250e8c63a85a4603466b7fce77 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-bluetooth-onboarding-results-20261123/TEST-com.chimali.core.bluetooth.impl.BluetoothHidAuthenticatorImplTest.xml | 8dd0d43c6e7f484e458695144b010c6acf012420753387705f9a4a4465b4e082 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-bluetooth-onboarding-results-20261123/TEST-com.chimali.feature.onboarding.presentation.viewmodel.OnboardingViewModelTest.xml | 726a944e5678573d55e211add1ce62578316f784eb4918bf19e79860a3b1daec |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml | 4e89f54284498271b943ba54ac1be3bffef29b8983d8d4b33da3875acfd70cec |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.BuildVariantPrivacyTest.xml | 8b6ac756ed8c7b0dee91b3285d77b8d0d2693829db781fcfa1509ac1d552e853 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.BuildVariantTest.xml | cd79ce8f0162571c3d77544e6a3e730e0724000a91ba62831b98a9fe0f369242 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.datastore.CrossPlatformDataStoreTest.xml | 661df3da1657b9e6a26d7fe482bafb1500b56783ea579d6d67741c090565e379 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.datastore.EncryptionWrapperOwnershipTest.xml | 60c26eca3e1a6ac73f78e386ce376f7522fde0509631946fa4cff29628f70638 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.datastore.UserPreferencesDataStorePerformanceTest.xml | ce4b072d44d33b452f4e4ca29e099196b669a2a2ada135232c1668ea910d8cf2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.datastore.UserPreferencesDataStoreTest.xml | 21cf32e1e6d9d443f356c56750f26b17a91e8f1eff3cb98988bd531a68300602 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.datastore.UserPreferencesSerializerTest.xml | f0376dec5911524b5a79233d18cf2a0546811246d6e871c959a2cfc4812c884e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/core-common/TEST-com.chimali.core.common.result.FunctionalCatchingPrivacyTest.xml | 41215bb34eac88a6264568d75fab07081014105b1f0aab6bb584a6290b947b23 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.api.VaultItemMemoryTest.xml | 7e7f6df375a77bc6c5505a0ebe6420b2a5b1e68edc02af76fcb912e7b5da817d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.CreditCardCryptoTest.xml | 63436249cc3da0b97efcd32fe07b6e3e084629b9950a07a0c88f2da6672535ab |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.PasswordCryptoTest.xml | d979663822fd2a066ca5f38286c2d285471f8e596a6cf4d092dd34925e187428 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.SecureNoteCryptoTest.xml | 35f5e40dbd49c4f9aecc931eb9b9326f51144e58461ee5ca9de847da4ff7910d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.VaultCancellationCleanupTest.xml | 49f7c54530b988e2082083bfbcefe7e197bbf07918a77b64f92a3f426cba3c34 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.VaultCryptoOwnershipTest.xml | c631212e378fc56185f7b43c499f6c20ae28a2a06c26207c6fddb34e78fea0c8 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.VaultCryptoServiceTest.xml | 4fd5659b571d6ae95e3796710eea8fbe39010723df0fdb5aad7553d664e5ee49 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.crypto.VaultPayloadCodecTest.xml | ec2f01d149bd42827521afcdec4075474356571c5f1b48c26d1e4d792791e9f1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.payload.PayloadCopyOwnershipTest.xml | 31cf996f2345c15484af4984702be9ba2a222ead58dc317e486f8ac20f9c1d03 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml | 4c2ffb22cf280f8cc5d9569c1b91bb5596d30600638d70b5f3537c7c497b5df4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultDetailOwnershipTest.xml | 370a057824d8c2a800fbbb2eaac0497ed1b79acdd162ef048d60984f4e81d75b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultRepositoryDiagnosticsPrivacyTest.xml | c5d7440de8e8d8d3d68f01576ee980e1b7b93e1e24c7c61aa863766735eb6e29 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml | f58a9c5180a4ccb2308a8366f50407d4748498861c902651e78f50edf82a186f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultSubmissionOwnershipTest.xml | 83c94d16f89c0c921acf0c696d164e968926dc8074265694d2d5d70db7640553 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml | 1605a88bdbab1ada80bdd0d9442c476f6f1444cd19921bb8acc8a5ddf6f6b6a5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.model.CustomFieldPrivacyTest.xml | bdc768776502f009bd1d806b897c83351f3fc29b79a530b77e1607885ea63d58 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.ComposeSecretRetentionTest.xml | 8c11d664193b4ec941d9b1749df03c640d3a71944463c4a38b3a8228894326d1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.DraftOwnershipTest.xml | bf57dfefbb6153a679bc14df98671bb422d3e7403a0a1b5d13c08d75ce7ab683 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.MutableDraftFieldTest.xml | ceb0eca9b135b1287165746335161eafb2c35bfef488939e95d9b192748e6ba9 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.navigation.VaultDestinationsTest.xml | 3cbe67e7972d2296a97a331a9f5c3faec68b90edcde92534031ac05067da1609 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.navigation.VaultEditingPayloadCleanupTest.xml | c0bfb61f1196c28a0716648f521c5c77cce10cf6f1e9a80a5c4ab05406fd64d5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.SecretRenderingAdapterTest.xml | f7b0bbc5b03893574e1ad6f2cb7174134a66d7b030eac3608826d2d5888b8c5a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.ui.VaultInputPolicyTest.xml | 5e26f629df857ec15a9eaaf5979cd02092ccbbacef4685823850f1052b677a3c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-configured-writer-instrumentation-disposition-20261123.md | 134805605a6aa38a3ef3ac88c7fd6e0fab86015c52bcef2ecbb18795ef813423 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest.xml | 914feeb4fc9509bdd096ccb436a1d66b85d2049a6e53735287b14db1848e4b00 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml | 53c4a0e894d971eea0726a3ad6a21fba386ffb06ea2f1b9c806391abe19e3045 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.SnapshotRepositoryImplTest.xml | 2f5d97e9ef781ade1b205c4c127f45168a6b503ba0a248e8b41ab9a57e8a08c3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplIntegrationTest.xml | 76730e67f87a3a38eeccce1ef007fa7714cdab1cad9a32acecc9cc4f0e990f12 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest.xml | 9e3745555704d1ce0cc7f703add78889d0f7ce15d59e63304a605cb1eed095a7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest.xml | 1963d06680327261a094b1a36aafc40fcbf311dac9cde6179d9f4f679e6106d8 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.VaultMetadataBufferOwnershipTest.xml | b4dccd127690a09e416842491cbe739863df65bad43534cb3e3cd8da32b57cb4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.VaultMetadataLegacyCompatibilityTest.xml | 3093f86ec3b3da39ecc5e084edce2375941428966105a7a5cea96fb6c563a9bc |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/core-data/TEST-com.chimali.core.data.eventsourcing.VaultMutableJsonCodecTest.xml | 9882af1643ffd23b199ed0405f3f34d856aa6cac5e92860abbfaefff8d5f42c9 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/database/TEST-com.chimali.core.database.EncryptedDriverFactoryTest.xml | 68fd5a3f73662e16cb43da39c5f3706fa87c544d546eaa65ad3173de62abde38 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-data-database-results-20261123/database/TEST-com.chimali.core.database.SQLiteMCDriverIntegrationTest.xml | 9b35038034efe78a6471e0f95c620b0571922b2d6e713df30fad577c662e581e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.OptimisticConcurrencyExceptionPrivacyTest.xml | fbcfc898e59d6080d78ce12674bc85738b944afb9c41f480c6a8ae1864a528b7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyDeciderTest.xml | 5e45319bd09eab91734b8223218354a2c82f1c663544d82eb05d25b7e9c2e814 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyEventPrivacyTest.xml | 2c4035f434a1155b685eed1f6edefcd1f18cb21ff16ceea24c23549553b3270c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.SnapshotPrivacyTest.xml | 7a0dd0aa6ef91a3fc2e5b7053339e503260e376e18e9a1d0553e2f484b4f25dc |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.TraceEntryPrivacyTest.xml | e0a787a983ee01c124e36347d71b960268688111894f89b6a320ff9974bf9d63 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.vault.VaultDeciderTest.xml | 08afac849527bdfd6c0479c09787414cb78d7037eec57a153c90fb4ced509503 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.eventsourcing.vault.VaultEventPrivacyTest.xml | cc0d0026436b38a35c7ffb1e13a0c736bc5c45330cd543eeb30f458148e4a049 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.exception.DomainExceptionPrivacyTest.xml | c18df4544b6baca39888d4154ac5058641e7b3ab25c8b08a331dde71e0896384 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.ConsentSummaryOwnershipTest.xml | cb4fa561030adc18c52eb8491e9945e4db8963c91a54bdf0d6a3784b3a6d3734 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.CredentialDiagnosticPrivacyTest.xml | 7103fede7f40ef5731de8824252c2130e0fda6345491c36d083ec8f2c96405ba |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.CredentialKeyDescriptorTest.xml | 1a062a0238790a3ecf1d69278a5085dc7f0af21f9241cce1fca67a1740f01ae0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.CredentialProtectionPolicyTest.xml | af5148dbabb1400cf43e2b7f4b3d6f49093b2bc21c9d811b2c4dca5d3705114b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.CredentialSummaryApiPrivacyTest.xml | 7d544cccc31bf8ddefe3f7b454af5578ed6188048820ceea67d3332f83427dcd |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.PasskeyTest.xml | 8b1ae4afb3002678dcbf60734cd3156d7cc25d7bb24914d8ac9f372ed47f62b0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.RelyingPartyOwnershipTest.xml | 5f630f28d6a18b30b290f1152e8842007c330468095a2d60dcfa6b2b2cd16e45 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.RelyingPartyTest.xml | 6e052b36d8c74aa05833f5d9b155238eb9d8304c2d958b493cb1d8ce8c8acf4d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.SensitiveTextTest.xml | 11b8fb89588b8b94e64d3f3155fc577e6f62017e7e97ac9bf180a33a183d9e30 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.model.UserConsentRecordBehaviorTest.xml | 56aa7420b0cb3d1effc3123eb06793393100c2ba1140ebdc2d87241b1500df04 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.repository.CredentialRepositoryTest.xml | 4fe84fffb45446b7066c9f1b6b6fa5d950e92f3bc38098af55ff0f8b78ed121e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.valueobject.CredentialIdTest.xml | 275de148326a7ad41a8b3a1754dbc70aa6a42d1272013d094a2b05ca136592c6 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.valueobject.RpIdPrivacyTest.xml | 00ee108b9e27cec09e56d62743bb58427c43e48aad31a56ed14c92c9953ec639 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.valueobject.SecureRandomStatusTest.xml | 53ce8b7995332abe77d326940dc84ed6f8a2b0ea6bc6db16c4ed1489da91b527 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.valueobject.UserIdPrivacyTest.xml | 10a8191b8fb50d1842e0aff9aea9fabde511dbef1c095fb1d5473560f05aaca9 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.biometrics.UnusedPlatformUserVerificationApiTest.xml | 72560af2057b12edaf142ddb788e8f8b14c6ebd040ef9419847ca98558ca0f23 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.di.SecurityModuleTest.xml | b4b1907081a5cb34af67816612bba556366790cb7be026309a03e2acdcabbb31 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.hdkeys.HdkP256Test.xml | 7b1c5a547cb1fbb146298458c1fd368ecbf597c2ebe9dec5444d6efd462c4762 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.hdkeys.HkdfSha256Test.xml | cf1a98856c239ac3b5bbcf2e1f3c2ba0a447eb9a90c88d17533c5cad18a6910f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.hdkeys.P256GroupTest.xml | dc46202b7862941ccf663d2acbcb5e22d6b9f189c4dcf070a86407c10a1cc7c3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.hdkeys.P256ParentKeyDerivationTest.xml | eb765b485966aea2978dd57c48af5a1cbe5e54b1b920a92bf792c5c5751c8afd |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.impl.AesEncryptionManagerTest.xml | b1064c399c2e38b714a5d705788c90a599d6a1d7a019621e8c3aaeff9a8152aa |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.impl.AesGcmEncryptedMetadataServiceTest.xml | 4c0a1f3340fe820e799a65950fbfd512c650ee0396b060dddae61049d77f0f9d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.impl.Bip39MasterSeedGeneratorTest.xml | 6ee571a7b9a6c3c1682770c997701093c65e2715c049a273e7a6b874509f53b2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.impl.EventStoreKeyProviderImplTest.xml | 70a951adee93ff04dfa4cbc46bdc6151c576d66eda13a887086ba444909ab4a4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.impl.HmacMetadataLookupTokenServiceTest.xml | e0bb6a5db927fbac2f40c2bcecff57b1ad06ea00a06d17cb73dd6bd103edd47e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.memory.ErasableCharBufferTest.xml | 08baaaa233fd81e257aee63c951232c238a46da68e09ca1c17c91d39f67b340f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-core-domain-security-results-20261122/security/TEST-com.chimali.core.security.platform.ResourceLoaderTest.xml | fac6dc3a8e96d785f6eed3dc67deb9e2ee08bb9ce3d975cdba8a2eb37932eae1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml | 46adb75c724f2d420f569aba87e7e67c72f362e85d4e5a3f7550028d7db0a832 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml | 6ffddc317a32b6fae2a9ece9fcd2a49f3ac14a9de85142122c69f3ff59bd4eb5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml | 8ded0f4441efd45ae9362859e72b42bffec7b94c7f800c2e2390f1be84af18ed |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml | 459cfab731b2982994d4da433c40dc528330eae0a8b559006c120fc731b868c4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml | b428d1e9259021181c0c21c7607024476d33f061a0248b3c397e5496152ce0e7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml | 175230784033eea78d415f712244666b444e52d3e4d00aa973c1348c22b167aa |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/configured-logcat-moto-api33-app-uid-followup-20261122.md | ba2fb6c7faf6cd86df61d5864820a7a85e9e716d486fb59d6194766b2376bb67 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/configured-rotation-fallback-moto-api33-instrumentation.txt | 14cbb9f38ce4d772ffdc043dc6e459222bfbb27033d600dbc513044a854c3f44 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/direct-sink-api35-instrumentation.txt | 8f69e13ef8f8dd9c27dbd813d78172eb353deda13e2afaa6983fd46058a02c40 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/direct-sink-api35-logcat-excerpt.txt | 477cfae2d523a15dcf413e528ee87e84d0205ec9448b4e21e4613572c40360e4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/direct-sink-mi-a2-api29-instrumentation.txt | b9c81aa4570c9e0f91cd880aeafd8335388b57384d7e7a76ef5b677d580eb89a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/direct-sink-mi-a2-api29-logcat-excerpt.txt | e12d997c39f20162342537576e6726667a4fe65d67e76542348698daa2d50493 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/direct-sink-moto-api33-instrumentation.txt | 20300f4d1c05758c7f9ad0cd05c899df321d2fd675406eeb3e9151fb84d2fed7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/moto-adbd-instrumentation-logcat-line.txt | f9079d3f19faff70805505ab9e0590a3b3e955c40ccfb00e3ba135457f0e684c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/moto-api33-isolated-configured-logcat-probe.txt | 2ea48f1e0f48654c1175427456da5ae069788fffd6e5c55d30d58688de65ace7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/startup-permission-direct-logcat-api35-instrumentation.txt | f58b2488b1a7f94eb984e254d52eba317ef26386935a4dcf6efb140e0519f87b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/startup-permission-direct-logcat-moto-api33-instrumentation.txt | c713a2cef7504b1ef050c6beaf4aeeb8e3d02a54ea7d5878687e98446f24cb7f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-candidate3b-isolated-api35.xml | 914ccac2bca998182ce0732e3bc3b29655539a07f188521eadf6c0a304919a81 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-existing-emulator-api35.xml | 06f40bfa5b882f46d217ac107a6d9d9feff239c55dd5010f27a0dea30f5ebcc2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-mi-a2-api29.xml | a5c6e061a8081a49123f2ed99882c3c5e7a5b7d7c2e1e5db300ff297a1c04040 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-diagnostic-results/TEST-moto-g-stylus-api33.xml | a840644a82bcbc6f48ca458fcf19e57f6ed26003f78b797ecfd34f7e09db3000 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml | eebde4feb70e59c4debc495a641a9212a008b1be34563c15ea7dce388794d8d8 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidConfigProviderPrivacyTest.xml | 8190a08bb67457db0faf548bd07f26f4145572b04e1ac3feb2f43de45c17dde9 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml | f89f5786c17c55ac7897946d27247e86c06f96ef3eed5da3f5a436ce68c7bc59 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidReportSenderPrivacyTest.xml | ded7911cc7eedc78169821c5dd0e0f2c59e090d6f4f6d06fe287526d5db6cd13 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidWarmRegistrationStressTest.xml | cca3a3ef256976e6baa72070a8f89d046e744bc38a0b57aae4a84dfc8c74f221 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.HidReportParserTest.xml | c6075e77445b9e4c3ad5faf0cc553309795a417b0f9683f57d00819171c957c7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2AttestationStatementTest.xml | 9d2bbc68a24d7a040b2e71bf414ac260a74a512458e22ab412acb828bccc2058 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2Fido21FlagsTest.xml | 61032d12f491c6465afa3d9b82873bbafeea4179d0ba5c5a15eeef80a5a9c28a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerPrfTest.xml | c042758bc3bf662c4123ab8d5fa9a916bcbb18d877cb8929c5edfc949b506a89 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml | 40d33224f4f98404c712e37cad9e8f4e6706816bc24f01d090d16888e469e0cb |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHeadlessTest.xml | f20dd510157daa9de57e409c3626a2e0e6946a6280078eb8ba5659f6eb853e3d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionLockTest.xml | 34bdbff0c1af74c0575d3cd18ce7bfce6f1b98cbd2dfedb5a0905ebb65613a13 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionMalformedSelectorTest.xml | 079873b1f8ca134712a25c315ca36c49b0f88b7d591fbd70d2acf6cc9ec06d1e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerAlgorithmTest.xml | 0b59475368950edd3121a12acc588360116e93603436a67e5d5e5de12c86fd53 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml | 221f3d5ca5bc8868ebd5247284305fefab1e274ab715f4cd9d4803d50f06657d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialPrfInputTest.xml | 240db68ea473e86450555e714f0d66c21674013009041742cb142d97f8d5b085 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2ProtocolTest.xml | ab5a1d0e460dfcb196b7929d41c12decb4df78fbcba72a37c091116711e3fa12 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2TimeoutPropagationTest.xml | abd4da62e4bbbfe7a60b7dd437c26f93d92874f6fb0f4250603f82f8c8d2c80c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2WindowsCompatibilityTest.xml | 35729d312876d60304dbd0529a4cf96a97dcfa9c32b656ee6ab7cc1e80a75a06 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml | 3435f5a8096bc0b12b8fdb38349d427352ee40a9cff88cd78e7990b2cb6386bc |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.CryptoOperationsTest.xml | 458287740509f64a4f4b0ccf4b18751ff9eab71982d969116f6b72b3aed9eafa |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml | e4a57885b17bfa8cc4fe0c4eac9037a37f9d814c888a846af5a2d6feeb5b4734 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.Fido2CryptoServiceTest.xml | 2e4f60b947124d0956d87414e02e62640e69225c8d7a063165f1fc208d99004e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.HdkKeyPairCopyOwnershipTest.xml | 0d704a653ab360c0a62d21905f52568219d7d8a2e07ab191dff490a0c284edb6 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml | 2ba0a5fcf96007e36aaa87b754a5abf7dfee03be93e194ef12ee947be7cd1026 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.PostQuantumCryptoTest.xml | 07e1be2bca9f22da6b2ce8c3c910f80eec9e6653064cff1e1521aab2d5e49ea8 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.PqcSigningTest.xml | 6a5c44291a88668a4a4e5364710c5ca0797777163d2252d14e217b4dafe72bf6 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationTest.xml | 3cee58dd13f964ca6406caf85701a154260898c9a92355c10ba8e2a9d5d9107e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationZeroingTest.xml | 61e80ad13ac0d3ce887d9a2ce025e12ea7e6e8fa784d44fcb05828396666ece0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.PublicKeyDecoderTest.xml | 34b597af4ce93b2b1a6b63eb7e8989c92e25ee482840ab0138d44c37d03c3980 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml | 3538f9d06654a8615290d49acb6c13b51d864d70154744056e753d6e461e676a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$GetOperations.xml | 308f67c5c28aea077bf38af9bcd06dfccc5dd0536e092c20841080b1cb48f6b5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$InsertUpdateOperations.xml | a9c066137b870244faac525fc2950c9876783623d2e1713259505ecad5ef6b26 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.dao.RelyingPartyConsentOwnershipTest.xml | 0b4e329b797210f46d1f431b629246de1fb702cfb02f50f53af1099b0c56500d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.dao.SearchableMetadataDaoTest.xml | df1e8a6c205b49dc2dc287dedcad27137d93bb999f2477bfa1eface8fc4e1c4d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.database.CredentialAuditSchemaTest.xml | 63e856fabead49682619b6dbe7a980ad6d4c0a9635da2970d0ae0375617ddb6f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.database.DatabaseSchemaTest.xml | 960f3fcc175f9419f10eadbf177899f25a7d9f81d47a160a8198d73063602506 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.database.Fido2DatabaseCredentialMigrationTest.xml | 377d0b4f5c00f4d9683549cd334af036f0bfc6696a1ce3476fbf1133e6367dc3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.database.RelyingPartyTimestampInvariantTest.xml | 0aaec0ac347365802ddf0627ffa2772ecb121c1d8e0c39efcf66e4b3cebe6d85 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml | 5270612b1c8f6eeaac22a832a67d12162b4c7392fb67adda2c6858617da3fef5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml | 1c53faf90f69c4462026cbab3bc50c70fe92c13b3f14cb38c50f348faa6c6d93 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceLifecycleTest.xml | 22c020961767d36185b199f366d59a419f20f34e374700965b242c3e17f31729 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateSnapshotValidationTest.xml | 625835aadcbe66661eb07f83c4899f1eda812fb9667aa1962b143ff71249d71f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventReplayOwnershipTest.xml | 43ebf92fd4a73eb35d5db6a160676b8b303ef03e283af4cf9ac660ef56b1a44f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml | a53d76c13474d1ad02c1d518d34933b2631d2a3364efbbef8e6a9296b03648de |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.eventsourcing.PasskeyStateCopyOwnershipTest.xml | f29003167922f3aea6bdd8b6a8d9a03bb76aa52430851996611056e5e42c36e5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.mapper.AuditTimestampMappingTest.xml | f6e4907e86f45198eb0d53d4c5e58b14a30c2e928e26be71b5ac610d0d0697bf |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.mapper.EntityMappersTest.xml | 7dc232a4a462e06cbec4c0b466602726cdcf296776ab7c833f913424a78eaa90 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.CredentialRepositoryConsentFlowOwnershipTest.xml | 093ecc4dbbd233c424df2d2f43f2c44ac6468cd830a0304f218d4afc1a032434 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.CredentialRepositoryDestructiveBatchTest.xml | 8161490720dd8b1866087294167f614d9bdf10cddab8660e471ece321bca4777 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml | 2acdfd1225018002e4934f9d5c144a94cb727275fae420de979065fd3e3df11e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml | a72642212103cb5c090e6efc55c140fe2b955f526a6298f871565b58b9f52b88 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.CredentialRepositorySearchableMetadataTest.xml | 81f2ea84a0fc95d6c31a0c2d389b8af98d9d81fe6b71565d6a1c1ca9942587b4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.PairedDeviceRepositoryPrivacyTest.xml | e86c3fef6ce223ca81e646fad761878557d3615ca9d43db420189e4a23849857 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.RelyingPartyRepositoryFlowOwnershipTest.xml | 98dee88e6c5fa37722bc5b7f1dfc265be075596550cfb9bc757dc71ebdfcba84 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.SearchableMetadataTestFixtureOwnerCleanupTest.xml | 81e3a10686ea541ba3c24e5c34176b002b00d965b32997e3b2d0af051acb1d0c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.TransportPreferenceRepositoryTest.xml | d01040d846a9a9f63fcbd8b4ce6a93e602c34edd20c1f9cf3852bf634115d329 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.service.CredentialMetadataProtectionServiceOwnershipTest.xml | 79e6909df3b59c2405124c243653ed14e99fb01fc77bdbb17fda814954ee31c1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.AndroidFidoBleGattServerHostPrivacyTest.xml | ef06a59c0df6a23be22477304efd1e8e67cc0df62ddec7e1e96596386b052948 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BleNotificationWriterTest.xml | 99224a05d6cafbef6db8f3b11d9d6780320192acb721b4483b6b3f2425451220 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BleSessionOwnerTest.xml | 63e493a19e2ccfae93fa4c8f6588c15f8e9d75d67255ab0629c702a37cc9ee64 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml | 21238343d6cce11f575983c15b1ff3d9c79a755f2371cb33343f006493db8566 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportRequestLifecycleTest.xml | 7a685cb0c394456b92726dfa90bf9fa174a414c6e5283004a9dce4bb2ff11ed2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportSessionGenerationTest.xml | c7af3b1200f074bc5b6fc0c0e8dc0ae402fb52a655e096d237636a68439d1d6b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.CtapHidCommandDispatcherPrivacyTest.xml | f8d330d6194dfd7aa3c5df437c3d5e5e796f82408d093c3570fe58fa6d8a0a88 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.CtapHidRequestOwnerTest.xml | 169bc88aefc0b2deb28dc64ecb68d0a292e2fbf0483bda45f0c85816358b24a1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleAssertionTest.xml | 0c2270f7b497402c1d6528d36f2e0917318eee6ae5e5f0ecfa5e630f80374518 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleCancellationTest.xml | 956183be2fe3109912158216cb7c3f967fd0fda88819d7b2a3c4a44e0585e221 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleFramingTest.xml | b4c725854da78a79f3b5bd2b1144f9380f235fe3a83d936e848e881bd8fc0d88 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleGattContractTest.xml | 9e31ed53ef5d0bdc32a8912f1b6b823ea6fb255a9411f46fd3df4bae6fa9b4d9 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleLifecycleTest.xml | 35a625906af5f08203e651df10274186648b55b13e55e2208b8009df79d60d9e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleRecoveryTest.xml | 629e2e6af4ef7ec2d97b3cdbe6ed64970ea82db24f80789447f5c74893467f65 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml | 15dec648a35a6fde4dd57ff2d360e31e8915001bb6415026e338af73ff7a3021 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.NeutralTransportContractTest.xml | e90850583a4596b263f99b4dc8bb7334b511751f371d9df2a3091120705ad1fa |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.NordicBleAdvertiserControllerTest.xml | 040bb890f440ce58f733aa89abed6d7abee6fadc7b2c756fea1390b443fd2592 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.ProcessTransportSelectionRecoveryTest.xml | 28e80157fb8fb08563b60513ea744a2bb0ee751274eb63dbb3cc183ca4da5bb0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.ProcessTransportSelectionTest.xml | ec1cf140e4eb2120a4f734f38b17a3746af03e034c697d9435ef747e4c34eb06 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.RawCtapOperationTest.xml | 5adc52f19877c05a6c5a9045366b8ce92c9ad8b280aa607e3dce69836c7ee761 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.TransportSelectionCeremonyTest.xml | 03463c1ef953bbadee49da7433e7483f2459208d4b92c1343fd19488cdf7873c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.exception.Fido2ExceptionPrivacyTest.xml | c74e62e7273facb0e7a7ef2cf77c72799a554c616dcb68c97b5fc74efd4753bd |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.AttestationObjectTest.xml | c50b36115ba4c50a4b1f25232c1710e30ddaba8532bb380ee93ea691f75be610 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.AttestationStatementTest.xml | 559e105cae9020fcd7305a0f5ff160ff0076f17faa14e565b8747afe2e52ef21 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.Fido2DomainModelsTest.xml | 81485e4452bea343ee390f55482fb4e230bad1f31c2ce1461c04e1a66094b26e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.GetAssertionOptionsTest.xml | be2d8aefabb8bdc4a65c6e7e99c0c95825074d34cfeca78c9cefecb7a5fc4598 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml | 15ce4f13deac36092c049164e1641a586f80f0ce67a7c613af8ff23f387d6ebd |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialCopyOwnershipTest.xml | 23e9559c87a8e2d8d4a491544758d9fe8fb8c19c6ee3f1baa03c5220363a36d3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest.xml | eca4e4fa616396d6b8c708907f3a7f4e5284333d03d3c0e9d9edae7bb60a4af8 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$BusinessLogicTests.xml | d9a9dd45839f53790cfed8a4ca94b4d7c092c14e614b831b8f871763904b3113 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$CompanionObjectTests.xml | b1847b81a40cea6fc002c5c24beaaaefce3d8d69fbbf4df5c304541b128b5b29 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$EdgeCases.xml | 4f2d9da3b4aa34462229beea7b79685cfa9acbb083dba93a605484475f826281 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$EqualsAndHashCodeTests.xml | 613a6f0c6dc137400e454169d495c99b0a20d67c9f03429e2f51e0ca69c429ec |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$ValidationTests.xml | b93e1b563901e9ae803bc5de2771cfa575432fb1f453874e6bfd6486ff98c7ae |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PrfExtensionInputTest.xml | 2fd4705ed54614013222e1a4310f6e872329463a3117c496ef2ac23630311e33 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.PublicKeyCredentialParametersTest.xml | 9cd645a1f720d5d942c4a9c1e5d20fd6c4f8336244bcc111256e719bd7fd621c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.RelyingPartyTest$BusinessLogicTests.xml | 79506f9557bb85bda9598bcca2ac67364330e073b48e4ff47d299cd53596b322 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.RelyingPartyTest$CompanionObjectTests.xml | b932f476b051ae42b27c53db4315c3ec6efe67cd424182e66c1f952646dc7890 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.RelyingPartyTest$EdgeCases.xml | 34cb4b9dcc9f73913c717769ad6276b03959ab4348b5fe5cb5fd40670a0ce63d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.RelyingPartyTest$ValidationTests.xml | bc1844a8c431ab3b99471bd12ac85be2057efb67f5ae9af21269b32d88f1f051 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.RequestEntityOwnershipFailureTest.xml | d134acf1eb413459bca360e0fb74276dd11ee207aef2d0c465b6372768f5329f |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.SensitiveCredentialTextTest.xml | 661d8f2b2507ab196b7b251631441c0bd3e83c0ed4c432df5605bfab80a062d2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest.xml | 26ce2ef3a063175c1c2f0b241d398b7350cc24cef6960b47dadaec6009cf4f13 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$BusinessLogicTests.xml | 6b31a97934b74f4b1a63c91260ca5229fb24ab78a23870360bd1ba6be1e4403a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$CompanionObjectTests.xml | c032075f147da76c1ffb3ffe624262e1dc81e21b14391decc763118a122b63c6 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$EdgeCases.xml | 72f5a7b5640b7ef19fe44161cdd73ee69b731fb530f98e702ee2a79cd9788db4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$IpAddressValidationTests.xml | 60df017fb06b3f4be05c3acab2d51e3a8dbf34256bf2bf1c7e903cd45125e1f2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$ValidationTests.xml | ea29faa8a54744ec80d7f217b52fd4b515094fa83eb1a48acdd86579ff517505 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.service.AuthenticatorInfoProviderTest.xml | 45859199916e2851121b3989fdfdc47032b626b9dcd31e3f4a54d0b2ddc8b01b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.service.impl.UserVerificationServiceCacheTest.xml | 39727b4180a3c48b98be41178c7f4727429e5c7ae63232652df9b1dea4435222 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.service.UserVerificationUnusedResultApiTest.xml | 101d1501e1de9f93f98c8f829695731b33955d76353ad779ced998d716639413 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCaseTest.xml | 43ed5b67539b83841ddbdb4e24e211c183faf01d5285538179ad443e438f5211 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.DeleteCredentialUseCaseTest.xml | 025d8c01a3aaddc2f948abaad37d57b36565afdec97ed419d47047359f5dfcda |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetAllCredentialsUseCaseTest.xml | 26fd38c995dc293f58f7635880127cf9ff141ec6b5802840e2b7d0ef670e4660 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetAssertionCandidateOwnershipTest.xml | a7e27ea3ba270acdd2c000669b26bb1897b5262232a631c52c541efea0abe55d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetAssertionCredentialMatchingTest.xml | 9600f3c7a0c56aae5edda51b705c99c6ddc7f751ec4f364a7f455288a1b2010e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml | 7526bbe49913b318a0f5fcd0fa1741920a561e0dbe4752cfdb04b02596dd8149 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentRetrievalTests.xml | eac5cb3c69fc56f3c24e70ae4c018fb47a7acef0a04eedccceed102f0fb13e9d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentStatisticsTests.xml | 265b12b4f03dd308019500b3868e02a72406dfc29e53931df8e936c2e7f5c7c5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$EdgeCases.xml | 507a5a8f2623112f578375634f34637e2e05258b07d7bc96b7f79b3a37f4dc2a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$OperationTypeTests.xml | c76a4263845c7948df01da5a17740f5d37e8d9589eb8d2e0ef3865fe5b7bf0b1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$RecentConsentCheckTests.xml | 5d20a787a98a280e706daf76671ae32de317bfa068204292ea545e9b42630805 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$SuccessfulConsentRecordingTests.xml | 9a30beab9b2bd6a08de9881f6e7e3871441a3e48f34a3cb6039304026ec10d60 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$UserVerificationFailureTests.xml | d71419faf3e08dc9589cc4c92215b5349572071a259c5e02fcad8496543c3e6b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ValidationFailureTests.xml | 8bfa9e2554d6c8aef5db392a2ee254b9e38a0b04185ffbb5ca7b279587b5bcea |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest.xml | f42c3a132b5460efe1b7047a5d88c6849ad5c8871b373fa3c2384e68b722678c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$AlgorithmSupportTests.xml | e822bb2d01e571c2c61082c7bf02d640c39fd4a77625dc8d8a677cc2c235d62c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$CredentialLimitTests.xml | c42648bb2ca9d434b2eef814c0d39c2ceb0ac0a857cd24839143e1a47ccbbe53 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$EdgeCases.xml | ee211350a7f1f670a99af109facbd8f611cf4352f7c218172441f301ca4eb669 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$StorageFailureTests.xml | 5fab16bd033538c1294937b3c5e13fe325e79dc1bb5427796dde8353969b7282 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$SuccessfulRegistrationTests.xml | 61b6774e79b761169210e0e59d1f1630f86fbe37373f6446ee12baebd287d2bf |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$UserVerificationFailureTests.xml | 8bc80a51ef29d7b8df5d92c40091eff7242b27207e47b4b7f5357434012ec80a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$ValidationFailureTests.xml | 6884c27bd212568367b101a1f7690a2715353b15947ed0428d7b5c0168463a55 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$VerificationPreferenceTests.xml | 68d569f02a10a21d0a2fe48791d98b01cfcbb3e72d442a271fee1cc2675fcbc7 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.ResetAuthenticatorUseCaseTest.xml | d2b5f686567eb06b227dfffef825752222fa87eacac99778f806d0b8dc9b6dd4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.usecase.SelectCredentialUseCaseTest.xml | 3a7124efec83aa573acfd8465dd723aad0ce7457b8e337397ae54d452ca4287d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.domain.util.CredentialIdComparisonTest.xml | 99e87634fad17d34e74b105858db8c847d1e8e162b3627e370ca36fa28fcaac6 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.AuthenticationConsentStateOwnershipTest.xml | 4dffe582aa0d92e26c9d57188d9f5bd4a06bb860cfdc16940acedea895c38371 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.AuthenticationIntegrationTest.xml | 790cfe62b29d83afedadae2d43c20c6dfe203c285baff1405a3c18ad2d3d4b72 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.Fido2StressTest.xml | 8ac30c7b7bea8c689a239e411e6ba008c7b5a4c1f05959184229c18be085ae99 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.ManagementIntegrationTest.xml | 15696103d86cf4fd350dac5ef7008c9cf8771d6bedf9d8d47e0a813fdc3fb573 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.MultiAlgorithmIntegrationTest.xml | 499e589d079adb0c3b505931b502a9baf4696dcc42ded7674fe20ae11ccaf2b2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.RegistrationAuthenticationDataIntegrationTest.xml | 6571d6f30651cd960b98053bdc9e810679535cbbff2a0944c9af5a2f89ff3508 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.RegistrationOwnerIntegrationTest.xml | 78c368dcc93baccf0e1c4457e8640963a0176b485715e5ea0293611c552b45a0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.RequiredRegistrationVerificationIntegrationTest.xml | 11f4daf3eaf53eee709cec5ae9502310235ae9a03cad663c3e3e7de2a63b1fe5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.integration.SearchableMetadataPerformanceTest.xml | d72f9673b8e2f8d3ff9acd03d40c38a6f7f0139ba2b088d7c221f91dc6d69a87 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.GetInfoResponseValidationTest.xml | 07c7213fa3bd1c9397ed30a581f94ea723377202c793fb937e248b3e2b74ac42 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.MeasurementReportTest.xml | 97919ea2928aecc3345f0a080afed8e3e7fe656acf42e7cdaa03c34a3e5f7ccb |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.SimulatedCeremonyTest.xml | c1086cc37cc90f3685dca08fbc3959598c6c10ca6a7c18f95c7ee56f42cd5b72 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.SimulatedLatencyAssessmentTest.xml | ac5acc8379dea167a5bd7ff55b54b553fba90f9aa3de68b898a6ef4850eae729 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.SimulatedRegistrationIntegrationTest.xml | 5ef3d51d238545878866a20e1e2ce9ec588f20f77cd85045a25d10834d7a0e62 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.SimulatedRelyingPartyTest.xml | 19ad29d2171d169cbc057f4f56b1d38d9ca5a6abc3c684d5e96cd555f32d8baf |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.SimulatedUserVerificationTest.xml | a5092f92c4897d9928dd73e8313dd35c7af3cd9c4bfcdc4bdeec10abe1df8164 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.SimulatedWorkloadIntegrationTest.xml | 536144d55a400f3c1069b228d235e78dd4d6f874beacbc7128538c08094126fe |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.performance.TimingAssessmentTest.xml | 0524acb3273aeeac7849d0080a8e297f41a132ca63af24f111809ecb92de18d0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.error.Fido2ErrorHandlerTest.xml | 69795539e812d68d4734d17b11bcc257caf4d90d7acf2e213862527475630d36 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml | 43cce168cca1c03063a7fc6fbfabc4fee08b729d44c51a485b05d7e497ac8bdb |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.navigation.Fido2UiEventBusTest.xml | 84a9bf8e53c453df1db8fccdf66579fbdd28321b948903d7d5eea169e6893ff5 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml | 3beb03715dd2a92ecd6b36fc02a4d06ba609ddf63daddf743c7f5c3c2e8ff84d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.ui.MnemonicFrameLifecycleTest.xml | cb08f3f48bb9be8337870b02984e478b65d88199912b17ea09cb788ef23c1667 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest.xml | 9c50f172d796bf4f613f86019e7965f7aebf9417034ae9fe5b996e32f7ce90c3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest$BiometricLockoutTests.xml | 1cb045ebae04851b9683216e2461a9991b7570c30634a0bc06184b63614fafda |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.viewmodel.Fido2HomeViewModelTest.xml | dbf73162ee99f7a0e30b5656aa5deed68c9cf3f67d2b6a3724a263eb80826088 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.viewmodel.PairedDevicesViewModelOwnershipTest.xml | 018a843e8658bf254125c867deca44b0d99afc1ec09b348033a7c8bfba446e0c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModelTest.xml | d3df5259164d0131141a7fc47bb0df227c407b6f43eebbf890cc8cbfe066f98c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.security.SecurityStorageIntegrityTest.xml | 4cc1175bd27ccb0ce6086f41745ca18ba436b8292e5ec9ad7a85e3f27ffdfa5e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.service.Fido2TransportServiceForegroundPermissionTest.xml | 6fe9de685e2546537ba416d8188264f17cc977ba46cf46a799bf282d070bd6ce |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.service.Fido2TransportServiceNotificationPrivacyTest.xml | d9ea0787dd1e06fc995ec0314904bcb7654170974640e3bbca2b6ea8c88ee97e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.testing.SensitiveCborCodecMockTest.xml | 9b6f501733a90c14fc8324ef1d7ca1d7389734edf2b45fa6879bbaa6d1ae53b2 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml | 91c32f79a95b42af7952a219e13832e72a6691627d984b478d38d98f95a18e17 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml | 2661f7ece979a5f7146e3be1de82cda3ed626cae2b10b128b0a6cbeccf84fc51 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml | 2c5f4dc06631ffed0d54c516cba6deac8987419fe17065d50f449a3a2255b69a |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml | 27446e6fdd01fa2b7a6c94e80e1439800e648a5b4aac9c9c79442706c78ee8f8 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.CoroutineTraceLifecycleTest.xml | d29ac8c97199610686a5824fc47af032bdb1fecc118fcbf8794a9d6c2e2cf25d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.InternalOperationTimingTest.xml | 7ede393ec2d467c1c25576a8dc25557e322a56ad198ba60d16ea4cf36d407293 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml | 0c3278aa58b644bc496e4f002d433900fcd86c0d4929e01248714359751c720d |
| specs/065-security-secret-cleanup/evidence/candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.WarmUpHelperPrivacyTest.xml | d6ca58cba46ff1079257d1b8978cb11d86ba3be88a452b966b31f95562f4de6c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-host-test-usage-crosswalk-20261123.md | 0f117efb69d21edcb10ed01b2976529dbad4ec903fa0f09831d69d9fcaefca72 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-source-inventory-snapshot-20261122.json | 6801837c3c3edcd0a043f6f89f18c338bed66c86b134c9cfc652ed792a0afd26 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.core.bluetooth.impl.BluetoothHidAuthenticatorImplTest.xml | ef13d1db8c972d0c7fcf06528281ef6af0495cd20df58d85d9e6e58cd8edeacc |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml | 206f5d8f01557f4fa65f6c5c2c828d56fc5c622e109b46ceacc5ff6155537a80 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml | f84135ea8530f8b3f3cd1552b527de3394df9ac41d9570ac7ae6dae954536614 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml | 463760ab62f73095d4caf2efb567249d52da612d3861819897f2705b5831d0a3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml | fcbdb72d27b35236f553952c4ec0b25c8ea6a3089007ec62cab4a9aef960a572 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.bluetooth.BluetoothHidConfigProviderPrivacyTest.xml | 2b24123f4f4d0add576627a19beeef3a65f1d2256a4d8500ad4c8042381ece44 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml | b087a8e8f639d0e699528315ac92372d52818013e193448958fe7e919a3d15ed |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml | f14bfb6c81da8946be11cdbf5713d6cfbd728cefe86bd99e6a24bb42643dad45 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml | c46b17099642f3718fc91de056733d92492219109f0403e777363bd3c95fcd7e |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationTest.xml | 846ae9cd1f5326252dfe92231c7cba867111935343bb75a0e3eb4fee2c6000d3 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml | 7668ec8b8db001788c4a1e1baa09c0da6168bd5930f855fd48ab54630be72709 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.data.repository.PairedDeviceRepositoryPrivacyTest.xml | d8cfb0150ad48c90ceb3c86d09b8443e54334cdbe0a70e76e3eb3ef76fdd66c0 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.data.transport.AndroidFidoBleGattServerHostPrivacyTest.xml | 39193564f8baa28271a44f0744eceee89751868fa73ab6b9f5a1ac0621eb9f68 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.data.transport.CtapHidRequestOwnerTest.xml | 7affbaa06b9fa10c0dd1b751945ca34597641b2fe77f74c53515660047878685 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml | ac509fcf338ee7422a6ef7efb25544179fd41c6be59cd1aad1011427973b7373 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml | ac910768a2bb81e0810798dea77f9e90c9d9de82806431e03a3d539746d66001 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModelTest.xml | 293106f5abd814c4b527a6c0c5a67553ab6d6e4b9887699c095c0a7142472d1c |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml | 5f0002ab11c542213b0b749f4dc0e9c19a922b81a6d2a49ae520bca322371412 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml | 5a5582589b82d02504f1565e1a459359afc7df3ce4cc30e36d3bd65ad7869de4 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml | 7609d867df1b94f2870da4232e60c91c2f04f0c7c217b525a8e0b474b981f7a6 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml | e1bccd20d41e8b621a378a4fc1cb7b452e4a278a329051285fe970842ea59dda |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.CoroutineTraceLifecycleTest.xml | 6b504d27b0b12abee3ccac2617b1cf331212b8b9c3d50948276a3a941403860b |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml | d11ca7f6de53bcfb37aa5ac71d3bd99c7b853cfa477166d785a591f1d95b5db1 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.WarmUpHelperPrivacyTest.xml | 4f15e65e3ed7cf1cbe126933674afcc2859a66a30894288e1e5990229b301b94 |
| specs/065-security-secret-cleanup/evidence/candidate-3b-test-results/TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml | 004dae549f9e60aaffc8799d92928cea9d9de0caa1b896c7f24dbd82e47a9741 |
| specs/065-security-secret-cleanup/evidence/cbor-decoded-owner-list-admission.md | d2f10ae629f569381085950eab954177ffb5f1e546ac160b83afe07b5f4cc26d |
| specs/065-security-secret-cleanup/evidence/cbor-decoder-map-alias-review.md | 3dd953ab4d057a04cb88a6dc6fad508d915621eb7c0449e82436a0240d8e2cc8 |
| specs/065-security-secret-cleanup/evidence/cbor-map-key-scratch-cleanup.md | ffe9f49615c25e377624b400ea83309b0742fea872d12d380aa2841c3c04eb4d |
| specs/065-security-secret-cleanup/evidence/cbor-shape-test-fixture-cleanup.md | 0b151bd9278a29538a66ffb66638d7f3d6f118e39ce47ad9e98aa62ee4695ee9 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29death20261122.json | 13e3ffecaf78c0dc3091edd1383247d69f67e2c7d51a9fd499ee650004bb097f |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29manual20261122.json | 03e356a4c97ef9b84c5132e282fef9a1b3783927ba84cf844fea322dd50b3055 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29recovery20261122.json | ef98ee6c4e873f40e3352688b20409d37a5514f78d3d482614a97bc9daefd574 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29reject20261122.json | 185eb9f11c4334cd8161b1da32be9f909f17393081f62469c89f594c2eead3b9 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29repeat20261122.json | d84b714e55fb250424ab63d35e2ff9fb03afff95eebdb4b25da4c1c377a6272c |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29replace20261122.json | ea6276dbf919796fc0e004c02bb510144951c75f6f69b3e3a24f9ff3c7be9257 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29sched20261122.json | 2b06695d80cd0ab7d8e44b7e619fb2c318038d6df2b1a34f519124362139094e |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29sleep20261122.json | 56f49155fcf0e495345c4a6f426ed808ca8453b733c7f1c6bdbc4feef4c94387 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-candidate-20261122/clipboard-observation-sec065candidateapi29switch20261122.json | 2b5bfd07e33912612d14bfd082976fae4a2e19f689c80e83e2e311ff122117de |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-frozen-candidate-20261122.md | 0de7fa14aa195e5a819adcdbb1f7c4c587f4d306893fbc5bdb816fedfd073f78 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122.md | a8adee8f977d2d6078378704296efee49231b48b285d19e756d0d7e82221dd4a |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2preview20261122.json | 1c02b0f00503544120f9d73561bd0b9acc9c85e04902fa3afaed5e873959585d |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2preview20261122b.json | c2c4208c1ee2a0a4473d11fc02e0d1e0b63a5292a1f53caf7c5f5825ec0d0dc8 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2sleepcleanup20261122a.json | 222afd34281296ad6d23669bc478877f023e0d3945a99557e6c5e5ef179b37aa |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2sleepunlock20261122.json | 409ef19a5f3b2680bd12d259e78d3036b4c7a7dfe349d262b8f57d1664b8dd8c |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122a.json | f8fee8d44974d103df71cde47d927779297b8d061d9f49679f69b168bf5fef59 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122b.json | 9ab6cc0e9c9e589534217e02902433cff8e0010cb5f1fca7ae7aec4d8f6b6f74 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122c.json | a207e355b3abc1366f879398f7321bf52b1d89f01e0627a26a63e780b4599db0 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122d.json | 1d9ce46d22bfcd1b812e03057ea3cca89000e1744e06be40aae98e32669bdc79 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122e.json | ccc419c4e4063e35597993e6b77535159488d7eb0f1fe0f500d084f6eb4d55a1 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122f.json | 0b3d94f6e53e42b0277cbef087cc91075ccb46c7b4088776baf464143dcca140 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122g.json | 8b4decddac726723e551e61d5a7d319e42f5db13fdcb5e8a0221282d12dbdeb5 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2waiver20261122h.json | fa07daa87dbcdc0f44082416ff7baef4498bbef7585e64db7c96ceaaaf733cc6 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/preview-frame_00.png | 9b45528b204bb5fc3d8c24b8482f0661a0f21066fcfd6c3f1f1bb50a13f76e22 |
| specs/065-security-secret-cleanup/evidence/clipboard-api29-mia2-20261122/window-polls.txt | 32ca4b1631b5667e91681dd46bd6f4d3b618aba00055f41d47dbb5ecea586f86 |
| specs/065-security-secret-cleanup/evidence/clipboard-api35-preview-20261122.json | dbc83fdc62d6c2794d593b4d99ef9f7c3f9465e335a7dccfc40a7a46ce77579e |
| specs/065-security-secret-cleanup/evidence/clipboard-api35-preview-20261122.md | b0273ad2fbc1546b5d45ae2549d00826fdc228b1a91bd6f6d6dd5c9b6a1a17fc |
| specs/065-security-secret-cleanup/evidence/clipboard-api35-preview-20261122/frame_00.png | e13e4f74c34dd706d33eae17ed22d32cf9aa65bbfa634ecfcd97be861dcffaf4 |
| specs/065-security-secret-cleanup/evidence/clipboard-audit-minimal-app-postchange-api35.md | df43e8bf532fa7bf70e7948b8362e5f67d3e790ca93c8c5657bba5635274e8da |
| specs/065-security-secret-cleanup/evidence/clipboard-device.md | 1327e8e7b6c5f87d9d058af40bb331020bf4171e9b9cb6249a2d057b69caf5e4 |
| specs/065-security-secret-cleanup/evidence/clipboard-host.md | 9d9f6c66fcb0e5fe258e0484727764b4e0af6e8b483c6094203d33ddc4a80d47 |
| specs/065-security-secret-cleanup/evidence/clipboard-owner-inventory-delta-20261122.md | 51738b67b1323e2ce84c0a6fb486548a3f2e471370dc7f9239cea674242eaae2 |
| specs/065-security-secret-cleanup/evidence/clipboard-owner-outcome-reconciliation-candidate-3b349c-20261122.md | 88840a0c014e571d13004d158862e6b0c67b0080ec0e2fd6051d11cf1e0771e4 |
| specs/065-security-secret-cleanup/evidence/clipboard-receipt-host-candidate-3b349c-20261122.md | 84bbb66dc8e7e30c8e489e309aa06799dc9eef897940a57624ee63ddc7d61ee9 |
| specs/065-security-secret-cleanup/evidence/clipboard-receipt-races-and-rejection-20261122.md | ddf272fab063cfe1fb53a157dbe3816d60fc3b078e564c7ac12bae49352dde03 |
| specs/065-security-secret-cleanup/evidence/clipboard-scheduled-cleanup-mi-a2-api29-approved.md | 638805b71109fe21540dd80a057b87d1fece21cf07f400d235804fc68f38e23e |
| specs/065-security-secret-cleanup/evidence/clipboard-wiring-owner-review-candidate-3b349c-20261123.md | 6b6715472561caeda1b42dbdd423054de975e4e1326ea8748753e30df9de52bc |
| specs/065-security-secret-cleanup/evidence/configured-diagnostics-audit-current-api35.txt | f178961976fac72af3651907b9775ad83d5f85e5145d1dcb67342f5836f5e57e |
| specs/065-security-secret-cleanup/evidence/connected-host-display-name-cache-lifecycle.md | 7ac16d96e3be88275e24fa7d55e82f321d92c3b925ba3f3523af777985d3d1c8 |
| specs/065-security-secret-cleanup/evidence/consent-context-historical-migration.md | 85ffa1c2cab462b19a7bdcb70afce48e0697b990edef5bb9442ef60e1420e30d |
| specs/065-security-secret-cleanup/evidence/consent-context-noncollection.md | 74859055f2f8aa6a80392f10f283302518f5aea2bb429993800e4ab6d7481209 |
| specs/065-security-secret-cleanup/evidence/consent-creation-failure-owner-cleanup.md | ab4064672fe94148fda044fb46e8685dda1fa1c1394eb3cb42bc3e274b314a24 |
| specs/065-security-secret-cleanup/evidence/consent-repository-stub-owner-review.md | 2a3546ba1691a20769e155e34f400d50752812eaf26897bf88b0c103133beb1e |
| specs/065-security-secret-cleanup/evidence/consent-statistics-collection-admission-cleanup.md | a641ffec15cafe8a47dc0cf14f8fa7532e7e0114a708a5775e11b4d5b4d6c351 |
| specs/065-security-secret-cleanup/evidence/core-common-vault-host-candidate-3b349c-20261122.md | 3335b0526df42e131133a9cfa7ec0c00fd355cb95a23cfedce0f429f710f8e81 |
| specs/065-security-secret-cleanup/evidence/core-data-database-host-candidate-3b349c-20261123.md | 666faa5ed06f5c0b2985285cd485312336a05abccc5c3607ae16047619c33553 |
| specs/065-security-secret-cleanup/evidence/core-data-owner-review-candidate-3b349c-20261123.md | 01a0070f5d0351679ac6f0d475feaf8c285192ad1014ecd2da1593674d1af793 |
| specs/065-security-secret-cleanup/evidence/core-domain-diagnostic-owner-review-candidate-3b349c-20261123.md | f8e26681329be879554839ea823ab2b6ea97b63b2fbd9e0de5b5fb366534b550 |
| specs/065-security-secret-cleanup/evidence/core-domain-security-host-candidate-3b349c-20261122.md | a22dbf8dabdac195125e2af11df70f251a8ec60d38e0d6e5f26615ecf5bc23f5 |
| specs/065-security-secret-cleanup/evidence/core-domain-security-test-usage-crosswalk-candidate-3b349c-20261123.md | dee3028568533b4dd78e977b21adcc3a5d2261a729eb167835049095a3017944 |
| specs/065-security-secret-cleanup/evidence/credential-components-rendering-boundary.md | 95fbf9f2eef9714615ec9c291f023032afcf6dcad56e7af2c33d82ea811c5700 |
| specs/065-security-secret-cleanup/evidence/credential-dao-write-buffer-cleanup.md | 65892f441c58fe1c4927e53e44845f5ce188e2e7d7a8797293a1c1cb6d8e7bfc |
| specs/065-security-secret-cleanup/evidence/credential-deletion-biometric-subtitle-redaction.md | 2a00f1b25ff25dcc12f2f063e36931679d72a3e742d02118f059129069e612ec |
| specs/065-security-secret-cleanup/evidence/credential-deletion-selector-owner-map.md | ba38ea1f60350f54a8f622d44df897c8017c166bdabfc33df980c8cbee136ba6 |
| specs/065-security-secret-cleanup/evidence/credential-deletion-usecase-owner-map.md | 4901180289eee6e40a619ee05451824a97ef3f4e4570be002b3397da7e885391 |
| specs/065-security-secret-cleanup/evidence/credential-id-decoder-cause-discard.md | 547b40c5ec32fd995b82720220f2b2b68d7cad621b39f403e89a67fee6b1ae62 |
| specs/065-security-secret-cleanup/evidence/credential-id-unused-hex-projections-removed.md | 853d75a007566fe6ddc0c4e39b70e7bb35c1d2b705a0f6d16de471cea6bd6129 |
| specs/065-security-secret-cleanup/evidence/credential-key-descriptor-error.md | d2788542793577bd273fcd27ca2ca04dcd7741163042e64b0cc4bbb770d81cba |
| specs/065-security-secret-cleanup/evidence/credential-list-lifecycle-owner-cleanup.md | 1a8fafbd3a5072709ab182df280674a83d16a4737bfd94472432c9d321e01bfd |
| specs/065-security-secret-cleanup/evidence/credential-management-page-admission-cleanup.md | 5657c7f64832530ee1378c76c21160763019594a5dda0b9b93299fc124cfae5b |
| specs/065-security-secret-cleanup/evidence/credential-management-viewmodel-search-success-teardown.md | c3276b5ec6f6590a1f32fab6c7a6f8df24ba5b040f2372987defe7c65f582b78 |
| specs/065-security-secret-cleanup/evidence/credential-metadata-caller-owner-review.md | 2e94f379fc057a77a3395d611d6a274cfb0143032b1f9b48b2b8a610d88d68f6 |
| specs/065-security-secret-cleanup/evidence/credential-policy-test-fixture-cleanup.md | 3ebc0ec6893d3fb9953296f4bdcedb633ce6ab0f6941f62cb6094d4817eb6871 |
| specs/065-security-secret-cleanup/evidence/credential-read-downstream-exception-boundary.md | e0cd89d831bb36bcc9b673e12cafbfcbf35220a1f6967f0827a17d59e8564087 |
| specs/065-security-secret-cleanup/evidence/credential-repository-batch-transfer-cleanup.md | 12836adf30a4d0119e1ff0cc61f276aa34bfef89d66ead9ebefd9ce60d6df2d2 |
| specs/065-security-secret-cleanup/evidence/credential-repository-concurrent-cold-flow-ownership.md | 662782d63023268b3ae2bb3cfb0e65d0a507ac5866bbbd265584477927326952 |
| specs/065-security-secret-cleanup/evidence/credential-repository-interface-owner-contract.md | cfc01b3c3fde53558dd160e6b9cd84c477525c642f9356f25ba7ebdd6ede0321 |
| specs/065-security-secret-cleanup/evidence/credential-repository-owner-review.md | 9dc97b8c1acef472b129db7063f2739bd9535ab60df151bd502713c0d3dbd9d3 |
| specs/065-security-secret-cleanup/evidence/credential-row-outcome-transfer-cleanup.md | 17bc164fc3f19598664a8509d3667846e10648a14a0d3b4dae10bdf7c87ae910 |
| specs/065-security-secret-cleanup/evidence/credential-search-owner-and-fixture-lifecycle.md | 9ba840ebc50aec07ff608a0ab292372577617f2af499bd67779841a859d8969e |
| specs/065-security-secret-cleanup/evidence/credential-search-query-borrower-contract.md | 5739dc0bc2eec56c6624ca7afc90c4efd8c1e52e6ce5f825db10e919c6cb3b5d |
| specs/065-security-secret-cleanup/evidence/credential-selection-state-cleanup.md | e5e91b76cfa92011fe9cd2d47c7a536c9323bd85a96acf91edcba49868782aae |
| specs/065-security-secret-cleanup/evidence/credential-selector-options-minimization.md | 9cd9684ea934805e9f3beaccd8a519716b0a9ed4f59d278290ee1359d2e48a2f |
| specs/065-security-secret-cleanup/evidence/credential-summary-owner-construction-cleanup.md | 6fc6c5b4de9f1103d5fd320348cd967f259595b220110d7d49528f676aa548e5 |
| specs/065-security-secret-cleanup/evidence/ctap-extension-salt-cleanup.md | 53c4e4fc13aee2d340242dfebcf9793f9c7fdca96e12855913703ba9a05a8bb8 |
| specs/065-security-secret-cleanup/evidence/ctap-response-builder-buffer-cleanup.md | 3fb44893a6eb5131bf19f94085b5d50a0f0515be05238b35d3d9be8e8136bea9 |
| specs/065-security-secret-cleanup/evidence/ctap-response-frame-partial-cleanup.md | 8584035945497f360ed6ccaff47e5deb659bf984a94ac604c43d3db201e6062d |
| specs/065-security-secret-cleanup/evidence/ctap-sensitive-text-length-failure-cleanup.md | d99d32633234a48661f37988777918b419337154140a9ca1770b02dfc50e2fda |
| specs/065-security-secret-cleanup/evidence/ctap-text-owner-list-admission-cleanup.md | af65f532f54fb1be8aaa09bb523324a9b29a82f44a73dc15a6cd5cbb788b31fb |
| specs/065-security-secret-cleanup/evidence/ctap-timeout-test-fixture-cleanup.md | 6a1d62d330cfc3f3cc45a8f868597a67a4c2855018b630d6489712f6e0b044c8 |
| specs/065-security-secret-cleanup/evidence/ctap-windows-compatibility-test-fixture-cleanup.md | 239aeb95e5aedea98183c476670c15788b2fa57dc381781aa4d12fb29512f134 |
| specs/065-security-secret-cleanup/evidence/ctap2-algorithm-negotiation-test-no-use.md | 7fcc9444d0b2725a1f4ae40672ee3b724f7ab9fc38c3aa1d939a9c8af6ada51c |
| specs/065-security-secret-cleanup/evidence/ctap2-attestation-statement-test-fixture-cleanup.md | 64c479b26a884e66dbb45ac72c32ab0a4609e8d750887156e07402325a43a4a5 |
| specs/065-security-secret-cleanup/evidence/ctap2-fido21-flags-fixture-cleanup.md | ea0b58ad5d15c8ace4fa0044211d6b61d5e823e55877e98e6547c6845c452961 |
| specs/065-security-secret-cleanup/evidence/ctap2-get-assertion-headless-test-fixture-cleanup.md | 4867406604029992e3c134d77ab2ea4281aa43b6a58e0b0b410f9904f4745f8c |
| specs/065-security-secret-cleanup/evidence/ctap2-get-assertion-lock-test-cleanup.md | 4fe82c65f8dc83d56ea1dd6bafd2683fbc16cad3a0ee608fee7607ae6153470d |
| specs/065-security-secret-cleanup/evidence/ctap2-malformed-selector-test-fixture-cleanup.md | c1f258c5e116acb47d4925dec427ee3333d621962b26c1d5b31df3bdcfbe7f8c |
| specs/065-security-secret-cleanup/evidence/ctaphid-channel-owner-cleanup.md | 2117c4b0abd87815da1397a4fb71d390091d972f9ca9d0065492f85aa525ed61 |
| specs/065-security-secret-cleanup/evidence/custom-field-diagnostic-redaction.md | ffd7091ab3212ec14d833cf7e53afabad6066f8b790619219a5264d9655265a9 |
| specs/065-security-secret-cleanup/evidence/dashboard-compose-teardown-remediation.md | ea071c54333763ba70b8bde9ab40b7945f630da154cd169b389192fc221cbf84 |
| specs/065-security-secret-cleanup/evidence/database-migration-owner-review-candidate-3b349c-20261123.md | d5a408ff665fef3cc0327fae6fef2cf85fff1905f312a393fb82cb5314df4e2d |
| specs/065-security-secret-cleanup/evidence/database-test-buffer-cleanup.md | e1bb8aaf71f36d5179cc9de82485a01a23448ec3c3d3120f56a43700e324d581 |
| specs/065-security-secret-cleanup/evidence/db-dao-metadata-cleanup.md | fe7fa4438eb68b5879f0aa15b7e0a992a4e6d8ab5c06646258546d9396b4f7c2 |
| specs/065-security-secret-cleanup/evidence/destructive-batch-error-cause-discard.md | e21b0f4a45ec041ab6c287a7a32fa84100beeaf12dafba1a0517cf1065ee1119 |
| specs/065-security-secret-cleanup/evidence/devtools-viewmodel-test-mnemonic-fixture-cleanup.md | c039729d4024a26d5d5d3a03ecb59d31710562f0fe74247431b5368bd075be18 |
| specs/065-security-secret-cleanup/evidence/diagnostic-direct-logcat-api35.md | 7ea0d101ff0245c20345735e0bbabb3011185f2cdb0e293455878b5a0d4ecb7f |
| specs/065-security-secret-cleanup/evidence/diagnostic-emitter-dispositions-candidate-3b349c-20261123.md | c8b6307b84d40953b46e26c8ccf59222903b256e9a923c9925cec31d6bece14e |
| specs/065-security-secret-cleanup/evidence/diagnostic-file-rotation-fallback-api35-success.md | 43fa5a6906ac6a46b54899388dc6ae6aba99ca8fcf6d3183ec102f8599239974 |
| specs/065-security-secret-cleanup/evidence/diagnostic-file-rotation-fallback-api35.md | 56a464c8f6f2464f0e47e57e2981b819a450cc845382c96a27922b79e08cc1de |
| specs/065-security-secret-cleanup/evidence/diagnostic-file-rotation-fallback-minified-api35.md | 45dd6407073bbc136c002831b6f03f78c60abe2b4bf3beffd66871912d004efb |
| specs/065-security-secret-cleanup/evidence/diagnostic-host-emitter-supplement-candidate-3b349c-20261122.md | 83998cd7effcf7bdfc64cfd4d351c1a039169bd7a6139f5024938f238c9c435d |
| specs/065-security-secret-cleanup/evidence/diagnostic-host-emitter-tests-candidate-3b349c-20261122.md | 84fc31f315387c8b00a0ad5c6e01cf42304092d0db57e28a3ca3a89b968649f6 |
| specs/065-security-secret-cleanup/evidence/diagnostic-host-source-supplement-2-candidate-3b349c-20261123.md | 5150020948a08d282f0c1ad735af0d0f4d323482152a81796cc3df9d2587bcbd |
| specs/065-security-secret-cleanup/evidence/diagnostic-host-source-supplement-3-candidate-3b349c-20261123.md | e4e9b72c93ac7db60dfe2e6f77662bd5a02b5352a0a30a1a22898c930a45411e |
| specs/065-security-secret-cleanup/evidence/diagnostic-host-source-supplement-4-candidate-3b349c-20261123.md | bd2d03c1472770cdf04de10877ce07cf4c8c2cce98e3b5861accbc5e9597a274 |
| specs/065-security-secret-cleanup/evidence/diagnostic-host-source-supplement-candidate-3b349c-20261123.md | 7cd87bd48213ec9f2e6b80b90c7308d5e4bb7102405a91c49f239104d7f4c159 |
| specs/065-security-secret-cleanup/evidence/diagnostic-koin-emptylogger-api35.md | dc8f22ce30e551f5cc5f7e2ae5548ee6ee0c15a656cd566428bc910b85fa24c8 |
| specs/065-security-secret-cleanup/evidence/diagnostic-logcat-debug-api35.md | 795dd45401fe8d59acbb1e332bd7bf74d33c21ad04b8ca4814880b7863dd8b53 |
| specs/065-security-secret-cleanup/evidence/diagnostic-logcat-release-api35.md | dfe815307e1f317a3808092cb9b8e4749ba145c9b54b0d001785c07360539566 |
| specs/065-security-secret-cleanup/evidence/diagnostic-output-candidate-3b349c-20261122.md | a096f41ea165b2461f731a85e628416d856c8671cd042da8d866192fdb7556f0 |
| specs/065-security-secret-cleanup/evidence/diagnostic-reconciliation-candidate-3b349c-20261122.md | d157c02db6e817bd6154d86a9e05b40e69f302b32ef4b3efa7f34bcba0a439ac |
| specs/065-security-secret-cleanup/evidence/diagnostic-release-full-graph-api35.md | e7de0ef7a6ce55a33deaac2372ce8108995bba4d3150d3b792c49ffd4c9338bb |
| specs/065-security-secret-cleanup/evidence/diagnostic-scrubber-multiline-release-api35.md | f4b3bb93cab8aab6289d19661b0563d1bd5f70dafe41bc8391fc40084539be9b |
| specs/065-security-secret-cleanup/evidence/diagnostic-scrubber-release-writer-failure-api35.md | 47281ae1434f34ddec8ec23cbca2b923c566be87a2d2b7c812bcf565599c808c |
| specs/065-security-secret-cleanup/evidence/diagnostic-scrubber-startup-registration-api35.md | 8f7da0e9c3f0adae9d16d349c394e5135776ac2583bc7871fdbf04cbb79ddf5d |
| specs/065-security-secret-cleanup/evidence/diagnostic-source-census-candidate-3b349c-20261123.md | 29ceeebff3eea67f59d7c75764c778d648a0769020dd747bcce1e347100d5cc2 |
| specs/065-security-secret-cleanup/evidence/diagnostic-source-census.md | 3e039d671c894a30ef68b09af5bd2f542f9cfd67e51597943c717b5d4aa6b9b5 |
| specs/065-security-secret-cleanup/evidence/diagnostics.md | 6c1e7183eda5873770c53e72060f53e9c200793d9b81de6287db4b9875dafce0 |
| specs/065-security-secret-cleanup/evidence/domain-exception-diagnostic-redaction.md | fd08e97f3d37061dbd846b39fc6b9bf3175a96a5b168af3c5ee775519b86f17f |
| specs/065-security-secret-cleanup/evidence/dormant-passkey-label-update-removal.md | 1d51314003d22751f9b8b04bb517668e407b6896b22b28f9276ff13b70c33946 |
| specs/065-security-secret-cleanup/evidence/edit-paired-device-screen-lifecycle-cleanup.md | db06f1d1f17af25543a437233bf9733380d4b4a3cde0dbb21301cfab5866d488 |
| specs/065-security-secret-cleanup/evidence/encrypted-driver-owner-review-candidate-3b349c-20261123.md | c4808522a0d65cb300b7c0c41c2f2cbd399c69597e36f76eb8acc26d5fcaf4e4 |
| specs/065-security-secret-cleanup/evidence/event-diagnostic-redaction.md | 155feb1f964dcf19e91fec786c9340e18077a5caa2e77af111c1f693023d2a7d |
| specs/065-security-secret-cleanup/evidence/event-sourcing-owner-review-candidate-3b349c-20261123.md | 5499d10c41385972eb26df56bb540ea4f275641853d84433448c7af00ea8e327 |
| specs/065-security-secret-cleanup/evidence/event-sourcing-representation-redaction.md | 2bfdd787269fb0f1737cd9ad39e3df7f6563aa873a038a54ab5aaa7bf0a80bc4 |
| specs/065-security-secret-cleanup/evidence/event-store-key-owner-review.md | 55895531cc35a9f057e80a387e4b10254de7da4ec2499ddb1bf969970c2152f6 |
| specs/065-security-secret-cleanup/evidence/evidence-validation.md | 3e72e4fd1bcb23c649bfb06c386418c1dbb9eb0b5010e27a423ea95a0dc29605 |
| specs/065-security-secret-cleanup/evidence/evidence-validator-digest-refresh.md | b92816d3739b6f6c45336b2d62ed27854a4fd91d4ea004d2c973ab2795a5277d |
| specs/065-security-secret-cleanup/evidence/fake-credential-repository-reference-cleanup.md | 3a3a3d8c50892a035f4145a3e483e7c4ea8d6599c0d6f3afca61e4f0ae0eba75 |
| specs/065-security-secret-cleanup/evidence/feature065-candidate-claim-coverage-20261122.md | 33089814abcd8d4ceee53796e3df13a9f87014342f8a7739406857f3a2b39523 |
| specs/065-security-secret-cleanup/evidence/feature065-candidate-claim-coverage-3b349c-20261122.md | a265535db0f672418d8385f68f47d74fc88801957fc0fb40f89e05306b57cc65 |
| specs/065-security-secret-cleanup/evidence/feature065-candidate-local-ci-20261122.log | cd56181dcf9ea4f5893dda91664e3c901aa86f6a5c65fac9b32358ef4226b16f |
| specs/065-security-secret-cleanup/evidence/feature065-candidate-local-ci-20261122.md | 9a831b9ba3798e23897d59b58fbfa3f7ebc1ccca1ca240b9c5cd3fd34e157eda |
| specs/065-security-secret-cleanup/evidence/fido-auth-notification-lifecycle.md | 887de53b73d0dcc7baa56b2ae82c53921ed8cf2b0a696eb34a5ded8cb2d3c1de |
| specs/065-security-secret-cleanup/evidence/fido-auth-notification-manager-api35.md | 23494fa2b9d93feb7b3fcb8027f5d2b170247a92c965b0548d8664f8f3ed7061 |
| specs/065-security-secret-cleanup/evidence/fido-auth-notification-privacy.md | dfccd1ed1cae2ced5e900ede58afde47b31b33ceab6e945a549fc5288a15e814 |
| specs/065-security-secret-cleanup/evidence/fido-ble-advertised-device-name-privacy.md | 098c147270674013e303b0e6fb11ff12e98dd32fdf875ab79ac4edfcd2aa2f0f |
| specs/065-security-secret-cleanup/evidence/fido-ble-assertion-test-fixture-cleanup.md | 270463e698b9e5228dc655fba6f892491cbc0681a491b1aa6a27c351ced83b90 |
| specs/065-security-secret-cleanup/evidence/fido-ble-cancellation-test-fixture-cleanup.md | e9770bf99cc391c219780a3fd470b325a684d85cba6ccdc9bd6e7147b11854ff |
| specs/065-security-secret-cleanup/evidence/fido-ble-corpus-client-output-redaction.md | c912277d85cc5a5587e1bd383585e834a72a05da910d736787db590f61e04dae |
| specs/065-security-secret-cleanup/evidence/fido-ble-discovery-test-state.md | 88215ed69fb4a709516ec1dea23184844f9302d5635ed29ee3786dee4856621c |
| specs/065-security-secret-cleanup/evidence/fido-ble-framing-payload-owner.md | 6d7ada676b81b6945203c3bee5b3b302b785bb33d0d5cc5b62d0a6cf25466926 |
| specs/065-security-secret-cleanup/evidence/fido-ble-lifecycle-test-fixture-cleanup.md | 4a534c2064de9c26749af99311a7cf8742addeef5f4f77d5bf2a80bc3c887a34 |
| specs/065-security-secret-cleanup/evidence/fido-ble-recovery-test-fixture-cleanup.md | d972721b7e8103e5d16a68804a9ac5c8211ee23eb454fd5d3dafc5843e1c1afe |
| specs/065-security-secret-cleanup/evidence/fido-ble-security-device-test-no-use.md | b7e5afc7bd9897dafc386019a2164068e9f63eaace5860d266cc0a9c6303a2cb |
| specs/065-security-secret-cleanup/evidence/fido-device-and-credential-ui-test-lifecycles.md | 7e1620402c408bb7f42b0cda69759a432e15b4e3ca41c9d68dab657f69392718 |
| specs/065-security-secret-cleanup/evidence/fido-full-host-candidate-3b349c-20261122.md | fab10a6c10c330fe3fd7c70bffa2d57a26e27af7b6cc3eb7765b8709752efabe |
| specs/065-security-secret-cleanup/evidence/fido-home-event-request-lifecycle.md | 933dfc34dbe3a5b8204db97587f349f23957b834466d85aed70942b0607b972b |
| specs/065-security-secret-cleanup/evidence/fido-home-screen-lifecycle-state-cleanup.md | 0c0ed6300811e61d5a106b275fdd39285f48bb55b20e8dca5a7973cd1360070a |
| specs/065-security-secret-cleanup/evidence/fido-host-test-helper-buffer-cleanup.md | 858cc632f9f5f934dda07e655463e896df9e07a4b3116dc08e108f4ee53844fd |
| specs/065-security-secret-cleanup/evidence/fido-navigation-paired-address-owner.md | 7257fcc3a32676709be0717fac630a63b291fcbe27a31c757aff52d81a787a54 |
| specs/065-security-secret-cleanup/evidence/fido-navigation-static-source-no-use-review.md | 17d95b92f9eefa624cc15fd7a2c824fc8c0d58ac40c53294dc0fbbfaa7ecefba |
| specs/065-security-secret-cleanup/evidence/fido-performance-clock-test-no-use.md | bd265bf2720334284fa04f29c62736c2fb07377a724ec5fd79acf10a553e5bb9 |
| specs/065-security-secret-cleanup/evidence/fido-persistence-ceremony-owner-cleanup.md | cbd3a1d827cb94ae569f2046eb7e3c2de2488941bb11c55047e5c2fdf7ddc1d1 |
| specs/065-security-secret-cleanup/evidence/fido-search-flow-rejected-emission-owner.md | e97b943a9ea8f4d819286042a08ef2c4edae3c2ce700673348fe5281aa54df89 |
| specs/065-security-secret-cleanup/evidence/fido-sensitive-model-serializer-removal.md | 3abe558db3ce77b9b5328ee5a69a23e74fb7785aa4b8010a49b3a1738f10d9b1 |
| specs/065-security-secret-cleanup/evidence/fido-settings-keystore-fixture-cleanup.md | 723cd235463958a9ee79d0191beb318e5f66535cd284e1e261da4b9200ce4ecf |
| specs/065-security-secret-cleanup/evidence/fido-static-ui-sources-no-use.md | de66a9907bcd3993112e649455df19731f430342d9fc0bceafb79639a7a5db77 |
| specs/065-security-secret-cleanup/evidence/fido-test-usage-crosswalk-candidate-3b349c-20261122.md | cde067f58799c66747e132b2bb609ce8df01164701c2571c1813f38f14972436 |
| specs/065-security-secret-cleanup/evidence/fido-transport-settings-test-fixture-cleanup.md | c499a316b0cbfced2ce3f1ced8b7b01e54432092ff9878c0d1698eef2fbe8492 |
| specs/065-security-secret-cleanup/evidence/fido-writer-startup-order.md | 5acfe5c3a9923325173f3683e8359599ab083276fc29cf3a783af9700c4058c8 |
| specs/065-security-secret-cleanup/evidence/fido2-auth-notification-device-candidate.md | 56e98478fd065b2a4a2b0ba8d1514e1cbad838d5d186703a67bfac4c66eaddf8 |
| specs/065-security-secret-cleanup/evidence/fido2-credential-restart-device-candidate.md | a62abfe3ad0ab4a3a4e834b299cef4da0723e630004625c49ed21029dd0de5f8 |
| specs/065-security-secret-cleanup/evidence/fido2-crypto-service-test-owner-cleanup.md | c2d998c778b0dd96b56681277f938e57df00b6655a211c4c6996b1b85e132f90 |
| specs/065-security-secret-cleanup/evidence/fido2-database-credential-migration-test-fixture-cleanup.md | 5a76c3a54cfe573f3cfef1fc84e4758665bf584dcbe7cca96035e164ea90e409 |
| specs/065-security-secret-cleanup/evidence/fido2-exception-message-scope.md | 9886696d85cd4f5b97072b6f17bd11a8552cb7d4139c9a0b6e5e30848ea937f5 |
| specs/065-security-secret-cleanup/evidence/fido2-host-candidate-20261122.md | a220e1f4d60d2c5e2f719e6e5e08066d9e1d3984a5feb6f70dd112a94153c660 |
| specs/065-security-secret-cleanup/evidence/fido2-host-candidate-20261122.sha256 | 5e1e760a067d1763131fcc6625d7f5347e75539cc9fd5fd6b6915057009821cf |
| specs/065-security-secret-cleanup/evidence/fido2-host-convergence-20261122.md | 9df57ae26e6084ab17c60d9c6b9d12dd6384d01a21c0432afac909df5c0279b3 |
| specs/065-security-secret-cleanup/evidence/fido2-legacy-repository-owner-map.md | 920db2c8e7759ca5a19ad73609ee56bec988c9449dacae40e5a0a80b2673187e |
| specs/065-security-secret-cleanup/evidence/functional-catching-cause-discard.md | d332553a5146b3a64538c9f375c860b124e77e7fb4229687e04bfe156bdcbda8 |
| specs/065-security-secret-cleanup/evidence/functional-catching-fatal-error-propagation.md | 9fe8ad318d02c13119d74c2deb5bb71625493a5a101440eb2f6186c577d02432 |
| specs/065-security-secret-cleanup/evidence/generated-sqldelight-credential-row-ownership.md | 5bbeb62a8f89188e36ac1fb3ddfc1f45c77de990351f72c33b4f915147022582 |
| specs/065-security-secret-cleanup/evidence/get-all-credentials-page-owner-transfer.md | 57904f7b5d84545f1576393dad40c9e652edb15c8a2d772d16ea2df4614ee7b9 |
| specs/065-security-secret-cleanup/evidence/get-assertion-candidate-result-transfer-cleanup.md | 8eb6728184a07ddbe97ee7132b261e457f6df85c9c346b0974f1bfcb364bf54d |
| specs/065-security-secret-cleanup/evidence/get-assertion-candidate-test-owner-cleanup.md | d1bab55f2cc6b2ffce0b35aa6d1874a8f2980820154c618dade8561d884f7c93 |
| specs/065-security-secret-cleanup/evidence/get-assertion-credential-matching-test-fixture-cleanup.md | e707c6d70528ca7e029814ab591fdf9497218937415951fec5bdd25fb443518c |
| specs/065-security-secret-cleanup/evidence/get-info-response-validation-test-no-use.md | 4b2f5ba2dfaf86bd976def51dbba12e841a819e6df50de2093c1f5decfc70225 |
| specs/065-security-secret-cleanup/evidence/hdkey-hkdf-p256-owner-review.md | 9babfcb61af7d35c3fe0a8a59e05d39becf3a026f9036124d542a8dc804f46f6 |
| specs/065-security-secret-cleanup/evidence/heap-artifact-access.md | 0c67f0cefee6dc3ee91b53cc5b6985d5d785ee49254aedbc7ee5b0f188be5e1c |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122.md | c65e73ecffe8b2eb2f6ff8119ce8bddd6fb39ca84d756ffe084fd83811a274b1 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35passkey20261122_active_analysis.txt | df107f901fb0456cd24db2fe7d513e0fb21f6d6824eb118c546180e9fc5d5a15 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35passkey20261122_baseline_analysis.txt | efd5d659a8104b015f8b576679403ecc79b30653f49d0195a80a9b7751033608 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35passkey20261122_terminal_analysis.txt | b05f8bc7c0dd1334a703f67e25132ce0eaa58aab36bb769e7a7062563e162dcd |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultnote20261122_active_analysis.txt | bc9ed38189a34e7818d5d6d17be212a2ec994aaa8decbf3c7045c242548ba0e4 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultnote20261122_baseline_analysis.txt | 1a9c2069398515db390434bef69747e2103cae2f7ca0436e66a2573fc94e32b2 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultnote20261122_disposed_analysis.txt | 45b5ba3824a9d2b30647a6924a08c36b10c670194797d676274fc77ced4c2304 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultnote20261122_terminal_analysis.txt | 8e38b4a4efb94e9d78418531fcb2a4430d6130b34df29de58baa71c501f50119 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultpayload20261122_active_analysis.txt | b4a6c850260fc854df402ac9605894e43e46979792947260e37c6accd303c8d4 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultpayload20261122_baseline_analysis.txt | f79b290f71cc2a669585ff92e6fba26f0dbed4ee71c0eb3ea29a645c3f3468a9 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultpayload20261122_disposed_analysis.txt | 412ceae77a919e2cca96576d1f93f682a1fc6738b0eeb77dadbb9b61609b400f |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35vaultpayload20261122_terminal_analysis.txt | 157d7be6c8d909046dbd4e9f01c37c338a2834dcd90e2b0036f9b24cd31fc1cf |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35wallet20261122_active_analysis.txt | 9728a3868cf23d67ae6cfa1af4316514cfddc4db2f25bf9d0e985c1f8d6222a4 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35wallet20261122_baseline_analysis.txt | 7617d3f92dd58d6b88c3d704dd1082dfc2f4e4f2085e7574d62b8c8f2acac7b1 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35wallet20261122_derivation_analysis.txt | 8d379238b2755dda951ade703f80b446db95822937d4543a6131965b9236ed22 |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35wallet20261122_disposed_analysis.txt | 73442bec6afefdcd5c5e19489880132c9f0a9dc76caaa62b9c8d2750f41a402c |
| specs/065-security-secret-cleanup/evidence/heap-candidate-physical-api35-20261122/sec065heapcandidateapi35wallet20261122_terminal_analysis.txt | b913d2995e8108549ae817c6ba4f62ab24debaa02f99b2f91ecf8a28586fe799 |
| specs/065-security-secret-cleanup/evidence/heap-capture-mnemonic-api35-20261117.md | d7e1db16e7f0bcef5bbd9299585bc891f0f9c106846ac0b4aa11b073475c2cce |
| specs/065-security-secret-cleanup/evidence/heap-capture-passkey-api35-20261117.md | ad7177de4adea7068151ac568664db916f6e30e6505196500bf2b5d1fdbf6439 |
| specs/065-security-secret-cleanup/evidence/heap-capture-passkey-api35-20261120.md | baf3e710894c596a94726218b58adcc9b417a06ce7d98cdaf057accdd032e7c5 |
| specs/065-security-secret-cleanup/evidence/heap-capture-passkey-candidate-api35-20261120.md | 784dae4ee15694d81370cf42a6e5868d8e44f3e40129f50a3bf303fe8e56756c |
| specs/065-security-secret-cleanup/evidence/heap-capture-passkey-candidate-asus-api35-20261120.md | d4a996aa5f7a405de2abc959f72c4c8c8a3c9ae643a56d68cecb5882050a186d |
| specs/065-security-secret-cleanup/evidence/heap-capture-passkey-candidate-mia2-api29-20261120.md | 6c48d1ee3f38aff9607e1865b1dcbd4390f7199e3808e630ac95c9ca8a5fb530 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-note-api35-20261117.md | b9dd85899e6c313ca6db2cba92d02935e1d6bfd5ef0bc5f20a9900cb59585463 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-note-api35-20261120.md | 964a6f431688cf25f34f02890b7d3c26070f3cb8353230812f931443b4b69c09 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-note-candidate-api35-20261120.md | 90a8e34d139da810c154cade30102ad4d7c6e30195d025b790a03fd8f6ee9e38 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-note-candidate-asus-api35-20261120.md | ae9183d898d2783c56bf12386f79b1ce1e43c99d027526e380acad1b05d06de5 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-note-candidate-mia2-api29-20261120.md | c2a96ea8ce7b85a2b54f93256c30c3eecfb39cd773ba3b296d52e9776e67fbf6 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-password-card-api35-20261117.md | 4152d6937f7c2dfc10a21a4a4bd696eee0a8dd31359b2285c9b236931e81f1ae |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-password-card-api35-20261120.md | 55bb5d960159f9dd21a81b66ded7fe47e87502ced2e18d5a300c1ae1dabb42b3 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-password-card-candidate-api35-20261120.md | 90f96475f522501876715985acedcd285846ed559e31a7207473f7948acde42e |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-password-card-candidate-asus-api35-20261120.md | e496d95169b6c8099f3c5c014c3a38332e98500985c2ee406c5d552bf62f33b6 |
| specs/065-security-secret-cleanup/evidence/heap-capture-vault-password-card-candidate-mia2-api29-20261120.md | ded712bc6217d6f3aec396888f7001ba0fda7c524ed5c549dc8e0cbcb613289d |
| specs/065-security-secret-cleanup/evidence/heap-capture-wallet-derivation-api35-20261117.md | 07a4674a7cdcff9faf6a7cb7a3ca900153a32b0fbfc7bc705e678aaf2df9e860 |
| specs/065-security-secret-cleanup/evidence/heap-capture-wallet-derivation-api35-20261120.md | ad0bbb75c8f49fae16ebce6ccd2428334a6c6ce73bf130bd7d317c46ef923de2 |
| specs/065-security-secret-cleanup/evidence/heap-capture-wallet-derivation-candidate-api35-20261120.md | 3917fe09230d219ac8901b1c60a5f0958f4bded349e3068e5e2e2118ba1b8a37 |
| specs/065-security-secret-cleanup/evidence/heap-capture-wallet-derivation-candidate-asus-api35-20261120.md | 01c2f39984e962bda4461b2f355fd4e9b90b14bd97953fcfc3db1fd9a2ea5dcc |
| specs/065-security-secret-cleanup/evidence/heap-capture-wallet-derivation-candidate-mia2-api29-20261120.md | 92de52ec9d16ce4749afceb8d77a505b8373deb6b15f9ceb8cdf871c9d9e4227 |
| specs/065-security-secret-cleanup/evidence/heap-inspection-completion-api35-20261117.md | 09bc9edad39f4c652ecbd4147dc26357495c438770451519523f9f042f660ea6 |
| specs/065-security-secret-cleanup/evidence/heap-lifecycle-control-api35-20261117.txt | caebd3cd8d05d4c692ef1b93239fa1478b32c814ef2355fc0a71a4dbe801fb5d |
| specs/065-security-secret-cleanup/evidence/heap-lifecycle-control.txt | 113680f4db12b2051180db08421675ded4b3b0a452388971bd2e8924bc458311 |
| specs/065-security-secret-cleanup/evidence/hmac-metadata-token-owner-review.md | 269f9cdc9cbe32e826064b97baab2f2912568ea7056584552bb9006867a2cf0c |
| specs/065-security-secret-cleanup/evidence/hmac-secret-test-fixture-cleanup.md | 45a90428554980d5855779939d2a0a95733a2ed8242205ba9d9c0e439124cb5c |
| specs/065-security-secret-cleanup/evidence/index.md | 93874fb371612dceb3adbf8b61be5fb2ac047b2a1138084d1bad211321601d0b |
| specs/065-security-secret-cleanup/evidence/ios-clipboard-platform-boundary.md | 2185074ddcc61cf2963d645d519343fb70eacf4770f3e2e2d98b57825dc66c86 |
| specs/065-security-secret-cleanup/evidence/label-manager-lifecycle-cleanup.md | e34510497d65dded69a73f0837241d1100f325fe16bcad67b47f658d49e1c45c |
| specs/065-security-secret-cleanup/evidence/latency-profiler-user-window-log-test-owner.md | e09bf4f7d9ea8ebe6c04415cd3cdefc58fb817429704cfff6cbf411467b21ef1 |
| specs/065-security-secret-cleanup/evidence/legacy-credential-owner-review-candidate-3b349c-20261123.md | 260696d7f094907e7ba5eb1f3bc5f2b4fb5e6de8ec9f021b060853a0198da519 |
| specs/065-security-secret-cleanup/evidence/legacy-crypto-removal.md | 2376dd96fe56926fba3a5c72a36c2a7c42dddf2216c68539614bc4ee4caede73 |
| specs/065-security-secret-cleanup/evidence/legacy-event-serializer-removal.md | da4494e05f8c2209aa5c7886f4909a635be2d681c63197719a7e53576a8df593 |
| specs/065-security-secret-cleanup/evidence/local-crash-log-final-output-privacy.md | 55fe486aa21967872874eda8e2b3f82cacb1e99bd3c015a410f96c64aa8c2c8d |
| specs/065-security-secret-cleanup/evidence/make-credential-attestation-format-log-redaction.md | 74ef682f3ad4a7a7c44636f9d323d1ab601e3e4a7b55d41097cccc88171fcc92 |
| specs/065-security-secret-cleanup/evidence/make-credential-challenge-cause-discard.md | 6744cb4062d91d0a0ea4344e6ebdfc36f8a1900de42fdfc92e50315fedc1239b |
| specs/065-security-secret-cleanup/evidence/make-credential-identifier-diagnostic-removal.md | 58f779f34f010f1e541108863da2f136bdd3bf2f2b1091dea47351eed3bdb302 |
| specs/065-security-secret-cleanup/evidence/make-credential-prf-test-fixture-cleanup.md | bf4e9dfdab5be6fbfd290aaf7decef2f732f55f2bf6c12babe6cc16885a5c1c3 |
| specs/065-security-secret-cleanup/evidence/make-credential-response-cbor-temporary-cleanup.md | 8d3297d37bb71b432899463ffcd1f74faf68d4948c1bbb050904c722b6112f31 |
| specs/065-security-secret-cleanup/evidence/manual-mnemonic-ime-retention-boundary.md | e6d406f7f3547fe63efd35513b55c8fb9310201b90c0c11f26ac4f46fdf50215 |
| specs/065-security-secret-cleanup/evidence/mldsa-cross-engine-resource-owner.md | bddd16be89928ecefc7c9addbaded3d190255786ebc2deb295215bc783282e3c |
| specs/065-security-secret-cleanup/evidence/mnemonic-qr-scanner-owner-review.md | 6b06babce2f71a01c86203c34827380dd132cfbe886ede42e949aff76052b236 |
| specs/065-security-secret-cleanup/evidence/multi-algorithm-integration-test-fixture-cleanup.md | 9b561f510d15b3795ec225592f93c700c500ad8777df069e5fa148cc8de5e0f8 |
| specs/065-security-secret-cleanup/evidence/neutral-transport-contract-test-no-use.md | a8378f8501abc601864cda07642c6c5c831963df226d669efe6842050308de2b |
| specs/065-security-secret-cleanup/evidence/obsolete-public-key-parameter-salt-removal.md | 70b9b8b1e3342860d647e08be814c8679d392bdcf4e58d508d307a3a8fecfafb |
| specs/065-security-secret-cleanup/evidence/onboarding-error-sanitization-owner-map.md | 14a275bfaab29e97f6ca6d0af97605146a5f8eef2b7468577eb6fcb0591377c3 |
| specs/065-security-secret-cleanup/evidence/optimistic-concurrency-error-message-redaction.md | 1e41e4076e1367e27cd97bab853ade827ee86b7cb42c0a098a4a126b573bf594 |
| specs/065-security-secret-cleanup/evidence/owner-outcome-gap-register-candidate-3b349c-20261122.md | 779af861b21ed59dcb43a7b8859aab6343a47fadd27cd4e544be66e538e9343d |
| specs/065-security-secret-cleanup/evidence/owner-revision-scope-audit-candidate-3b349c-20261122.md | 880f5d813cb537eb966bf340368a9e11a8fdee86eddf06fe948d31cee0e722e7 |
| specs/065-security-secret-cleanup/evidence/ownership-heap.md | 5eef8b48826b45ccd6ad8da3796e570fc5bbaaf5b2f499d66519a62ceca15570 |
| specs/065-security-secret-cleanup/evidence/paired-device-alias-save-owner-map.md | 3c17ff76e696147f624d29ec3582e6da40a9479924765b6337df558162dbed05 |
| specs/065-security-secret-cleanup/evidence/paired-device-viewmodel-replay-owner-cleanup.md | 1f74c2eecaa00d7d79d986831a686a28228cdbebfc9fce2adaca3540906a2b6b |
| specs/065-security-secret-cleanup/evidence/passkey-aggregate-error-cause-discard.md | f8b8d9fcf00a9204ee77b1919bca6fcd94218b0152bc6705583d2f9fe0b4de1c |
| specs/065-security-secret-cleanup/evidence/passkey-event-json-capacity-cleanup.md | bad37210f4d53b576b203cfd4db433e5b052e658056f84c0df67bea3dcd42c2b |
| specs/065-security-secret-cleanup/evidence/passkey-event-json-path-projection-cleanup.md | 2e5c6448678f26469af1a229821cd1ecd75f22e1db165504a752cfab945ffcf9 |
| specs/065-security-secret-cleanup/evidence/passkey-event-replay-batch-transfer.md | b7232dc26794674b27d16f8e20b414a09705399ff2a910715dedc3fe8abfdc7e |
| specs/065-security-secret-cleanup/evidence/passkey-heap-candidate-api35-20261122.md | 15611d56a82b433bd785e8ac3011f55b5be215eed6ad136a198eeab13acf1b47 |
| specs/065-security-secret-cleanup/evidence/passkey-heap-producer-frame-isolation-20261122.md | e5b4da45cf69f3b4b2869ce110b1a4d43294b2d7751cde943e43682f4988d4d7 |
| specs/065-security-secret-cleanup/evidence/passkey-owner-outcomes-candidate-3b349c-20261122.md | 3ba598c0399c31be12af7dfc43ba41cccd8f8cce8fee719d6a7c8f5e0323c268 |
| specs/065-security-secret-cleanup/evidence/passkey-snapshot-validation-test-fixture-cleanup.md | 7aa1159659f13a783a14b9ade33cd6c49ee6433753684da973dd40c48c54320a |
| specs/065-security-secret-cleanup/evidence/passkey-storage-error-cause-discard.md | 12abe7536b658a5379c1c478f6062d8f0e64d6747afcbd7e4ed7882a2d37cfe5 |
| specs/065-security-secret-cleanup/evidence/platform-bluetooth-hid-capability-no-sensitive-usage.md | 9224d09d056eae3da76a9755f25cfd21b84a22089c9e778e969e1107cefb6a6a |
| specs/065-security-secret-cleanup/evidence/platform-boundary-candidate-20261122.md | 95c9045430f41af67ca4660cbbcba1639fa27e47da7890a763db7323b58b6a06 |
| specs/065-security-secret-cleanup/evidence/post-quantum-crypto-fixture-owner-cleanup.md | 568d98a831c116d9906e8bdead27b1b6a170fccdbcd74ef54fa1b6a905ba213d |
| specs/065-security-secret-cleanup/evidence/pqc-signing-test-fixture-cleanup.md | c7bd9d9fde41c673218a1a21369f0b150eeeab4be9d878f54cf9ffc1cdfa200e |
| specs/065-security-secret-cleanup/evidence/prf-derivation-test-fixture-cleanup.md | 77aedbff554c4c1e7ac59f19eb0469c1237fe099e77e5a53a7cf77100046f05a |
| specs/065-security-secret-cleanup/evidence/prf-test-fixture-buffer-cleanup.md | 08aca982d2a90d5f843f47564999586a41628afe49505d09aef9fb295af94de8 |
| specs/065-security-secret-cleanup/evidence/privacy-scrubber-multiword-field-redaction.md | cf7606191a90e9c6dacf4ae6ef8cccdb60f0a04496c5f24747a1b67f027a70d2 |
| specs/065-security-secret-cleanup/evidence/privacy-scrubber-synthetic-fixture-review.md | 6a2f24933b5cbbf35b72f7adcb5e2633d3312a302eaa2b36c540da768e75716d |
| specs/065-security-secret-cleanup/evidence/process-transport-selection-address-handoff.md | 0d141d4480dc4bce9e79c3e27db3184411724d306eb48840c9d8807bf0b2a8f1 |
| specs/065-security-secret-cleanup/evidence/public-key-decoder-cause-discard.md | 0f4bcc3915794e1b2f774b42492c1e3693587896bbcc394fed4da09a25c4d519 |
| specs/065-security-secret-cleanup/evidence/public-key-decoder-owner-scope.md | 45a479d5491b0c2662ff83e4bd1c5a49b65f2d5a5288c1f4241f70c59c67c318 |
| specs/065-security-secret-cleanup/evidence/qr-seed-export-remediation.md | aaf6d8c85790c0c7e608867ebcc8b282f83df0d9e306fd9c6031453609815874 |
| specs/065-security-secret-cleanup/evidence/raw-ctap-operation-test-fixture-cleanup.md | fe41fd54ac061e25282bf95b16391dec2665930b7428dbac5d3606a58592f640 |
| specs/065-security-secret-cleanup/evidence/registration-attestation-independent-credential-id.md | 3fee1134caa38126bab4502a67f8a29d435f1d9ecbabcf5ea6973566d18ac587 |
| specs/065-security-secret-cleanup/evidence/registration-authentication-integration-test-fixture-cleanup.md | f4f1d8e882b53749bc4d398413dc4c89e88da74b5d5ac44745c292461328ea91 |
| specs/065-security-secret-cleanup/evidence/registration-prompt-rendering-boundary.md | c04f8e178136bce0399a3056b0e0c430b146cb0e6df3a05f7547b72efa275dfe |
| specs/065-security-secret-cleanup/evidence/registration-prompt-state-partial-copy-cleanup.md | 9ef22ce9657daf52b50ec4e686542c707cb2d0bab4b06e767860b79eacf40bf3 |
| specs/065-security-secret-cleanup/evidence/regression.md | 975bb1ff26d259ac0229b9d15ab58aa9f5a6764b884cc0b69606478e22fb48fd |
| specs/065-security-secret-cleanup/evidence/release-camera-permission-scope.md | 00233a59c298526f19c820de9a6194596c38482922e91957bd9e24a6d1394d32 |
| specs/065-security-secret-cleanup/evidence/release-configured-diagnostics-api35.txt | b14dbee5292fe6a4a5e05015cf2bf9c5a2f81cc97805fed70c051fd3704d7791 |
| specs/065-security-secret-cleanup/evidence/release-configured-diagnostics-current-api35.txt | a4020f0092def78505b7ca8cc103ca9ae2d5d69debb42329f41e495e8df48d2a |
| specs/065-security-secret-cleanup/evidence/relying-party-batch-admission-cleanup.md | 8f0c79e0a8176f3e496f531c08a6df6ed91dc095ebc564b596383c2b1f0fefc2 |
| specs/065-security-secret-cleanup/evidence/relying-party-projection-row-cleanup.md | 8d344375b03aacd192f024cfe3da4ad18c73a34ec15a08021ad01cd4b6ebde40 |
| specs/065-security-secret-cleanup/evidence/relying-party-repository-contract-owner-map.md | 5718fec0943de15c686f6b6738e326c5e2f95fa5f8b1a80a9ec689c72f379bb8 |
| specs/065-security-secret-cleanup/evidence/relying-party-repository-error-cause-discard.md | dace8afdd11898a206d0048518f83e4d83755f5c0c975f631ad802c62f1813f8 |
| specs/065-security-secret-cleanup/evidence/relying-party-timestamp-test-row-cleanup.md | aed97d75990ad37355a552ac67b676dc10e26cf7205654b146d7280f36ccdfaf |
| specs/065-security-secret-cleanup/evidence/request-entity-ownership-failure-test-cleanup.md | 09a133a0d65105ae07896d880c47e3126524ba63417f50e525a4d822284fe684 |
| specs/065-security-secret-cleanup/evidence/request-owner-model-inventory.md | a9921de54a2fd89477ea8bd10ff07dfd117380dd10376d6c9da5d97f4ce3d888 |
| specs/065-security-secret-cleanup/evidence/rp-entity-unused-display-helper-removal.md | 6af791307a1a86299cbcd36a47aa063db57cddabf357dd06123a12d4fdbbf6d6 |
| specs/065-security-secret-cleanup/evidence/rpid-diagnostic-redaction.md | c23b522fce9c5467c2037afc5b72544b6e5d4aca38c92a3579a7fb9e9a29a3b0 |
| specs/065-security-secret-cleanup/evidence/searchable-metadata-dao-query-test.md | 639d5353f4d8916ca358899291cfd015733db6fe09d02fc1068a3e0eb0add2cb |
| specs/065-security-secret-cleanup/evidence/searchable-metadata-performance-test-fixture-cleanup.md | 5b5b8c8a463abb5b73d6aad4a0ca5e6b30bb5254d96fa4dc412e042391266d61 |
| specs/065-security-secret-cleanup/evidence/searchable-metadata-test-fixture-cleanup.md | 8d6915fbe3aa7925d0977536cabd6bb9b2dbc902b387522c0e289d75ead490aa |
| specs/065-security-secret-cleanup/evidence/secure-memory-and-mnemonic-buffer-review.md | 6b1b36483437adec5689dbbb4277988357ff0509d7737261cc8c617b5f69d4fd |
| specs/065-security-secret-cleanup/evidence/secure-random-owner-review-candidate-3b349c-20261123.md | 6009f2b10a15b9b5e64ced4f4c4158a266c49b293a83909bc09fabe6d2fe3447 |
| specs/065-security-secret-cleanup/evidence/secure-random-platform-failure-cleanup.md | d4b85129cdd6bc901693a9025d146b646af4f2cc54498580d047b23b7bfcd286 |
| specs/065-security-secret-cleanup/evidence/select-credential-summary-transfer.md | 5f7728673bc8f8aa63758619649c2b25fe686e101b2a9bc3527d68a7bdd9c951 |
| specs/065-security-secret-cleanup/evidence/sensitive-credential-text-conversion-failure-cleanup.md | 18a2299d78b6c1fd3e96aa7b3842ce64bbdd30d7e526f5d3c5d4660a5dad0f25 |
| specs/065-security-secret-cleanup/evidence/sensitive-text-active-conversion-review.md | 5ea41db1c4ebdd9cc69f54d294dcbbfed61caf3813d9042d5039a8bc75ce7fe4 |
| specs/065-security-secret-cleanup/evidence/sensitive-text-unused-userid-conversion-removal.md | 60c595efa9c8ff97480bdafced96fa196d8058bc6a15a55149a65d1570157a01 |
| specs/065-security-secret-cleanup/evidence/sensitive-ui-test-fixture-disposition.md | 48b76f6afc2da3f94dad9bf04575e133b0bdfa9f03bf265f0ed649b4d56f1996 |
| specs/065-security-secret-cleanup/evidence/settings-area-no-relevant-use-review.md | acdd84f95a1ff20f673ebee2f18e5491d7dda3c90f92ac5499299fce9adcc40d |
| specs/065-security-secret-cleanup/evidence/shrunkdebug-configured-diagnostics-api35.txt | 76b606b140a75dc69aff77c15608c5b32eebdb86fbfa0c23743305c6bac04678 |
| specs/065-security-secret-cleanup/evidence/shrunkdebug-configured-diagnostics-current-api35.txt | d38c0e76fef4729e8b2f2c0f0e98cb6e33d43d7126c75f7cd1fe1849ced7044b |
| specs/065-security-secret-cleanup/evidence/simulated-ceremony-test-fixture-cleanup.md | 8b624a8411b13cf7de2b2addb8475f894defaaf0df91310e5510c419cdafbf0d |
| specs/065-security-secret-cleanup/evidence/simulated-latency-assessment-test-owner.md | 8f30ac22900458254956e4f9a38b5d636f9b25d5d9db9669bae88e133f0779ee |
| specs/065-security-secret-cleanup/evidence/simulated-workload-integration-owner-cleanup.md | ab8dde19d9406c250d4f8547acbb8f3cb3437dd2c915c10bb9b2a07a44157256 |
| specs/065-security-secret-cleanup/evidence/source-inventory-reconciliation-candidate-3b349c-20261122.md | e0c6b720e9ec788ecdd1bc5a6dbbed97dc878487cfb5383cdd5eeee240296e1d |
| specs/065-security-secret-cleanup/evidence/source-inventory-validation.md | 2ab75a2ab58d09317340f62d84458e3c44d8e8db69b2b90b1c95b1b009ba61cf |
| specs/065-security-secret-cleanup/evidence/sql-delight-generated-row-signatures.md | 4fee4310d39e5f5ab6515a630489479bba55693cee51567fc9447069740528fe |
| specs/065-security-secret-cleanup/evidence/sqldelight-row-payload-cleanup.md | 4f2af6d0f67e481e04efde8fa1cc2a7e7b91490cc63946b6b3bdee396ba8d460 |
| specs/065-security-secret-cleanup/evidence/transport-preference-error-cause-removal.md | ba89addc1b5322b35a11506e64f406a10f53b9209f832c635a4ed5d94382a48a |
| specs/065-security-secret-cleanup/evidence/transport-selection-ceremony-test-fixture-cleanup.md | 7457cf75b6539a96d4946f577901c2a43e6444017f99f0376a6238bc2540d8bb |
| specs/065-security-secret-cleanup/evidence/transport-settings-no-secret-disposition.md | 2964232bf1960d377e06c4e9d7707ff4a16d0e4f04631879c967a877ebea5587 |
| specs/065-security-secret-cleanup/evidence/unreferenced-rp-statistics-api-removal.md | 5ba5e1926106b3727d0bd57e21294720abac34e15421ecf477fa06a69eca440d |
| specs/065-security-secret-cleanup/evidence/user-consent-record-test-fixture-cleanup.md | 67155316501a8d32b668aee700c9044f1ac4f509aad4ae9b494181da9dc06136 |
| specs/065-security-secret-cleanup/evidence/user-verification-cache-monotonic-ttl.md | c4511bab71b43a2fbd2a22358a86d39f9e53060e383b27ba1b5547c312d00614 |
| specs/065-security-secret-cleanup/evidence/user-verification-dead-api-removal.md | 571f59edeb2cf669eda2eaccbcfa940fc2071645e4ee02689788a5832d35b52a |
| specs/065-security-secret-cleanup/evidence/user-verification-dto-removal.md | dfb7614ab1100ffb1c958bef546222ecb5bae7ca730146a7d82772d5de0727da |
| specs/065-security-secret-cleanup/evidence/userid-diagnostic-redaction.md | 7a49c0d6df30af97938de2e2fb37944d2d827c671a57a42eeb652220c2b2076f |
| specs/065-security-secret-cleanup/evidence/validator-followup-summary-20261122.md | d4773917ff8ba7089923a89635fc8cc8c900a350898eb74e711f500193900a75 |
| specs/065-security-secret-cleanup/evidence/validator-refresh-3b349c-20261122.md | 1cc36d1811a8e784f9e4c7f14bf90c8ed9b1f569927fcd9b2ed389d6a3997d15 |
| specs/065-security-secret-cleanup/evidence/vault-aggregate-integration-owner-cleanup.md | ff623f2dd5f46a0e590dff70501b256a3e8b9a4efc6a5972de5b53cd722e3c49 |
| specs/065-security-secret-cleanup/evidence/vault-aggregate-retrieval-error-cause-discard.md | 37a845fed8c8889b712db1734cf9255e99dad7c90356b1c41a5e6c997374136b |
| specs/065-security-secret-cleanup/evidence/vault-aggregate-retry-error-cause-discard.md | 108dfa8a167db3794a91de5a52aecc8f7b7e3a7794e67ffd47e2cd5aa108b83b |
| specs/065-security-secret-cleanup/evidence/vault-codec-cause-discard.md | 8e06188d9c03c8fd61c59e773b9cc822ea4d7e7ebddd4a49034462bef82cbf21 |
| specs/065-security-secret-cleanup/evidence/vault-crypto-contract-and-cancellation-owner.md | ae4751991e9dcd5f5e90fa550a45c8883a03810a78328518a73fee165abe5c89 |
| specs/065-security-secret-cleanup/evidence/vault-crypto-service-test-owner-cleanup.md | 10f7900e67177190f9eafcdb56f040136dba758096ee6ffc3b7bd49add87b2dc |
| specs/065-security-secret-cleanup/evidence/vault-crypto-staged-output-cancellation.md | c7f613cb23d858bd5f6f02a03a11d077a50ec6596e2bda1ae487803ef8884881 |
| specs/065-security-secret-cleanup/evidence/vault-detail-screen-borrowers.md | def7719f5e226ee6743be8a703fb1ef2a12fb913864fab75a082c59d7e052663 |
| specs/065-security-secret-cleanup/evidence/vault-editing-payload-terminal-cleanup.md | c70b4cb7efd6dca069e127cf1c41b6e1025d8286f27bcdeb6aacb939017d1528 |
| specs/065-security-secret-cleanup/evidence/vault-editor-background-session.md | f5e51c68408c6c6508d688c660ea6ab5bcd84261214475379d44980aedf5342f |
| specs/065-security-secret-cleanup/evidence/vault-editor-owner-and-ime-boundary.md | 298ec2d43fa41be31edca24a15b2c50d63f907567fd0cd917516c064ca15b8eb |
| specs/065-security-secret-cleanup/evidence/vault-encrypted-output-construction-cleanup.md | 46e9a988e419b54892dd4f512b45af4d51a4e924d3df902d6fac8199c5444e7c |
| specs/065-security-secret-cleanup/evidence/vault-event-repository-cause-discard.md | ae91142d075b29c4b59049389f3536e64b2743bce3a5e9c62edf03a27a835ff5 |
| specs/065-security-secret-cleanup/evidence/vault-label-selection-and-navigation-boundaries.md | 4ecf0f9339b9de3c89ec98cdd23277739dc9369922180328af924794d776da54 |
| specs/065-security-secret-cleanup/evidence/vault-legacy-fixture-and-payload-test-map.md | ac0b440aa94a8ac53c756753c741a85f5eb9714593f8a34bf44633d0853ac127 |
| specs/065-security-secret-cleanup/evidence/vault-list-background-owner.md | 3078d95a7f3f95ca0d489bc095b3ab240ce8b1d16f94364553e7214f12516f5c |
| specs/065-security-secret-cleanup/evidence/vault-list-title-rendering-boundary.md | 2126ab93af6bba4ece37030b495fc023ae282bccb9e2faf7dd744df9e24c2dac |
| specs/065-security-secret-cleanup/evidence/vault-navigation-emulator.md | 71c7c8a5e244cb1bb5a7c28964e11de72b690444f6e1db55309a621dd94bb374 |
| specs/065-security-secret-cleanup/evidence/vault-owner-test-fixture-cleanup.md | 882798e5d432fe9e77695dc350867aabf1041e9446fd759d5052c42bc8f6d0ee |
| specs/065-security-secret-cleanup/evidence/vault-payload-copy-owner-isolation.md | 48a2ef377186b977af997fac7b158bbe107eada110330a538e2d0db0d2d1a24d |
| specs/065-security-secret-cleanup/evidence/vault-repository-read-buffer-ownership.md | b00d3e25e6070fc65b3f14254c4172aa9f3d9b29e8f8dae8b67a256255b4246f |
| specs/065-security-secret-cleanup/evidence/vault-secret-rendering-immutable-boundary.md | 8a6ac6024ea45aad0491f36e67cc8b990378713bd7de18ed56fde7a79ebb2688 |
| specs/065-security-secret-cleanup/evidence/vault-snapshot-repository-cause-discard.md | 9ff52f1fcaa29fa9ff7062dea1f8ca9c8358a1a28567e55563c8b066ce11054a |
| specs/065-security-secret-cleanup/evidence/wallet-parent-key-copy-admission.md | 84ea29cf34795614fcf469b127211860268fba243b090622c420c03bce8356ea |
| specs/065-security-secret-cleanup/independent-review-candidate-3b349c-20261122.md | b37c96e245727d3e582b4beaa2489d95f50c3f8cbc9beae75697a18803ce1a0b |
| specs/065-security-secret-cleanup/independent-review-packet-candidate-3b349c-20261122.md | 2e80bcce8f5057cc1105556fb45befcc791b6e6e4ff36197baeab7ad1e98350c |
| specs/065-security-secret-cleanup/independent-review-packet.md | 63302abc0f1386363b40601427ac94a9b4538e02d18f3a3edf6ae14b997cd551 |
| specs/065-security-secret-cleanup/independent-review.md | 518b1f656a3ded2ebf706032a098e00f144b513eaeb24cd9b3cd3d19e7e6ff65 |
| specs/065-security-secret-cleanup/source-inventory.json | caa3bbc0f123c8de5e08a24e7494cc2ad81798812826e340e777ce4205b0e47b |
| specs/065-security-secret-cleanup/tasks.md | 5d211fbbea56e7d99dd38d52c6eea02672e1086fda5c0decf9f9154654c87a6b |
| tools/run-hdk-app-process-restart-test.ps1 | 1b34e19ad6ea576be4a346e8a204cceb2b3b98b7ded8a197b0788decdf2cc0f2 |
| tools/security/run-clipboard-observation.ps1 | 39b23af9185f23aa7af88db14d8cd247486fd54fe3bead015f2656a0cc5e5fd4 |
| tools/security/validate-diagnostic-source-coverage.ps1 | 2b07cd8db41c406c0e2d7f99f13544c974548c06d26fac92fec90f1976c8bd48 |
| tools/security/validate-feature-065-evidence.ps1 | 6c61f4c042764e9f5eb2c6e97452b2860c3b0ba2e3d69556e31ad1cde4b8552a |

## Findings

- Row 14: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationZeroingTest.xml
- Row 15: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialPrfInputTest.xml
- Row 17: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositorySearchableMetadataTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.SearchableMetadataTestFixtureOwnerCleanupTest.xml
- Row 18: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml
- Row 19: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.SelectCredentialUseCaseTest.xml
- Row 20: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.DeleteCredentialUseCaseTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCaseTest.xml
- Row 23: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentStatisticsTests.xml
- Row 24: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$RecentConsentCheckTests.xml
- Row 25: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentRetrievalTests.xml
- Row 26: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.RelyingPartyTest$ValidationTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$SuccessfulRegistrationTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.Fido2StressTest.xml
- Row 27: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.RelyingPartyTest$BusinessLogicTests.xml
- Row 28: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.RelyingPartyRepositoryFlowOwnershipTest.xml
- Row 29: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml
- Row 56: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-observer-preflight-20261114t.json
- Row 57: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-observer-scheduled-20261114c.json
- Row 58: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261114_sched01.json
- Row 93: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 95: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml
- Row 101: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261114_appsw08.json
- Row 102: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 106: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest.xml
- Row 107: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml
- Row 109: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.exception.Fido2ExceptionPrivacyTest.xml
- Row 110: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.HidReportParserTest.xml
- Row 113: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 115: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml
- Row 130: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml
- Row 131: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2ProtocolTest.xml
- Row 132: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest.xml
- Row 136: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml
- Row 137: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 143: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.SensitiveCredentialTextTest.xml
- Row 154: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.service.CredentialMetadataProtectionServiceOwnershipTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventReplayOwnershipTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryConsentFlowOwnershipTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.SensitiveCredentialTextTest.xml
- Row 155: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 163: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionCandidateOwnershipTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml
- Row 164: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.RequiredRegistrationVerificationIntegrationTest.xml
- Row 165: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ValidationFailureTests.xml
- Row 168: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.Fido2DomainModelsTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.AuthenticationIntegrationTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.performance.SimulatedRelyingPartyTest.xml
- Row 170: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml
- Row 172: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 174: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest.xml
- Row 178: malformed clipboard controller artifact has unknown provenance and cannot support an accepted device-result record: tools/security/validate-feature-065-evidence.ps1
- Row 179: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 180: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 181: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CryptoOperationsTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.RelyingPartyConsentOwnershipTest.xml
- Row 182: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.Fido2DomainModelsTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml
- Row 183: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml
- Row 184: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.navigation.Fido2UiEventBusTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.RegistrationOwnerIntegrationTest.xml
- Row 185: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml
- Row 187: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.util.CredentialIdComparisonTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 188: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml
- Row 189: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest.xml
- Row 190: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.mapper.EntityMappersTest.xml
- Row 191: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest.xml
- Row 192: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml
- Row 193: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml
- Row 194: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml
- Row 195: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventReplayOwnershipTest.xml
- Row 196: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidConfigProviderPrivacyTest.xml
- Row 197: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml
- Row 198: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml
- Row 199: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.service.CredentialMetadataProtectionServiceOwnershipTest.xml
- Row 201: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.PairedDevicesViewModelOwnershipTest.xml
- Row 202: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.service.Fido2TransportServiceNotificationPrivacyTest.xml
- Row 204: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml
- Row 207: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$BusinessLogicTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$CompanionObjectTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$EdgeCases.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$IpAddressValidationTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$ValidationTests.xml
- Row 208: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml
- Row 212: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.util.performance.CoroutineTraceLifecycleTest.xml
- Row 214: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml
- Row 215: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.FidoBleGattContractTest.xml
- Row 216: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.AndroidFidoBleGattServerHostPrivacyTest.xml
- Row 217: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261115_sched_fresh01.json
- Row 219: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261115_appswitchguard02.json
- Row 220: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml
- Row 225: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerAlgorithmTest.xml
- Row 227: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.service.UserVerificationUnusedResultApiTest.xml
- Row 229: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.service.impl.UserVerificationServiceCacheTest.xml
- Row 230: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml
- Row 231: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryConsentFlowOwnershipTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryDestructiveBatchTest.xml
- Row 232: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$GetOperations.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$InsertUpdateOperations.xml
- Row 233: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$InsertUpdateOperations.xml
- Row 234: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.SearchableMetadataDaoTest.xml
- Row 244: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml
- Row 245: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.Fido2CryptoServiceTest.xml
- Row 247: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PostQuantumCryptoTest.xml
- Row 249: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAllCredentialsUseCaseTest.xml
- Row 256: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.PairedDevicesViewModelOwnershipTest.xml
- Row 258: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.mapper.AuditTimestampMappingTest.xml
- Row 259: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.RelyingPartyConsentOwnershipTest.xml
- Row 260: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BleNotificationWriterTest.xml
- Row 271: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-miA2_api29_sched01.json
- Row 272: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-miA2_api29_sched02.json
- Row 274: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-miA2_api29_appswitch02.json
- Row 275: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-miA2_api29_appswitch03.json
- Row 276: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-miA2_api29_death01.json
- Row 277: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261115_mia2_sched02.json
- Row 278: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261115_mia2_appswitch01.json
- Row 279: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261115_mia2_death01.json
- Row 281: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PublicKeyDecoderTest.xml
- Row 282: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryDestructiveBatchTest.xml
- Row 284: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_sched02.json
- Row 285: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_approved02.json
- Row 286: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_sched01.json
- Row 287: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.SensitiveCredentialTextTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml
- Row 292: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceLifecycleTest.xml
- Row 294: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml
- Row 296: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml
- Row 297: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml
- Row 298: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.RelyingPartyRepositoryFlowOwnershipTest.xml
- Row 299: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml
- Row 300: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.TransportPreferenceRepositoryTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModelTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.ProcessTransportSelectionRecoveryTest.xml
- Row 301: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PublicKeyDecoderTest.xml
- Row 310: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.Fido2HomeViewModelTest.xml
- Row 315: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest$BiometricLockoutTests.xml
- Row 327: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml
- Row 336: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation-mia2scheduled20261116.json
- Row 337: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261116_mia2_userapproved01.json
- Row 346: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$UserVerificationFailureTests.xml
- Row 347: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.ManagementIntegrationTest.xml
- Row 348: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml
- Row 349: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 350: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml
- Row 353: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.performance.SimulatedWorkloadIntegrationTest.xml
- Row 355: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.performance.SimulatedRegistrationIntegrationTest.xml
- Row 358: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.NordicBleAdvertiserControllerTest.xml
- Row 359: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.DeleteCredentialUseCaseTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCaseTest.xml
- Row 360: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.SelectCredentialUseCaseTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionCredentialMatchingTest.xml
- Row 367: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_approved01.json
- Row 368: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_appswitch01.json
- Row 374: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.testing.SensitiveCborCodecMockTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 379: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationTest.xml
- Row 380: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml
- Row 381: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PqcSigningTest.xml
- Row 382: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.AttestationStatementTest.xml
- Row 383: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.AttestationObjectTest.xml
- Row 384: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2AttestationStatementTest.xml
- Row 385: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionCandidateOwnershipTest.xml
- Row 386: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2Fido21FlagsTest.xml
- Row 388: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml
- Row 394: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.RequestEntityOwnershipFailureTest.xml
- Row 395: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.RelyingPartyTimestampInvariantTest.xml
- Row 396: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionLockTest.xml
- Row 397: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.FidoBleAssertionTest.xml
- Row 398: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.FidoBleCancellationTest.xml
- Row 399: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.FidoBleLifecycleTest.xml
- Row 400: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.FidoBleRecoveryTest.xml
- Row 401: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BleSessionOwnerTest.xml
- Row 402: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.RawCtapOperationTest.xml
- Row 406: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHeadlessTest.xml
- Row 407: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionMalformedSelectorTest.xml
- Row 408: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionCredentialMatchingTest.xml
- Row 410: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest.xml
- Row 411: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.RegistrationAuthenticationDataIntegrationTest.xml
- Row 412: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.MultiAlgorithmIntegrationTest.xml
- Row 413: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.Fido2DatabaseCredentialMigrationTest.xml
- Row 414: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateSnapshotValidationTest.xml
- Row 415: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$BusinessLogicTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$CompanionObjectTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$EdgeCases.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$IpAddressValidationTests.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$ValidationTests.xml
- Row 416: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2TimeoutPropagationTest.xml
- Row 417: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2WindowsCompatibilityTest.xml
- Row 418: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.SearchableMetadataPerformanceTest.xml
- Row 419: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.TransportSelectionCeremonyTest.xml
- Row 420: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.performance.SimulatedCeremonyTest.xml
- Row 433: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_procdeath01.json
- Row 439: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261117_api35_postisolation01.json
- Row 440: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_approved01.json
- Row 441: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.RelyingPartyConsentOwnershipTest.xml
- Row 443: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml
- Row 451: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml
- Row 452: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.GetAssertionOptionsTest.xml
- Row 457: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261117_mia2_userreply02.json
- Row 465: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml
- Row 466: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml
- Row 468: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml
- Row 469: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml
- Row 471: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 474: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.Fido2DomainModelsTest.xml
- Row 476: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.RegistrationOwnerIntegrationTest.xml
- Row 478: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.service.Fido2TransportServiceNotificationPrivacyTest.xml (SHA-256 b233dc2eafbd302400bf48dd58af90e93ef47904847e75cad0a9cf88f13f0944)
- Row 482: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PublicKeyDecoderTest.xml
- Row 491: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.util.performance.CoroutineTraceLifecycleTest.xml
- Row 493: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.HdkKeyPairCopyOwnershipTest.xml
- Row 495: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.SensitiveCredentialTextTest.xml
- Row 496: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml
- Row 497: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.HidReportParserTest.xml; artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.FidoBleFramingTest.xml
- Row 498: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 499: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml
- Row 500: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.mapper.EntityMappersTest.xml
- Row 501: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml
- Row 505: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.RelyingPartyRepositoryFlowOwnershipTest.xml
- Row 506: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentStatisticsTests.xml
- Row 507: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentStatisticsTests.xml
- Row 511: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml
- Row 512: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionCandidateOwnershipTest.xml
- Row 513: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml
- Row 514: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_locksleep01.json
- Row 515: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_clipreplaced02.json
- Row 517: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_sched01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_appswitch01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_death01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_locksleep02.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_clipreplaced03.json
- Row 518: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emulator_manualclear07.json
- Row 519: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_manualclear01.json
- Row 520: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_clipreplaced01.json
- Row 522: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_sched01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_appswitch01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_death01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_manualclear02.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_matrix_clipreplaced02.json
- Row 527: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-sec065emu_lockedsleep02.json
- Row 530: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_sensitiveflag01.json
- Row 532: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emu_repeatcopy02.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_repeatcopy01.json
- Row 533: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emu_copyreject01.json; clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_copyreject01.json
- Row 535: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_emu_doze01.json
- Row 537: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_mia2_doze01.json
- Row 538: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-codex20261119_moto33_sched02.json
- Row 539: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: build/security/clipboard-observation/clipboard-observation-asus35_sched01.json
- Row 599: artifact digest mismatch at the declared path: tools/security/validate-feature-065-evidence.ps1; malformed clipboard controller artifact has unknown provenance and cannot support an accepted device-result record: tools/security/validate-feature-065-evidence.ps1
- Row 616: artifact is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml; artifact digest target is inaccessible: feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml
- Row 622: clipboard controller artifact is simulated or has unknown provenance and cannot support an accepted device-result record: evidence/clipboard-api29-mia2-20261122/clipboard-observation-mia2sleepcleanup20261122a.json

This report is a remediation aid, not a T037 pass. Any stale evidence or missing linked artifact must be corrected or explicitly recorded as Unverified before acceptance.

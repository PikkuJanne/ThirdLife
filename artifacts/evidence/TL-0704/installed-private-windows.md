# TL-0704 installed private desktop and upgrade rehearsal

On 29 November 2026, the existing ThirdLife-W11 guest ran Windows 11 Pro
26H2 build 26300.9974 on native x64. The guest used a dedicated local
standard user in the Basic console and the verified private x64 .NET
Desktop Runtime 10.0.11. Each installer and reference ZIP was checked on
the host and guest before use. Both MSIs were unsigned private packages.
[Exact package sources, digests and runtime](private-qualification-candidates.md)

## Desktop preparation

The guest had no active console account at the start of qualification.
An orderly guest restart used one Windows sign-in bound to the dedicated
test account. The password was held in the Windows LSA store during that
restart, and its removal was verified afterward. The first staging attempt
stopped when the test script used a read-only registry handle. The partial
credential staging was cleared before the retry. An account-variable name
collision stopped standard-user directory protection on the first attempt.
The never-signed-in synthetic account and its empty directory were matched
and reused with a new credential and verified restricted access.

For the disposable standard user, the documented Windows policy to skip
the privacy screen at sign-in was scoped to this guest for one sign-in.
The previous policy value was absent. The guest confirmed an active
standard-user console, loaded profile, Explorer, and no running first-use
privacy host. It then removed the temporary policy value and the one-time
sign-in state. No optional privacy choice was submitted. Installed window
observation below verifies that the standard-user desktop was usable.
[Windows privacy experience policy](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-privacy#disableprivacyexperience) ·
[Protected Windows automatic logon](https://learn.microsoft.com/en-us/windows/win32/secauthn/protecting-the-automatic-logon-password)

## Exact private lifecycle

The independent observer ran through a limited interactive scheduled task.
It verified 19 installed files against each package's reviewed ZIP before
launching `ThirdLife.UI.exe` from the installed per-user path. Windows
Installer product and Desktop feature states and the component markers
were checked separately from the exit codes.

| Operation | Directly observed result |
| --- | --- |
| Clean install 0.3.8 | Installer returned 0, product and Desktop feature were installed, and all 19 installed files matched. |
| Installed 0.3.8 window | The initial combined test installed the files but stopped during window observation, without a successful receipt. The independently scheduled observer then passed in 18.043 s against that existing installation. It created a job, confirmed Inspect stayed blocked before intake, closed normally, and reopened the same job after relaunch. |
| Upgrade to private 1.0.0 | After checking the 0.3.8 receipt, installed inventory and registration, the resume driver upgraded the same profile. Installer returned 0, 0.3.8 registration was absent, and the 19 newer files matched. The closed schema-22 store bytes stayed identical. |
| Installed 1.0.0 window | The window opened the exact 0.3.8 job, showed the missing-intake block, closed normally, and reopened the job after relaunch. The observer passed in 17.187 s. |
| Try reinstalling 0.3.8 | Installer returned 1603 with the current-version LaunchCondition. The new inventory, registration and store bytes remained intact. |
| Repair 1.0.0 | The fixture removed the exact installed runtime configuration file. Repair returned 0 and restored all 19 reviewed files. Independent registration and closed store checks passed. |
| Remove 1.0.0 | Uninstall returned 0. No owned files or component values remained. Both products and Desktop features read back as absent, and the schema-22 store remained byte-identical. |

Both observer launches and relaunches used .NET Desktop 10.0.11. Initial
window observation took 12.703 s for 0.3.8 and 11.889 s for 1.0.0 in this
fixture. Relaunch observations took 1.195 s and 1.294 s, respectively.
These are guest fixture timings. A controlled startup resource measurement
remains separate. The resumed upgrade through removal passed in 26.410 s.
The closed store SHA-256 at upgrade, reopen, repair and removal was
`b7e58452ae35bd68e49ccb4efe3ac58a9b21ced900836e926fde4ad571a71e21`.

The first lifecycle driver SHA-256 was
`8ec7e5fb689808799619e594b629f8770ad8a346a39f64e092a7f38ab7cf6685`.
For the continuation, the supervisor bound the earlier successful window
receipt, the unchanged installed 0.3.8 state and a separate result directory.
The resume driver SHA-256 was
`6bc0a63ed6a915b89b267c2fdd9e3cc7c20f8f8d36eda830535a32e314d96753`.
The resumed window observer used a 35-second observation budget per step
and had SHA-256
`17c822ccd917bc1336ac2bc768416472e938ad54b101c3d400be55cf7a8b6e7f`.
The three task receipts and temporary test scripts are restricted local
engineering evidence. The guest fixture persisted the synthetic app job
in its normal per-user store.

The earlier exact 0.3.6 to 0.3.8 lifecycle still covers the schema-21 to
22 migration and preservation of separately chosen synthetic copies.
Stable installer and adopted pilot bytes require their own lifecycle evidence.
[Earlier migration, cancellation and recovery](schema-22-private-lifecycle.md)

## Native interruption and recovery

The standard-user fixture exercised an independent Windows Installer
record callback for each interruption. Before a cancellation, it observed
the affected file appear with the reviewed digest or disappear during
removal. The native x64 fixture SHA-256 was
`06793e148b34f7c0d273fb09c68f095d1d225080644513f956bc961af3997e2a`.
Each case began with both products absent and independently checked the
same closed SQLite digest throughout. Durations are approximate from
task start to the case receipt.

| Case | Native return and independent result | Time |
| --- | --- | ---: |
| Fresh 1.0.0 install canceled | 1602. Files, component values, product and feature returned to absent. | 2.6 s |
| 1.0.0 repair canceled | 1602. The test file returned to absent, the other 18 files matched, and registration stayed installed. Normal repair and removal passed. | 5.5 s |
| 0.3.8 to 1.0.0 upgrade canceled | 1602 after observing the newer UI assembly bytes. All 19 older files and older registration returned. The newer product and feature were absent. Normal 0.3.8 uninstall passed. | 7.6 s |
| 1.0.0 removal canceled | 1602. All 19 files returned, but product and Desktop feature reported Advertised. The driver stopped before any further operation. An independent readback confirmed the 19 restored file digests, 19 component values and unchanged database. | 5.5 s |
| Recover canceled 1.0.0 removal | A separate run checked the previous receipt digest and exact restored state. Exact 1.0.0 reinstall returned 0 and restored installed registration. Normal removal returned 0. A new standard-user readback found both products and features absent, zero owned files, zero component values and unchanged store bytes. | 2.5 s |

The same registration limitation was previously observed for 0.3.8.
Automatic restoration of registration after canceled removal remains
incomplete for both private versions. Use the exact matching package and
the reviewed recovery state before attempting reinstall. Stable bytes
retain their own interruption and recovery evidence requirement.
[Private recovery procedure](../../../docs/uninstall-and-data-preservation.md#update-repair-and-recovery-for-the-private-preview)

## Cleanup

The guest removed nine completed test tasks and the temporary standard-user
account. It found no ThirdLife service or running app or broker. Readback
confirmed the untouched test database after the synthetic profile unloaded.
The private runtime extraction and the host's temporary encrypted fixture
credential were removed. The restricted guest stage and unloaded synthetic
profile preserve the test evidence. Selected-copy preservation remains
covered by the prior exact 0.3.6 to 0.3.8 case.

## Checkpoint verification

The clean active-host checkout at `c5df5d9d3dc54ed2581364a864f503dabbb21863`
passed `eng/verify.ps1 -Tier Quick -Restore` with 1,451 .NET tests in
226.602 s, above the 120 s target. The WPF selection accounted for 134 s
in this run. The same source passed `eng/verify.ps1 -Tier Full -Restore`
with 323 governance tests and 2,711 .NET tests in 533.289 s, including
locked restore, formatting and a warning-free Release build.

On the qualification branch, `eng/verify.ps1 -Tier Targeted -Restore`
with the UI and Persistence projects passed in 265.932 s. It included the
1,451 Quick tests, 13 no-op preview and broker client checks and nine
job-data lifecycle store checks. The checkpoint updates documentation and
evidence. The separate guest receipts above establish the installed
outcomes. Private scripts and native fixture sources are retained in the
host qualification directory under `%LOCALAPPDATA%\ThirdLife`.

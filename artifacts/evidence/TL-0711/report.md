# TL-0711 ThirdLife and TRACE licensing cutover

## Policy and source

Janne Vuorela supplied `ThirdLife-TRACE-Licensing-Implementation-v1.0.zip`
on 29 November 2026 and authorised the ThirdLife-specific terms in
`01-OWNER-DIRECTION.txt` and `policies/`. The bundle SHA-256 is
`b216c9b8d28ea7daed2fd76b2b2ef4aa55bb06a1d9c82082a2f395f087ab1602`.
Codex verified every supplied `SHA256SUMS.txt` entry and separately reviewed
the build, notices, dependency matrix and resulting candidate bytes.
[Owner direction](../../../docs/amendments/2026-11-29-thirdlife-licensing.md)

The reviewed baseline, starting local `main` and fetched `origin/main` were
`12db0076fe4225504810f39de0bc0e0147edf63b`, with zero divergence. The
isolated licensing cutover commit is `120d444cfa1ede7eda0fa97870b0c84012a8d56d`.
The final private candidate source is `00d4ace7dcca49a898b828533110aeddfa638257`.
It includes the focused follow-up that gives the document selector's UI
Automation options their visible titles.
Initial SSH authentication failed. The configured GitHub account's HTTPS
credential verified the same repository and branch without changing the
stored remote. Untracked root attachments and existing worktrees were preserved.

The cutover adopts the ThirdLife Free Use Licence 1.0, establishes the
no-registration commitment, and records Janne Vuorela as official publisher
and licensor of the rights he holds. The separate TRACE terms v1.1 and
copyright notice retain the exact supplied bytes. The ThirdLife addendum,
17-entry traceable asset schedule and prior-permissions record scope their
application. Contributor copyright and actual earlier grants retain their
scope. The reviewed history contains no established ThirdLife-wide MIT grant.
[Terms and distribution scope](../../../legal/LICENSING-SCOPE.txt)

The repository, release interface, package metadata, recipient guide and
operator help carry the policy. The normal unelevated shell exposes the
complete licence and notices locally through **About / Licences**, including
with no job open. ThirdLife has no new first-party consent or entitlement
stage. Windows activation and action-specific consent remain separate.

## Private artifacts and provenance

| Item | Bytes | SHA-256 |
| --- | ---: | --- |
| Private ZIP `0.3.9-dev` | 1,377,682 | `cd3c4f6c3fae2d31c068c3fa2a1419cfcaa86a091e33dd926561cca5860d105f` |
| Private MSI `0.3.9` | 1,372,160 | `b51aec300ed7957fb455d07b1a573de34dabcec72396f8b3c68fbeb6294e4aac` |
| Source-bound CycloneDX 1.6 SBOM | 173,955 | `caf7256b0f7242f33e3d1fb9be0a55adca6740842e59032d8d2fd516cbecf7ea` |
| Extracted MSI cabinet | | `f1ee8b3d5790d7d02eb1ee21cb12032c0fefa218403f9aaaecbb4739f81cd762` |
| Exact dependency matrix | | `b9a8ae553ca0ea34629251bdc0b99bf0c95e7526707f4ea6c0be98dddaadb985` |
| Canonical legal manifest | | `5f4bd5ffa40604ee58402b4414dc18d768a47d72a6b5577b2ba211ab60b55e7e` |
| Technical closure receipt | | `4b9640545ab60d863d513641a819d00f58314a88a69f041b0e147053ab23f3f6` |

The technical receipt records all 29 member lengths and SHA-256 values,
including each of the ten canonical legal inputs. The four shipped managed
DLLs were compared with the exact independently hashed NuGet archives for
Microsoft.Data.Sqlite.Core 10.0.11 (MIT), SQLitePCLRaw.bundle_winsqlite3
2.1.11, SQLitePCLRaw.core 2.1.12 and SQLitePCLRaw.provider.winsqlite3
2.1.11 (Apache-2.0). The x64 apphost code matched the pinned 10.0.11 host
pack template. The shipped notices include the applicable upstream licence
and NOTICE material. The SBOM gives the custom application licence and
separate TRACE scope while retaining dependency terms.
[Exact closure and legal hashes](licensing-technical-closure.json) · [Upstream notices](../../../legal/THIRD-PARTY-NOTICES.txt)

The desktop requires Windows-supplied SQLite and fonts and installed x64 .NET
and Windows Desktop frameworks. The ZIP/MSI contain no native Windows
library, font, .NET installer, vendor Notepad++ MSI or broker executable.
The exact separately delivered Native AOT 10.0.14 broker still needs its own
distribution inventory and notice linkage before adoption. Future inclusion
of a runtime installer requires its own exact rights and payload evidence.
The historical `xunit.abstractions` immutable-evidence limitation remains
scoped to development. Notepad++ 8.9.9.1 remains a direct vendor download
under its existing approval and trust controls.
[Dependency scope and historical reviews](../../../docs/supply-chain/dependencies.md)

## Verification on 29 November 2026

| Command or review | Tier, environment and result |
| --- | --- |
| `eng/verify.ps1 -Tier Quick -Restore` | Baseline `12db007` on the active Windows host. The isolated checkout initially lacked PyYAML. The baseline passed 1,451 .NET checks in 236.597 s using the original checkout's pinned environment, above the 120 s Quick target. The same pinned wheel was installed in the isolated checkout for subsequent runs. |
| `eng/verify.ps1 -Tier Targeted -Restore` with UI and Reports filtered to `ShellAccessibility` and `RecipientGuide` | Engineering checkout on the active host. 1,452 Quick checks and ten additional .NET checks passed in 230.641 s. The loaded WPF shell check exercised all ten documents, selectable text, the existing system high-contrast palette, narrow layout with enlarged text, keyboard tab order, and focus return. |
| `eng/verify.ps1 -Tier Full -Restore` | Clean detached `120d444` on the active host. The governing contract, locked build and full deterministic suite passed with 327 repository tests and 2,712 .NET tests in 529.469 s. The later UI Automation title adjustment changes only the About document records and their focused regression. |
| Final `eng/verify.ps1 -Tier Targeted -Restore`, same UI and Reports filters | Clean detached `00d4ace7` on the active host. All 1,452 Quick checks and ten additional shell and guide checks passed in 195.813 s, including exact accessible option names. |
| `python -B -m unittest tools.tests.test_supply_chain tools.tests.test_validate_repository` and packaging/MSI unit selections | Pinned host Python, 68 governance and 16 packaging checks passed. The package checks rejected unsafe paths and names, alternate executables, case collisions, missing or changed legal members and CRC corruption. A change to local legal bytes invalidated source-bound evidence. |
| `eng/package-development-preview.ps1`, `tools.build_development_msi`, `tools.verify_development_package`, `tools/review_licensing_candidate.py` | Clean detached `00d4ace7` with locked restore and fresh publish intermediates. Build, package and verification completed in 23.243 s, followed by exact closure reconciliation in 7.617 s. |
| Native MSI table and cabinet readback and managed resource comparison | All 29 cabinet members exactly matched the ZIP. All ten embedded resources and publish copies matched the canonical legal digests. MSI manufacturer and app metadata identify Janne Vuorela and the existing install ownership and upgrade identity were retained. |
| Exact private guest install, repair and removal | ThirdLife-W11 build 26300.9974, disposable standard-user fixture via limited guest-console Secondary Logon. All three native operations returned 0 in 8.195 s. The installed 29 files included all ten exact legal files. Repair restored the deliberately removed verified notice. Removal left zero owned files and cleared registration. The closed schema-22 store and original reference copy remained unchanged. [Lifecycle](guest-lifecycle.json) · [Supervisor](guest-lifecycle-supervisor.json) |
| External desktop keyboard and UI Automation | Exact unpacked candidate, ThirdLife-W11 build 26300.9974, unelevated console task, virtual adapter disconnected. Space opened About / Licences, Down selected the complete licence, Tab and Ctrl+A selected the text, and Escape closed the dialog and restored focus. All ten selectable options exposed their visible names. Both displayed documents matched their canonical local copies. The owned process exited normally in 10.965 s. [Desktop receipt](guest-offline-about.json) |

The first lifecycle preflight found a zero-byte rollback journal next to
the earlier fixture. The revised admission verified the exact closed database,
a zero-byte ordinary journal and no WAL/SHM before copying only the database.
The synthetic task and account were removed and Secondary Logon returned to
Manual and Stopped. The restricted profile and stage retain fixture evidence.

The initial exploratory desktop probe lacked the guest's runtime prerequisite.
The final run staged copies of the host's x64 .NET and Windows Desktop
10.0.11 test frameworks in a restricted directory, verified Microsoft
signatures on four key binaries and checked the staged archive SHA-256
`13d74f84b32fe617bf4457102c256ab8f104922313a6c8bef100be9e9395c095` on
both sides. Only the observation process received the staged runtime path.
The observer bound the owned modal window and verified actual keyboard
delivery. The first exact build exposed record metadata in its selector's
UI Automation names. The focused correction uses the visible labels and
the final candidate was rebuilt and rechecked. Readback
found the 29 staged payload files, no desktop task or running app, and the
original virtual switch restored. The guest observation used the exact
unpacked package. Installed byte equality was independently established by
the MSI lifecycle. Technical accessibility evidence covers these objective
signals. Audible perception and broader physical display testing remain open.

Current candidate scope is unsigned private engineering. Earlier private
upgrade, migration and cancellation observations retain their own source and
hashes. Production signing, stable installation and pilot adoption remain
separate. TL-0611 holds controlled pilot exposure. TL-0710 holds the stable
release and Team B exit. The next independent engineering step is the TL-0609
pilot security and privacy audit update using this private closure and a fresh
bounded advisory query against the governed lock graph.

Automatic approval review blocked recursive cleanup of an exploratory local
shape-check folder. The verified location and stated reason were recorded
outside the repository. The residue was preserved and excluded from source
and artifact delivery. The exact candidate used a different output location.

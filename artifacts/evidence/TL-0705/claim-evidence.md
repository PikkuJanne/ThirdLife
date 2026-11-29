# TL-0705 support and limitation evidence

This is a source and evidence review for the private engineering
candidate. It records which claims already have a measured basis and
which still need exact release scope.

| Subject | Evidence used | Limit |
| --- | --- | --- |
| Security and privacy | Privileged-route, bounded local storage and support-preview review. [Security and privacy audit](../../audits/v0.1-security-privacy.md) · [Reporting status](#reporting-and-release-status) | Release support, version coverage and confidential handling remain pending. |
| Operator accessibility | External 240 DPI keyboard, UI Automation and fractional wheel checks. Separate fixtures exercised scaled and high-contrast Handover controls. [External audit](../../audits/v0.1-accessibility.md) · [Handover keyboard evidence](../TL-0608/backup-readiness-controls.md) | Each result covers the recorded build, route and environment. Audible speech, physical display usability and wider assistive-technology coverage remain unobserved. |
| Recipient accessibility | Native unelevated Toggle Keys read and controlled apply, independent check and reversal. [Toggle Keys evidence](../TL-0701/toggle-keys.md) | Real mutation and reversal require the exact recipient-approved native operation. |
| Backup onboarding | Bounded destination preflight and protected sample preparation, reopening and comparison. [Sample continuity](../TL-0702/reopen-sample.md) · [Restore attribution](../TL-0702/restore-attribution-review.md) | Equal bytes leave backup pending. A native backup and an attributable restore of the exact sample remain open. |
| Resources | Hashed assessment inputs, single-worker and four-worker working-set and time observations, a 350 ms delayed-destination scenario, and measured private unpacked startup. [Metrics and constraint summary](../../../LOW_SPEC.md#5-resource-evidence) · [Input hashes](../TL-0112/inputs.json) · [Reference machine](../../../docs/testing/reference-machine-profile.md) | The assessment used an in-memory store and the destination delay was injected. The launch runs cover only their named private builds and host context. Stable resource budgets remain open. |
| Support export | Protected exact preview, local publication, and verification after reopening. The unpacked 0.3.8 desktop also made an exact approved ZIP from the reopened synthetic job. [Support recovery](../TL-0606/reopened-support-recovery.md) · [Private packaged desktop](../TL-0706/private-interface.md#private-038-packaged-desktop) | Verified local copies. Confidential forwarding and response handling require an approved route. |
| Installer lifecycle | Both private installed windows opened under a standard user. The 0.3.8 to 1.0.0 private upgrade preserved and reopened the same job, and repair and removal preserved the closed store. The earlier 0.3.6 to 0.3.8 run covers the schema migration. [Installed windows](../TL-0704/installed-private-windows.md) · [Earlier migration](../TL-0704/schema-22-private-lifecycle.md) | Canceled removal restored files and required exact reinstall for registration in both private versions. The production and adopted pilot artifacts require their own installed checks. |

The candidate maintenance, contact and limitation pages remain usable
while the release-specific decisions and observations are pending.
[Support](../../../docs/support.md) · [Known limitations](../../../docs/known-limitations.md)

## Reporting and release status

On 28 November 2026, `gh repo view PikkuJanne/ThirdLife --json visibility`
returned `PUBLIC`. The read-only query
`gh api repos/PikkuJanne/ThirdLife/private-vulnerability-reporting --jq .enabled`
returned `false`, confirming the 27 November observation. The query did not
file a report or inspect any report contents. Current packages remain
private engineering artifacts. The repository setting establishes the
availability of that GitHub route only. It supplies no approved alternate
route, response terms, version coverage or maintenance commitment.

Before finalizing the stable wording, reconcile TL-0701's recipient
accessibility evidence, TL-0702's File History backup and attributable restore,
and TL-0704's exact installer and preservation results. Use the proposed
version coverage, maintenance window, confidential channel and handling
procedure when preparing the accountable decision at TL-0710.
Stable distribution remains at TL-0710. On 29 November, a read-only
check reconfirmed that GitHub's private reporting feature was disabled.
The linked proposal states the draft support terms and which operations
or claims still need evidence or a decision. The merged TL-0706 private
interface and synthetic samples are available for reuse at their recorded scope.
[Stable support and reporting proposal](stable-support-disposition.md) · [Task graph](../../../TASKS.yaml) · [Security guidance](../../../SECURITY.md#2-supported-reporting-path)

## Workload provenance

The delayed-destination run identifies source
`e737f799e724ac60eb104db68f5250d1fb152a42`. Its
`tests/ThirdLife.UI.Tests/M5ResourceTests.cs` Git blob has SHA-256
`645326e4361a606ebbc553859f0b9b2ff8b9e1abc5d648f65a82738e535cc538`.
This is the hash of the repository's LF source bytes. The TL-0112
input manifest retains the hashes of its separately tested checkout files.
[Handover measurement](../TL-0702/handover-sample.md) · [Assessment input hashes](../TL-0112/inputs.json)

## Verification

On 27 November 2026 the active Windows 11 native x64 host ran
`python tools/validate_bundle.py` and
`python tools/validate_repository.py`.
The three focused security, privacy and testing document contract
checks passed in 1.179 s. The local link pass resolved 25 references
in the support, limitation and evidence pages. The link to the security
reporting heading and the public repository setting were reviewed
directly. This checkpoint documents the named evidence and stops
short of release support or disclosure commitments.

## Support export and recovery documentation

The support procedure now follows the controls in Handover. An operator
reviews and approves the two-file ZIP before choosing a local folder.
The current window can retry saving the publication record. After
reopening, the operator may select an unconfirmed archive by code and
verify the existing file against the recorded digest in the original
folder. A missing, inaccessible or changed file leaves its outcome
unconfirmed. The earlier fixture preserved the approval actor, recorded
the verifying actor and kept the chosen path out of the audit. The
documentation uses those measured behaviors and retains the approved
route requirement for sharing.
[Support procedure](../../../docs/support.md#recover-an-interrupted-export) · [Workspace guidance](../../../docs/ui/audit-workspace.md#sanitized-support-archive) · [Security policy](../../../SECURITY.md#9-data-secrets-and-logging) · [Verified recovery](../TL-0606/reopened-support-recovery.md)

The accessibility claim still covers the recorded keyboard and UI
Automation routes, including the named 240 DPI run. The resource claim
still covers the hashed in-memory workload and the separate simulated
destination delay. Audible perception, broader device coverage and
production performance budgets remain open. Confidential support
handling and the exact stable lifecycle retain their release prerequisites.
[Accessibility audit](../../audits/v0.1-accessibility.md) · [Resource metrics](../TL-0112/resource-metrics.json) · [Delayed destination](../TL-0702/handover-sample.md)

On 28 November 2026, the active Windows 11 native x64 host checked the
documentation against base `d57ce297ff57845046bcd9a78afc070ef7db5f2a`.
The manual reading-order review traced the preview, publication and
recovery controls in their respective display states. A local Python link and
XAML comparison resolved 48 references and checked five exact control
labels in 0.729 s. Three focused Python security, privacy and testing
document checks passed in 1.136 s.

The first `eng/verify.ps1 -Tier Targeted -Restore` invocation verified
repository governance, restored the locked graph and built Release
with zero warnings and errors. All 1,451 Quick and three selected
WPF support cases passed. The Reports filter matched no case and the
wrapper exited 1 after 235.894 s. The corrected `dotnet test` selection
`FullyQualifiedName~Support` in `ThirdLife.Reports.Tests` passed both
cases in 150 ms of test time, including rejection of changed ZIP bytes.

The governed rerun passed in 210.505 s with the locked assets already
restored. All 1,451 Quick, seven selected WPF and two selected Reports
cases passed with zero skips. The new result covers local engineering
verification. Confidential transfer, exact stable installed behavior
and support commitments remain subject to their existing prerequisites.

The integration with the TL-0704 checkpoint updated the installer
limitation and retained the verified recovery evidence. Bundle and
repository validation and 71 local references across the support and
continuity pages passed on the integrated documentation.

```powershell
.\eng\verify.ps1 -Tier Targeted `
  -TestProject @('tests/ThirdLife.UI.Tests/ThirdLife.UI.Tests.csproj',
                 'tests/ThirdLife.Reports.Tests/ThirdLife.Reports.Tests.csproj') `
  -Filter 'FullyQualifiedName~Support'
```

## Candidate documentation verification

On 28 November 2026 the active Windows 11 Pro native x64 host (build
26300) ran the candidate documentation review in an isolated worktree
based on `ed83edec54cbcc6da32b77fa5027e9f80647cafe`. The tested
application, .NET tests, runner and governance regression sources
match `023348e04e51f2c464cb755af4488af43786ba19`. The bundle and
repository validators also passed on the committed documentation.

The Release build had zero warnings and errors. Targeted passed in
228.849 s with 1,451 Quick and 15 focused UI and Reports cases and zero
skips. The selected cases included exact support preview and reopened
receipt recovery, controlled Toggle Keys approval and reversal,
distinct Windows Update findings, and bounded File History sample
comparison. Native recipient changes and File History restoration were
outside this run. The separate complete Python governance regression
passed 323 tests in 323.839 s, including the check that TL-0706 remains
selectable while its stable release prerequisites are pending.

The documentation review followed the support procedure from preview
through interrupted publication and reopened receipt verification.
It checked five labels against the WPF controls and resolved 136
local references including 16 heading anchors. The scope review
distinguished the private MSI lifecycle, read-only native observations,
controlled results, and unobserved stable behavior. Full and Extended
runtime tiers were outside this documentation and task-graph change.

```powershell
.\eng\verify.ps1 -Tier Targeted -Restore `
  -TestProject @('tests/ThirdLife.UI.Tests/ThirdLife.UI.Tests.csproj',
                 'tests/ThirdLife.Reports.Tests/ThirdLife.Reports.Tests.csproj') `
  -Filter '(FullyQualifiedName~Support|FullyQualifiedName~AuditBackupReadinessTests|FullyQualifiedName~AuditToggleKeysTests|FullyQualifiedName~FileHistoryRestoreProbeTests)&Category!=ActiveMachine&Category!=Extended&Category!=SandboxOnly'
python -m unittest discover -s tools/tests -p 'test_*.py'
```

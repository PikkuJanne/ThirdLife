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
| Resources | Hashed assessment inputs, single-worker and four-worker working-set/time observations, and a separate 350 ms delayed-destination scenario. [Metrics and constraint summary](../../../LOW_SPEC.md#5-resource-evidence) · [Input hashes](../TL-0112/inputs.json) · [Reference machine](../../../docs/testing/reference-machine-profile.md) | In-memory assessment and injected delay. Stable peak memory, temporary storage and cache growth remain unmeasured by these scenarios. |
| Support export | Protected exact preview, local publication, and verification after reopening. [Support recovery](../TL-0606/reopened-support-recovery.md) | The test retained the verified archive locally. Confidential forwarding and response handling require an approved route. |
| Installer lifecycle | Private MSI 0.3.6 to 0.3.8 in the existing guest standard-user profile. A private packaged reader reopened the migrated archive after repair and removal. Exact reinstall recovered registration after canceled removal. [Private schema-22 lifecycle](../TL-0704/schema-22-private-lifecycle.md) | The installed WPF window, exact production and pilot bytes, and release admission remain open. |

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
and TL-0704's exact installer and preservation results. Document the
proposed exact version coverage, maintenance window, named confidential
channel and report handling for the accountable decision at TL-0710.
Stable distribution remains at TL-0710.
Independent interface and sample preparation continues at TL-0706.
[Task graph](../../../TASKS.yaml) · [Security guidance](../../../SECURITY.md#2-supported-reporting-path)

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

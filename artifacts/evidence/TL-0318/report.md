# TL-0318 — Attended application broker qualification

Preparation uses merged application source
`c5df5d9d3dc54ed2581364a864f503dabbb21863` and the existing
`ThirdLife-W11` Hyper-V guest. The reviewed Native AOT x64 broker was built
from `a5fcef310c685045f7ca0f282bb70ea08d4bb51a`. Its qualification SHA-256 is
`ea3d534d885b46b396e5aa8c31b81666c4fc8d5195a27e86cca464fc90bb3861`.
The active host copy matched this digest on 2026-11-29 and Windows
Authenticode reported `NotSigned`. The runner also verifies the separately
pinned provisioner, Windows Desktop SDK bundle and guest installation.
[Hyper-V profile](../../../eng/thirdlife-hyperv-profile.json) ·
[Protected broker evidence](../TL-0317/report.md)

## Plans and operator choices

Each fresh WPF **Prepare** review is titled **Synthetic no-op proposal**. It
displays these actions in order.

| Displayed action | Synthetic catalog package shown |
| --- | --- |
| Document editing (essential) | `generic.synthetic.package.document-editor` |
| PDF reading (essential) | `generic.synthetic.package.pdf-reader` |
| Web browsing (essential) | `generic.synthetic.package.web-browser` |

Each row shows version `0.0.0-fixture.1`, source
`synthetic-fixture-source`, publisher `synthetic-fixture-publisher`,
machine scope and required elevation to exercise the protected broker.
The plan estimates 0 bytes of download and installation. The compiled
no-ops have no network effect, restart, machine changes or rollback.
The deferred browser, accessibility, cloud sign-in and backup choices are
display-only. The runner reports the new job's plan and impact SHA-256 when
the review becomes available. Each case creates a different job with its
own approval. [Plan and impact presentation](../../../src/ThirdLife.UI/Features/PlanReview/PlanReviewPresentation.cs) ·
[Qualification fixture](../../../tests/ThirdLife.UI.Tests/PlanReviewTests.BrokerQualification.cs) ·
[Synthetic catalog](../../../fixtures/catalog/catalog.json)

Codex starts the cases sequentially with the operator present in the
admitted Basic VMConnect console. The fixture runs under the existing guest
account's limited token. In each case the operator reviews the displayed
scope, enters their **Workshop operator code** and selects **Approve plan**
then **Run approved no-op**. The fixture allows 145 seconds after the review
appears to start the action. Windows should then show the secure-desktop
**User Account Control** consent prompt for the protected local
`ThirdLife.Broker.exe`. The prior native qualification observed the
unsigned candidate as **Unknown publisher**. Codex checks the actual prompt
before the operator responds and waits for the runner's
consent-process marker.

| Case | Windows choice | Technical result to verify |
| --- | --- | --- |
| `ApplicationAccept` | **Yes** | Three correlated `Applied` results. Independent postcondition verification remains pending. |
| `ApplicationDecline` | **No** | Zero action sends. Three pre-dispatch `AuthorizationDeclined` results and a fresh approval is available for the same plan. |
| `ApplicationCancel` | **Yes** | The fixture invokes **Cancel no-op execution** after broker authentication and before send. Zero action sends, three pre-dispatch `Cancelled` results and a fresh approval is available for the same plan. |

Codex records the actual Windows prompt and choice separately from the
fixture output. For each run, verify the limited client, exact approval,
reopened plan and impact, the single correlated terminal result per action
and the absence of a surviving broker. The runner removes its owned
scheduled task and isolated run directory. Keep raw run receipts and console
images local. [Application procedure](../TL-0313/report.md#controlled-application-qualification) ·
[Runner cleanup and evidence](../../../docs/security/broker-launch.md)

## Readiness evidence

The active Windows 11 Pro 26H2 x64 host (build `26300.9974`, SDK
`10.0.400`) ran these checks on 2026-11-29.

| Command or review | Tier and result | Scope |
| --- | --- | --- |
| `dotnet test tests/ThirdLife.UI.Tests/ThirdLife.UI.Tests.csproj -c Release -p:RestoreLockedMode=true --filter 'FullyQualifiedName~NoOpApplicationPreviewSavesTheExactPlanWithoutApproval\|FullyQualifiedName~BrokerBatchClientTests&Category!=ActiveMachine' --nologo` | Focused, 13 passed in 6 s test time | Clean source `c5df5d9`. Deterministic WPF/SQLite preview and broker client checks. |
| `eng/run-thirdlife-hyperv.ps1 -Prepare` and independent `Get-FileHash` plus ZIP entry review | Host preparation verified, 1.156 s independent review | `source.txt` matched `c5df5d9`. Guest driver, SDK, provisioner and broker pins matched. Payload SHA-256 `d37f26f76173949c3ed86c4514882872639ca8d238310288a469a9fb5ac33aa1`. UI test assembly SHA-256 `52ec321d3ec8a2e30878a99bb1e7ba5e82afb51d0892fe930a5dd9375724670b`. |
| `dotnet vstest <staged UI test DLL> /ListTests` from the extracted prepared archive | Host discovery passed in 3.330 s with cleanup verified | All four exact `ApplicationPreview`, `ApplicationAccept`, `ApplicationDecline` and `ApplicationCancel` selections were discovered. |

The current protected guest `Verify` case passed in 137.653 s on Windows
build 26300 with the same source and payload. The limited client verified
the installed broker digest and rejected direct write access. The runner
verified cleanup. The admitted Basic console reported `EnableLUA=1`,
`ConsentPromptBehaviorAdmin=5` and `PromptOnSecureDesktop=1`. The local
receipt SHA-256 is
`81d46239c3ceacc56606cb8a0b250cb92715f5b5c4d07071feb9ed786c39db58`.
This case exercises installed identity and launch guards without broker action
approval.

The approval-free `ApplicationPreview` also passed in 112.195 s against
the same source, payload and protected broker. The unelevated WPF
client displayed the three actions and the fixture saved the exact snapshot
through the real SQLite journal. Reopening the same job and rebuilding the
review matched the saved plan, action identities and impact. SQLite had zero
approvals and zero action journal entries. The fixture recorded zero broker
attempts and zero pre-send checks. The host observed no consent process or
surviving broker, and verified cleanup. The receipt reported `Previewed`,
`reopened=true` and zero terminal results.

| Preview identity | SHA-256 |
| --- | --- |
| Plan | `e9511ae81467719df36f5c73034aa1a948b5238d870f8e44a05b6130618417e9` |
| Impact | `cf1083bffaf5d33578732363c803ae8dbc9730c724ad26f2302b2adb31528da2` |
| Local receipt | `255ca4ae79a70df72dd464ac5dcd7bdaa50670ae200e9092319c2253afdc36b8` |

All three attended selections are prepared. After the private installer
checks, Codex reopened the dedicated Basic console, verified the live
display and secure-desktop policy, and rechecked the pinned protected
broker digest. The guest had no surviving broker or pending consent.
At the start of the attended window, Codex rechecks admission using the
same candidate binding. Each attended run reports the exact hashes for
its own fresh displayed plan.

The earlier TL-0313 guest preview on `da3b01b` reopened the saved plan
with zero approvals and zero journal entries. Its acceptance attempt timed
out at `CandidateReady` and cleaned up. The independent TL-0317 transport
rehearsal observed the actual Windows prompt, accept and decline, protected
no-op reply, and broker teardown. These remain reusable for their original
scope. Acceptance, decline and cancellation through the composed application
require their own actual observations.
[Previous application evidence](../TL-0313/report.md) ·
[Previous protected broker evidence](../TL-0317/report.md)

## TL-0314 decision

The composed rehearsal covers the exact v1 broker digest above and the
three compiled Basic-profile no-ops. A decision to enable ordinary use of
this broker would require the actual TL-0318 results, a reviewed deployment
route and acceptance of the documented residual risks for that candidate.
These include administrator or kernel compromise and filesystem races,
ambiguity in user consent, and the limits of the measured IPC workload and
resource evidence. Each eventual execution also requires attributable
approval of its actual plan and applicable Windows consent.

The private desktop MSI has no broker executable or broker deployment
route. The ordinary application initializes its coordinator without a
broker backend. A privilege decision for ordinary use is pending a concrete
deployment proposal and the applicable qualification. The attended
qualification requires only the three plan approvals and Windows choices
above. [M3 gate](../../gates/M3-safe-planning.md) ·
[Broker testing and residual risks](../../security/broker-test-plan.md#residual-risk-and-decisions) ·
[Private release interface](../../../RELEASE_INTERFACE.md#6-offline-resource-and-privilege-behavior)

The separately built Windows Update v2 image is from
`80aad3735506c0b06fb3f140b6d002725a27f951`, SHA-256
`9e7246c1876bf8fd278ca1677c48c1585861f626b577b24e1ce8a2f059ee9b62`.
Its protected refusal and native transaction remain unobserved. Any
disposition for v2 must bind its own exact protected deployed artifact and
the WUA-specific action, reviewed installation and grant issuance,
and eligible revision and recovery policy as applicable.
[Windows Update broker v2](../../../docs/security/windows-update-broker.md) ·
[TL-0504 evidence](../TL-0504/report.md#protected-windows-update-servicing)

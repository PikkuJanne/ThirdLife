# TL-0706 private black-box interface evidence

On 27 November 2026 the active Windows 11 x64 host built the private
unsigned development ZIP from clean source
`c3284b46dfc94c2b30b2f129a08476b5d7e1d0b0`. The release-package script
used locked dependencies and package metadata version `0.3.2-dev`.
The package verifier checked the independent SHA-256 and AMD64 apphost.
All 19 extracted entries matched the private published payload byte for byte.

| Artifact | Observed identity |
| --- | --- |
| Development ZIP | 1,264,727 bytes, SHA-256 `a21835c7b311e7453abb211eb8c8236cbc3c433e53035fce36c68403bb3eb695` |
| CycloneDX SBOM | SHA-256 `629a9c1e17f4b41573079d00da8702673595064e22b189e03cf88c13232636c4` |
| Apphost | SHA-256 `67439fee0761a7db30459475f05cf746987b4cea40b91f5831fce8654fe02257` |
| Main assembly | SHA-256 `cfd2898374fc0424346a5de6f06c0f33d0a60713e99d6d0c230d4c75b4f17ede` |

The packaged normal desktop entry opened Inspect under an unelevated
token in 1.663 s and closed normally in 1.845 s. The observed process
peak working set was 175,988,736 bytes, and its CPU time through the
Inspect observation was 1,593.75 ms. These are single scope host
measurements from default WPF, with no minimum-hardware claim.

External Windows UI Automation drove **Prepare** from an unpacked
copy without opening a workshop job. It previewed the Basic and Job
Seeker synthetic configuration choices. Both exposed the three
expected members. Through the native folder picker it saved Job
Seeker to a fresh isolated local folder. The observer verified the
exact folder and its owned dialog before confirming. The resulting
ZIP matched the visible SHA-256 and each member matched the pinned
source bytes. The run observed the save in 11.249 s and closed the
app normally after that observation. The earlier preview-only run
completed in 3.080 s. Initial runner attempts exposed incomplete
UI Automation patterns on the owned picker and produced no successful
save evidence. [Job Seeker configuration sample](job-seeker-configuration.zip)

The original eight-item sample manifest recorded hashes and expected results.
The synthetic support archive contains four typed observations and
the two fixed files with the expected field allowlists. The historical
workshop sample remains tied to its original renderer. The public
tree contains synthetic reference files only. The private application
payload, observer output and fixture folders remain outside deliverables.
[Sample manifest](sample-manifest.json)

Clean Full and focused application verification on the 0.3.2-dev source
are recorded with the resume implementation. The installed MSI
lifecycle, stable signing, freeze and exposure remain separate.
[Resume verification](../TL-0702/reopen-sample.md) · [Guest MSI lifecycle](../TL-0704/schema-22-private-lifecycle.md)

## Private 0.3.8 packaged desktop

On 28 November 2026, the active Windows 11 Pro 26H2 native x64 host
(build 26300.9974) verified and unpacked the exact private archive
from `11d2b792fbaefd23ebd374e4e67d1cd2777f50d2`. Its SHA-256 was
`2de9c759481ca5ecbe596c2cc88fbd0bdcb6bb7160e2bcac91dee2c145150742`.
The package verifier checked its 19 entries and native AMD64 apphost.
The ordinary `ThirdLife.UI.exe` entry point opened without arguments or
UAC. The launch identity reported no Administrator role. External
Windows UI Automation observed these results in the private ZIP.
[Package identity](../TL-0703/private-package-ownership.md#exact-private-038-after-job-data-deletion)

| Check | Independent observation |
| --- | --- |
| Launch and job reopening | The app opened in 2.567 s. It created and reopened the same new synthetic job by its displayed code. **Start assessment** stayed disabled while sanitization was unconfirmed. A later app process reopened the same archived job. |
| Workshop record | Handover generated and opened the protected `workshop-technical-v3` report in the first process by 7.736 s. The recorded 2,433-byte file matched its preview and had SHA-256 `3d6ec2d8e150a6399dbbed40767f5e292e79d61316491728b4cd5099a87972f9`. It identified readiness as unknown. |
| Support export | After reopening the job, the preview showed the two allowlisted files and eight typed unknown or unavailable checks by 7.913 s. Export required review and approval. The owned native picker saved the exact ZIP to the selected fresh local folder and the app confirmed the publication record by 13.754 s. |
| Independent readback | The 1,180-byte ZIP matched the preview SHA-256 `9a242ba3fba7efea9f1fe2790dd4602678a524373231f7b5e6be1dafe944cd00`, both displayed texts and the internal observations digest. The two-member archive and field allowlists passed inspection. |

The private temporary observers were `observe.ps1` and
`observe-support-retry.ps1`, run with `powershell.exe -NoProfile -STA
-ExecutionPolicy Bypass -File` after the default process policy declined
the temporary script. The retry took the same synthetic job code. The
first support attempt reached the preview and stopped before approval
when the observer failed to resolve its file tabs. The revised observer
resolved the tabs from their displayed labels and used the same archived
synthetic job. The job was archived again. Both app processes exited
normally, and the final process readback found no remaining app process.
The support preview contained no device facts.
The run retains its restricted job, report and local support copy on
the active machine. The committed sample archive remains the earlier
portable synthetic reference. Device assessment, privileged transactions,
installed-window behavior and stable qualification were outside this run.

## Controlled current workshop record

On 28 November 2026, the active Windows 11 Pro 26H2 native x64 host
ran the existing seven-case `PackagePlanUsesDurableApprovalAndReportsTheReopenedJournal`
selection in an isolated detached checkout of
`4e78288867a59487aa19a67f30ce5d1111649785`. All seven cases passed.
A temporary test-only capture saved the exact reopened
`workshop-technical-v3` preview from the successful controlled case.
The sample repeats the saved plan SHA-256 alongside its approval and in
the journal record, distinguishes independently verified launch from device readiness,
and keeps whole-device handover and unresolved checks open.
[Controlled technical record](controlled-workshop-report.txt)

```powershell
dotnet restore tests/ThirdLife.UI.Tests/ThirdLife.UI.Tests.csproj --locked-mode
dotnet test tests/ThirdLife.UI.Tests/ThirdLife.UI.Tests.csproj -c Release --no-restore `
  --filter FullyQualifiedName=ThirdLife.UI.Tests.PackageSetupTests.PackagePlanUsesDurableApprovalAndReportsTheReopenedJournal
```

Locked restore, build and test took 48.556 s. This fixture uses controlled
package and verification adapters. Its output is a portable reference for
plan, journal and verification reading. Live execution and exact stable
black-box qualification retain their own evidence requirements.

## Sample manifest recheck

On 28 November 2026, the active Windows 11 native x64 host checked the
eight tracked private samples at `ed83edec54cbcc6da32b77fa5027e9f80647cafe`.
An inline Python check using `pathlib`, `hashlib`, `zipfile` and Git
matched all SHA-256 digests and byte counts, 57,214 bytes total, in
0.381 s. The synthetic support ZIP contained two files and four
allowlisted typed observations. The internal payload digest and ZIP
integrity checks passed. The three Job Seeker configuration files matched
the pinned historical source and the current checkout byte for byte.
That run covered private engineering fixtures. The later controlled
current report adds plan, journal and verification coverage.

The updated nine-item set passed a second inline Python check in 0.319 s
on the active Windows 11 native x64 host. The check matched 63,353 bytes
and nine SHA-256 digests, checked both ZIP inventories and integrity,
verified all four typed support observations and their payload digest,
and compared the configuration members with the pinned historical source
and current checkout. The controlled report matched its captured preview
and linked the same plan digest to the saved journal and independently
verified action while leaving finalization open. Review found only
synthetic values and no personal identifiers, credentials, addresses or
host paths in the new report. The exact stable installed sequence and
candidate-specific black-box verification remain open.
[Sample manifest](sample-manifest.json)

## Checkpoint verification

The first locked Targeted baseline on `4e78288867a59487aa19a67f30ce5d1111649785`
passed repository validation, formatting and the Release build. One of
231 Quick WPF cases timed out while waiting for the restart checkpoint
selector to receive its keyboard selection. The native desktop observer
and report fixture were also active during that baseline. The wrapper
stopped after 241.703 s. To check whether desktop contention affected
the input, the next run started after both observers had exited. All
three `ReopenedJobRequiresASelectedCheckpointAndAnExplicitDecision`
cases passed in 3 s with the same binaries and inputs.

The documentation review checked the exact package identity, privately
exercised controls, eight typed support outcomes and lifecycle limits.
An independent Python check resolved 84 local links and heading anchors
and verified the nine sample digests, byte counts and both ZIP inventories.
The active application, installer authoring, runtime lock and package
build inputs match the source of the earlier clean Full verification.
This checkpoint changes documentation, samples and recorded task state.
[Reusable Full evidence](../TL-0704/schema-22-private-lifecycle.md#host-verification)

The corrected Targeted run passed on 28 November 2026 in 209.031 s with
zero build warnings or errors. All 1,451 Quick cases, 20 focused UI
cases and three focused Reports cases passed with zero skips. The
complete Python governance regression passed 323 tests in 353.038 s.
These are active-host deterministic results. Exact installed and stable
candidate scope remains with the release prerequisites.

```powershell
.\eng\verify.ps1 -Tier Targeted `
  -TestProject @('tests/ThirdLife.UI.Tests/ThirdLife.UI.Tests.csproj',
                 'tests/ThirdLife.Reports.Tests/ThirdLife.Reports.Tests.csproj') `
  -Filter '(FullyQualifiedName~WorkshopConfigurationExportTests|FullyQualifiedName~AuditReportTests|FullyQualifiedName~Support|FullyQualifiedName~TechnicalRecordReportsBoundPlanProvenanceAndWithholdsHostileValues)&Category!=ActiveMachine&Category!=Extended&Category!=SandboxOnly'
python -m unittest discover -s tools/tests -p 'test_*.py'
```

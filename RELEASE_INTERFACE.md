# ThirdLife Setup Core — Minimal Release Interface Sheet

**Status:** Private candidate interface · Bundle 0.8.0 · TL-0706

This sheet describes standalone installation, launch, saved jobs and local
outputs. It is not a shared application API. The current artifacts are for
restricted engineering use. **Draft placeholder** values in the stable
release table remain pending. Pilot exposure is decided at `TL-0611`.
Stable release and Team B/B1 exit are decided at `TL-0710`.
[Product contract](docs/product-contract.md) · [Task graph](TASKS.yaml)

## 1. Product identity and platform

| Field | Current candidate |
| --- | --- |
| Product family and name | ThirdLife / ThirdLife Setup Core |
| Team | Team B / B1 |
| Official publisher and application licence | Janne Vuorela · ThirdLife Free Use Licence 1.0. Read the complete terms and notices offline under **About / Licences** in current builds. [Licensing scope](legal/LICENSING-SCOPE.txt) |
| Private MSI registration at the historical source below | **ThirdLife Setup Core (Private Preview)**, manufacturer field **ThirdLife**, version `0.3.8`. Current private builds label the manufacturer **Janne Vuorela**. |
| Private ZIP metadata | `0.3.9-dev` for the licensing cutover. The earlier private ZIP used `0.3.8-dev`. |
| Product scope | Windows 11 client on native x64. Windows 10, Windows Server, x86 and Arm64, including x64 emulation on Arm64, fall outside that scope. |
| Private MSI admission | Windows 11 client build 26300 on native x64. |
| Observed MSI coverage | ThirdLife-W11, Windows 11 Pro 26H2 build 26300.9974, under a standard-user profile. |
| Runtime | The framework-dependent package uses the x64 .NET Windows Desktop Runtime. The private guest lifecycle staged the reviewed 10.0.11 runtime. |

The app checks structured Windows identity at launch. Preparation also
requires current reviewed servicing and policy evidence for the edition,
release and date. An admitted host can open existing jobs when servicing
evidence is stale, but stale evidence cannot satisfy preparation
requirements. The private MSI's build rule is specific to that installer.
Stable edition, build and servicing coverage remain pending.
[Platform decision](DECISIONS.md#d-005) · [Private MSI lifecycle](artifacts/evidence/TL-0704/schema-22-private-lifecycle.md)

## 2. Exact private artifact and integrity

The private licensing cutover uses the `0.3.9-dev` ZIP and MSI `0.3.9`.
Its exact source, artifact hashes, offline About / Licences and installed
legal-file repair and removal are recorded with TL-0711.
[Private licensing candidate](artifacts/evidence/TL-0711/report.md)

The previously qualified private package pair below comes from source
`11d2b792fbaefd23ebd374e4e67d1cd2777f50d2`. Both are unsigned development
artifacts. Obtain the approved restricted copies and keep the package
receipts and SBOM with them. Compare each SHA-256 with the matching reviewed
record. Stop if any file, receipt, source or digest differs.
[Reviewed package identity and inventory](artifacts/evidence/TL-0703/private-package-ownership.md#exact-private-038-after-job-data-deletion)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `ThirdLife-SetupCore-Private-x64.msi` | 1,286,144 | `37c2e904f24005faa27c0694f5569074e27118ad565ef6bf6934513131aa2319` |
| `thirdlife-development-preview-x64.zip` | 1,296,638 | `2de9c759481ca5ecbe596c2cc88fbd0bdcb6bb7160e2bcac91dee2c145150742` |
| `thirdlife-development-preview.cdx.json` | 156,677 | `6f0b028af2ee5de1025db999a00499a1fac0956c6bf50d6b7a05f7dc9564d36c` |

Run `Get-FileHash -Algorithm SHA256 -LiteralPath $packagePath` on each
selected file, with `$packagePath` set to its local path. The MSI's 19 native
cabinet payload files matched the verified ZIP. The receipts associate both
files with the same source and SBOM. Engineering preflight can verify the
receipts and the AMD64 apphost using the repository verifier.
[Verification procedure](docs/pilot/deployment-rollback.md#check-a-private-package)

## 3. Install, upgrade, repair and remove

Use the standard Windows user who will run the app. Close ThirdLife before
changing the installation. The private installer owns the per-user desktop
payload and its component markers. It creates no shortcut, service or
startup entry. Launch the installed executable directly as described below.

| Operation | Local route | Expected private behavior |
| --- | --- | --- |
| Install | Open the verified MSI under the standard Windows user. | All 19 reviewed files go under `%LOCALAPPDATA%\Programs\ThirdLife Private Preview`. |
| Upgrade | Open the reviewed newer MSI under the same user. | The 0.3.6-to-0.3.8 transaction preserved the closed schema-21 store. The 0.3.8 reader migrated the store to schema 22 on open. Keep a compatible app version for that store. |
| Repair | Use the exact installed version and Windows Installer repair. | Repair restored missing reviewed files and preserved the schema-22 store. |
| Remove | Use **Installed apps** to uninstall **ThirdLife Setup Core (Private Preview)** under the same user. | Windows Installer removes the registered files and markers. Ordinary app removal preserves the job store and workshop outputs. |

In the qualified private transaction fixture, Windows Installer used `/i`
for install and upgrade, `/fa` for repair, and `/x` for removal, each with
the exact MSI path and `/qn /norestart`. The observed lifecycle ran under
the standard user. Before any retry, inspect the installer result and
check the actual registration, files and saved job. A restart requirement
remains a separate Windows result. Broader silent deployment, redirected
paths and production restart behavior remain pending.

Private 0.3.8 automatically rolled back the tested fresh-install and
repair cancellations. A canceled removal restored all 19 files and left
registration incomplete. For that verified state the same reviewed
0.3.8 MSI recovered registration before normal removal. The earlier
0.3.6 reader refused the migrated store and preserved its bytes. Stop
and retain the store if the package or recovery state differs from the
reviewed case.
[Private recovery procedure](docs/uninstall-and-data-preservation.md#update-repair-and-recovery-for-the-private-preview)
· [Cancellation evidence](artifacts/evidence/TL-0704/schema-22-private-lifecycle.md)

## 4. Launch, reopen and check the interface

1. Use an isolated workshop profile for a synthetic black-box check.
   For the MSI, open `%LOCALAPPDATA%\Programs\ThirdLife Private Preview\ThirdLife.UI.exe`.
   For the ZIP, extract all members to a fresh local directory and open
   `ThirdLife.UI.exe` with the other members in place. Run it under the
   standard-user token. The app opens at the workshop job chooser. It has no
   documented command-line options or file associations.
2. Select **Jobs**, then **Create job**. Record the displayed workshop job
   code in the restricted verification record. On **Intake**, leave
   sanitization unconfirmed for a harmless negative check. In **Inspect**,
   verify that assessment remains blocked. Close the job and app, relaunch,
   select **Jobs** and use **Open by job code** → **Open job**. Verify that the
   same code and blocked status return. The app returns to **Intake** for a
   job with missing sanitization evidence.
3. Open **Prepare** and select the bundled **Job Seeker** candidate under
   **Configuration export**. Choose **Preview configuration ZIP** and
   inspect the archive digest and member details for `profile.json`,
   `catalog.json` and `policy.json`. Choose **Choose folder and save ZIP**
   and select an existing local folder. Compare the file under
   `ThirdLifeConfiguration` with the visible digest using `Get-FileHash`.
   Compare the three reviewed member bytes with the synthetic reference.
4. With the synthetic job open, go to **Handover**, choose **Generate
   workshop report** and use **Open workshop report** to read the saved
   result. Check that it identifies the same job and leaves readiness
   unknown. Follow the support steps below. For the install lifecycle,
   repair or remove and reinstall only the exact reviewed package selected
   for the check. Reopen the same job code and confirm its saved state.
   Record the visible window, installer outcomes, and independently
   observed job and output results.

The private 0.3.8-dev ZIP opened unelevated, reopened the same synthetic
job, and kept **Start assessment** disabled without saved sanitization.
It generated and opened the restricted report in the first session and
confirmed the exact reviewed support publication in a second session.
The earlier 0.3.2-dev ZIP saved the exact Job Seeker configuration
through the native picker. The 0.3.8 MSI lifecycle used its byte-exact
persistence assembly to open and verify the populated store.
On the prepared standard-user desktop in ThirdLife-W11, the exact 0.3.8
MSI opened the installed window, created a synthetic job, kept assessment
blocked before intake and reopened the same job after relaunch. The private
1.0.0 upgrade rehearsal reopened that job and preserved the closed store
through repair and removal. Stable and adopted pilot packages require their
own qualification.
[0.3.8 desktop check](artifacts/evidence/TL-0706/private-interface.md#private-038-packaged-desktop)
· [Historical ZIP check](artifacts/evidence/TL-0706/private-interface.md)
· [Installed windows and lifecycle](artifacts/evidence/TL-0704/installed-private-windows.md)

## 5. Data, inputs and outputs

| Item | Interface and custody |
| --- | --- |
| Workshop input | Record the applicable external sanitization evidence in **Intake**. Record manual observations in **Inspect**. Windows providers supply bounded typed facts. The operator reviews versioned policy and actions in **Decide** and **Prepare**. Recipient choices and backup destination settings remain recipient-controlled. |
| Configuration | The app uses reviewed declarative profile, catalogue and policy data. Its configuration export copies the exact validated JSON into the chosen local `ThirdLifeConfiguration` folder. A configuration ZIP left in that folder has no effect on the job. |
| Job and history | `%LOCALAPPDATA%\ThirdLife\SetupCore\JobStore` holds the protected database, rollback journal and attributed local job records. Use **Jobs** and a workshop job code to open history. The fixture YAML files are reference scenarios. |
| Workshop record | In **Handover**, **Generate workshop report** produces a restricted text projection of the job. Use **Open workshop report** to reopen its recorded copy. The protected `WorkshopReports` folder sits beneath `%LOCALAPPDATA%\ThirdLife\SetupCore`. |
| Recipient guide | In **Handover**, **Preview recipient guide** then **Save printable guide** emits plain-language printable HTML from the applicable saved handover state. The local copy is under `RecipientGuides` beneath the same app root. The assisted and sealed variants disclose different remaining recipient tasks. |
| Support ZIP | In **Handover**, create a separate allowlisted support projection, preview it and publish its exact bytes to `ThirdLifeSupport` beneath the chosen local folder. |
| Deletion | **Jobs** archives and restores a job. **Review job-data deletion** separately approves permanent deletion of one archived job and its recorded local files. Chosen exports, system backups and recovered copies retain the destination's custody and retention. |

Keep the workshop record restricted. Give the recipient only the applicable
guide. Use separate authorized transfer for a confirmed support copy.
[Registered paths](docs/data-locations.md) · [Configuration export](docs/profile-policy-export.md)
· [Data preservation](docs/uninstall-and-data-preservation.md) · [Retention](docs/retention-and-cleanup.md)

## 6. Offline, resource and privilege behavior

Job management, assessment, policy evaluation, manual checks and local
reports use the local workstation and require no ThirdLife account or
server. Network-dependent categories include catalogue update, software
downloads, Windows Update and any approved application update mechanism.
Disconnection or unavailable provider evidence can leave a check
unavailable. Read the saved results before retrying. The private
application is updated through its reviewed MSI replacement.
[Product contract](docs/product-contract.md) · [Operator runbook](docs/pilot/operator-runbook.md)

The app is designed for modest supported hardware. Its assessment defaults
to one worker, with an internal bound of one to four workers. Its core
design requires no GPU. Jobs open on demand, and the report and archive
stores enforce file and byte limits. Cancel work through the active
operation's cancellation control and reopen the job to inspect the
saved checkpoint. Preparation checks available disk space and rollback
headroom where the approved action requires them. The reference-machine
record and resource evidence identify the actual input hashes, measured
results and constraints for the hashed assessment and the injected
350 ms destination-delay trial. The 0.3.2-dev ZIP reached Inspect in
1.663 seconds with a peak process working set of 175,988,736 bytes in
the recorded host run. Exact stable peak, temporary storage, cache
growth and resource budgets remain pending. The measurements establish
no minimum hardware specification or cross-hardware certification.
[Resource evidence](LOW_SPEC.md#5-resource-evidence) · [Machine and toolchain](docs/testing/reference-machine-profile.md)
· [Startup observation](artifacts/evidence/TL-0706/private-interface.md)

The UI stays unelevated. Supported Windows, WinGet or vendor routes apply
their own privilege and consent requirements to exact qualified actions.
ThirdLife-owned privileged work requires the typed ephemeral broker.
The private desktop MSI contains no broker executable or permanent service.
**Prepare** shows the approved action's scope, source, privilege,
restart, rollback and verification requirements. Dispatch requires the
exact reviewed plan and current qualification. A missing prerequisite
leaves the affected action unavailable. **Verify** records independent
observations separately from installer or provider completion. Review
the saved journal before repeating an interrupted action. Credentials
and recovery material stay with their accountable owner.
[Privilege policy](docs/product-contract.md#product-invariants) · [Broker protocol](docs/security/broker-protocol.md)
· [Supply-chain controls](docs/supply-chain/dependencies.md)

## 7. Support archive and contact

1. In **Handover**, choose **Preview support archive**. Read
   `manifest.json` and `observations.jsonl`, and record the preview's ZIP
   byte count and SHA-256 in the restricted support record.
2. Enter the **Support export operator code**, select **I reviewed both
   files and approve this exact support archive**, and choose
   **Choose folder and export**. Select an existing local folder for the
   protected `ThirdLifeSupport` subfolder.
3. Check the saved publication result and compare the actual ZIP digest
   and size with the preview. The ZIP has exactly two members. The
   manifest carries version, opaque support code, time, coarse machine
   facts when available and an observations digest. The observations are
   allowlisted typed check or package outcomes. This format excludes
   job and account identifiers, credentials, network and device
   identifiers, personal content, raw output, full workshop records and
   attachments. New exports receive fresh support codes and timestamps.
4. After an interrupted publication, use **Retry saving the export
   record** in the current window if offered. After reopening, use
   **Choose original folder and verify archive** under **Unconfirmed
   support archive**, with the same selected local parent folder. An
   inaccessible, missing or changed ZIP leaves the receipt unconfirmed.

The archive is limited to 64 observations and 256 KiB. An approved
local publication records the digest, versions, operator and outcome in the
job. Retention of the copy follows the chosen destination. Keep the
copy in workshop custody until a named authorized route is available.
[Detailed support procedure](docs/support.md) · [Diagnostic field allowlist](docs/privacy/logging-standard.md#sanitized-support-schema)
· [Publication recovery evidence](artifacts/evidence/TL-0606/reopened-support-recovery.md)

For a controlled exposure use the contact and transfer channel in its
approval record. For a suspected vulnerability, preserve the materials
privately and follow the security policy. The approved stable support
contact, maintenance terms and confidential reporting channel are pending.
[Support contact procedure](docs/support.md#contact-and-reporting) · [Security reporting status](SECURITY.md#2-supported-reporting-path)

## 8. Synthetic samples

The reference manifest gives each sample's source path, byte count,
SHA-256, purpose and expected outcome. The set includes accepted and
blocked intake, partial observations and disposition, a historical
workshop report, assisted and sealed recipient guides, a sanitized
support ZIP, and the exported Job Seeker configuration ZIP. These
synthetic examples need no development build to inspect. Compare fixed
reference bytes with their manifest and compare new support archives with
their own preview and field allowlists.
[Sample manifest](artifacts/evidence/TL-0706/sample-manifest.json) · [Sample verification](artifacts/evidence/TL-0706/private-interface.md)

The controlled workshop record captured the plan, operator approval,
package journal and independent launch verification from a synthetic
fixture. It retains final profile verification and handover as open.
The recorded package and the launch result come from controlled providers.
[Controlled workshop record](artifacts/evidence/TL-0706/controlled-workshop-report.txt)

## 9. Source continuity

Development uses the ThirdLife repository, its `main` branch and the
review workflow. From a clean Windows checkout
with the pinned .NET SDK and Python environment, run
`.\eng\verify.ps1 -Tier Quick -Restore` to restore locked dependencies and
run the Quick tier. Use the repository procedure for precise environment
setup and Targeted, Full and Extended selections.
[ThirdLife repository](https://github.com/PikkuJanne/ThirdLife) · [Repository verification](README.md#repository-verification) · [Integration workflow](DEVELOPMENT_WORKFLOW.md)
· [Test tiers](TESTING.md)

## 10. Validation evidence

| Evidence | Scope and limit |
| --- | --- |
| Private 0.3.8 package and guest | Two clean builds reproduced the app ZIP, MSI and SBOM. Exact guest checks preserved the archived job through schema migration, repair and removal. Installed window and stable package qualification remain open. [Package evidence](artifacts/evidence/TL-0703/private-package-ownership.md) · [Guest verification](artifacts/evidence/TL-0704/schema-22-private-lifecycle.md#host-verification) |
| Private black-box export | The current private ZIP saved the exact reviewed support archive. The earlier ZIP saved the exact reviewed Job Seeker configuration. Independent checks verified all nine sample digests and ZIP allowlists. [Private interface evidence](artifacts/evidence/TL-0706/private-interface.md) |
| Accessibility, update and backup | Technical accessibility checks and controlled recipient workflows have separate evidence. The exact recipient setting change and reversal, attributable File History restore and eligible Windows Update transaction have their own qualifications. [Claim evidence](artifacts/evidence/TL-0705/claim-evidence.md) · [Known limitations](docs/known-limitations.md) |

The active Codex machine supplies all physical validation. ThirdLife-W11
is the sole Windows guest. Read the reference-machine and workload scope
with each result. The known-limitations record covers provider availability,
recipient boundaries, backup, package recovery and accessibility. Device
security, sanitization, reliability, hardware compatibility and fraud
guarantees are outside the claim scope.
[Known limitations](docs/known-limitations.md) · [Standalone boundary](PROJECT_BOUNDARY.md)

## 11. Stable release and future consumption

| Field | Core 1.0 stable disposition |
| --- | --- |
| Publisher and product licence | Janne Vuorela · ThirdLife Free Use Licence 1.0 for original first-party material. [Application licence](LICENSE.txt) · [TRACE and third-party scope](legal/LICENSING-SCOPE.txt) |
| Application ID and exact release version | Draft placeholder pending exact candidate qualification and freeze. |
| Artifact names, sizes, hashes, verification method, delivery route and immutable tag | Draft placeholder pending exact candidate qualification and freeze. |
| Source revision, dependency-lock digest, third-party notices and SBOM digest | Draft placeholder pending the frozen version. |
| Installed lifecycle, qualified Windows coverage and black-box evidence | Pending the exact candidate and TL-0704/TL-0707 qualification. |
| Supported versions, maintenance window, release owner, support and confidential security contacts | Pending the accountable release decision. |

TL-0704 carries the exact release candidate's installed lifecycle and
data-preservation evidence. TL-0705 carries stable claims, and TL-0708
freezes the qualified artifact and evidence. TL-0710 records the stable
release decision. B4 may consume the frozen installer, hashes, interface,
samples and public documentation only after that stable gate. The
documented standalone UI and public behavior define that later scope.
[Release tasks](TASKS.yaml) · [Release interface decision](DECISIONS.md#d-052)

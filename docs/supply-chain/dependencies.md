# Dependency, licence, provenance, and SBOM controls

This document is the governed supply-chain contract introduced by `TL-0006`. It covers every external component used to build, validate, test, or distribute ThirdLife Setup Core and every catalogue application identity, including project-created synthetic placeholders. Dated audit checkpoints below are point-in-time technical evidence. The matrix records applicable dependency terms, scope-specific rights and planned distribution. Owner policy and Codex technical verification are recorded separately. A scoped direct-vendor installation review identifies its exact package and scope.

## Current scope

The checked-in matrix has exactly these current counts:

| Scope | Count | Distribution |
|---|---:|---|
| Runtime NuGet dependencies | 4 | Two direct and two transitive managed packages classified as `bundled-runtime` for the private desktop ZIP/MSI with the applicable notices |
| Build-only dependencies and toolchains | 10 | Three GitHub actions are `remote-ci-only`. PyYAML, the SDK and Python toolchains and three Native AOT tool inputs are `not-shipped`. The fourth Native AOT input is `incorporated-in-separate-broker`. |
| Test-only NuGet dependencies | 14 | `not-shipped` |
| Catalogue application identities | 5 | Four non-installable synthetic placeholders and the [direct-source Notepad++ setup route](../adr/0009-winget-backend.md) |
| **Total governed supply-chain components** | **33** | 28 external runtime, build and test components, four synthetic catalogue placeholders, and one direct-vendor package |

The 22 NuGet rows cover production and test lock files and the separately downloaded Native AOT runtime pack pinned in the broker project. `ThirdLife.Persistence` directly references `Microsoft.Data.Sqlite.Core` 10.0.11 and `SQLitePCLRaw.bundle_winsqlite3` 2.1.11. Their runtime closure adds `SQLitePCLRaw.core` 2.1.12 and `SQLitePCLRaw.provider.winsqlite3` 2.1.11. The bundle and provider use `winsqlite3.dll` supplied by supported Windows. Microsoft.Data.Sqlite.Core requires core 2.1.12, while the provider's 2.1.11 minimum is resolved to that higher compatible core.

Project-to-project references are part of this repository and are excluded from the matrix. A direct runtime package can appear as `CentralTransitive` in a consuming test lock under NuGet central package management. Inventory normalization treats that occurrence as transitive and preserves the direct/runtime relationship in the owning production lock. The four fixture rows correspond to the project-created identities in `fixtures/catalog/catalog.yaml`. Each is marked `production_eligible: false`, carries `NOASSERTION`, and withholds installation and redistribution rights separately.

### Desktop deployment matrix

This deployment view supplements the 33-row dependency matrix. A candidate review records
the actual ZIP payload by filename, byte length, SHA-256, component and distribution role.

| Material | Private desktop ZIP/MSI | Applicable evidence |
|---|---|---|
| ThirdLife first-party assemblies and configuration | Bundled under ThirdLife Free Use Licence 1.0, with separate TRACE scope | Source-bound SBOM and canonical legal payload |
| Microsoft.Data.Sqlite.Core and three SQLitePCLRaw managed DLLs | Bundled runtime | Verify each shipped DLL against its exact independently hashed NuGet archive |
| Windows x64 .NET apphost 10.0.11 | Adapted SDK template in `ThirdLife.UI.exe` | SDK 10.0.400 pack input, official template and code-section comparison |
| .NET and Windows Desktop shared frameworks | Installed prerequisites | The shipped runtime configuration specifies the required framework families and version floors |
| `winsqlite3.dll`, Segoe UI, Consolas and Windows system fonts | Supplied by Windows | Managed provider uses Windows SQLite and UI styles reference OS fonts |
| Native AOT 10.0.14 broker | Outside this desktop payload | Runtime code is incorporated in a separate native broker whose exact distribution requires its own inventory, notices and toolchain provenance |
| SDK, CPython, PyYAML, three Native AOT tool inputs and 14 test components | Development inputs only | Governed pins, scope and limitations in the dependency matrix |
| Three GitHub Actions | Remote CI only | Full commit pins in the verification workflow |
| Notepad++ 8.9.9.1 | Separate direct vendor download under the scoped approval | Exact vendor MSI and action scope in ADR 0009 |
| Four synthetic catalogue fixtures | Non-production placeholders | NOASSERTION and withheld rights |

The applicable texts are in [THIRD-PARTY-NOTICES.txt](../../legal/THIRD-PARTY-NOTICES.txt).
The combined SQLitePCLRaw notice covers the upstream project and mentions SQLite,
SQLCipher and OpenSSL. The payload inventory identifies the four exact managed DLLs,
Windows-supplied SQLite and the separate vendor path. The .NET apphost redistribution
carries its official MIT and complete upstream notice material. The desktop archive
includes neither shared frameworks nor a .NET installer.

Every future runtime dependency or external or production catalogue application requires a complete matrix row, reviewed source and integrity evidence, and the update workflow below before admission. A catalogue row must identify the exact application identity, source or clearly declared synthetic origin, publisher, version, installation rights, redistribution rights, provenance, and distribution plan. The presence of a synthetic placeholder identity is not production admission or package approval. Absence from the matrix is a fail-closed condition, not implicit approval.

The accountable ThirdLife role in every current row is `Principal Software Architect`. `owner` names that project role; `upstream_publisher` separately names the external author/publisher or the explicit project-created synthetic origin. The owner is not presented as an external upstream publisher.

## Governed inputs

| Input | Control |
|---|---|
| `Directory.Packages.props` | Central direct NuGet versions; projects may not override them |
| `Directory.Build.props` | Locked restore and NuGet audit policy |
| `.gitattributes` | Cross-platform byte normalization for the matrix and other governed text inputs |
| `src/**/packages.lock.json`, `tests/**/packages.lock.json` | Exact resolved NuGet closure and NuGet `contentHash` values |
| `src/ThirdLife.Broker/ThirdLife.Broker.csproj` | Exact Win-x64 Native AOT runtime pack version and archive SHA-256, checked before native compilation |
| `tools/requirements.txt` | Exact PyYAML release and the admitted CPython 3.14 Windows x64 wheel SHA-256 |
| `tools/supply_chain.py`, `eng/generate-sbom.ps1` | Validator/generator implementation and pinned-toolchain wrapper |
| `eng/verify.ps1` | Governed repository verification entry point that invokes the validator regressions |
| `global.json` | Exact .NET SDK version with roll-forward disabled |
| `eng/verify.ps1`, `.github/workflows/verify.yml` | Exact Python version and full-commit GitHub action pins |
| `fixtures/catalog/catalog.yaml` | Exact current synthetic catalogue identities and their shared fixture-file SHA-256; no executable package behavior |
| [Workshop package catalogue](../../src/ThirdLife.UI/Features/PlanReview/PackageSetup/catalog.json) | External package's reviewed MSI SHA-256, source identity, exact version, licence/privacy review dates and scope |
| `LICENSE.txt`, `legal/` | Canonical first-party licence, separate TRACE rights, asset and prior permission inventories, and third-party notice inputs |
| `eng/package-development-preview.ps1`, `tools/*development_package.py`, `tools/build_development_msi.py`, `tools/review_licensing_candidate.py` | Exact private distribution build, verifier and candidate review inputs |
| `docs/supply-chain/license-matrix.csv` | Ownership, purpose, scope, upstream evidence, proposed rights, distribution plan, integrity, provenance, and limitations |

[NuGet's lock-file guidance](https://learn.microsoft.com/nuget/consume-packages/package-references-in-project-files#locking-dependencies), [locked restore documentation](https://learn.microsoft.com/dotnet/core/tools/dotnet-restore), [pip's repeatable-install guidance](https://pip.pypa.io/en/stable/topics/secure-installs/), and [GitHub's guidance to pin actions to a full commit SHA](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions#using-third-party-actions) are the upstream control references.

### Matrix fields

The CSV headers and their order are contractual so generation and review remain deterministic.

| Field | Meaning |
|---|---|
| `component_type` | Ecosystem or control type: `github-action`, `nuget`, `pypi`, `toolchain`, or future `catalog-application` |
| `component_id` | Exact case-preserved upstream identity |
| `version` | Exact release or annotated action tag corresponding to the pinned material |
| `relationship` | `direct`, `transitive`, `ci`, or `toolchain` |
| `scope` | `runtime`, `build-only`, `test-only`, or `catalog-application` |
| `owner` | Accountable ThirdLife role |
| `upstream_publisher` | External author, project, foundation, publisher, or explicit project-created synthetic origin |
| `source` | Exact primary download or immutable source location where available; a clearly labelled non-routable sentinel only when a synthetic no-artifact row must satisfy the HTTPS field contract |
| `purpose` | Narrow project need served by the component |
| `declared_license` | Upstream's declaration; this is evidence, not ThirdLife approval |
| `license_evidence` | Primary upstream licence evidence, immutable when available |
| `proposed_license_conclusion` | Component-specific interpretation supported by primary evidence |
| `proposed_installation_rights` | Installation/use proposal, separate from redistribution |
| `proposed_redistribution_rights` | Redistribution proposal and required conditions, separate from installation |
| `distribution_plan` | `bundled-runtime`, `incorporated-in-separate-broker`, `separate-vendor-download`, `remote-ci-only`, or `not-shipped` |
| `integrity_algorithm` | Meaning of the integrity value, without treating a version as a digest |
| `integrity_value` | Exact governed digest/commit, or a manifest field reference when the mechanism is a version pin |
| `provenance_reference` | Checked-in and primary upstream evidence connecting identity to the pin |
| `limitations` | Unresolved, mutable, platform-specific, or distribution-specific gaps |

Rows are sorted case-insensitively by `(component_type, component_id)`. Every field is required. The strings `version-pin` and `not-shipped` describe explicit mechanisms/states; an empty field is invalid.

### Integrity and provenance interpretation

- A NuGet lock-file `contentHash` is restore-integrity metadata recorded by NuGet. It is **not** an independently computed hash of the downloaded `.nupkg`, a signature result, or proof of publisher identity. The matrix therefore labels it `nuget-content-sha512` and preserves the exact base64 value without calling it an artifact hash.
- The Native AOT runtime pack is an SDK download outside the ordinary lock inventory. Its project pin records the exact `.nupkg` SHA-256. The matched compiler, linker tasks and runtime pack use 10.0.14 because the SDK's 10.0.11 AOT compiler fails audited restore. Native code incorporated into a release broker still needs applicable notices and redistribution review. [Microsoft security advisory](https://github.com/dotnet/runtime/security/advisories/GHSA-p3jp-9v83-76w9)
- The PyYAML SHA-256 covers only `pyyaml-6.0.3-cp314-cp314-win_amd64.whl` from the exact `files.pythonhosted.org` URL in the matrix. It does not admit an sdist or a wheel for another Python version, architecture, or operating system.
- A GitHub action's integrity value is the full 40-character Git commit SHA used by the workflow. Its human-readable release tag is descriptive; the SHA is the execution pin.
- `.NET SDK` and `CPython` use the governed `version-pin` mechanism, referencing `global.json#sdk.version` and `.github/workflows/verify.yml#python-version` respectively. A version pin is not a binary digest: no exact Windows x64 installer hash is currently governed. They are not release payloads; any proposal to redistribute either toolchain must stop until exact binary provenance, hash/signature evidence, applicable licences, and complete third-party notices are recorded and reviewed.
- `xunit.abstractions` 2.0.3 exposes a legacy `licenseUrl` to a mutable `master` branch rather than a licence expression or immutable licence artifact. Its Apache-2.0 conclusion and both rights statements remain proposals with an explicit immutable-evidence gap.
- `Microsoft.Data.Sqlite.Core` 10.0.11 declares MIT and explicitly excludes a native SQLite library. `SQLitePCLRaw.bundle_winsqlite3`, `SQLitePCLRaw.core`, and `SQLitePCLRaw.provider.winsqlite3` declare Apache-2.0. Their matrix evidence is bound to immutable upstream revisions and exact NuGet lock `contentHash` values, but those values remain restore metadata rather than independently computed `.nupkg` hashes. The new desktop packaging carries their MIT/Apache permissions and attribution in the canonical notices. Candidate review independently verifies the four exact NuGet archives and compares the selected managed DLL bytes to the ZIP.
- The four fixture `catalog-application` rows use `sha256` over `fixtures/catalog/catalog.yaml`. Their shared digest is `7f80078a24d9fa890738d344d3c705549c45d17d7712ce1f8d543d4ce47f8901`. They use `example.invalid` for source and licence evidence, with installation and redistribution withheld.
- The reviewed runtime catalogue row uses the SHA-256 of the exact vendor MSI. The verifier compares the matrix pin to the checked-in runtime catalogue and the live adapter verifies the downloaded bytes and Windows Authenticode chain. The matrix scope excludes shipping, mirroring and distributing the vendor binary. [Package provenance and scoped review](../adr/0009-winget-backend.md)

## Deterministic offline SBOM

From a clean checkout with the pinned Python 3.14.7 toolchain available, generate the SBOM without network access:

```powershell
$sourceRevision = (git rev-parse HEAD).Trim()
powershell -NoProfile -File .\eng\generate-sbom.ps1 `
  -ProductVersion 0.3.0-dev `
  -SourceRevision $sourceRevision
```

The default output is:

```text
artifacts/sbom/thirdlife-setup-core.cdx.json
```

The wrapper accepts a different `-OutputPath`, a release-frozen `-ProductVersion`, and an optional lowercase 40-character `-SourceRevision`. Omit the source revision for a working-tree SBOM. When it is supplied, the generator requires it to equal the checked-out `HEAD` and requires the complete governed input set and bytes, including the matrix, to match that commit; a fabricated, stale, or dirty provenance claim fails closed. The generator reads only the governed source inputs, including canonical legal files, the asset and permissions inventories, lock files, the workflow and the matrix. It performs no restore, package download, licence lookup, vulnerability lookup, or other network request. For the same bytes and options, it writes the same canonical UTF-8 CycloneDX 1.6 JSON bytes; volatile timestamps and random serial numbers are not inputs. The [CycloneDX 1.6 JSON specification](https://cyclonedx.org/docs/1.6/json/) is the format authority.

Confirm byte determinism and retain the reported digest:

```powershell
powershell -NoProfile -File .\eng\generate-sbom.ps1 -ProductVersion 0.3.0-dev -SourceRevision $sourceRevision
$first = (Get-FileHash .\artifacts\sbom\thirdlife-setup-core.cdx.json -Algorithm SHA256).Hash
powershell -NoProfile -File .\eng\generate-sbom.ps1 -ProductVersion 0.3.0-dev -SourceRevision $sourceRevision
$second = (Get-FileHash .\artifacts\sbom\thirdlife-setup-core.cdx.json -Algorithm SHA256).Hash
if ($first -cne $second) { throw "SBOM output was not deterministic." }
```

Generation rejects missing or inconsistent matrix rows for discovered NuGet, PyPI, GitHub action, toolchain, and catalogue components. It also rejects empty required fields, ambiguous identities or order, and conflicts with governed pins. The validator extracts bounded application identity and version fields from the synthetic YAML fixtures and reviewed runtime catalogue, verifying a one-to-one match with matrix rows. The generated inventory records the dependency-input digest, licence-matrix SHA-256, source revision when supplied, and provenance and integrity references for each component.

The [catalog v1 schema](../../schemas/catalog.schema.json) describes the runtime JSON input. `CatalogSchema.Parse` validates an in-memory snapshot against a caller-supplied time and, for updates, the trusted current snapshot. It rejects expired or future-dated review metadata, lower catalog versions, and changed bytes under the same version. The parser records declared installation and redistribution rights separately. Package admission still requires independent matrix, provenance, and rights checks before execution. The four governed synthetic fixtures retain withheld rights and have no package artifacts.

## Dependency update workflow

1. State the narrow purpose, accountable owner, relationship, scope, and distribution plan. Prefer no new dependency when a small, maintainable standard-library implementation is sufficient.
2. Add or update the matrix row using primary upstream evidence. Record installation and redistribution proposals separately. Mutable, missing or contradictory licence/provenance evidence blocks the affected distribution.
3. Pin the exact material: central NuGet version plus regenerated lock closure; exact Python artifact SHA-256; full GitHub commit SHA; exact toolchain version; or exact catalogue identity, publisher, source, installer digest/signature policy, and version.
4. For an intentional NuGet update, edit the central pin, regenerate locks with `dotnet restore ThirdLife.sln --force-evaluate --configfile NuGet.Config`, inspect every lock-file change, then return to `dotnet restore ThirdLife.sln --locked-mode --configfile NuGet.Config`. Normal verification must not rewrite the lock graph.
5. Run the expected test tier and the triggered Full tier for a dependency change. Generate and inspect the offline SBOM, compare its component set to the intended diff, and retain its SHA-256.
6. Run the point-in-time ecosystem audits below. A network, schema, source, or advisory failure is `not audited`; it is never converted to a pass.
7. Bind the technical review to the exact source, matrix digest and artifact inventory. Verify the upstream terms and required notices within the recorded owner policy. Use change control for a genuinely conflicting licence, unresolvable missing right or proposed new paid or reciprocal obligation.

A version, source, publisher, licence, integrity value, purpose, scope, relationship, or distribution-plan change invalidates the earlier component review. “Latest”, a floating action tag, an unbounded package source, a missing hash, an undocumented tool, or an undeclared catalogue application fails closed.

## Locked restore and vulnerability review

These commands define repeatable review procedures. Their presence in this document is **not** a claim that an audit ran or found no vulnerabilities.

### NuGet

Run the Full tier so the audited, locked restore policy in `Directory.Build.props` is active:

```powershell
.\eng\verify.ps1 -Tier Full
```

After that exact restore, capture the full direct and transitive package result as machine-readable JSON without changing the graph:

```powershell
New-Item -ItemType Directory -Force .\artifacts\audit | Out-Null
dotnet package list `
  --project ThirdLife.sln `
  --vulnerable `
  --include-transitive `
  --configfile NuGet.Config `
  --format json `
  --output-version 1 `
  --no-restore `
  > .\artifacts\audit\nuget-vulnerabilities.json
if ($LASTEXITCODE -ne 0) { throw "NuGet vulnerability query failed." }
```

Inspect the JSON, record the UTC review time and configured sources, and hash the evidence file. The [`dotnet package list` vulnerability options](https://learn.microsoft.com/dotnet/core/tools/dotnet-package-list) and [NuGet audit behavior](https://learn.microsoft.com/nuget/concepts/auditing-packages) are the upstream references.

Limitations: the advisory query is network- and source-dependent and is point-in-time evidence. `--no-restore` is valid only after the exact locked restore in the same checkout; stale assets invalidate the result. A timeout, inaccessible source, authentication response, malformed JSON, unsupported output schema, warning that prevents a complete audit, or missing transitive result is `not audited`. No result certifies that an advisory is complete, that a package is safe, or that upstream metadata is truthful.

### PyPI exact-release check

The Python build dependency is intentionally limited to one admitted wheel, so the current check uses the official [PyPI JSON API](https://docs.pypi.org/api/json/) directly and introduces no additional audit package. Run this bounded exact-release procedure while online:

```powershell
$uri = 'https://pypi.org/pypi/PyYAML/6.0.3/json'
$expectedFile = 'pyyaml-6.0.3-cp314-cp314-win_amd64.whl'
$expectedHash = '4a2e8cebe2ff6ab7d1050ecd59c25d4c8bd7e6f400f5f82b96557ac0abafd0ac'

$response = Invoke-WebRequest -UseBasicParsing -Uri $uri
$raw = [string]$response.Content
if ([Text.Encoding]::UTF8.GetByteCount($raw) -gt 1MB) { throw 'PyPI response exceeded 1 MiB.' }
$metadata = $raw | ConvertFrom-Json
foreach ($property in 'info', 'urls', 'vulnerabilities') {
  if ($null -eq $metadata.PSObject.Properties[$property]) { throw "Missing PyPI field: $property" }
}
if ($metadata.info.name -cne 'PyYAML' -or [string]$metadata.info.version -cne '6.0.3') {
  throw 'PyPI identity/version mismatch.'
}
if ([bool]$metadata.info.yanked) { throw 'PyYAML 6.0.3 is yanked.' }
$wheel = @($metadata.urls | Where-Object { $_.filename -ceq $expectedFile })
if ($wheel.Count -ne 1 -or [bool]$wheel[0].yanked) { throw 'Expected wheel is missing or yanked.' }
if ([string]$wheel[0].digests.sha256 -cne $expectedHash) { throw 'Expected wheel hash changed.' }
$active = @($metadata.vulnerabilities | Where-Object { [string]::IsNullOrWhiteSpace([string]$_.withdrawn) })
if ($active.Count -ne 0) { throw "PyPI reports $($active.Count) non-withdrawn vulnerability record(s)." }
```

Record the UTC review time, endpoint, result, and a SHA-256 of the raw response when this check becomes release evidence. A request, size, JSON/schema, identity, wheel, yanked-state, digest, or vulnerability-field failure is `not audited` or a failed audit, never a pass.

Limitations: this checks only the exact PyYAML release and admitted Windows x64 wheel, and only vulnerability records returned by PyPI at that moment. It is not a general Python environment scanner, does not cover an sdist or other wheel, does not prove the absence of unpublished vulnerabilities, and leaves the separate licence and provenance review applicable. Adding a separate audit tool would itself be a dependency change requiring this workflow.

### TL-0006 implementation audit checkpoint

The following checks ran from the active Windows checkout on 2026-08-21 after a successful locked restore. They establish the task implementation checkpoint; they do not remain current indefinitely and must be repeated for a release or dependency change.

| Ecosystem | UTC start | Command or endpoint | Result | Duration | Evidence SHA-256 |
|---|---|---|---|---:|---|
| NuGet | `2026-08-21T15:34:22Z` | `dotnet package list --project ThirdLife.sln --vulnerable --include-transitive --configfile NuGet.Config --format json --output-version 1 --no-restore` against the sole configured `nuget.org` audit source | Exit 0; 26 projects and 26 target frameworks inspected; 0 vulnerable top-level and 0 vulnerable transitive package records | 6.700 s | Raw UTF-8 response: `52947476747cce6e5f8919ef06d50ec212c537709525fc3c1c9254460cb38316` |
| PyPI | `2026-08-21T15:20:07Z` | `https://pypi.org/pypi/PyYAML/6.0.3/json` | Identity matched; admitted CPython 3.14 Windows x64 wheel present and not yanked; wheel SHA-256 matched; 0 non-withdrawn vulnerability records; response `last_serial` 31526105 | 0.372 s | Raw response: `c3f35597bc2f08cc990c2a5fe57bef6687b3a3d7c61d8b0ba4cc067777eb1def` |

Environment: Windows, .NET SDK 10.0.400, and CPython 3.14.7. The NuGet result is limited to advisories returned through the configured source for the already-restored graph. The PyPI result is limited to the exact release and wheel named above. Neither zero-result observation proves the absence of unpublished, delayed, incomplete, or incorrectly mapped advisories, and neither substitutes for licence and redistribution review.

### TL-0102 runtime-dependency audit checkpoint

The following NuGet check ran from the active Windows checkout on 2026-08-27 after the exact TL-0102 lock graph was restored. It is a point-in-time dependency-change checkpoint, not release authorization or proof that unpublished, delayed, incomplete, or incorrectly mapped advisories do not exist.

| Ecosystem | UTC start | Command or endpoint | Result | Duration | Evidence SHA-256 |
|---|---|---|---|---:|---|
| NuGet | `2026-08-27T19:25:05Z` | `dotnet package list --project ThirdLife.sln --vulnerable --include-transitive --configfile NuGet.Config --format json --output-version 1 --no-restore` against the sole configured `nuget.org` audit source | Exit 0; 26 projects and 26 target frameworks inspected; 0 vulnerable top-level and 0 vulnerable transitive package records | 5.923 s | Captured UTF-8 response: `52947476747cce6e5f8919ef06d50ec212c537709525fc3c1c9254460cb38316` |

Environment: active Codex machine, Windows 11 x64, .NET SDK 10.0.400. The result covers the exact restored graph only. It is distinct from the named licence and redistribution approval below, and neither record authorizes a release.

## Release-interface evidence mapping

`RELEASE_INTERFACE.md` remains the release authority; development values must not be copied into frozen fields as guesses.

| Release-interface evidence | TL-0006 source |
|---|---|
| Product licence | [ThirdLife Free Use Licence 1.0](../../LICENSE.txt), with [separate TRACE scope](../../legal/LICENSING-SCOPE.txt) |
| Dependency-lock revision | Frozen source commit plus dependency-input digest emitted in the SBOM |
| SBOM/third-party notices | Generated CycloneDX file, matrix and legal manifest digests, [canonical notices](../../legal/THIRD-PARTY-NOTICES.txt), and exact candidate review |
| Source commit | Exact checked-out `HEAD` supplied as `-SourceRevision`, with every governed input verified against that commit |
| Package/update provenance and verification | Matrix source/integrity/provenance fields plus locked-restore and audit evidence |
| External-asset restoration | Exact pins and hashes in the governed inputs; toolchain installer hashes remain an explicit gap because toolchains are not shipped |

The private licensing candidate is separate from the exact production installer, signing disposition, release artifact freeze and exposure decisions.

## Boundary, data, accessibility, and resource impact

- **Project vacuum:** the inventory covers project-local fixtures, public generic tooling and a reviewed generic package from its publisher. B1 remains independent of sibling repositories, catalogue entries, adapters, data and releases.
- **Data and migration:** TL-0102 adds a versioned local SQLite store under the registered per-user ThirdLife root and opaque per-job directories. It persists bounded Core-owned job snapshots, typed observations/evidence, sanitization evidence, and checkpoints; it adds no telemetry, raw-output store, personal-content scan, sibling data access, retention enforcement, deletion lifecycle, or release migration claim. Generated SBOM/audit files remain local development/release evidence under `artifacts/`, not application runtime data.
- **Network and privilege:** offline SBOM generation is local, foreground, and unelevated. The explicit vulnerability procedures are developer/release operations that require network access; the Core application does not gain background network activity or privilege.
- **Accessibility:** the supply-chain tooling has no application UI. The native **About / Licences** view displays the same legal payload and has separate keyboard, focus, readable text, scaling and high-contrast checks under TL-0711.
- **Modest hardware:** generation scans a finite set of checked-in text files, uses conservative single-process work, and writes one bounded JSON artifact. It adds no GPU requirement, resident service, background index, cache, or runtime memory/storage cost. Results apply only to the active reference machine and deterministic repository inputs; they make no cross-hardware claim.

## Owner licensing policy authority

| Field | Value |
|---|---|
| Owner/licensor | Janne Vuorela |
| Policy date | 2026-11-29 |
| Policy source | ThirdLife-TRACE-Licensing-Implementation-v1.0 / 01-OWNER-DIRECTION.txt |
| Owner direction SHA-256 | e6f11cbe13a69926e26ecff431087e5a1b6a246dc69875516f35c5b6f7bfe4e2 |
| Technical verification | Separate source- and artifact-bound Codex evidence |

The owner directed free use without registration for present and future official
ThirdLife versions and authorized Codex to complete compatible notice and
distribution obligations. The owner direction governs the policy. Codex
records what it verified on exact candidate bytes. The release or controlled
pilot disposition is a separate exposure decision.

### Verify an exact private candidate

Build the ZIP and author the MSI from the same clean revision. Supply archive,
MSI and SBOM hashes from the independently retained artifact record. From that
exact checkout run the following with the matching SDK apphost template and
NuGet cache:

```powershell
python tools/review_licensing_candidate.py $packageDirectory `
  --source $sourceRevision --archive-sha256 $zipSha256 --sbom-sha256 $sbomSha256 `
  --installer-directory $installerDirectory --installer-version $msiVersion `
  --installer-sha256 $msiSha256 --apphost-template $sdkWinX64ApphostTemplate `
  --output $technicalEvidenceFile
```

The evidence identifies the reviewed source, matrix, canonical legal manifest,
source-bound SBOM and ZIP/MSI digests. It inventories every ZIP member. The
verification compares the shipped managed assemblies to independently hashed
NuGet archives and the apphost code section to the measured .NET SDK template.
It checks the MSI receipt link. Use native cabinet and installed-file evidence
for those separate checks. Keep this post-build record outside the governed
source input set so the reviewed commit can precede its artifact evidence.

## Historical licence and rights reviews

The historical records retain their original scope and digest. The 29 November
policy direction prospectively supersedes aggregate exact-matrix owner approval
for routine compatible licence and notice work. Historical evidence remains at
[TL-0006](../../TASKS.yaml).

On 2026-08-28 Janne Vuorela, acting as Principal Software Architect & Sole Project Owner and Dependency and Licence Owner, approved the exact 28-component proposal at commit `d6807937f5eff712821c7927ce1953daaa5dfeb8` and matrix SHA-256 `e85f3002175dfadc860f0d2c92de0787f52364f491e50a030c936a5421395418` without added conditions. That approval preserves the mutable `xunit.abstractions` evidence limitation, withheld `.NET SDK` and `CPython` redistribution, every synthetic placeholder's `NOASSERTION` and withheld rights, and the withheld runtime packaging and notice admission. Native SQLite redistribution and release authorization remained withheld.

On 2026-08-21 Janne Vuorela, acting as Principal Software Architect & Sole Project Owner, approved the exact 24-component matrix at commit `7afc6c7599523fb56a66774a29e9107e6a9a0aac` and matrix SHA-256 `32ff63e4e6deb703f978efad368ba54cdc898004106fa443e211d046126ee193` without added conditions. The recorded limitations and withheld rights applied to that review.

The original 2026-08-21 review at `11711bcab68c5c23fea4705a49ca7ff2d021d485` and matrix SHA-256 `f88260289c14c8b3d651d6149f560f083232bf131ee5398563462e1df4e9ca73` preceded the amended 24-component review. Its recorded limitations remain in the original evidence.

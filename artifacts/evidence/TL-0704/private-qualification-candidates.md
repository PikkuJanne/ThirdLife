# TL-0704 exact private packages for installed qualification

The active Windows 11 Pro 26H2 native-x64 host, build 26300.9974,
verified three private MSI versions on 29 November 2026. The 0.3.6
and 0.3.8 files retain their
identity from the [schema-22 lifecycle](schema-22-private-lifecycle.md).
Use 0.3.8 for the missing installed-window observation and as the
proposed engineering pilot input for the private upgrade rehearsal.
The newer 1.0.0 MSI uses the same private installer family and
per-user installation path. This version number identifies the new
engineering rehearsal. Controlled-pilot adoption and exposure remain
at TL-0611, and stable freeze and release remain at TL-0708 and TL-0710.

| MSI version | Exact source revision | ZIP and SBOM version | MSI SHA-256 |
| --- | --- | --- | --- |
| 0.3.6 | `fa2fa35812a8960a35c3131bc902f2d7eee49b39` | `0.3.6-dev` | `1a4a679db5cdc0cdd88c01277acd5aa9064a40582f05bd44d91c0dcbb3b25c9c` |
| 0.3.8 | `11d2b792fbaefd23ebd374e4e67d1cd2777f50d2` | `0.3.8-dev` | `37c2e904f24005faa27c0694f5569074e27118ad565ef6bf6934513131aa2319` |
| 1.0.0 | `c5df5d9d3dc54ed2581364a864f503dabbb21863` | `1.0.0-rc.1` | `0a28bd72ce8ec29060e5ca6fd5d89558c0216e919b1f42be5405b7b79f63b706` |

| MSI version | Desktop ZIP SHA-256 | CycloneDX SBOM SHA-256 |
| --- | --- | --- |
| 0.3.6 | `44e87e7f973a9c5bddab497025f610a445bc307b005b9df408fd542871d6eff0` | `7c8ced8ac671741c72154b3ac1da80aa269946d27cea31b3522db9148c8df525` |
| 0.3.8 | `2de9c759481ca5ecbe596c2cc88fbd0bdcb6bb7160e2bcac91dee2c145150742` | `6f0b028af2ee5de1025db999a00499a1fac0956c6bf50d6b7a05f7dc9564d36c` |
| 1.0.0 | `64222081376ad1f39feebfd8e3c96592c9ea57a400af7e61c101dfaa537a9770` | `7c40a96e94e28e4362688389b2e620ed506681fa5e397b3f6c5c0a0207d80517` |

Windows Authenticode reported `NotSigned` for each exact MSI and
`ThirdLife.UI.exe`. The MSI manufacturer field reads `ThirdLife` and
each package registers **ThirdLife Setup Core (Private Preview)**.
The supported test route requires a Windows 11 client on native x64.
The private MSI admits build 26300 and installs per user. Its 19-file
payload is framework-dependent. Each packaged runtime configuration
requests `Microsoft.NETCore.App` and `Microsoft.WindowsDesktop.App`
10.0.0 through the normal .NET runtime roll-forward rules. The scoped
guest tests use the separately staged x64 10.0.11 runtime for both
frameworks, without a system-wide runtime install.

The reviewed runtime bundle, `guest-runtime-10.0.400.zip`, is a
76,012,358-byte extract of the pinned x64 .NET SDK 10.0.400 input.
Its SHA-256 is
`bbbe1ea2d8ba22e84baba9d322ccf43a077bd80c1237ee259ab7baee5ee3eb69`.
Readback confirmed the two 10.0.11 framework manifests. Windows reported
valid Authenticode and a Microsoft `.NET` signer for the exact staged
`dotnet.exe`, `hostfxr.dll`, `coreclr.dll` and `PresentationFramework.dll`
samples. The runtime samples identify the test dependency. Production
runtime admission and distribution rights remain pending.
[Pinned SDK source and SHA-512](../../../eng/thirdlife-hyperv-profile.json)

## Read-only qualification and reproducibility

Two clean detached checkouts of `c5df5d9` used the same publish run name
with different checkout paths. The locked development publish followed
by private MSI authoring took 32.315 and 24.527 seconds. The output ZIP,
MSI, SBOM and both receipts matched by SHA-256. The second builder used
the ZIP and SBOM digests recorded from the first build, and its final
verifier used the separately recorded MSI digest and version. The same
verifier rechecked the exact retained 0.3.6 and 0.3.8 packages.

```powershell
.\eng\package-development-preview.ps1 -RunName tl-0704-rc-rehearsal `
  -ProductVersion 1.0.0-rc.1
$package = 'TestResults/development-preview/tl-0704-rc-rehearsal-c5df5d9d'
$source = 'c5df5d9d3dc54ed2581364a864f503dabbb21863'
$zip = '64222081376ad1f39feebfd8e3c96592c9ea57a400af7e61c101dfaa537a9770'
$sbom = '7c40a96e94e28e4362688389b2e620ed506681fa5e397b3f6c5c0a0207d80517'
$msi = '0a28bd72ce8ec29060e5ca6fd5d89558c0216e919b1f42be5405b7b79f63b706'
python -m tools.build_development_msi $package TestResults/private-msi `
  --source $source --archive-sha256 $zip --sbom-sha256 $sbom --version 1.0.0
python -m tools.verify_development_package $package `
  --source $source --archive-sha256 $zip --sbom-sha256 $sbom `
  --installer-directory TestResults/private-msi --installer-sha256 $msi `
  --installer-version 1.0.0
```

The 1.0.0 MSI is 1,286,144 bytes and uses package code
`{2209F20D-C525-563F-AA98-EFD6B7663FC9}`. Windows Installer database
readback matched the 15-table private ownership contract, distinct
product version, fixed per-user file and registry locations, and
private upgrade family. Native extraction of the MSI's embedded
cabinet compared all 19 files byte for byte with the ZIP. The cabinet
SHA-256 is `130fa2dbfdb4bf9bffc2734635113cdaa3c0ee8149661d667bfb532f35e93f63`.
The read-only inventory and extraction passed in 0.196 seconds.
`python -m unittest tools.tests.test_build_development_msi tools.tests.test_verify_development_package`
passed all 11 scoped checks in 1.260 seconds. These checks cover
artifact preparation. Guest install and upgrade results have their
own receipts and exact scope.

The runtime source, dependency locks and private packaging code have
identical tracked contents between 0.3.8 and the new source revision.
The new MSI and app ZIP have distinct bytes and require their own
installed verification. The observer is an external Windows PowerShell
5.1 UI Automation fixture. It verifies all 19 files before launching
the installed path under the limited fixture SID, then checks visible
job creation or reopening, the missing-intake assessment block and
reopening after a normal app restart. Its SHA-256 is
`71225d3a21856cba7892ea9b62fc2ac8767ff4ec1bfdb360ef8aa174a8dad489`.
On the active host, Windows PowerShell refused mismatched SID, absent
runtime and mismatched reference ZIP in 0.183, 0.130 and 0.208 seconds
respectively. Those checks stopped before launching an app.

Earlier byte-exact 0.3.6 to 0.3.8 evidence still covers the schema-21 to
22 migration, upgrade and downgrade refusal, repair, normal removal,
and the reported cancellation phases. An exact reinstall recovered
0.3.8 after canceled removal left registration incomplete. The 1.0.0
rehearsal exercises a new MSI version and a schema-22 store. Changing
the publisher, package identity, signature or runtime admission requires
qualification against the resulting release bytes.
[Migration, cancellation, and recovery](schema-22-private-lifecycle.md)

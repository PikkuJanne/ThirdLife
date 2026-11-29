#!/usr/bin/env python3
"""Record the exact licensing closure of a reviewed private desktop ZIP and linked MSI."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import struct
import zipfile
import zlib

import supply_chain
from verify_development_package import (
    APPHOST,
    ARCHIVE,
    INSTALLER,
    LEGAL_SOURCE_PATHS,
    MAX_ARCHIVE,
    SBOM,
    inspect_package,
    legal_file_digests,
    read_bounded,
    read_json,
    verify_installer,
)


# Independent nupkg SHA-256 values measured in the owner bundle's runtime-package audit.
MANAGED_INPUTS = {
    "Microsoft.Data.Sqlite.Core/10.0.11": (
        "lib/net8.0/Microsoft.Data.Sqlite.dll",
        "cc25e443b5e63bed99c846f584fc2be92f077cb042eaa376c39c247bea866f97",
    ),
    "SQLitePCLRaw.bundle_winsqlite3/2.1.11": (
        "lib/netstandard2.0/SQLitePCLRaw.batteries_v2.dll",
        "85a3fd9a245f745489dfcab066e831729692357d08a146fc31fa5926cd219183",
    ),
    "SQLitePCLRaw.core/2.1.12": (
        "lib/netstandard2.0/SQLitePCLRaw.core.dll",
        "af06904138ffa6dc95a599133d64d254716d6facc7543a6b3b910793dae9dca5",
    ),
    "SQLitePCLRaw.provider.winsqlite3/2.1.11": (
        "lib/netstandard2.0/SQLitePCLRaw.provider.winsqlite3.dll",
        "100ff501124785b50a381d8fa6bd23943493d48e112b453ab2761ce892b1464f",
    ),
}
APPHOST_PACK = "Microsoft.NETCore.App.Host.win-x64/10.0.11"
APPHOST_PACK_SHA256 = "b7990e8ef5922bb141d9f96efb3da3dbaae0edcef0ae67598cb5872424107e30"
APPHOST_TEMPLATE_SHA256 = "40097086830aaef3892c0d1a44040cd20d93d197bd61aaf3c62d1f0fc49d8a4d"
DEPS = "ThirdLife.UI.deps.json"
RUNTIME_CONFIG = "ThirdLife.UI.runtimeconfig.json"


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def apphost_code(content: bytes) -> bytes:
    """The SDK edits configuration and resources. Compare the original executable code section."""
    pe_offset = struct.unpack_from("<I", content, 0x3C)[0]
    if content[pe_offset:pe_offset + 6] != b"PE\0\0\x64\x86":
        raise ValueError("The apphost is not an AMD64 PE image.")
    sections = struct.unpack_from("<H", content, pe_offset + 6)[0]
    optional_size = struct.unpack_from("<H", content, pe_offset + 20)[0]
    section_table = pe_offset + 24 + optional_size
    for index in range(sections):
        section = section_table + 40 * index
        if content[section:section + 8] == b".text\0\0\0":
            size, start = struct.unpack_from("<II", content, section + 16)
            if not 0 < size <= len(content) - start:
                break
            return content[start:start + size]
    raise ValueError("The apphost code section is absent or outside the image.")


def runtime_closure(
    result: supply_chain.SupplyChainResult,
    nuget_root: Path,
    payload: dict[str, tuple[int, str]],
    deps: dict,
) -> tuple[dict[str, dict], set[str]]:
    matrix = {
        f"{component.component_id}/{component.version}": component
        for component in result.inventory
        if component.distribution_plan == "bundled-runtime"
    }
    external = {identity for identity, value in deps["libraries"].items() if value["type"] == "package"}
    if external != matrix.keys() or external != MANAGED_INPUTS.keys():
        raise ValueError("The exact published NuGet closure differs from the reviewed managed runtime matrix.")
    target = deps["targets"][deps["runtimeTarget"]["name"]]
    managed: dict[str, dict] = {}
    for identity, component in matrix.items():
        member, archive_sha256 = MANAGED_INPUTS[identity]
        name = Path(member).name
        if set(target[identity]["runtime"]) != {member} or name not in payload:
            raise ValueError(f"{identity} does not contribute the reviewed runtime DLL.")
        component_id, version = identity.lower().split("/")
        package_path = nuget_root / component_id / version / f"{component_id}.{version}.nupkg"
        package_bytes = read_bounded(package_path, supply_chain.MAX_TEXT_BYTES)
        if digest(package_bytes) != archive_sha256:
            raise ValueError(f"Independent NuGet archive SHA-256 mismatch for {identity}.")
        with zipfile.ZipFile(io.BytesIO(package_bytes)) as package:
            if digest(package.read(member)) != payload[name][1]:
                raise ValueError(f"Published {name} differs from the independently verified package member.")
        managed[name] = {
            "component": identity,
            "license": component.declared_license,
            "source": component.source,
            "upstream_package_member": member,
            "upstream_nupkg_sha256": archive_sha256,
        }

    projects = set()
    for identity, library in deps["libraries"].items():
        if identity in external:
            continue
        name = identity.partition("/")[0]
        if (
            library["type"] != "project"
            or not name.startswith("ThirdLife.")
            or not supply_chain.PACKAGE_NAME_RE.fullmatch(name)
            or not (result.root / "src" / name / f"{name}.csproj").is_file()
            or set(target[identity]["runtime"]) != {f"{name}.dll"}
        ):
            raise ValueError(f"Unreviewed project or runtime material in the desktop closure: {identity}.")
        projects.add(f"{name}.dll")
    return managed, projects


def review(args: argparse.Namespace) -> dict:
    result = supply_chain.validate_supply_chain(args.root)
    if result.errors:
        raise ValueError("; ".join(result.errors))

    payload = inspect_package(args.package, args.source, args.archive_sha256, args.sbom_sha256)
    verify_installer(
        args.installer_directory, args.source, args.archive_sha256,
        args.sbom_sha256, args.installer_sha256, args.installer_version,
        legal_file_digests(payload),
    )

    sbom = read_bounded(args.package / SBOM, 1024 * 1024)
    if digest(sbom) != args.sbom_sha256:
        raise ValueError("The SBOM changed during verification.")
    bom = read_json(sbom)
    version = bom["metadata"]["component"]["version"]
    if bom != supply_chain.build_cyclonedx(result, version, args.source):
        raise ValueError("The SBOM differs from the independently regenerated governed source SBOM.")

    snapshot = read_bounded(args.package / ARCHIVE, MAX_ARCHIVE)
    if digest(snapshot) != args.archive_sha256:
        raise ValueError("The archive changed during verification.")
    with zipfile.ZipFile(io.BytesIO(snapshot)) as archive:
        if any(not 0 < payload[name][0] <= supply_chain.MAX_TEXT_BYTES for name in (DEPS, RUNTIME_CONFIG)):
            raise ValueError("The desktop dependency or runtime configuration exceeds its size limit.")
        deps = read_json(archive.read(DEPS))
        managed, projects = runtime_closure(result, args.nuget_packages, payload, deps)
        runtime = read_json(archive.read(RUNTIME_CONFIG))["runtimeOptions"]
        frameworks = runtime["frameworks"]
        if {item["name"] for item in frameworks} != {"Microsoft.NETCore.App", "Microsoft.WindowsDesktop.App"}:
            raise ValueError("Unexpected framework prerequisites in the desktop runtime configuration.")
        template = read_bounded(args.apphost_template, MAX_ARCHIVE)
        code = apphost_code(template)
        if digest(template) != APPHOST_TEMPLATE_SHA256 or apphost_code(archive.read(APPHOST)) != code:
            raise ValueError("The published apphost code does not match the reviewed SDK template.")

    expected = set(LEGAL_SOURCE_PATHS) | set(managed) | projects | {APPHOST, DEPS, RUNTIME_CONFIG}
    if set(payload) != expected:
        raise ValueError("The private payload has missing or unreviewed material outside the desktop closure.")

    members = {}
    for name, (size, sha256) in payload.items():
        member = {"bytes": size, "sha256": sha256}
        if name in LEGAL_SOURCE_PATHS:
            member.update(scope="legal-payload", canonical_source=LEGAL_SOURCE_PATHS[name])
        elif name in managed:
            member.update(scope="bundled-runtime", **managed[name])
        elif name == APPHOST:
            member.update(
                scope="adapted-native-apphost",
                component=APPHOST_PACK,
                license="MIT with applicable upstream notices",
                source="https://www.nuget.org/packages/Microsoft.NETCore.App.Host.win-x64/10.0.11",
                upstream_nupkg_sha256=APPHOST_PACK_SHA256,
                upstream_template_sha256=APPHOST_TEMPLATE_SHA256,
                verified_code_sha256=digest(code),
            )
        else:
            member.update(scope="first-party")
        members[name] = member

    return {
        "classification": "private-desktop-licensing-technical-evidence",
        "reviewed_by": "Codex",
        "policy_authority": supply_chain.POLICY_AUTHORITY,
        "source_revision": args.source,
        "matrix_sha256": result.matrix_digest,
        "governed_input_sha256": result.lock_digest,
        "legal_manifest_sha256": result.legal_digest,
        "artifact_sha256": {
            ARCHIVE: args.archive_sha256,
            INSTALLER: args.installer_sha256,
            SBOM: args.sbom_sha256,
        },
        "sbom_product_version": version,
        "installer_version": args.installer_version,
        "zip_payload": members,
        "runtime_prerequisites": {
            "target_framework": runtime["tfm"],
            "installed_dotnet_frameworks": frameworks,
            "os_supplied": ["winsqlite3.dll", "Segoe UI", "Consolas", "Windows system fonts"],
        },
        "outside_desktop_payload": {
            "separate_vendor_download": "Notepad++ 8.9.9.1",
            "separate_native_broker": "Native AOT 10.0.14 code and applicable notices require exact broker distribution evidence",
            "development_only": "build tools, test components and remote CI inputs",
        },
        "installer_verification_scope": "Exact MSI and receipt link; cabinet and installed-byte checks are separately evidenced.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--source", required=True)
    parser.add_argument("--archive-sha256", required=True)
    parser.add_argument("--sbom-sha256", required=True)
    parser.add_argument("--installer-directory", required=True, type=Path)
    parser.add_argument("--installer-sha256", required=True)
    parser.add_argument("--installer-version", required=True)
    parser.add_argument("--apphost-template", required=True, type=Path)
    parser.add_argument("--nuget-packages", type=Path, default=Path.home() / ".nuget" / "packages")
    parser.add_argument("--output", type=Path, help="Write the evidence to a new file. Defaults to stdout.")
    args = parser.parse_args()
    try:
        payload = json.dumps(review(args), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        if args.output is None:
            print(payload, end="")
        else:
            with args.output.open("x", encoding="utf-8", newline="\n") as output:
                output.write(payload)
    except (OSError, KeyError, TypeError, ValueError, RuntimeError, struct.error, zipfile.BadZipFile, zlib.error) as error:
        parser.exit(1, f"Private licensing review failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

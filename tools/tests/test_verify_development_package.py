import hashlib
import json
from pathlib import Path
import stat
import struct
import tempfile
import unittest
from zipfile import BadZipFile, ZipFile, ZipInfo

from tools import verify_development_package as package


SOURCE = "a" * 40
LEGAL_CONTENT = {name: name.encode() for name in package.LEGAL_SOURCE_PATHS}


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def apphost(machine=0x8664):
    content = bytearray(72)
    content[:2] = b"MZ"
    struct.pack_into("<I", content, 0x3C, 64)
    struct.pack_into("<4sH", content, 64, b"PE\0\0", machine)
    return content


def write_package(directory, entries, *, bom_revision=SOURCE):
    with ZipFile(directory / package.ARCHIVE, "w") as payload:
        for name, content in entries:
            payload.writestr(name, content)
    archive_data = (directory / package.ARCHIVE).read_bytes()
    legal_files = {name: sha256(content) for name, content in LEGAL_CONTENT.items()}
    sbom_data = json.dumps({
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "metadata": {"properties": [
            {"name": "thirdlife:source-revision", "value": bom_revision},
            *({"name": f"thirdlife:input-sha256:{path}", "value": legal_files[name]}
              for name, path in package.LEGAL_SOURCE_PATHS.items()),
        ]},
    }).encode("utf-8")
    (directory / package.SBOM).write_bytes(sbom_data)
    receipt = {
        "classification": "private_unsigned_development",
        "source": SOURCE,
        "archive": package.ARCHIVE,
        "archive_sha256": sha256(archive_data),
        "archive_bytes": len(archive_data),
        "apphost": package.APPHOST,
        "apphost_sha256": sha256(dict(entries)[package.APPHOST]),
        "sbom": package.SBOM,
        "sbom_sha256": sha256(sbom_data),
        "entries": [name.orig_filename if isinstance(name, ZipInfo) else name for name, _ in entries],
        "legal_files": legal_files,
    }
    (directory / package.RECEIPT).write_text(json.dumps(receipt), encoding="utf-8")
    return receipt


class DevelopmentPackageTests(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        self.root = Path(directory)
        self.entries = {**LEGAL_CONTENT, package.APPHOST: apphost()}

    def write_package(self, *, bom_revision=SOURCE):
        entries = sorted(self.entries.items(), key=lambda member: getattr(member[0], "orig_filename", member[0]))
        self.receipt = write_package(self.root, entries, bom_revision=bom_revision)

    def write_receipt(self):
        (self.root / package.RECEIPT).write_text(json.dumps(self.receipt), encoding="utf-8")

    def verify(self):
        return package.verify(self.root, SOURCE, self.receipt["archive_sha256"], self.receipt["sbom_sha256"])

    def test_valid_private_package_with_source_bound_sbom(self):
        self.entries["ThirdLife.UI.dll"] = b"assembly"
        self.write_package()
        self.assertEqual(self.verify(), len(self.entries))

    def test_archive_or_sbom_substitution_disagrees_with_reviewed_digest(self):
        for artifact in (package.ARCHIVE, package.SBOM):
            with self.subTest(artifact=artifact):
                self.write_package()
                with (self.root / artifact).open("ab") as file:
                    file.write(b"substitution")
                with self.assertRaisesRegex(ValueError, "independently supplied digest"):
                    self.verify()

    def test_corrupt_member_fails_crc_even_with_refreshed_archive_digest(self):
        assembly = b"fixture assembly content"
        self.entries["ThirdLife.UI.dll"] = assembly
        self.write_package()
        archive = self.root / package.ARCHIVE
        corrupted = bytearray(archive.read_bytes())
        corrupted[corrupted.index(assembly)] ^= 1
        archive.write_bytes(corrupted)
        self.receipt["archive_sha256"] = sha256(corrupted)
        self.write_receipt()
        with self.assertRaisesRegex(BadZipFile, "Bad CRC-32"):
            self.verify()

    def test_digest_match_without_exact_sbom_source_fails(self):
        self.write_package(bom_revision="b" * 40)
        with self.assertRaisesRegex(ValueError, "same reviewed source"):
            self.verify()

    def test_path_aliases_are_rejected_even_with_matching_receipt_and_digests(self):
        for alias in ("../Extra.dll", "C:Extra.dll", "CON.dll", "Extra.exe", "Thirdlife.UI.exe",
                      "legal/LICENSE.txt", "Extra.txt", "license.txt", "../LICENSE.txt", "prior-permissions.json"):
            with self.subTest(alias=alias):
                self.entries[alias] = b"unexpected"
                self.write_package()
                del self.entries[alias]
                with self.assertRaisesRegex(ValueError, "bounded private payload layout"):
                    self.verify()

    def test_canonical_name_is_rejected_for_symlink(self):
        member = ZipInfo("LICENSE.txt")
        member.create_system = 3
        member.external_attr = (stat.S_IFLNK | 0o777) << 16
        self.entries[member] = self.entries.pop("LICENSE.txt")
        self.write_package()
        with self.assertRaisesRegex(ValueError, "bounded private payload layout"):
            self.verify()

    def test_required_legal_file_cannot_be_omitted(self):
        del self.entries["TRACE-ASSET-SCHEDULE.json"]
        self.write_package()
        with self.assertRaisesRegex(ValueError, "missing a required canonical legal file"):
            self.verify()

    def test_changed_legal_file_fails_with_refreshed_archive_digest_and_receipt(self):
        self.write_package()
        sbom_digest = self.receipt["sbom_sha256"]
        self.entries["LICENSE.txt"] = b"Changed terms"
        self.write_package()
        self.receipt["legal_files"]["LICENSE.txt"] = sha256(self.entries["LICENSE.txt"])
        self.write_receipt()
        self.assertEqual(self.receipt["sbom_sha256"], sbom_digest)
        with self.assertRaisesRegex(ValueError, "LICENSE.txt differs from the canonical source digest"):
            self.verify()

    def test_empty_and_oversized_legal_files_fail(self):
        for content, message in ((b"", "bounded private payload layout"),
                                 (b"x" * (package.MAX_LEGAL_FILE + 1), "exceeds its size limit")):
            with self.subTest(message=message):
                self.entries["LICENSE.txt"] = content
                self.write_package()
                with self.assertRaisesRegex(ValueError, message):
                    self.verify()

    def test_altered_receipt_entry_list_fails(self):
        self.write_package()
        self.receipt["entries"].append("Extra.dll")
        self.write_receipt()
        with self.assertRaisesRegex(ValueError, "entries differ"):
            self.verify()

    def test_x86_apphost_fails(self):
        self.entries[package.APPHOST] = apphost(0x14C)
        self.write_package()
        with self.assertRaisesRegex(ValueError, "AMD64"):
            self.verify()


if __name__ == "__main__":
    unittest.main()

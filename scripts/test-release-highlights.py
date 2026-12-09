#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Exercise the release-page job's steps without publishing anything.

Adapted from oxml's scripts/test-release-highlights.py. Each test lifts a
step's shell out of .github/workflows/release-plz.yml and runs it against
stub tools, so a change to the workflow is tested as written.
"""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github/workflows/release-plz.yml"
NAME = "rss-gen"


def step_command(name: str) -> str:
    step = WORKFLOW.read_text().split(f"      - name: {name}\n", 1)[1]
    body = step.split("        run: |\n", 1)[1]
    lines = []
    for line in body.splitlines():
        if line.strip() and not line.startswith("          "):
            break
        lines.append(line[10:])
    return "\n".join(lines)


def extraction_command() -> str:
    for line in WORKFLOW.read_text().splitlines():
        command = line.strip()
        if command.startswith(("sed -n ", "awk ")) and '"$notes"' in command:
            return command
    raise AssertionError("release workflow has no highlights extraction command")


def vcs_check_command() -> str:
    for line in WORKFLOW.read_text().splitlines():
        command = line.strip().removeprefix("| ")
        if command.startswith('jq -e --arg sha "$sha"'):
            return command
    raise AssertionError("release workflow has no package source-commit check")


def write_tools(root: Path, tools: dict[str, str]) -> None:
    for name, source in tools.items():
        tool = root / name
        tool.write_text(source)
        tool.chmod(0o755)


class ReleaseHighlights(unittest.TestCase):
    def test_heading_and_last_bullet_survive_once(self) -> None:
        expected = "## Highlights ⭐️\n\n* **First**: retained.\n* **Last**: retained."
        for suffix in ["", "\n", "\n\n## Upgrade notes\nNot a highlight.\n"]:
            with self.subTest(suffix=suffix), tempfile.TemporaryDirectory() as directory:
                notes = Path(directory) / "notes.md"
                notes.write_text("# Release\n\n" + expected + suffix)
                result = subprocess.run(
                    ["bash", "-o", "pipefail", "-c", extraction_command()],
                    env={"PATH": os.defpath, "notes": str(notes)},
                    capture_output=True, text=True, check=True,
                )
                self.assertEqual(result.stdout.rstrip(), expected, result.stderr)

    def test_this_version_has_highlights(self) -> None:
        manifest = (ROOT / "Cargo.toml").read_text()
        version = manifest.split('\nversion = "', 1)[1].split('"', 1)[0]
        notes = ROOT / "docs/release-notes" / f"{version}.md"
        result = subprocess.run(
            ["bash", "-o", "pipefail", "-c", extraction_command()],
            env={"PATH": os.defpath, "notes": str(notes)},
            capture_output=True, text=True, check=True,
        )
        lines = result.stdout.strip().splitlines()
        self.assertEqual(lines[0], "## Highlights ⭐️")
        bullets = [line for line in lines[1:] if line]
        self.assertTrue(bullets)
        for bullet in bullets:
            self.assertRegex(bullet, r"^\* \*\*[^*]+\*\*: \S")


class RegistrySourceMetadata(unittest.TestCase):
    def test_source_commit_check_accepts_only_a_clean_matching_commit(self) -> None:
        expected_sha = "a" * 40
        for metadata, valid in [
            ({"git": {"sha1": expected_sha}, "path_in_vcs": ""}, True),
            ({"git": {"sha1": expected_sha, "dirty": True}}, False),
            ({"git": {"sha1": "b" * 40}}, False),
            ({"git": {"sha": expected_sha}}, False),
            ({"git": {}}, False),
        ]:
            with self.subTest(metadata=metadata):
                result = subprocess.run(
                    ["bash", "-o", "pipefail", "-c", vcs_check_command()],
                    env={"PATH": os.environ.get("PATH", os.defpath),
                         "sha": expected_sha},
                    input=json.dumps(metadata),
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(result.returncode == 0, valid, result.stderr)

    def run_package_step(self, checksum_override: str | None) -> subprocess.CompletedProcess[str]:
        expected_sha = "a" * 40
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            archive = root / "archive.crate"
            (root / f"{NAME}-0.0.0").mkdir()
            (root / f"{NAME}-0.0.0/.cargo_vcs_info.json").write_text(
                json.dumps({"git": {"sha1": expected_sha}})
            )
            subprocess.run(
                ["tar", "-czf", str(archive), f"{NAME}-0.0.0/.cargo_vcs_info.json"],
                cwd=root, check=True,
            )
            cksum = checksum_override or subprocess.check_output(
                ["sha256sum", str(archive)], text=True
            ).split()[0]
            write_tools(root, {
                "curl": (
                    "#!/bin/sh\n"
                    'case "$*" in\n'
                    f'  *--output*) cp "$TEST_ARCHIVE" "dist/{NAME}-0.0.0.crate" ;;\n'
                    f'  *) printf \'{{"version":{{"crate":"{NAME}","num":"0.0.0","checksum":"{cksum}"}}}}\' ;;\n'
                    "esac\n"
                ),
                "cargo": f'#!/bin/sh\nprintf "{{}}" > {NAME}-0.0.0.cdx.json\n',
                "git": f"#!/bin/sh\necho {expected_sha}\n",
            })
            return subprocess.run(
                ["bash", "-e", "-o", "pipefail", "-c", step_command("Package, SBOM and checksums")],
                cwd=root, capture_output=True, text=True, check=False,
                env={
                    "PATH": str(root) + os.pathsep + os.environ.get("PATH", os.defpath),
                    "VERSION": "0.0.0",
                    "TEST_ARCHIVE": str(archive),
                },
            )

    def test_package_sbom_and_checksums_step_executes(self) -> None:
        result = self.run_package_step(None)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"{NAME}-0.0.0.cdx.json", result.stdout)
        self.assertIn(f"{NAME}-0.0.0.crate", result.stdout)

    def test_package_step_refuses_a_registry_checksum_mismatch(self) -> None:
        result = self.run_package_step("0" * 64)
        self.assertNotEqual(result.returncode, 0)


class ReleaseProvenance(unittest.TestCase):
    """The attestation ships as release assets; every asset is checksummed."""

    def test_bundle_and_envelope_are_attached(self) -> None:
        workflow = WORKFLOW.read_text()
        self.assertIn("      - id: provenance\n"
                      "        uses: actions/attest-build-provenance@", workflow)
        envelope = {"payload": "e30=", "payloadType": "application/vnd.in-toto+json",
                    "signatures": [{"sig": "AA=="}]}
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp, "bundle.json")
            bundle.write_text(json.dumps({
                "mediaType": "application/vnd.dev.sigstore.bundle.v0.3+json",
                "verificationMaterial": {}, "dsseEnvelope": envelope}))
            Path(tmp, "dist").mkdir()
            subprocess.run(
                ["bash", "-euo", "pipefail", "-c", step_command("Attach the provenance")],
                cwd=tmp, check=True,
                env={**os.environ, "BUNDLE": str(bundle), "VERSION": "0.0.0"},
            )
            dist = Path(tmp, "dist")
            self.assertEqual((dist / f"{NAME}-0.0.0.sigstore.json").read_text(),
                             bundle.read_text())
            lines = (dist / f"{NAME}-0.0.0.intoto.jsonl").read_text().splitlines()
            self.assertEqual([json.loads(line) for line in lines], [envelope])

    def test_checksums_cover_every_asset(self) -> None:
        compose = WORKFLOW.read_text().split("      - name: Compose the release page\n", 1)[1]
        block = compose.split("echo '```text'\n", 1)[1].split("echo '```'\n", 1)[0]
        self.assertEqual(block.strip(), "(cd dist && sha256sum -- *)")

    def test_release_plz_does_not_make_its_own_release(self) -> None:
        config = (ROOT / "release-plz.toml").read_text()
        self.assertIn("\ngit_release_enable = false\n", config)


if __name__ == "__main__":
    unittest.main()

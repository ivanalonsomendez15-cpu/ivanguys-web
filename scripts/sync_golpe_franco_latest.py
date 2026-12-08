#!/usr/bin/env python3
"""Mirror only the newest complete canonical GOLPE FRANCO HTML to its own rolling release."""
from __future__ import annotations

import hashlib
import re
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from sync_golpe_franco_releases import REPO, HTML_NAME, releases, verified_github_asset

ALIAS = "golpe-franco-latest"
VERSION_TAG = re.compile(r"^golpe-franco-v([1-9]\d*)$")


def select_latest(items):
    candidates = []
    for release in items:
        match = VERSION_TAG.fullmatch(str(release.get("tag_name", "")))
        if not match or release.get("draft") or release.get("prerelease"):
            continue
        tag = release["tag_name"]
        expected_url = f"https://github.com/{REPO}/releases/download/{tag}/{HTML_NAME}"
        for asset in release.get("assets", []):
            if (asset.get("name") == HTML_NAME and verified_github_asset(asset)
                    and asset["browser_download_url"] == expected_url):
                candidates.append((int(match.group(1)), tag, asset))
    return max(candidates, key=lambda x: x[0], default=None)


def download_and_verify(asset, target):
    request = urllib.request.Request(asset["browser_download_url"],
                                     headers={"User-Agent": "Golpe-Franco-release-verifier"})
    digest = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(request, timeout=120) as response, target.open("wb") as file:
        while chunk := response.read(1024 * 1024):
            file.write(chunk)
            digest.update(chunk)
            size += len(chunk)
    value = digest.hexdigest()
    if size != asset["size"]:
        raise RuntimeError("Downloaded byte count differs from GitHub metadata")
    expected = asset.get("digest")
    if expected and expected.lower() != "sha256:" + value:
        raise RuntimeError("GitHub SHA-256 digest mismatch")
    with target.open("rb") as file:
        header = file.read(65536).lower()
    if b"<html" not in header and b"<!doctype html" not in header:
        raise RuntimeError("Asset does not appear to be an HTML document")
    if size < 1_000_000:
        raise RuntimeError("Asset too small for this game's current complete editions; refusing potential patch")
    return value


def gh(*args):
    subprocess.run(["gh", *args, "--repo", REPO], check=True)


def main():
    items = releases()
    selected = select_latest(items)
    if selected is None:
        print("No complete canonical public HTML. Nothing published or mirrored.")
        return
    version, tag, asset = selected
    rolling = next((r for r in items if r.get("tag_name") == ALIAS), None)
    if rolling and (rolling.get("draft") or rolling.get("prerelease")):
        raise RuntimeError("Rolling release exists in draft/prerelease state; refusing to alter it automatically")
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / HTML_NAME
        sha = download_and_verify(asset, source)
        notes = (f"Permanent download for GOLPE FRANCO NEXT only.\n\n"
                 f"Canonical version: V{version} ({tag}).\n"
                 f"Bytes: {asset['size']}\nSHA-256: {sha}\n"
                 f"Canonical release: https://github.com/{REPO}/releases/tag/{tag}\n")
        old = next((a for a in (rolling or {}).get("assets", [])
                    if a.get("name") == HTML_NAME and a.get("state") == "uploaded"), None)
        if old is not None and not verified_github_asset(old):
            raise RuntimeError("Unexpected rolling asset metadata")
        if old is not None and old.get("size") == asset["size"]:
            old_sha = download_and_verify(old, Path(work) / "old.html")
            if old_sha == sha:
                if notes != (rolling.get("body") or ""):
                    gh("release", "edit", ALIAS, "--notes", notes, "--latest=false")
                print(f"Rolling download already verified: V{version}, SHA-256 {sha}")
                return
        if rolling is None:
            gh("release", "create", ALIAS, str(source), "--target", "main",
               "--title", "GOLPE FRANCO NEXT - descarga permanente",
               "--notes", notes, "--latest=false")
        else:
            gh("release", "upload", ALIAS, str(source), "--clobber")
            gh("release", "edit", ALIAS, "--notes", notes, "--latest=false")
        updated = next((r for r in releases() if r.get("tag_name") == ALIAS
                        and not r.get("draft") and not r.get("prerelease")), None)
        mirrored = next((a for a in (updated or {}).get("assets", [])
                         if a.get("name") == HTML_NAME and verified_github_asset(a)), None)
        if mirrored is None:
            raise RuntimeError("Rolling release asset not found after upload")
        if download_and_verify(mirrored, Path(work) / "verified.html") != sha:
            raise RuntimeError("Rolling download differs from canonical release")
        print(f"Rolling download verified: V{version}, {asset['size']} bytes, SHA-256 {sha}")


if __name__ == "__main__":
    main()

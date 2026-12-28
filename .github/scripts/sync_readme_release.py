#!/usr/bin/env python3

import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path


API_VERSION = "2022-11-28"


def api_request(url, token, accept="application/vnd.github+json"):
    headers = {
        "Accept": accept,
        "User-Agent": "velix-readme-sync",
        "X-GitHub-Api-Version": API_VERSION,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:400]
        raise RuntimeError(f"GitHub API {exc.code} for {url}: {detail}") from exc


def latest_release(repo, token):
    payload = api_request(
        f"https://api.github.com/repos/{repo}/releases/latest", token
    )
    return json.loads(payload.decode("utf-8"))


def resolve_checksum(release, asset, token):
    digest = str(asset.get("digest") or "")
    if digest.startswith("sha256:"):
        return digest.split(":", 1)[1].lower()

    assets = release.get("assets") or []
    checksum_asset = next(
        (
            item
            for item in assets
            if item.get("name") in (f"{asset['name']}.sha256", "sha256sums")
        ),
        None,
    )
    if not checksum_asset:
        raise RuntimeError(f"no SHA-256 available for {asset.get('name')}")

    raw = api_request(
        checksum_asset["url"], token, accept="application/octet-stream"
    ).decode("utf-8", "replace")
    match = re.search(r"\b([0-9a-fA-F]{64})\b", raw)
    if not match:
        raise RuntimeError(f"invalid checksum asset {checksum_asset.get('name')}")
    return match.group(1).lower()


def required_sub(pattern, replacement, text, description, count=0, flags=0):
    updated, replacements = re.subn(
        pattern, replacement, text, count=count, flags=flags
    )
    if replacements == 0:
        raise RuntimeError(f"README format changed: could not update {description}")
    return updated


def render_files(readme, svg, repo, tag, asset_name, size, sha256):
    svg_updated, changed = re.subn(
        r"(<text\b[^>]*>)\s*下载\s+[^<]+(</text>)",
        lambda match: f"{match.group(1)}下载 {tag}{match.group(2)}",
        svg,
        count=1,
    )
    if changed != 1:
        raise RuntimeError("button SVG format changed: download label not found")

    svg_hash = hashlib.sha256(svg_updated.encode("utf-8")).hexdigest()[:8]
    size_mib = f"{size / (1024 * 1024):.1f} MiB"
    repo_url = re.escape(f"https://github.com/{repo}")

    readme_updated = required_sub(
        re.escape(f"https://github.com/{repo}")
        + r"/releases/(?:latest/download|download/[^/\"\s<]+)/[^\"\s<]+\.itb",
        lambda match: f"https://github.com/{repo}/releases/download/{tag}/{asset_name}",
        readme,
        "download asset link",
    )
    readme_updated = required_sub(
        re.escape(f"https://github.com/{repo}") + r"/releases/tag/[^\"\s<]+",
        lambda match: f"https://github.com/{repo}/releases/tag/{tag}",
        readme_updated,
        "release tag link",
    )
    readme_updated = required_sub(
        r'alt="下载 [^"]*"',
        lambda match: f'alt="下载 {tag}"',
        readme_updated,
        "download button alt text",
    )
    readme_updated = required_sub(
        r'src="assets/readme/btn-download\.svg(?:\?[^"]*)?"',
        lambda match: (
            f'src="assets/readme/btn-download.svg?v={tag}-{svg_hash}"'
        ),
        readme_updated,
        "download button image source",
    )
    readme_updated = required_sub(
        r"(<sub>\s*)([^<\s&]+)(\s*(?:&nbsp;)?·(?:&nbsp;)?\s*XR1710G 整包"
        r"\s*(?:&nbsp;)?·(?:&nbsp;)?\s*)([0-9.]+\s*MiB)([^<]*</sub>)",
        lambda match: (
            f"{match.group(1)}{tag}{match.group(3)}{size_mib}{match.group(5)}"
        ),
        readme_updated,
        "latest version summary",
        count=1,
    )
    readme_updated = required_sub(
        r"(\*\*文件\*\*\s*`)[^`]+(`)",
        lambda match: f"{match.group(1)}{asset_name}{match.group(2)}",
        readme_updated,
        "firmware file name",
        count=1,
    )
    readme_updated = required_sub(
        r"(\*\*文件\*\*\s*`[^`]+`\s*[（(])[0-9,]+\s*B([）)])",
        lambda match: f"{match.group(1)}{size:,} B{match.group(2)}",
        readme_updated,
        "firmware byte size",
        count=1,
    )
    readme_updated = required_sub(
        r"(\*\*SHA[^\n]*\*\*\s*\n\s*```text\s*\n)([0-9a-fA-F]{64})(\s*\n```)",
        lambda match: f"{match.group(1)}{sha256}{match.group(3)}",
        readme_updated,
        "SHA-256 checksum",
        count=1,
    )
    readme_updated = re.sub(
        r"再升级到 v[0-9A-Za-z._-]+",
        lambda match: f"再升级到 {tag}",
        readme_updated,
    )

    return readme_updated, svg_updated


def sync(root, repo, token):
    release = latest_release(repo, token)
    tag = str(release.get("tag_name") or "").strip()
    if not tag:
        raise RuntimeError("latest release has no tag_name")

    assets = release.get("assets") or []
    asset = next(
        (
            item
            for item in assets
            if item.get("name", "").lower().endswith(".itb")
            and "xr1710g-velix-" in item.get("name", "").lower()
        ),
        None,
    )
    if not asset:
        raise RuntimeError(f"latest release {tag} has no XR1710G .itb asset")

    asset_name = asset["name"]
    size = int(asset.get("size") or 0)
    if size <= 0:
        raise RuntimeError(f"invalid firmware size for {asset_name}")
    sha256 = resolve_checksum(release, asset, token)

    readme_path = root / "README.md"
    svg_path = root / "assets/readme/btn-download.svg"
    readme = readme_path.read_text(encoding="utf-8")
    svg = svg_path.read_text(encoding="utf-8")

    readme_updated, svg_updated = render_files(
        readme, svg, repo, tag, asset_name, size, sha256
    )

    if readme_updated != readme:
        readme_path.write_text(readme_updated, encoding="utf-8")
    if svg_updated != svg:
        svg_path.write_text(svg_updated, encoding="utf-8")

    print(f"latest={tag} asset={asset_name} size={size} sha256={sha256}")
    print(f"readme_changed={readme_updated != readme} svg_changed={svg_updated != svg}")


def main():
    root = Path(os.environ.get("SYNC_ROOT", ".")).resolve()
    repo = os.environ.get("GITHUB_REPOSITORY", "bitefor/velix")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
    if not token:
        raise RuntimeError("GH_TOKEN or GITHUB_TOKEN is required")
    sync(root, repo, token)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"sync failed: {exc}", file=sys.stderr)
        sys.exit(1)

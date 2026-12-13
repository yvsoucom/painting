"""Download catalogued Met Open Access images and write a checksum manifest.

This script never edits the curated source manifest. It writes an acquired copy
that records local paths, byte counts, media types, and SHA-256 checksums.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

MAX_IMAGE_BYTES = 50 * 1024 * 1024
ALLOWED_HOST = "collectionapi.metmuseum.org"
ALLOWED_PREFIX = "/api/collection/v1/iiif/"


def _safe_image_extension(content_type: str, data: bytes) -> str:
    media_type = content_type.split(";", 1)[0].strip().lower()
    signatures = {
        "image/jpeg": (b"\xff\xd8\xff", ".jpg"),
        "image/png": (b"\x89PNG\r\n\x1a\n", ".png"),
        "image/webp": (b"RIFF", ".webp"),
    }
    if media_type not in signatures:
        raise ValueError(f"unsupported image media type: {media_type or 'missing'}")
    signature, extension = signatures[media_type]
    if not data.startswith(signature):
        raise ValueError(f"image bytes do not match declared media type {media_type}")
    if media_type == "image/webp" and data[8:12] != b"WEBP":
        raise ValueError("invalid WEBP signature")
    return extension


def _validate_image_uri(uri: str) -> None:
    parsed = urllib.parse.urlparse(uri)
    if parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST:
        raise ValueError(f"image URI must use https://{ALLOWED_HOST}")
    if not parsed.path.startswith(ALLOWED_PREFIX) or not parsed.path.endswith("/main-image"):
        raise ValueError("image URI is not a recognized Met IIIF main-image endpoint")


def download_reference_images(
    manifest: dict[str, Any],
    download_dir: Path,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Download each reference image and return a copy with integrity metadata."""
    if not isinstance(manifest, dict) or not isinstance(manifest.get("items"), list):
        raise ValueError("manifest must contain an items array")
    open_url = opener or urllib.request.urlopen
    result = json.loads(json.dumps(manifest))
    download_dir = Path(download_dir)
    download_dir.mkdir(parents=True, exist_ok=True)

    for item in result["items"]:
        if not isinstance(item, dict):
            raise ValueError("each manifest item must be an object")
        reference_id = item.get("id")
        uri = item.get("image_uri")
        if not isinstance(reference_id, str) or not re.fullmatch(r"[a-z0-9-]+", reference_id):
            raise ValueError("reference item has an unsafe or missing id")
        if not isinstance(uri, str):
            raise ValueError(f"{reference_id}: missing image_uri")
        _validate_image_uri(uri)

        request = urllib.request.Request(uri, headers={"User-Agent": "yvsoucom-painting-research/0.1"})
        with open_url(request, timeout=30) as response:
            content_type = response.headers.get("Content-Type", "")
            data = response.read(MAX_IMAGE_BYTES + 1)
        if len(data) > MAX_IMAGE_BYTES:
            raise ValueError(f"{reference_id}: image exceeds {MAX_IMAGE_BYTES} bytes")
        extension = _safe_image_extension(content_type, data)
        digest = hashlib.sha256(data).hexdigest()
        filename = reference_id + extension
        target = download_dir / filename
        temporary = target.with_suffix(target.suffix + ".part")
        temporary.write_bytes(data)
        os.replace(temporary, target)

        item["image_downloaded"] = True
        item["local_path"] = target.as_posix()
        item["sha256"] = digest
        item["byte_size"] = len(data)
        item["media_type"] = content_type.split(";", 1)[0].strip().lower()
        item["annotation_status"] = item.get("annotation_status", "metadata_only")
        item["evaluation_split"] = item.get("evaluation_split", "unassigned")

    result["acquisition"] = {
        "method": "scripts/acquire_met_references.py",
        "integrity": "SHA-256 of downloaded response bytes",
        "images_downloaded": len(result["items"]),
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("knowledge/reference-set-v0.1.json"))
    parser.add_argument("--download-dir", type=Path, default=Path("data/reference_images"))
    parser.add_argument("--output-manifest", type=Path, default=Path("knowledge/reference-set-v0.1.acquired.json"))
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    acquired = download_reference_images(manifest, args.download_dir)
    args.output_manifest.parent.mkdir(parents=True, exist_ok=True)
    args.output_manifest.write_text(json.dumps(acquired, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Downloaded {len(acquired['items'])} images; manifest: {args.output_manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

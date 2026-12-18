#!/usr/bin/env python3
"""Optimize offline guide images and update local references."""

from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent / "static" / "guide"
ASSETS = ROOT / "wiki" / "assets" / "images"

MAX_SIZE = (1600, 1600)
QUALITY = 85


def optimize_images():
    mapping = {}
    originals = []
    before = 0
    after = 0

    for src in sorted(ASSETS.rglob("*")):
        if not src.is_file():
            continue

        if src.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue

        dst = src.with_suffix(".webp")

        if dst.exists():
            raise RuntimeError(f"Destination already exists: {dst}")

        with Image.open(src) as original:
            im = ImageOps.exif_transpose(original)

            if im.mode not in ("RGB", "RGBA"):
                im = im.convert(
                    "RGBA" if "transparency" in im.info else "RGB"
                )

            im.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)
            im.info.clear()

            im.save(
                dst,
                format="WEBP",
                quality=QUALITY,
                method=6,
                lossless=src.suffix.lower() == ".png",
            )

        with Image.open(dst) as check:
            check.verify()

        old_size = src.stat().st_size
        new_size = dst.stat().st_size

        before += old_size
        after += new_size

        old = src.relative_to(ROOT).as_posix()
        new = dst.relative_to(ROOT).as_posix()

        mapping[old] = new
        mapping[old.removeprefix("wiki/")] = (
            new.removeprefix("wiki/")
        )

        if src.parent.name == "features":
            mapping[src.name] = dst.name

        originals.append(src)

        print(
            f"{src.name}: "
            f"{old_size / 1024:.0f} KB -> "
            f"{new_size / 1024:.0f} KB"
        )

    # Update references in guide JSON, HTML, JS and CSS.
    for path in ROOT.rglob("*"):
        if path.suffix.lower() not in {
            ".json", ".html", ".js", ".css"
        }:
            continue

        original = path.read_text(encoding="utf-8")
        updated = original

        for old, new in sorted(
            mapping.items(),
            key=lambda pair: len(pair[0]),
            reverse=True,
        ):
            updated = updated.replace(old, new)

        if updated != original:
            path.write_text(updated, encoding="utf-8")
            print(f"Updated references: {path.relative_to(ROOT)}")

    # Remove originals only after conversion and reference updates.
    for src in originals:
        src.unlink()

    print()
    print(f"Converted: {len(originals)} images")
    print(f"Original:  {before / 1048576:.2f} MiB")
    print(f"Optimized: {after / 1048576:.2f} MiB")

    if before:
        print(f"Reduction: {100 * (1 - after / before):.1f}%")


if __name__ == "__main__":
    optimize_images()

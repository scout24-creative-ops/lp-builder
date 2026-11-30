#!/usr/bin/env python3
"""Offline WebP export for newly generated landing-page photography."""

import argparse
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps, features

HERO_SPLIT = {"standard": (1200, 675), "hires": (2400, 1350)}


def export(
    source: Path, output: Path, hero_split: str | None, ratio: tuple[int, int] | None = None
) -> tuple[int, int]:
    if output.suffix.lower() != ".webp":
        raise ValueError("Output must have a .webp extension.")
    if output.exists():
        raise ValueError("Output already exists; choose a new path.")
    if not features.check("webp"):
        raise ValueError("Pillow has no WebP support.")
    with Image.open(source) as original:
        if getattr(original, "n_frames", 1) != 1:
            raise ValueError("Expected a single-frame photo.")
        photo = ImageOps.exif_transpose(original)
        icc = photo.info.get("icc_profile")
        size = HERO_SPLIT[hero_split] if hero_split else photo.size
        width, height = photo.size
        expected = (16, 9) if hero_split else ratio
        if expected:
            x, y = expected
            if abs(x * height - y * width) > x:
                raise ValueError(
                    f"Source is not {x}:{y} within one pixel of rounding; do not crop."
                )
        if hero_split:
            if width < size[0] or height < size[1]:
                raise ValueError("Source is too small for the requested size; do not upscale.")
        photo = photo.convert("RGBA" if "A" in photo.getbands() else "RGB")
        if photo.size != size:
            photo = photo.resize(size, Image.Resampling.LANCZOS)
        data = BytesIO()
        options = {"icc_profile": icc} if icc else {}
        photo.save(data, "WEBP", quality=85, method=6, **options)
    data.seek(0)
    with Image.open(data) as result:
        if result.format != "WEBP" or result.size != size:
            raise ValueError("Output failed format and dimension verification.")
        result.load()
    with output.open("xb") as handle:
        handle.write(data.getbuffer())
    return size


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    formats = parser.add_mutually_exclusive_group()
    formats.add_argument("--hero-split", choices=HERO_SPLIT)
    formats.add_argument("--ratio", choices=("4:3", "16:9"))
    args = parser.parse_args()
    try:
        ratio = tuple(map(int, args.ratio.split(":"))) if args.ratio else None
        width, height = export(args.source, args.output, args.hero_split, ratio)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"WebP export failed: {exc}\n")
    print(f"WebP verified: {width} x {height}, {args.output.stat().st_size} bytes")


if __name__ == "__main__":
    main()

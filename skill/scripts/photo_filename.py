#!/usr/bin/env python3
"""Build a portable filename for a generated Content Factory photo."""
import argparse
import re
import unicodedata

EXTENSIONS = {"email": "jpg", "lp": "webp"}
GERMAN = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"})


def slug(value: str, label: str) -> str:
    text = unicodedata.normalize("NFC", value).lower().translate(GERMAN)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    result = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    if not result:
        raise ValueError(f"{label} needs a usable Latin-letter or numeric value.")
    return result


def filename(channel: str, product: str, module: str, motif: str, slot: int | None) -> str:
    parts = [channel, slug(product, "Product"), slug(module, "Module")]
    if slot is not None:
        if slot < 1:
            raise ValueError("Slot must be a positive integer.")
        parts.append(f"{slot:02}")
    parts.append(slug(motif, "Motif"))
    return "-".join(parts) + "." + EXTENSIONS[channel]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("channel", choices=EXTENSIONS)
    parser.add_argument("product")
    parser.add_argument("module")
    parser.add_argument("motif")
    parser.add_argument("--slot", type=int)
    args = parser.parse_args()
    try:
        print(filename(args.channel, args.product, args.module, args.motif, args.slot))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Kitchen Perfumery: Libre-inspired recipe (<= 800 characters).

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (else /output)
and prints it. The recipe mirrors Libre's public note pyramid: lavender
and citrus on top, orange blossom and jasmine in the heart, musk,
vanilla, cedar and ambergris accord in the base, at 20% strength.
"""
import os

TEXT = "Libre-inspired perfume, one 30g bottle at 20% strength\nOn a 0.1g scale, base first into a glass beaker: 0.8g musk, 0.6g vanilla absolute, 0.5g cedarwood oil, 0.3g ambergris accord; heart: 1.2g lavender oil, 0.8g orange blossom absolute, 0.6g jasmine absolute; top: 0.6g mandarin oil, 0.4g petitgrain oil, 0.2g blackcurrant bud absolute. Scent = 6.0g. Lavender leads, citrus sparkles, musk-vanilla warms.\nWarm sticky absolutes in warm water, stir, add 24.0g perfumer's alcohol (190-proof ethanol), stir till clear, funnel into an amber spray bottle and label it.\nMacerate 2 weeks in the dark, shaking daily, then rest 1 week.\nSafety: patch-test one spray inside the elbow and wait 24-48h; skip it if it itches or burns. Never wear undiluted oils; keep from flames, eyes and children."
LIMIT = 800


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = TEXT + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    assert len(TEXT) <= LIMIT, len(TEXT)
    assert "\n\n" not in TEXT  # compact single-spaced recipe lines
    print(TEXT)


if __name__ == "__main__":
    main()

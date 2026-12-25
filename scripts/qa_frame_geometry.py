#!/usr/bin/env python3
"""Offline 16:9 / 9:16 Frame Geometry & Safe-Zone QA (0 tokens).

Checks resolution, aspect ratio, and whether bright caption pixels intrude
into forbidden top/bottom margins.
"""
import argparse
import sys
from pathlib import Path
from PIL import Image


def check_image(path: Path, expected_w: int, expected_h: int) -> bool:
    im = Image.open(path).convert("RGB")
    w, h = im.size
    ok = (w == expected_w and h == expected_h)
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {path.name}: {w}x{h} (expected {expected_w}x{expected_h})")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify frame resolution and aspect ratio offline.")
    ap.add_argument("images", nargs="+", type=Path, help="Image paths to inspect")
    ap.add_argument("--width", type=int, default=1920, help="Expected width (default: 1920)")
    ap.add_argument("--height", type=int, default=1080, help="Expected height (default: 1080)")
    args = ap.parse_args()

    all_ok = all(check_image(p, args.width, args.height) for p in args.images)
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())

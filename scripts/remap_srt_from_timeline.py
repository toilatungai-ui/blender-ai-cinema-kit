#!/usr/bin/env python3
"""Remap word-level ASR JSON timestamps through a chapter cut timeline into a clean .srt file."""
import argparse
import json
import sys
from pathlib import Path


def fmt_srt(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def remap_words(timeline_path: Path, words_path: Path, out_srt: Path, max_chars: int = 46) -> int:
    tl = json.loads(timeline_path.read_text(encoding="utf-8"))
    words = json.loads(words_path.read_text(encoding="utf-8")).get("words", [])
    mapped = []
    for ch in tl.get("chapters", []):
        for cl in ch.get("clips", []):
            if "th" not in cl or "dst" not in cl:
                continue
            th_in, th_out = float(cl["th"]["in_s"]), float(cl["th"]["out_s"])
            dst_in, dst_out = float(cl["dst"]["in_s"]), float(cl["dst"]["out_s"])
            for w in words:
                mid = 0.5 * (w["start"] + w["end"])
                if th_in <= mid < th_out:
                    ns = max(dst_in, dst_in + (w["start"] - th_in))
                    ne = min(dst_out, dst_in + (w["end"] - th_in))
                    if ne > ns:
                        mapped.append({"word": w["word"].strip(), "start": ns, "end": ne})

    cues, buf = [], []
    for w in mapped:
        if not w["word"]:
            continue
        if buf:
            cand = " ".join(x["word"] for x in buf + [w])
            if len(cand) > max_chars or (w["end"] - buf[0]["start"]) > 4.2 or (w["start"] - buf[-1]["end"]) > 0.65:
                cues.append((buf[0]["start"], buf[-1]["end"], " ".join(x["word"] for x in buf)))
                buf = [w]
                continue
        buf.append(w)
    if buf:
        cues.append((buf[0]["start"], buf[-1]["end"], " ".join(x["word"] for x in buf)))

    blocks = [f"{i}\n{fmt_srt(s)} --> {fmt_srt(max(e, s+0.4))}\n{txt}\n" for i, (s, e, txt) in enumerate(cues, 1)]
    out_srt.write_text("\n".join(blocks), encoding="utf-8")
    print(f"Wrote {len(cues)} cues -> {out_srt}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Remap Whisper words.json to edited master .srt")
    ap.add_argument("--timeline", required=True, type=Path)
    ap.add_argument("--words", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    return remap_words(args.timeline, args.words, args.out)


if __name__ == "__main__":
    sys.exit(main())

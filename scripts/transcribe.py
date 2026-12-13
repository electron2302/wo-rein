#!/usr/bin/env python3
"""Transkribiert Marktgeflüster-Episoden mit faster-whisper.

Verbrauch: marktgefluester/*/episode.mp3 -> transcripts/*.txt
Überspringt Episoden, deren Transkript schon existiert.
"""
import os
import sys
from pathlib import Path

from faster_whisper import WhisperModel

AUDIO_DIR = Path.cwd() / "marktgefluester"
OUT_DIR = Path.cwd() / "transcripts"
MODEL_SIZE = sys.argv[1] if len(sys.argv) > 1 else "medium"


def claim(out: Path) -> bool:
    """Atomisches Lockfile: verhindert, dass zwei Worker dieselbe Episode ziehen."""
    try:
        fd = os.open(str(out.with_suffix(".lock")), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
        return True
    except FileExistsError:
        return False


def main():
    OUT_DIR.mkdir(exist_ok=True)
    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8", cpu_threads=4)
    episodes = sorted(AUDIO_DIR.glob("*/episode.mp3"))
    total = len(episodes)
    print(f"{total} Episoden, Modell {MODEL_SIZE}", flush=True)

    for i, mp3 in enumerate(episodes, 1):
        out = OUT_DIR / (mp3.parent.name + ".txt")
        if out.exists() or not claim(out):
            continue
        try:
            segments, info = model.transcribe(
                str(mp3), language="de", beam_size=1, vad_filter=True,
            )
            print(f"[{i}/{total}] {mp3.parent.name} …", flush=True)
            with open(out, "w") as f:
                for seg in segments:
                    f.write(f"[{seg.start:7.1f}] {seg.text.lstrip()}\n")
            print(f"  ok ({info.duration/60:.0f} min Audio)", flush=True)
        finally:
            out.with_suffix(".lock").unlink(missing_ok=True)

    print("fertig", flush=True)


if __name__ == "__main__":
    main()

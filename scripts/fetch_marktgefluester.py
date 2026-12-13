#!/usr/bin/env python3
"""Lädt alle Marktgeflüster-Episoden aus dem Megaphone-Feed herunter.

Je Episode ein eigener Unterordner: <Nr>_<Datum>_<Titel>/episode.mp3
Läuft fortsetzbar: vorhandene episode.mp3-Dateien werden übersprungen.
"""
import html
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from xml.etree import ElementTree

FEED_URL = "https://feeds.megaphone.fm/FGH8365603623"
DEST = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd() / "marktgefluester"

NS = {"itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd"}


def get_feed() -> bytes:
    r = subprocess.run(
        ["curl", "-sL", "--max-time", "120", FEED_URL],
        check=True, capture_output=True,
    )
    return r.stdout


def parse_items(xml_bytes: bytes):
    root = ElementTree.fromstring(xml_bytes)
    channel = root.find("channel")
    for item in channel.iter("item"):
        title = item.findtext("title") or "ohnetitel"
        pub = item.findtext("pubDate") or ""
        enc = item.find("enclosure")
        if enc is None or not enc.get("url"):
            continue
        url = enc.get("url")
        date = ""
        for fmt in ("%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y"):
            try:
                date = datetime.strptime(pub, fmt).strftime("%Y-%m-%d")
                break
            except ValueError:
                pass
        m = re.search(r"#(\d+)", title)
        num = int(m.group(1)) if m else None
        yield title, date, url, num


def slugify(text: str, maxlen: int = 40) -> str:
    text = html.unescape(text)
    text = re.sub(r"\s*\(\s*#\d+\s*\)\s*", " ", text)  # Folge-Nummer raus
    text = re.sub(r"[^\w\s.-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[_\s]+", "_", text).strip("._-")
    return text[:maxlen].rstrip("._-") or "titel"


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    items = list(parse_items(get_feed()))
    total = len(items)
    print(f"{total} Episoden im Feed", flush=True)

    for i, (title, date, url, num) in enumerate(items, 1):
        num_part = f"{num:03d}" if num is not None else f"X{i:03d}"
        folder = DEST / f"{num_part}_{date}_{slugify(title)}"
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / "episode.mp3"
        if target.exists() and target.stat().st_size > 0:
            print(f"[{i}/{total}] übersprungen (vorhanden): {folder.name}", flush=True)
            continue
        print(f"[{i}/{total}] {folder.name} …", flush=True)
        r = subprocess.run(["curl", "-fsL", "--retry", "3", "--max-time", "1800", url, "-o", str(target)])
        if r.returncode != 0:
            print(f"  FEHLER (exit {r.returncode}) bei {url}", flush=True)
            target.unlink(missing_ok=True)
        else:
            mb = target.stat().st_size / 1e6
            print(f"  ok ({mb:.0f} MB)", flush=True)

    print("fertig", flush=True)


if __name__ == "__main__":
    main()

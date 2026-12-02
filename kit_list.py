"""Run this after adding or replacing sounds in drumnbasskit (double-click kit_list.bat).
It counts the numbered samples of each drum and writes drumnbasskit/index.json, which the page reads."""
import json
from pathlib import Path

KIT = Path(__file__).resolve().parent / "drumnbasskit"
FILES = {"K": ("kicks", "kick"), "S": ("snares & claps", "snare"), "L": ("snares & claps", "clap"), "C": ("hi hats", "hat"),
         "O": ("hi hats", "open hat"), "P": ("percs", "perc"), "Q": ("percs", "perc")}

counts = {}
for drum, (folder, stem) in FILES.items():
    n = 0
    while (KIT / folder / f"{stem} {n + 1}.wav").is_file():
        n += 1
    counts[drum] = n
(KIT / "index.json").write_text(json.dumps({"files": FILES, "counts": counts}, indent=1), encoding="utf-8")
print("drumnbasskit/index.json updated:", counts)

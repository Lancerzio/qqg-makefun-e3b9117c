from pathlib import Path

note = "Known issue: Deleting polar ice does not free space; the Trash is mounted at sea level."
Path("/output/entry.txt").write_text(note, encoding="utf-8")

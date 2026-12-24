"""Print what gets extracted from each sample (uses the AI if a key is set)."""
import os
from datetime import date
from pathlib import Path
import app

extract = app.ai_extract if os.getenv("GROQ_API_KEY") else app.basic_extract
for f in sorted(Path("samples").glob("*.txt")):
    notes = f.read_text(encoding="utf-8")
    print(f"\n== {f.name}")
    for a in app.clean(extract(notes, date(2026, 12, 21)), notes)[1]:
        print(f"- {a['task']} | {a['owner']} | {a['due']}")

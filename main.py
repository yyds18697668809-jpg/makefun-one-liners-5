"""The One-Sentence Office Joke-Off entry."""

import pathlib

ENTRY = """The office printer jammed 12 times before lunch, so I filed a ticket, and IT sent back a PDF called 'How to Unjam the Printer' that I can't print."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

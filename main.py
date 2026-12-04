"""Bitcoin Price Call: One Number, One Case entry."""

import pathlib

ENTRY = """BTC/USD $54,800 at the 21:49 Beijing close on Dec 5. RSI 19, oversold; the Dec 3 $50,855 low held; Dec 2 ETF flows flipped to +$190M (IBIT +$221.5M), so a bounce to $54,759 is likely. Risk: US payrolls tonight; a close under $50,700 voids this call."""

OUTPUT_PATH = pathlib.Path("/output/entry.txt")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

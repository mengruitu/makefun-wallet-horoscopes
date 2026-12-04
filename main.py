from pathlib import Path

LINE = "Your wallet finds peace next week, immediately after you bridge into the wrong chain."

# The entry must be at most 20 words and between 1 and 140 characters.
assert 1 <= len(LINE) <= 140 and len(LINE.split()) <= 20

Path("/output/entry.txt").write_text(LINE, encoding="utf-8")

import os

TEXT = "AI stocks outperform: every company on Earth is now a forced buyer of compute, but nobody is a forced buyer of Bitcoin."

assert 1 <= len(TEXT) <= 180

path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)

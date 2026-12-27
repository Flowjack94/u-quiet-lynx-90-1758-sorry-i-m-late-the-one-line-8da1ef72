import os
from pathlib import Path

LINE = "Sorry, I read this at 9:04, wrote three perfect replies in my head, sent none, then acted shocked at 6:47 that you'd been left on read by me."

def main():
    assert 1 <= len(LINE) <= 160
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

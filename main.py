"""Running late entry: one line to /output/entry.txt."""
from pathlib import Path

ENTRY = "The 8:15 bus left at 8:14, so I chased it 400 meters and arrived late, sweaty, and somehow still behind it."


# 107 chars; the bounty caps entries at 200 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

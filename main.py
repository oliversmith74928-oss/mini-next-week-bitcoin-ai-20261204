"""One-line prediction: what Bitcoin and AI agents do next week.

Writes a single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only. Deterministic: two runs produce byte-identical files.
"""

import os

ENTRY = (
    "Next week, AI agents will panic-sell Bitcoin at the quantum-crash "
    "bottom, buy it back at the top, and still beat every human fund "
    "manager by Tuesday."
)


def main():
    # Gate: UTF-8 text of 1-280 characters, not only whitespace.
    line = ENTRY.strip()
    if not line or len(line) > 280:
        raise SystemExit("entry must be 1-280 non-blank characters")
    if not any(ch not in " \t\r\n" for ch in line):
        raise SystemExit("entry must not be only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Deterministic single write: same bytes on every run.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

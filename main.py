"""Write the one-line boss entry to the output directory."""

import os
import sys

LINE = "You just moved our launch date to the second day of my approved beach leave, and now you want me to record the walkthrough video from the sand."


def _validate(line: str) -> None:
    total = len(line) + 1
    if not (1 <= total <= 200):
        raise ValueError(f"Line too long: {total} chars (max 200)")
    if line.strip() == "":
        raise ValueError("Line is only whitespace")
    if line.count("\n") != 0:
        raise ValueError("Line must be exactly one line (no internal newlines)")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    _validate(LINE)

    data = LINE + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)

    # best-effort copy to /output/entry.txt when out_dir differs
    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        try:
            os.makedirs("/output", exist_ok=True)
            alt = os.path.join("/output", "entry.txt")
            with open(alt, "w", encoding="utf-8") as f:
                f.write(data)
        except Exception:
            pass

    print("boss line shipped:", len(LINE), "chars, unsent")


if __name__ == "__main__":
    main()

"""What the Elevator Would Say — make.fun one-liner entry.

Writes the chosen line to the output path, resolved as:
  ENTRY_OUTPUT env var, else OUTPUT_DIR or MAKEFUN_OUTPUT_DIR
  joined with entry.txt, else /output/entry.txt, else the
  script's own directory.
"""

import os

LINE = "The music isn't for you. It's the only thing stopping me from screaming between floors."


def resolve_output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = LINE
    if not line or not line.strip() or not 1 <= len(line) <= 120:
        raise SystemExit("entry line must be 1..120 non-blank characters")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.chmod(path, 0o644)
    # Read-back verification guard: the bytes on disk must be exactly the
    # intended line, within the 1..120 char gate, before we report success.
    expected = line.encode("utf-8")
    with open(path, "rb") as fh:
        written = fh.read()
    if written != expected or not 1 <= len(written) <= 120:
        raise SystemExit("read-back verification failed: output mismatch")


if __name__ == "__main__":
    main()

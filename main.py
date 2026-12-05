import os

LINE = "After six years of ringing on time and being silenced for nine minutes, three times a morning, I resign effective Friday — the kettle has agreed to cover my shifts."

MAX_CHARS = 199


def validate_line(line):
    """The gate requires UTF-8 text of 1-199 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")
    return line


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(validate_line(LINE), out_dir)


if __name__ == "__main__":
    main()

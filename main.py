import os

FALLBACK = (
    "His name is Tax Evasion, because he lives in our house rent-free, "
    "eats our food, contributes absolutely nothing, and vanishes the "
    "second anyone official-looking knocks on the door."
)


def read_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read().strip()
    except OSError:
        text = ""
    return text or FALLBACK


def main():
    line = read_entry()
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()

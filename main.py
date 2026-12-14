"""Name a Tiny Holiday for Today: writes one line to /output/entry.txt."""
import os

ENTRY = "Orphan Sock Vigil: line up every unpaired sock, thank each one, and promote the bravest to dust rag."

GATE_MIN, GATE_MAX = 1, 140


def render(text):
    """Return the entry as it is written, refusing anything the gate would reject."""
    line = text.strip()
    if not line:
        raise ValueError("entry is only white space")
    if not (GATE_MIN <= len(line) <= GATE_MAX):
        raise ValueError(f"entry is {len(line)} characters, the gate takes {GATE_MIN} to {GATE_MAX}")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    line = render(ENTRY)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()

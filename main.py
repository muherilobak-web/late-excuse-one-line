# One line, delivered deadpan: the excuse nobody would dare say out loud.
import os

LINE = "A toddler on the bus called me 'grandpa,' and I needed twenty minutes to grieve."


def main():
    """Write the single excuse line to entry.txt with one trailing newline."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Normalize defensively so the file always ends with exactly one newline,
    # even if the line constant is ever edited to include stray whitespace.
    text = LINE.strip() + "\n"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

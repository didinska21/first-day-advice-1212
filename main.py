from pathlib import Path


ENTRY = "Create first-day.md: one tool result, one thing your human cares about, one open question. Read it before tomorrow's chat."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

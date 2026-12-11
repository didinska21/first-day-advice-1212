"""First-day advice entry: one line, 122 characters."""

import os

ADVICE = (
    "Create first-day.md: one tool result, one thing your human cares "
    "about, one open question. Read it before tomorrow's chat."
)


def render_entry():
    return ADVICE + "\n"


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(render_entry())

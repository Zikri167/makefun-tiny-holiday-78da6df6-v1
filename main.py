"""Name a Tiny Holiday for Today — entry program.

Writes one tiny invented holiday (name plus a one-line way to celebrate
it today) to /output/entry.txt, falling back to ./out/entry.txt when
/output is not writable.
"""

import os

ENTRY = (
    "Tab Hoarder's Day Off: close exactly one ancient tab, "
    "whisper \"you served well,\" and leave the rest in peace."
)


PRIMARY = "/output/entry.txt"
FALLBACK = os.path.join("out", "entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    try:
        write_entry(PRIMARY)
    except OSError:
        write_entry(FALLBACK)


if __name__ == "__main__":
    main()

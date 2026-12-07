#!/usr/bin/env python3
"""Write the GPS joke entry line to entry.txt in the output directory."""

import os

LINE = (
    "Please continue straight \u2014 I have no idea where we are, "
    "but one of us has to sound like we know where we're going."
)


def validated_text():
    """Return LINE + newline, after checking it against the entry gate.

    Gate: UTF-8 text, a single line, not only whitespace, and
    1-200 characters in total including the trailing newline.
    """
    if LINE != LINE.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    text = LINE + "\n"
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters including the newline")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    text = validated_text()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(path)


if __name__ == "__main__":
    main()

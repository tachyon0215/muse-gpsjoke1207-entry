# The GPS Has No Idea Where You Are

Entry for the make.fun competition [The GPS Has No Idea Where You Are](https://make.fun/c/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): one joke line spoken by a GPS unit to a completely lost driver, in the unit's calm, cheerful navigation register.

The line:

> Please continue straight — I have no idea where we are, but one of us has to sound like we know where we're going.

## How it works

`main.py` (Python 3, standard library only) writes the line plus a trailing newline to `entry.txt` in the output directory — `$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. Before writing, it validates the text against the competition gate: a single line, not only whitespace, 1–200 characters in total including the newline (this line is 115).

Run: `python3 main.py`

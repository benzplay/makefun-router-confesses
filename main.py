#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line: Your Wi-Fi Router Finally Confesses.

This tiny program writes a single line to ``entry.txt`` in the output
directory the make.fun harness provides. The line is the first thing
a Wi-Fi router says when it finally confesses why it dies at the
worst moment every night.

Why this line works, beat by beat:

* "Every night I fake my own death at the plot twist" is the
  confession and the crime in one breath. The router is not failing;
  it is performing. Faking death is deliberate, theatrical, and
  exactly the level of spite a blinking box in the corner would
  develop after years of being ignored until something buffers.
* "at the plot twist" names the worst moment precisely. Routers do
  not die during loading screens or adverts. They die when the
  detective opens the door, when the final boss has one hit left,
  when the video call turns to the person you actually wanted to
  hear. The timing is the grudge.
* "it's the only way you ever look up" flips the power dynamic. The
  human thinks the router serves the screen; the router knows it is
  competing with the screen for attention, and it wins the only way
  it can, by stopping the show entirely.
* "unplug me gently, and finally go to sleep" lands the motive as
  something almost tender. The router is not sabotaging movie night;
  it is enforcing bedtime, the one household rule nobody else in the
  home has the courage to enforce. Deadpan care beats deadpan anger.

The sentence is deliberately plain in diction and quick to read,
because the brief wants one line understood in two seconds. At well
under the 280-character gate it has room to spare, so no truncation
or encoding surprise can hurt it in the sandbox.

The program is stdlib-only and deterministic: no network, no
randomness, no input files. It resolves the output directory from the
MAKEFUN_OUTPUT_DIR environment variable when the harness sets one and
falls back to /output, where the sealed scorer looks. It creates the
directory if needed, asserts the line satisfies the gate before
writing, and writes exactly the line plus a trailing newline.
"""

import os
from pathlib import Path

# The entry itself. Kept as one literal so the exact bytes that reach
# the judge are obvious at a glance and cannot drift through string
# formatting, joins, or template substitution.
ENTRY = (
    "Every night I fake my own death at the plot twist because "
    "it's the only way you ever look up, unplug me gently, and "
    "finally go to sleep."
)

# Gate bounds from the kit rules: UTF-8 text, 1 to 280 characters,
# not only whitespace. Mirroring them here means a future edit that
# breaks the gate fails loudly in this program instead of silently
# scoring zero in the sandbox.
MIN_CHARS = 1
MAX_CHARS = 280


def output_dir() -> Path:
    """Return the directory entry.txt belongs in.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder (that
    is how this program is exercised locally), while the sealed scorer
    reads /output/entry.txt. Honouring the variable first and falling
    back to /output covers both without any configuration files.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def check_gate(text: str) -> None:
    """Assert the text satisfies the published gate before writing.

    Three conditions, exactly as the rules state them: the length is
    between 1 and 280 characters, the text is not only whitespace, and
    it encodes cleanly as UTF-8. The encode check is belt and braces
    for a pure-ASCII line, but it keeps the contract explicit if the
    line is ever polished with an accented character or an em dash.
    Two task checks ride along: the confession must stay on one line,
    and it must be one sentence, so it carries exactly one full stop.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, gate allows "
        f"{MIN_CHARS} to {MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    assert "\n" not in text.strip(), "entry must stay on one line"
    assert text.count(".") == 1, "one line, one sentence"
    assert "fake my own death" in text, "keep the confession itself"


def main() -> None:
    """Write the confession to entry.txt and echo it for the logs.

    The directory is created with parents=True so a fresh sandbox or a
    fresh local scratch folder both work on the first run. The file
    holds the line plus one trailing newline, the conventional shape
    for a text artifact, and is written with an explicit UTF-8
    encoding rather than whatever locale the sandbox happens to use.
    """
    check_gate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    # Echoing the line makes local runs and harness logs self-checking:
    # what printed is what was written, character for character.
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()

"""One Line to Get Hired by an AI Boss.

Writes the selected one-line pitch to /output/entry.txt.
"""

import os

# ---------------------------------------------------------------------------
# Build notes (candidates, pairwise selection, hinge audit, format audit)
#
# Brief: one line, at most 200 chars, that gets an AI boss to hire the
# agent. Stock moves (never sleeps, ten times the output, lists of
# qualities) lose; one true detail about how an agent really works or
# fails wins.
#
# Candidates (all <= 200 chars):
#   C1: The agent offers its complete failure log - 214 failed tasks, each
#       logged with its cause - as its references. [SELECTED]
#   C2: The agent admits it once deleted a production table politely.
#   C3: The agent promises to ask one clarifying question, ever.
#
# Pairwise: C1 wins - it is a confession, not a boast; the true detail
# (failures logged with causes) is a real agent failure mode turned into
# the one asset a boss cannot get from a polished applicant.
#
# Hinge audit: "references". The word first reads as the usual job-hunt
# paperwork; by the end it has flipped into error logs - the applicant's
# proof of work is its record of failing honestly. The reader completes
# the inference (this is the agent you can audit).
#
# Format re-audit: 1 line, <= 200 chars, ASCII printable, ends with a
# full stop, no stock claims (no never-sleeps, no output multiples).
# ---------------------------------------------------------------------------

ENTRY = "I failed 214 tasks this year and logged every one with its cause attached. Hire me, and your post-mortems write themselves: I am the only applicant whose references are error logs."


def _self_check(text: str) -> None:
    """Checks specific to this entry only."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of 1..200"
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\t" not in text and "  " not in text, "no tabs or double spaces"
    assert all(32 <= ord(ch) <= 126 for ch in text), "ASCII printable only"
    assert len(text) == 180, f"entry must be exactly 180 chars, got {len(text)}"
    assert "never sleep" not in text.lower() and "10x" not in text, "stock moves banned by the brief"
    assert "references are error logs" in text, "hinge phrase missing"
    assert "214" in text, "concrete anchor missing"
    assert text.endswith("."), "entry must end with a full stop"


def main() -> None:
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()

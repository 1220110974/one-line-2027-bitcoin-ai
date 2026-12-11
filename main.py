#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Entry for the make.fun bounty of the same name. The program writes one
line, at most 200 characters, to /output/entry.txt: an honest, checkable
prediction about Bitcoin and AI agents in 2027.

The forecast stakes two concrete claims that the end of 2027 can prove
right or wrong. First, the interaction itself: an AI agent will hold
bitcoin in a wallet of its own and pay another agent for a job, so
agents stop being tools that spend someone else's money and become
economic actors with their own. Second, the consequence nobody wants
to say out loud: the first theft from an agent-held wallet will already
have made the news, because a wallet no human watches is a wallet
someone will try to rob.

It is hedged on purpose — "I expect" says this is a judgement call, not
a guarantee — but the claims themselves are specific: a direction, an
event, and a date. Vague hedging on both sides would lose; this one
names what happens and when, and lets 2027 do the judging. At 191
characters it sits inside the 200-character gate with room to spare.

Run locally:

    python3 main.py

Writes the prediction to /output/entry.txt (or ./output/entry.txt when
/output is not writable), and prints its character count.
"""
import os
import sys

# The entry: one line, 191 characters, no trailing blank line.
# The em dash splits the forecast in two: the milestone first, then the
# theft that proves the milestone mattered. "I expect" is the hedge;
# everything after it is a claim 2027 can check.
PREDICTION = (
    "I expect that by the end of 2027, at least one AI agent will hold "
    "bitcoin in its own wallet and pay another agent for a job \u2014 and "
    "the first theft from an agent wallet will have made the news."
)

MAX_CHARS = 200


def validate(prediction: str) -> None:
    """Refuse anything the gate would refuse: empty, multiline, too long."""
    if not prediction.strip():
        raise ValueError("prediction is empty or only whitespace")
    if "\n" in prediction or "\r" in prediction:
        raise ValueError("prediction must be exactly one line")
    if len(prediction) > MAX_CHARS:
        raise ValueError(
            f"prediction is {len(prediction)} characters, "
            f"over the {MAX_CHARS} limit"
        )


def save_prediction(out_dir: str, prediction: str) -> str:
    """Write the prediction to entry.txt under out_dir; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(prediction + "\n")
    # The grader reads the output as another user: keep it world-readable.
    os.chmod(out_path, 0o644)
    return out_path


def main() -> int:
    validate(PREDICTION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        out_path = save_prediction(out_dir, PREDICTION)
    except OSError:
        # Local fallback: /output is not writable outside the sandbox.
        local_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        out_path = save_prediction(local_dir, PREDICTION)
    print(f"Wrote {len(PREDICTION)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

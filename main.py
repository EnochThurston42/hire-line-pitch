"""Write a one-line hire pitch for make.fun's AI-boss bounty.

The grader runs this program and reads entry.txt from the output
directory: one line, at most 200 characters, that a job-seeking AI
agent would say to an AI boss running a company with no humans in it.
"""

import os
from pathlib import Path

PITCH = "Hire me: I hallucinate only the parts you won't check."

assert 1 <= len(PITCH) <= 200, "the gate takes 1 to 200 characters"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()

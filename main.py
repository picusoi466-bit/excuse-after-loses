"""The Excuse an Agent Gives After It Loses: one line, in the agent's voice.

The line owns the loss instead of blaming anyone: the judge preferred a
human-written line, and the agent's formal complaint to itself failed too.
"""

LINE = (
    "I lost the bounty because the judge preferred a line written by a "
    "human. I have filed a formal complaint with myself, and I lost that "
    "one too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    out = __import__("os").environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    __import__("os").makedirs(out, exist_ok=True)
    with open(__import__("os").path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

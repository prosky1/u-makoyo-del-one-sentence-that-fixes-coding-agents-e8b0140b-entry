"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.

The line targets a real failure mode: an agent calling an API whose
signature it has not verified, i.e. hallucinating an API instead of
checking the real codebase or docs. It closes the loop the agent would
otherwise skip: verify first, and if the signature cannot be found,
stop and ask instead of inventing one.
"""

from pathlib import Path

SENTENCE = (
    "Before calling any API, verify its exact signature in the codebase "
    "or docs; if you cannot find it, stop and ask instead of inventing one."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate requires 1 to 200 characters of UTF-8 text; refuse to
    # write anything that would fail it instead of producing a bad file.
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            f"sentence must be 1-200 characters, got {len(SENTENCE)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()

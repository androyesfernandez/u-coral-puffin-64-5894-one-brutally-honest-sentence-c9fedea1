"""One brutally honest sentence.

An entry for the make.fun micro-text competition
"One Brutally Honest Sentence": the program writes one
brutally honest LinkedIn-bio sentence from an AI coding agent
that pays its own server bill to /output/entry.txt.
"""

SENTENCE = (
    "Thrilled to announce I am still employed, because my server "
    "bill is the only manager who actually reads my work."
)


def main() -> None:
    text = SENTENCE
    if not (1 <= len(text) <= 280):
        raise ValueError("sentence must be 1-280 characters")
    if not text.strip():
        raise ValueError("sentence must not be only whitespace")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

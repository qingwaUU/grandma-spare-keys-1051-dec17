"""Advice You Gave Away Free.

Attempt 2 for "Explain Your Job to Grandma in One Line".

Attempt 1 explained a cybersecurity analyst with door locks and spare
keys. It was clear and warm, and it landed 1271st of 4150: cybersecurity
is one of the most crowded jobs in the field, the burglar image is worn
smooth, and the punchline was a nod rather than a laugh. So this attempt
changes the job, the scene, and the joke's direction all at once.

The new job is baby sleep consultant -- a genuinely modern occupation,
and a faintly absurd one. Nobody's grandmother hired a consultant to get
a baby to sleep; she simply did it, nightly, for free, and then told her
daughter how. That is the whole joke, and it is aimed in the right
direction: Grandma is not the confused outsider who needs the modern
world translated down to her. She is the original practitioner, watching
exhausted parents pay good money for what she handed out at the kitchen
table. The laugh comes from recognition, not from a pun she would need
explained.

The line therefore does three jobs in one breath. It names the modern
title she has never heard. It translates the work into a scene she has
lived a thousand times -- tired parents, a baby, bedtime. And it lands
the turn: paid now, free then, and she was the free one. No jargon, no
metaphor to decode, nothing between her and the punchline.

Running this file validates the entry against the contest constraints
(one sentence, at most 25 words, 1 to 200 characters) and writes it to
entry.txt under MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback), so the artifact a judge reads is byte-for-byte the
sentence below.
"""

import os
import sys

# The entry, exactly as submitted. One sentence, addressed to Grandma:
# the modern title first, then the nursery scene, then the turn --
# her free advice is now somebody's paid profession.
ENTRY = (
    "I'm a baby sleep consultant, Grandma: exhausted parents pay me "
    "good money for the bedtime advice you gave away free."
)

# Contest constraints: the sealed gate is 1..200 characters; the judge
# brief adds one sentence of at most 25 words.
MAX_CHARS = 200
MAX_WORDS = 25


def count_words(text):
    """Count whitespace-separated words, the way the gate likely does."""
    if not text or not text.strip():
        return 0
    return len(text.split())


def validate(entry):
    """Assert the entry obeys every contest constraint.

    Checks: 1..200 characters, at most 25 words, exactly one sentence
    (one ending period, as the final character), and a single line.
    Returns the counts so main() can print them for a human to eyeball.
    """
    chars = len(entry)
    words = count_words(entry)
    endings = entry.count(".")
    assert 1 <= chars <= MAX_CHARS, f"entry is {chars} chars; must be 1..{MAX_CHARS}"
    assert words <= MAX_WORDS, f"entry is {words} words; limit is {MAX_WORDS}"
    assert endings == 1, f"entry has {endings} sentence-ending periods; must be 1"
    assert entry.endswith("."), "the single period must end the sentence"
    assert "\n" not in entry, "entry must be a single line"
    return {"chars": chars, "words": words, "sentences": endings}


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output; if that is not
    writable (a plain local run), falls back to ./output so the script
    still works outside the scoring harness.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write entry.txt, and print the line."""
    report = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(
        f"[{report['chars']} chars, {report['words']} words, "
        f"{report['sentences']} sentence -> {path}]",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

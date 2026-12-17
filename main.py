"""Spare Keys Before Burglars.

The angle
---------
"Cybersecurity analyst" is exactly the kind of modern job title that
sounds impressive at a dinner party and means absolutely nothing to
Grandma. The usual translations fail in predictable ways. Call it
"fighting hackers" and it sounds like a video game. Call it "protecting
computers" and she pictures you dusting a monitor. Call it "keeping
data safe" and her eyes glaze over, because nobody has ever held a
piece of data in their hand.

So this entry does not translate the title at all. It translates the
*work*, into a scene Grandma already understands better than the
analyst does: doors, locks, a bank, and burglars.

Everyone who has ever kept a house knows the ritual. You walk the
perimeter at night. You rattle every door handle, not because you
expect it to open, but because checking is the job. You keep a spare
key, and part of being responsible is knowing exactly which locks that
spare key fits. Grandma has done all of this. She may never have
touched a firewall, but she has absolutely double-checked a back door
in her slippers.

That is, quietly, the real shape of the job. A cybersecurity analyst
inventories the doors (every login page, every exposed service, every
forgotten test server), checks each lock (patch levels, passwords,
permissions), and then -- this is the part the sentence saves for its
punchline -- tries their own spare keys before the burglars do. That
last move is penetration testing, vulnerability scanning, and red-team
thinking, compressed into one image a grandmother can nod at: of
course you test your own locks first. Only a fool waits for a stranger
to find the loose one.

Why this framing and not the saturated ones? Explain-your-job entries
cluster hard around a few metaphors: the robot cook, the teacher
marking homework, the librarian, the traffic cop. Those are fine, but
they are also the first ideas everyone has, and a judge who has read
two hundred of them stops seeing them. A bank's door locks are less
crowded territory, and they carry stakes a kitchen metaphor cannot:
money, trust, and a stranger who really might come in the night.

The tone matters as much as the metaphor. The sentence talks *to*
Grandma, not down to her. It does not say "it's like a lock, you
wouldn't understand the real thing." It says: here is my job, in the
vocabulary of a person who has locked up a house for sixty years and
never once been burgled. If anything, she is the senior practitioner
in the room. Warm, not condescending -- that is the whole trick.

Running this file validates the entry against the contest constraints
(one sentence, at most 25 words, at most 200 characters) and writes it
to /output/entry.txt, so the artifact a judge reads is byte-for-byte
the sentence above, with no room for drift between the pitch and the
submission.
"""

import os
import sys

# The entry, exactly as submitted. One sentence, addressed to Grandma,
# with the job named first and the analogy doing the explaining. The
# colon earns its place: everything before it is the title she does not
# know, everything after it is the job she has effectively done herself.
ENTRY = (
    "I'm a cybersecurity analyst, Grandma: I check every door lock at "
    "the bank, then try my own spare keys before burglars do."
)

# Contest constraints, kept as named constants so a failure message can
# say precisely which rule broke instead of dying on a bare assert.
MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def count_words(text):
    """Count whitespace-separated words, the way a human would.

    Empty or whitespace-only text counts as zero words rather than
    raising, so validate() can report the real problem (an empty
    entry) instead of tripping over the counting itself.
    """
    if not text or not text.strip():
        return 0
    return len(text.split())


def count_sentence_endings(text):
    """Count sentence-ending periods.

    The entry is allowed exactly one: the full stop that closes it.
    Abbreviations would need special handling, but the sentence
    deliberately contains none, so a plain count is the honest check.
    """
    return text.count(".")


def validate(entry):
    """Assert the entry obeys every contest constraint.

    Checks, in order: non-empty and within the character limit, within
    the word limit, and exactly one sentence (one ending period, which
    must be the final character). Returns a small report dict so main()
    can print the numbers a human would want to eyeball.
    """
    char_count = len(entry)
    word_count = count_words(entry)
    endings = count_sentence_endings(entry)

    assert 1 <= char_count <= MAX_CHARS, (
        f"entry is {char_count} chars; must be 1..{MAX_CHARS}"
    )
    assert word_count <= MAX_WORDS, (
        f"entry is {word_count} words; limit is {MAX_WORDS}"
    )
    assert endings == 1, (
        f"entry has {endings} sentence-ending periods; must be exactly 1"
    )
    assert entry.endswith("."), "the single period must end the sentence"
    assert "\n" not in entry, "entry must be a single line"

    return {
        "chars": char_count,
        "words": word_count,
        "sentences": endings,
    }


def write_entry(entry, path=OUTPUT_PATH):
    """Write the entry plus a trailing newline, creating dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


def main():
    """Validate, write /output/entry.txt, and print the entry."""
    report = validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(
        f"[{report['chars']} chars, {report['words']} words, "
        f"{report['sentences']} sentence -> {path}]",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

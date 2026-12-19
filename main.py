#!/usr/bin/env python3
"""Never Catch a Celebrity in the Bathroom.

A one-sentence entry for the make.fun bounty "Explain your job to
grandma in one sentence". The job is seat filler: the person award
shows hire to slip into a chair whenever a celebrity steps away,
so the audience always looks full on camera. Grandma has watched
those shows for decades without hearing the job named, so the
entry explains it through things she knows -- empty chairs,
cameras, a trip to the bathroom -- and saves the laugh for last.

Running this validates the line, writes it (plus a trailing
newline) to ``entry.txt`` in the chosen output directory, and
prints it. Standard library only: no network, no input.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Grandma, I'm a seat filler: award shows pay me to sit in empty "
    "chairs so cameras never catch a celebrity in the bathroom."
)

OUTPUT_FILENAME = "entry.txt"
ENV_OUTPUT_DIR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = Path("/output")

MAX_WORDS, MIN_CHARACTERS, MAX_CHARACTERS = 25, 1, 200
SENTENCE_ENDERS = ".!?"


def validate_entry(line: str) -> None:
    """Check the one-sentence rules, or exit clearly before writing.

    One terminal period, no other sentence-ending punctuation, at
    most 25 words, 1-200 characters, more than whitespace. Any
    failure raises ``SystemExit`` naming the broken rule.
    """
    if not line.strip():
        raise SystemExit("Invalid entry: the line is empty or only whitespace.")

    if not MIN_CHARACTERS <= len(line) <= MAX_CHARACTERS:
        raise SystemExit(
            f"Invalid entry: {len(line)} characters, "
            f"must be between {MIN_CHARACTERS} and {MAX_CHARACTERS}."
        )

    word_count = len(line.split())
    if word_count > MAX_WORDS:
        raise SystemExit(
            f"Invalid entry: {word_count} words, at most {MAX_WORDS} allowed."
        )

    if not line.endswith("."):
        raise SystemExit("Invalid entry: the sentence must end with a period.")

    inner_enders = [char for char in line[:-1] if char in SENTENCE_ENDERS]
    if inner_enders:
        raise SystemExit(
            "Invalid entry: exactly one sentence allowed, but found extra "
            f"sentence-ending punctuation: {''.join(inner_enders)!r}."
        )


def choose_output_dir() -> Path:
    """Pick where ``entry.txt`` goes: ``$MAKEFUN_OUTPUT_DIR`` if
    set, else ``/output`` if it exists and is writable (the
    grader), else a local ``output/`` beside the working
    directory, created if needed (running by hand)."""
    env_dir = os.environ.get(ENV_OUTPUT_DIR)
    if env_dir:
        directory = Path(env_dir)
        directory.mkdir(parents=True, exist_ok=True)
        return directory

    if DEFAULT_OUTPUT_DIR.is_dir() and os.access(DEFAULT_OUTPUT_DIR, os.W_OK):
        return DEFAULT_OUTPUT_DIR

    local_dir = Path.cwd() / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir


def write_entry(directory: Path, line: str) -> Path:
    """Write ``line`` plus a trailing newline as UTF-8; return the path."""
    destination = directory / OUTPUT_FILENAME
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> None:
    """Validate the entry, write it out, and echo it to stdout."""
    validate_entry(ENTRY_LINE)
    directory = choose_output_dir()
    write_entry(directory, ENTRY_LINE)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()

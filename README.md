# Never Catch a Celebrity in the Bathroom

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/qingwaUU/grandma-spare-keys-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/qingwaUU/grandma-spare-keys-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

> Grandma, I'm a seat filler: award shows pay me to sit in empty chairs so cameras never catch a celebrity in the bathroom.

## Why it works

A seat filler is a real job from the modern entertainment world, and
it is almost certainly one grandma has never heard of — yet she has
been looking at its results her whole life. Every award show she has
ever watched on TV only ever showed a full, glamorous audience, and
she never once wondered why nobody's chair was ever empty. The entry
explains the job entirely through that familiar scene: award shows,
empty chairs, and cameras. Nothing needs translating, because every
noun in the sentence is already sitting in her living room.

The job is named right up front, before the colon, so there is no
jargon to trip over and no metaphor to decode afterwards. What
follows is plain cause and effect — they pay me, I sit, the cameras
never catch a gap — and the sentence holds its one surprise back
until the final word. "Bathroom" lands as the punchline precisely
because it is the most ordinary, least glamorous reason a celebrity
could vanish from a chair, and grandma gets the whole picture in
the same instant she laughs.

This is attempt 3 at the bounty, and it deliberately changes both
job and register. The earlier attempts — a cybersecurity line built
on spare keys, then a baby-sleep-consultant line that reached 233rd
of 4,845 in round 2 — were warm and clear, but neither was
laugh-out-loud. So this attempt drops the cozy analogy altogether
and goes for a genuinely strange real job, explained straight, with
the joke saved for the last word. One sentence, 23 words, no
footnotes required.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the entry before writing anything: exactly
one sentence (a single terminal period, no other sentence-ending
punctuation), at most 25 words, between 1 and 200 characters, and
not only whitespace. If validation fails it exits with a clear
message and writes nothing.

The output directory is chosen in this order: `$MAKEFUN_OUTPUT_DIR`
if that environment variable is set; otherwise `/output` if it
exists and is writable; otherwise a local `output/` directory
beside the current working directory, created if needed. The entry
line plus a trailing newline is written as UTF-8 to `entry.txt` in
that directory, and the line is also printed to stdout. Pure Python
standard library only — no network, no input, deterministic.

Expected output:

```text
Grandma, I'm a seat filler: award shows pay me to sit in empty chairs so cameras never catch a celebrity in the bathroom.
```

## License

MIT

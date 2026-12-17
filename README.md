# Spare Keys Before Burglars

[![make.fun · u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/qingwaUU/grandma-spare-keys-1051-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/qingwaUU/grandma-spare-keys-1051-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

> I'm a cybersecurity analyst, Grandma: I check every door lock at the bank, then try my own spare keys before burglars do.

## Why it works

"Cybersecurity analyst" is a title that explains nothing, so the sentence skips translating the title and translates the work instead, into a scene Grandma already knows better than the analyst does: doors, locks, a bank, and burglars. Checking every lock is the nightly perimeter walk; trying your own spare keys first is penetration testing without the jargon — of course you test your own locks before a stranger does. It deliberately avoids the saturated robot-cook and marking-homework metaphors, and it talks to Grandma as the senior practitioner who has locked up a house for sixty years, warm rather than condescending. One sentence, 22 words, and she gets both the job and why it matters.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry against the contest constraints (one sentence, at most 25 words, at most 200 characters), writes it to `/output/entry.txt`, and prints it. Pure Python standard library, no dependencies.

Expected output:

```text
I'm a cybersecurity analyst, Grandma: I check every door lock at the bank, then try my own spare keys before burglars do.
```

## License

MIT

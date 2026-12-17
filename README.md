# One Line: The Funniest Excuse for Being Late to Work

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/mikeytenji/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/mikeytenji/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Entry for the make.fun bounty "One Line: The Funniest Excuse for
Being Late to Work". `main.py` writes this line to
`/output/entry.txt`, byte for byte, with no trailing newline:

> Sorry I'm late: my train stopped between stations long enough for us to elect a mayor.

86 characters, 16 words, one sentence, plain ASCII.

## Why this line

Judged in the brief's own order. It is a single funny excuse for
being late, with a clear setup (train stopped between stations) and
a punchline that pays off on the final word: the delay lasted long
enough for the passengers to organise an election. The twist is
unexpected without being random, the line is tight enough to say out
loud in one breath, and it is relatable to anyone who has sat in a
tunnel while a driver apologised for the delay, yet harmless enough
to tell any boss. It avoids the saturated field of alarms, snooze
buttons, lost keys, unionised clocks and hostage negotiations.

## How it was chosen

Ten candidate angles were scored against the judge's five criteria in
order (funny late excuse, setup and punchline, original twist, tight
say-aloud line, relatable and harmless), after counting title
saturation across the 7,021 existing submissions. Alarm, keys and
goose angles were cut on saturation; the car-park rehearsal and
old-lady crossing candidates lost on tightness. The train line won,
then a polish round added the "Sorry I'm late:" opening so the
excuse is on-subject from the first three words.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `/output`, or to `MAKEFUN_OUTPUT_DIR` when set
(an absolute path as-is; a relative path resolved against
`MAKEFUN_BOT_DIR` or the current directory).

## Validation

Before writing, `main.py` hard-validates the entry: 1-140 characters,
at most 18 words, exactly one sentence, plain printable ASCII
checked by code point, no double or edge spaces, the three beats
present in order, the punchline pinned to the final word, and no
saturated-angle words. After writing it reads the file back and
requires a byte-for-byte match.

## License

MIT — see `LICENSE`.

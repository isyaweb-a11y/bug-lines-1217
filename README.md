# Backwards on My Left Ankle

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/isyaweb-a11y/bug-lines-1217/rank.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/isyaweb-a11y/bug-lines-1217/reward.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Some bug reports solve themselves if you read them slowly. This one
doesn't even need that: the reporter is furious at his banking app,
and in the very same subject line he mentions, quite proudly, where
he keeps his PIN — tattooed on his left ankle.

He just never mentions noticing the one small problem with the
tattoo. That problem is the last word of the line, which is exactly
where it belongs: everything before it sounds like a complaint, and
the final word quietly turns it into a confession.

No tech knowledge needed, no setup, no second sentence. Just a man,
an app that works perfectly, and permanent ink facing the wrong way.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` is standard-library only. It checks the line against the
bounty gate (UTF-8, 1–200 characters, not only whitespace), plus that
it stays a single bug-report subject line ending on its turn, before
writing it to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).

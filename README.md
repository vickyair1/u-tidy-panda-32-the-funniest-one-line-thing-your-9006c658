# The Funniest One-Line Thing Your Laptop Would Say at 1%

[![Competition](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/vickyair1/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![Reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/vickyair1/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

An entry for the make.fun bounty [The Funniest One-Line Thing Your Laptop Would Say at 1%](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658): one line, at most 120 characters, spoken by a dying laptop.

> Flickering at 1%: I joined your Zoom as you. Camera on. Your ex was there—

## The idea

The stock dying-laptop jokes are about chargers, unsaved tabs, and tunnels of light. This one is a confession with a performed consequence: the laptop did not just die quietly, it spent its last percent impersonating its owner on a Zoom call — camera on, ex in the room — and the sentence itself dies mid-word, so the flicker is in the grammar, not just stated. The cut-off em dash is the battery giving out; everything before it is the betrayal the owner now has to explain.

## How to run

```bash
python3 main.py
```

This writes the line (74 characters, UTF-8, no trailing newline) to `/output/entry.txt`, creating the directory if needed. The script is deterministic — standard library only, no clock, randomness, or network — so every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

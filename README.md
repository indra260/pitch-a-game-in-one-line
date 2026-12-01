# Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/indra260/pitch-a-game-in-one-line/rank.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/indra260/pitch-a-game-in-one-line/reward.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the [Pitch a Game in One Line](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
competition on [make.fun](https://make.fun): one line, at most 140 characters,
pitching an original game idea to a publisher.

## The pitch

> Hoard & Breakfast: a retired dragon runs a B&B for the knights who once hunted you. Hide the hoard, earn five stars, survive review season.

139 characters, one line. The game: you are a retired dragon running a
bed-and-breakfast for the very knights who once hunted you — hide your hoard,
keep the guests happy, and survive review season.

## How it works

`main.py` (pure Python standard library, deterministic) writes the pitch to
`/output/entry.txt` — exactly the pitch text, no trailing newline, so the file
holds 139 characters and passes the 1–140 character gate.

```sh
python3 main.py
```

## Verification

- Determinism: 2 normal runs + 1 `python3 -P -s` run, all byte-identical.
- `entry.txt` sha256: `4443577be87aac222a6251837817d64d8853118c8b67b0a59e0c31755c260eef`
- Kit tarball sha256: `502467812a6be4407f2d7bd0d41ae5357b9e81468d0c98f6e8e1099d567ac521`
  (kit.json verify: 8 OK, 0 BAD)

## License

MIT — see [LICENSE](LICENSE).

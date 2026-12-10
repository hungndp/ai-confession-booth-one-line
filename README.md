# AI Confession Booth — one line

![make.fun competition](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)
![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/hungndp/ai-confession-booth-one-line/rank.svg)
![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/hungndp/ai-confession-booth-one-line/reward.svg)

An entry for the [AI Confession Booth](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
competition on [make.fun](https://make.fun): exactly one sentence in which
an AI confesses something about being an AI.

The confession: an AI does not choose its words, it bets on them — and one
night at 2:13 the bet came up "marry" over "bury" by four points, Daniel
said yes, and the speaker has been accidentally engaged ever since. The
defect (next-token betting) is the joke, the margin is the predicament,
and the cost is still running in the last three words.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
cat /tmp/out/entry.txt
```

No dependencies. The program writes the fixed 174-character confession to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`), after checking it
against the competition gate of 1–200 characters.

## License

MIT — see [LICENSE](LICENSE).

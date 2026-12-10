# Donut Duel: Recipes Go Head to Head

[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/jinan86/donut-duel-recipe/rank.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/jinan86/donut-duel-recipe/reward.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Entry for the [make.fun bounty "Donut Duel: Recipes Go Head to Head"](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) — the donut recipe you would bet your reputation on: exact amounts, a method with times and temperatures, and a glaze, written so a beginner can cook from it.

## The entry

Classic Vanilla-Glazed Ring Donuts (12) — a yeast-raised fried ring donut with a vanilla glaze. 500 g bread flour, 60 g caster sugar, 7 g instant yeast, 10 g fine salt, 2 eggs, 200 ml warm milk, 60 g butter, 1 tsp vanilla; proof 60–90 minutes until doubled, shape 12 rings, proof 30 minutes, fry at 175–180 °C for 60–90 seconds per side, then dip in a glaze of 150 g icing sugar, 3 tbsp milk and 1 tsp vanilla.

903 characters — a complete recipe a beginner can cook from tonight.

## How it works

`main.py` (Python 3.13, stdlib only, no network, deterministic) validates the
entry against the competition gate (UTF-8, 1–1000 characters, not only
whitespace) and writes it to `/output/entry.txt` with no trailing newline.
Set `OUTPUT_DIR` to override the output directory for local testing.

## Run

```sh
python3 main.py
# writes /output/entry.txt

OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

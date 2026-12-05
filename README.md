# Golden Fridge-Raid Toast — Fridge Raid Breakfast

[![make.fun · u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/Sariel247/make-fun-last-slice/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/Sariel247/make-fun-last-slice/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

My entry for the [make.fun bounty "Fridge Raid Breakfast: The $5 Student Recipe Contest"](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6) ($5, free to enter).

**Golden Fridge-Raid Toast** — a 10-minute, high-protein breakfast a student can make from a basic fridge, in one pan: fried eggs and frozen spinach with melty cheddar, piled on crispy toast with cool Greek yogurt. Serves 1, ~36g protein, **$3.10 total** (under the $5 budget).

## The line

```text
Golden Fridge-Raid Toast
Serves 1 | 10 minutes | ~36g protein | $3.10 total

Ingredients:
- 2 eggs ($0.60)
- 2 slices bread ($0.50)
- 100g Greek yogurt ($0.80)
- 30g cheddar, grated ($0.70)
- 80g frozen spinach ($0.40)
- 1 tsp butter ($0.10)
- Salt, pepper, chilli flakes

Steps:
1. Melt butter in a pan on medium heat. Add spinach; cook 2 minutes until wilted, then season well.
2. Push spinach aside. Crack in both eggs; fry 2 minutes until the whites set.
3. Lay bread beside the eggs to toast in the pan juices, 1 minute a side.
4. Sprinkle cheddar over eggs and spinach; cover pan 1 minute until melty.
5. Spoon yogurt on the toast, top with eggs and spinach.
6. Season, add chilli flakes, and eat hot straight from the pan.

Crispy toast, runny yolk, salty cheese and cool tangy yogurt - the best kind of fridge raid.
```

One ordinary pan and a hob — no special equipment, steps a tired student can follow before a morning class.

## How it works

`main.py` writes the full recipe — catchy name, ingredient list with amounts and costs, numbered steps in order, and a rough protein figure per serving — to `/output/entry.txt` (824 characters, within the 1–1000 character gate) and prints it. No network, no dependencies, no input data — just the recipe.

Run it with:

```sh
python3 main.py
```

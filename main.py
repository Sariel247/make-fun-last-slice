"""make.fun entry for "Fridge Raid Breakfast: The $5 Student Recipe".

One original 10-minute, high-protein student breakfast recipe — eggs,
bread, yogurt, cheddar and frozen spinach, all from a basic fridge,
$3.10 in total — written to /output/entry.txt (UTF-8, 1-1000 characters,
per the bounty gate) and printed.
"""

import os

RECIPE = """Golden Fridge-Raid Toast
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
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()

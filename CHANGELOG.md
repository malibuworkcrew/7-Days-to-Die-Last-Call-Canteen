# Changelog

## v1.0.0-beta.1 · 2026-12-28

First public test build. Cook six two-serving meals at a campfire with a pot. Turn crops and pantry finds into shared food, water, healing and stamina.

Every pot makes two portions by default. Each row lists the base effect of one serving. Ingredients use the game item IDs for precise identification.

| Menu | Meal | Ingredients per batch | Food | Water | Health | Stamina |
|---|---|---|---:|---:|---:|---:|
| Breakfast | Dawn Patrol Hash | 3 foodEgg, 2 foodCropPotato, 1 foodGrilledMeat, 1 drinkJarBoiledWater | 42 | 10 | 12 | 15 |
| Breakfast | Blacktop Berry Cakes | 3 foodCornMeal, 1 foodEgg, 4 foodCropBlueberries, 1 drinkJarCoffee | 36 | 18 | 6 | 24 |
| Pantry | Dockside Chowder | 1 foodCanSalmon, 1 foodCanStock, 2 foodCropPotato, 1 foodCropCorn | 52 | 26 | 20 | 12 |
| Pantry | Rail Yard Chili | 1 foodCanChili, 1 foodCanBeef, 1 foodCornBread, 2 foodCropMushrooms | 58 | 10 | 24 | 16 |
| Harvest | Moonrise Hotpot | 1 foodCropPumpkin, 3 foodCropCorn, 2 foodCropMushrooms, 1 drinkJarRedTea | 50 | 32 | 15 | 20 |
| Harvest | Last Bell Supper | 2 foodGrilledMeat, 1 foodCanPeas, 3 foodCropPotato, 1 foodHoney, 1 drinkJarBoiledWater | 75 | 24 | 30 | 30 |

Disabling a menu removes its recipes but keeps the item definitions so existing stacks can still be eaten. Higher portions give more servings for the same ingredients.

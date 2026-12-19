# Check existing numbers

From this directory, run the following command using kcal and grams on a common basis.

```sh
python3 scripts/check.py --kcal 2300 --protein 140 --fat 80 --carbs 250
```

The gap is estimated energy minus stated energy. A positive result means the gram figures imply more energy. Supply zero explicitly for a known zero. Omit the carbohydrate flag only to solve for the theoretical remainder after protein and fat. If the remainder is negative, check inputs and units.

The 4/4/9 approximation cannot reconcile every label. Fiber, alcohol, sugar alcohols and rounding can change the total. The script does no body-weight calculation, meal optimization, medical assessment or target selection.

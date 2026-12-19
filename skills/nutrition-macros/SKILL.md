---
name: nutrition-macros
description: "Reconcile calories and grams of protein, fat and carbohydrate in an existing plan and identify rounding errors."
---

# Check the arithmetic of a macro plan

For general adult education. Keep logs private. With minors, pregnancy, nursing, medical restrictions, possible underfueling or disordered eating, avoid weight and macro targets. Offer support and refer to an appropriate clinician or registered dietitian. Respect a preference to skip tracking.

## Procedure

1. Confirm a daily or per-serving basis, grams and kcal. Separate quoted targets from observed food. Do not select a calorie budget from body size.
2. Estimate kcal using 4 per gram of protein and carbohydrate and 9 per gram of fat. Subtract the quoted energy to report the signed gap. For a known energy budget, calculate residual carbohydrate only when requested.
3. Use the [arithmetic guide](input.md) and `python3 scripts/check.py --kcal 2300 --protein 140 --fat 80 --carbs 250`. Check units, fiber, label rounding and other energy sources before calling a difference an error.
4. Report whether numbers reconcile separately from nutritional adequacy. Never solve a negative remainder by recommending food restriction.

## Worked decision

140 g protein, 80 g fat and 250 g carbohydrate imply 2,280 kcal. That is 20 kcal below the stated 2,300. Check rounding before editing a plan.

## Basis

Eric Helms, Andrea Valdez and Andy Morgan, *The Muscle & Strength Pyramid: Nutrition*, 2nd ed. (2018), pp. 75–78, 82–91. This workflow, its safeguards and examples are independent adaptations. Check current guidance before acting on health claims.

Further context — [WHO guidance on a healthy diet](https://www.who.int/news-room/fact-sheets/detail/healthy-diet).

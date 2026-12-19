---
name: nutrition-weight-trend
description: "Compare dated adult weigh-ins using matched weekdays, identify missing observations and distinguish scale noise from a trend."
---

# Compare like days across two weeks

For general adult education. Keep logs private. With minors, pregnancy, nursing, medical restrictions, possible underfueling or disordered eating, avoid weight and macro targets. Offer support and refer to an appropriate clinician or registered dietitian. Respect a preference to skip tracking.

## Procedure

1. Only proceed when weighing is useful and comfortable. Confirm dates, units and similar conditions. Flag travel, illness, unusual meals and training changes before interpretation.
2. For complete weeks compare means. With gaps, compare the same weekdays and disclose omissions. Do not fill missing entries with zero. See the [local tool](input.md) and run `python3 scripts/trend.py example.csv` from this folder.
3. Report both means, the signed difference and percentage of the earlier mean. Sparse or unusual weeks call for another observation window. Never infer fat loss or prescribe a calorie change from this calculation alone.

## Worked decision

If the first week includes Sunday and the second lacks it, omit both Sundays from the matched comparison. Report the six pairs and the missing date.

## Basis

Eric Helms, Andrea Valdez and Andy Morgan, *The Muscle & Strength Pyramid: Nutrition*, 2nd ed. (2018), pp. 37–39, 44–46, 180–184. This workflow, its safeguards and examples are independent adaptations. Check current guidance before acting on health claims.

Further context — [NIDDK Body Weight Planner and its limitations](https://www.niddk.nih.gov/bwp).

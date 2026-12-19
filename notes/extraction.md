# Edition and extraction notes

Eric Helms, Andrea Valdez and Andy Morgan, *The Muscle & Strength Pyramid: Nutrition*, second edition. The copyright page says 2018. References in the [index](../README.md) refer to this supplied edition, with physical PDF positions matching the visible page numbers. The precise minor revision was unconfirmed.

## What was checked

- Three local text passes visited 290 pages each with PyMuPDF, PDFKit in reverse order and pypdf. After Unicode normalization, letter and digit frequencies agreed across all three for 289 pages. Page 23 had an extra instance of title text in two extracts. The rendered page was checked directly. Frequency agreement alone cannot verify word order or table layout.
- Two full rendered OCR passes with Apple Vision returned 290 records each. Standard recognition returned text on all pages. Fast recognition misread the opener on page 8 and returned an empty page 283. Standard recognition recovered both headings and a separate Unlimited OCR check confirmed page 283.
- Sixteen local Unlimited OCR jobs exited successfully. These targeted the front matter, introductory material, ten section openings, and selected pages including 37, 44–45, 68, 75, 88, 131, 145, 180, 231, 255 and 283. Decorative lettering caused some recognition errors. These were selective passes, with direct visual review of pages 23, 45, 88 and the heading on 221.
- The 159 bookmark destinations were checked against normalized page text. Eight labels needed reconciliation, including number placement on the five level openers, a contents abbreviation, a singular/plural difference and an outdated risk heading.
- The [authors’ second-edition correction log](https://muscleandstrengthpyramids.com/update-log/) covers the chart on page 45 and the risk ordering on page 221. The rendered pages already show both corrections. The bookmark for page 221 still reverses the order. The competition workflows avoid acute weight manipulation.

## Coverage and limits

| Source area | Starting page | Application |
| --- | ---: | --- |
| Tracking choices | 26 | [Choose a method](../skills/nutrition-tracking/SKILL.md) |
| Energy balance | 42 | [Check maintenance](../skills/nutrition-maintenance/SKILL.md) |
| Macros and fiber | 74 | [Reconcile energy](../skills/nutrition-macros/SKILL.md) |
| Micronutrients and fluids | 104 | [Review variety](../skills/nutrition-variety/SKILL.md) |
| Timing | 117 | [Fit meals around training](../skills/nutrition-workout/SKILL.md) |
| Supplements | 142 | [Evaluate claims](../skills/nutrition-supplement-evidence/SKILL.md) |
| Feedback | 175 | [Review progress](../skills/nutrition-progress/SKILL.md) |
| Competition | 194 | [Meet logistics](../skills/nutrition-meet/SKILL.md) |
| Recovery | 226 | [Plan support](../skills/nutrition-recovery/SKILL.md) |
| Behavior | 245 | [Build routines](../skills/nutrition-habits/SKILL.md) |

The workflows are selective educational adaptations. Matched weekday exclusion, the minimum pair count, example menus and safety boundaries are project choices. No source pages, purchaser records or raw transcripts are distributed.

For current context, see [WHO dietary guidance](https://www.who.int/news-room/fact-sheets/detail/healthy-diet), [NIH supplement evidence](https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-HealthProfessional/) and the [NIDDK planner’s eligibility guidance](https://www.niddk.nih.gov/bwp). Recheck clinical or sport-specific questions against current qualified advice.

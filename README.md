# Muscle & Strength Pyramid nutrition skills

Use `$nutrition-plan` to fit food around training, then select a specialist for the decision that needs attention. This collection includes 33 Codex skills and two optional Python tools.

The workflows are independent adaptations of *The Muscle & Strength Pyramid: Nutrition*, second edition (2018), by Eric Helms, Andrea Valdez and Andy Morgan. Each one includes a decision procedure, an original example and page references. This is an unofficial educational project.

## Try a decision

- `$nutrition-plan` — I am returning to lifting three times a week. Show a training day, a rest day and a backup for late shifts without counting calories.
- `$nutrition-weight-trend` — I missed one Sunday. Compare only matching weekdays and tell me what the data cannot show.
- `$nutrition-macros` — Check whether the gram figures in my existing plan agree with its energy total. Explain the sign of the difference.

See [worked examples](notes/examples.md) and [edition, corrections and scan coverage](notes/extraction.md).

## Install for this user

Use Python 3.9 or later and a filesystem supporting symbolic links. Keep the checkout in a permanent location.

```sh
git clone --branch v1.0.0 https://github.com/jpoindexter/muscle-and-strength-pyramid-nutrition-skills.git
cd muscle-and-strength-pyramid-nutrition-skills
python3 tests/test_pack.py
python3 install.py
```

The installer checks for conflicting names before linking each skill under `$CODEX_HOME/skills` or the default `~/.codex/skills`. Running it again leaves matching links in place. Start a new Codex session to discover the skills. Before moving the checkout, remove only the links that point to it.

## Run a local calculation

```sh
python3 skills/nutrition-weight-trend/scripts/trend.py skills/nutrition-weight-trend/example.csv
python3 skills/nutrition-macros/scripts/check.py --kcal 2300 --protein 140 --fat 80 --carbs 250
```

Both commands use the Python standard library. The figures are fictional. Store private records outside this repository. A successful calculation checks arithmetic only. It cannot determine energy needs or assess health.

## Scope

General adult education. For medical conditions, possible underfueling, disordered eating, pregnancy, nursing or youth nutrition, seek qualified care. Competition skills focus on logistics, referral and recovery. No rapid weight-cut protocols are included. See the [IOC consensus on relative energy deficiency in sport](https://pubmed.ncbi.nlm.nih.gov/37752011/) and [Australian Institute of Sport guidance](https://www.ausport.gov.au/ais/position_statements/making-weight-in-weight-category-sports).

## Skill index

### Tracking and energy

- [`$nutrition-tracking`](skills/nutrition-tracking/SKILL.md) — Choose a comfortable tracking method (pp. 27–35, 246–249, 254–259)
- [`$nutrition-food-log`](skills/nutrition-food-log/SKILL.md) — Audit portions and recipe entries (pp. 35–37, 44–46)
- [`$nutrition-weight-trend`](skills/nutrition-weight-trend/SKILL.md) — Compare like days across two weeks (pp. 37–39, 44–46, 180–184)
- [`$nutrition-maintenance`](skills/nutrition-maintenance/SKILL.md) — Estimate a maintenance baseline (pp. 44–49, 180–184)
- [`$nutrition-phase`](skills/nutrition-phase/SKILL.md) — Choose a nutrition goal for the block (pp. 43–44, 50–54, 66–69, 239–243)
- [`$nutrition-fat-loss`](skills/nutrition-fat-loss/SKILL.md) — Review a fat-loss plan for sustainability (pp. 50–55, 66–70, 180–187, 259–264)
- [`$nutrition-gain`](skills/nutrition-gain/SKILL.md) — Evaluate a muscle-gain phase (pp. 50–54, 66–68, 84–89, 186–188, 256–259)
- [`$nutrition-cardio`](skills/nutrition-cardio/SKILL.md) — Coordinate cardio with lifting and meals (pp. 55–63, 68–70, 186–188)
- [`$nutrition-availability`](skills/nutrition-availability/SKILL.md) — Recognize possible underfueling (pp. 68–70, 186–187, 227–235)

### Food composition and variety

- [`$nutrition-macros`](skills/nutrition-macros/SKILL.md) — Check the arithmetic of a macro plan (pp. 75–78, 82–91)
- [`$nutrition-protein`](skills/nutrition-protein/SKILL.md) — Review the protein pattern (pp. 78–82, 85–87, 128–135)
- [`$nutrition-fuel-mix`](skills/nutrition-fuel-mix/SKILL.md) — Compare carbohydrate and fat preferences (pp. 82–85, 91–96, 131–136)
- [`$nutrition-fiber`](skills/nutrition-fiber/SKILL.md) — Improve fiber intake gradually (pp. 96–99, 107–113)
- [`$nutrition-variety`](skills/nutrition-variety/SKILL.md) — Check food variety and possible gaps (pp. 105–112, 152–155)
- [`$nutrition-hydration`](skills/nutrition-hydration/SKILL.md) — Plan access to fluids (pp. 112–114, 203–205, 212–213)

### Meal timing and supplements

- [`$nutrition-diet-break`](skills/nutrition-diet-break/SKILL.md) — Plan a maintenance interval (pp. 118–122, 227–235)
- [`$nutrition-cycling`](skills/nutrition-cycling/SKILL.md) — Audit training-day food changes (pp. 122–128, 250–251)
- [`$nutrition-meals`](skills/nutrition-meals/SKILL.md) — Design a meal rhythm (pp. 128–131, 246–249, 254–259)
- [`$nutrition-workout`](skills/nutrition-workout/SKILL.md) — Fit meals around training (pp. 131–137)
- [`$nutrition-supplement-screen`](skills/nutrition-supplement-screen/SKILL.md) — Check a product before purchase (pp. 143–149, 155–159)
- [`$nutrition-supplement-evidence`](skills/nutrition-supplement-evidence/SKILL.md) — Evaluate a performance claim (pp. 147–165)

### Progress and competition

- [`$nutrition-progress`](skills/nutrition-progress/SKILL.md) — Review progress across several signals (pp. 175–192)
- [`$nutrition-measurements`](skills/nutrition-measurements/SKILL.md) — Standardize optional body measurements (pp. 177–180, 184–191)
- [`$nutrition-plateau`](skills/nutrition-plateau/SKILL.md) — Investigate an apparent stall (pp. 63–69, 180–192, 246–251)
- [`$nutrition-meet`](skills/nutrition-meet/SKILL.md) — Prepare a weight-class decision (pp. 213–224)
- [`$nutrition-show`](skills/nutrition-show/SKILL.md) — Prepare competition-day logistics (pp. 195–196, 203–206, 210–213)
- [`$nutrition-recovery`](skills/nutrition-recovery/SKILL.md) — Support recovery after a diet (pp. 226–238)
- [`$nutrition-season`](skills/nutrition-season/SKILL.md) — Map a nutrition season (pp. 231–243)

### Habits and planning

- [`$nutrition-flexible`](skills/nutrition-flexible/SKILL.md) — Build a flexible fallback (pp. 28–35, 246–251)
- [`$nutrition-dining`](skills/nutrition-dining/SKILL.md) — Handle meals away from home (pp. 30–35, 250–254)
- [`$nutrition-habits`](skills/nutrition-habits/SKILL.md) — Build a routine without counting (pp. 254–265)
- [`$nutrition-support`](skills/nutrition-support/SKILL.md) — Ask for useful support (pp. 265–270)
- [`$nutrition-plan`](skills/nutrition-plan/SKILL.md) — Build an adult sports nutrition plan (pp. 21–25, 27–35, 43–50, 175–192, 245–265)

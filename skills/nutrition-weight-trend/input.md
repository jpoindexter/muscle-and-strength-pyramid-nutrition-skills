# Optional matched comparison

Run `python3 scripts/trend.py example.csv` in this folder. Use a private copy of [the fixture](example.csv) for real records. Supply 14 consecutive calendar dates in YYYY-MM-DD form and weights in kilograms. Leave a blank for any missing weight. Avoid names or identifiers. The order of rows does not matter.

Each date pairs with the date seven days later in the second week. If one observation is absent, exclude both from the averages. Excluded pair indices start at 1 for the earliest date. The tool lists the missing dates as well. Fewer than three pairs produce no estimate. This cutoff is a software choice. Three observations cannot establish a dependable trend.

Change equals the second matched mean minus the first. Percentage uses the first mean as its denominator before rounding. A partial comparison can miss systematic differences on omitted days. Consider usual intake, travel, fluid shifts, training and any symptoms separately. The output cannot identify body composition or calculate an appropriate deficit.

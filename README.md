# Can I predict my half marathon time before I run it?

I'm running my first half marathon on March 20, 2027 at 7:30 am. Before I
started training, I had basically only run 5Ks, so I have no idea what my
time will be. I'm using my own training runs to try to predict it before
race day.

**My gut guess:** about 2:24:00 (11:00 per mile), which accounts for
getting tired in the later miles

**Current prediction:** coming soon

**Actual time:** coming March 20, 2027

## The data

`runs.csv` has every run I've tracked, updated as I train.

| Column | Meaning |
|---|---|
| date | Day of the run (YYYY-MM-DD) |
| distance_mi | Distance in miles |
| time | Total time (h:mm:ss) |
| effort | How it felt: easy, medium or hard |
| elevation_gain_ft | Total climbing in feet |
| notes | Anything that affected the run |

Effort is self-reported, so it's subjective. Blank means I didn't track it.

## Plan

1. Start with a standard race-time formula as a baseline
2. See if my own training data can beat it
3. Lock in a final prediction the day before the race
4. Compare it with my actual time
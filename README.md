# Can I predict my half marathon time before I run it?

I'm running my first half marathon on March 20, 2027 at 7:30 am. Before I
started training, I had basically only run 5Ks, so I have no idea what my
time will be. I'm using my own training runs to try to predict it before
race day.

**My gut guess:** about 2:24:00 (11:00 per mile), which accounts for
getting tired in the later miles

**Current prediction:** 2:18:46 (as of December 28, 2026)

| Date | Prediction | Based on |
|---|---|---|
| 2026-12-28 | 2:18:46 | Riegel formula, 3.1 mi hard run on 12/15 |

I think this is a little too fast. The formula only knows my 5K time, and
the longest run I've tracked so far is 3.64 miles, so it can't tell how I'll
hold up over 13.1. It's also really sensitive to one number. The standard
exponent is 1.06, but changing it to 1.15 moves the prediction to about 2:38,
which is almost 20 minutes slower. I trust my gut guess more for now, and
I'm hoping longer runs will show me which number actually fits me.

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

### Syncing from Strava

`sync_strava.py` adds new runs from Strava to `runs.csv` once a week. It
fills in everything except effort and notes, which I add by hand.

One-time setup:

1. Create an app at https://www.strava.com/settings/api and set the
   Authorization Callback Domain to `localhost`
2. Make a `.env` file next to the script with the app's Client ID and Client
   Secret (this file is gitignored):
   ```
   STRAVA_CLIENT_ID=12345
   STRAVA_CLIENT_SECRET=abc123
   ```
3. Run `python sync_strava.py --auth` and follow the prompts

## Plan

1. Start with a standard race-time formula as a baseline
2. See if my own training data can beat it
3. Lock in a final prediction the day before the race
4. Compare it with my actual time
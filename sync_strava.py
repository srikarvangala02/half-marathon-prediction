import csv
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

# Adds new Strava runs to runs.csv. Effort and notes are left blank to fill in by hand.
#   First time:   python sync_strava.py --auth
#   After that:   python sync_strava.py

HERE = Path(__file__).parent
ENV_FILE = HERE / ".env"
RUNS_FILE = HERE / "runs.csv"

METERS_PER_MILE = 1609.344
FEET_PER_METER = 3.28084


def read_env():
    env = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                env[key.strip()] = value.strip()
    return env


def write_env(env):
    ENV_FILE.write_text("".join(f"{key}={value}\n" for key, value in env.items()))


def post(url, data):
    body = urllib.parse.urlencode(data).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=body)) as response:
        return json.load(response)


def authorize(env):
    # One-time step: you approve access in the browser, then paste back the code Strava gives you
    params = {
        "client_id": env["STRAVA_CLIENT_ID"],
        "response_type": "code",
        "redirect_uri": "http://localhost",
        "approval_prompt": "force",
        "scope": "activity:read_all",
    }
    print("Open this link, click Authorize, then copy the code= part of the page address:")
    print("https://www.strava.com/oauth/authorize?" + urllib.parse.urlencode(params))
    code = input("Code: ").strip()
    tokens = post("https://www.strava.com/oauth/token", {
        "client_id": env["STRAVA_CLIENT_ID"],
        "client_secret": env["STRAVA_CLIENT_SECRET"],
        "code": code,
        "grant_type": "authorization_code",
    })
    env["STRAVA_REFRESH_TOKEN"] = tokens["refresh_token"]
    write_env(env)
    print("Saved. From now on just run: python sync_strava.py")


def get_access_token(env):
    tokens = post("https://www.strava.com/oauth/token", {
        "client_id": env["STRAVA_CLIENT_ID"],
        "client_secret": env["STRAVA_CLIENT_SECRET"],
        "refresh_token": env["STRAVA_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    })
    # Strava sometimes hands back a new refresh token, and the old one stops working
    if tokens["refresh_token"] != env["STRAVA_REFRESH_TOKEN"]:
        env["STRAVA_REFRESH_TOKEN"] = tokens["refresh_token"]
        write_env(env)
    return tokens["access_token"]


def get_runs_since(access_token, since_date):
    after = int(datetime.strptime(since_date, "%Y-%m-%d").timestamp())
    url = f"https://www.strava.com/api/v3/athlete/activities?after={after}&per_page=100"
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {access_token}"})
    with urllib.request.urlopen(request) as response:
        activities = json.load(response)
    return [a for a in activities if a["sport_type"] in ("Run", "TrailRun")]


def to_row(activity):
    seconds = activity["moving_time"]
    return {
        "date": activity["start_date_local"][:10],
        "distance_mi": f"{activity['distance'] / METERS_PER_MILE:.2f}",
        "time": f"{seconds // 3600}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}",
        "effort": "",
        "elevation_gain_ft": str(round(activity["total_elevation_gain"] * FEET_PER_METER)),
        "notes": "",
    }


def add_new_runs(activities):
    with open(RUNS_FILE, newline="") as f:
        existing = list(csv.DictReader(f))
    already_have = {(row["date"], row["distance_mi"]) for row in existing}

    new_rows = [to_row(a) for a in activities]
    new_rows = [row for row in new_rows if (row["date"], row["distance_mi"]) not in already_have]
    new_rows.sort(key=lambda row: row["date"])
    if not new_rows:
        return []

    # Start on a fresh line if the file doesn't already end with one
    needs_newline = not RUNS_FILE.read_text().endswith("\n")
    with open(RUNS_FILE, "a", newline="") as f:
        if needs_newline:
            f.write("\n")
        writer = csv.DictWriter(f, fieldnames=list(existing[0].keys()), lineterminator="\n")
        writer.writerows(new_rows)
    return new_rows


def main():
    env = read_env()
    if "--auth" in sys.argv:
        authorize(env)
        return

    with open(RUNS_FILE, newline="") as f:
        last_date = max(row["date"] for row in csv.DictReader(f))

    # Look from the start of the last logged day, so a second run that day isn't missed
    activities = get_runs_since(get_access_token(env), last_date)
    added = add_new_runs(activities)

    if added:
        print(f"Added {len(added)} run(s). Fill in effort and notes for:")
        for row in added:
            print(f"  {row['date']}  {row['distance_mi']} mi  {row['time']}")
    else:
        print("No new runs.")


if __name__ == "__main__":
    main()

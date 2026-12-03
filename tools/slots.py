"""List the posting slots to fill in a Friday batch run.

usage: python3 slots.py --last-due 2026-12-11T00:00:00+02:00 [--run-date 2026-12-04]

--last-due : dueAt of the latest post already scheduled on the Football History Slices channel
--run-date : the Friday the run happens on (default: today in Europe/Bucharest)

The batch covers every free slot after --last-due up to and including the Sunday 16 days after
the run Friday (that Sunday's third slot goes out at 00:00 on the Monday).

Each calendar day D (Iasi) has three slots: This Day in History 15:00 D, Stat of the Day 20:00 D,
and the third slot at 00:00 on D+1. The third slot belongs to day D (that evening in London/New York).
"""
import argparse, datetime as dt
from zoneinfo import ZoneInfo
IASI, LON, NY = ZoneInfo('Europe/Bucharest'), ZoneInfo('Europe/London'), ZoneInfo('America/New_York')
THIRD = {0: 'rotating pool', 1: 'rotating pool', 2: 'QUIZ reel', 3: 'rotating pool', 4: 'rotating pool', 5: 'rotating pool', 6: "THE STREETS WON'T FORGET"}
ap = argparse.ArgumentParser(); ap.add_argument('--last-due', required=True); ap.add_argument('--run-date')
a = ap.parse_args()
last = dt.datetime.fromisoformat(a.last_due).astimezone(IASI)
run = dt.date.fromisoformat(a.run_date) if a.run_date else dt.datetime.now(IASI).date()
end_sunday = run + dt.timedelta(days=16)
if end_sunday.weekday() != 6: print('WARNING: run date is not a Friday; end date', end_sunday, 'is not a Sunday')
slots = []
d = (last - dt.timedelta(days=2)).date()
while d <= end_sunday:
    for kind, hour, off in (('This Day in History', 15, 0), ('Stat of the Day', 20, 0), ('Third slot', 0, 1)):
        t = dt.datetime.combine(d + dt.timedelta(days=off), dt.time(hour), IASI)
        if t > last: slots.append((d, kind, t))
    d += dt.timedelta(days=1)
print(f'run {run} | last scheduled {last:%a %d %b %H:%M} | batch ends Sun {end_sunday:%d %b} | {len(slots)} slots')
for d, kind, t in slots:
    lt, nt = t.astimezone(LON), t.astimezone(NY)
    extra = f' [{THIRD[d.weekday()]}]' if kind == 'Third slot' else ''
    print(f'{t:%a %d %b %H:%M} Iasi | {lt:%H:%M} London | {nt:%H:%M} NY | {kind} of {d:%a %d %b}{extra}   dueAt={t.isoformat()}')

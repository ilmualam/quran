"""Fetches the official JAKIM prayer timetable for every zone used in tools/solat.py and writes
assets/data/solat/<ZONE>-<YEAR>.json. Runs in GitHub Actions (.github/workflows/solat-data.yml).
Source 1: www.e-solat.gov.my (JAKIM). Source 2: api.waktusolat.app (open mirror of JAKIM data).
A zone file is written only when a full year passes validation; otherwise the site falls back to calculation.
Past years (e.g. `python3 tools/solat_fetch.py 2024 2025`) fetch only WLY01, for the official Hijri dates."""
import json, os, sys, time, datetime as dt, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solat import CITIES, ZONES, solat_day

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{REPO}/assets/data/solat"
UA = {"User-Agent": "Mozilla/5.0 (quran.ilmualam.com timetable sync; +https://quran.ilmualam.com/waktu-solat/)"}
KEYS = ["imsak", "fajr", "syuruk", "dhuhr", "asr", "maghrib", "isha"]
MON = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
IMSAK_FIX = {}  # zone -> days where the feed's imsak was not Subuh - 10 (e.g. PLS01 publishes imsak = Subuh)
MON.update({"mac": 3, "mei": 5, "ogo": 8, "okt": 10, "dis": 12})  # e-solat uses Malay abbreviations


def get(url, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=UA), timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def mins(v):
    if isinstance(v, (int, float)):  # unix seconds
        t = dt.datetime.fromtimestamp(v, dt.timezone(dt.timedelta(hours=8)))
        return t.hour * 60 + t.minute
    h, m = str(v).split(":")[:2]
    return int(h) * 60 + int(m)


def esolat(zone, year):
    # period=year only serves the current year; period=duration serves any published year (e.g. next year's Ramadan),
    # and keeps JAKIM's own zone corrections (PRK07 Bukit Larut altitude) that the mirror drops.
    d = get(f"https://www.e-solat.gov.my/index.php?r=esolatApi/TakwimSolat&period=duration&zone={zone}",
            {"datestart": f"{year}-01-01", "dateend": f"{year}-12-31"})
    out = {}
    pt = d.get("prayerTime")
    for p in pt if isinstance(pt, list) else []:  # an unpublished zone/year answers {"data": [...]} with status NO_RECORD!
        dd, mm, yy = p["date"].split("-")
        day = dt.date(int(yy), MON[mm.lower()[:3]], int(dd))
        if day.year != year:
            continue
        fajr = mins(p["fajr"])
        out[day] = ([fajr - 10] + [mins(p[k]) for k in KEYS[1:]], p.get("hijri", ""))
        if p.get("imsak") and mins(p["imsak"]) != fajr - 10:
            IMSAK_FIX.setdefault(zone, []).append(day.isoformat())
    return out


def waktusolat(zone, year):
    out = {}
    for m in range(1, 13):
        d = get(f"https://api.waktusolat.app/v2/solat/{zone}?year={year}&month={m}")
        for p in d.get("prayers") or []:
            day = dt.date(year, m, int(p["day"]))
            fajr = mins(p["fajr"])
            out[day] = ([fajr - 10] + [mins(p[k]) for k in KEYS[1:]], p.get("hijri", ""))
            if p.get("imsak") and mins(p["imsak"]) != fajr - 10:
                IMSAK_FIX.setdefault(zone, []).append(day.isoformat())
        time.sleep(0.3)
    return out


def fix_typos(days, label=""):
    """A single day whose time jumps >=30 min away from both neighbours, which agree within 3 min, is a data-entry
    slip in the feed (e.g. WLY02 2027-01-10 Asar 14:50 between 15:49 and 15:50): take the neighbours' mean."""
    keys = sorted(days)
    for a, k, b in zip(keys, keys[1:], keys[2:]):
        t, pa, pb = days[k][0], days[a][0], days[b][0]
        for i in range(1, 7):
            if abs(pa[i] - pb[i]) <= 3 and min(abs(t[i] - pa[i]), abs(t[i] - pb[i])) >= 30:
                print(f"{label}: {k} {KEYS[i]} {t[i] // 60:02d}:{t[i] % 60:02d} looks like a typo, set to the neighbours' mean")
                t[i] = (pa[i] + pb[i]) // 2
                if i == 1:
                    t[0] = t[1] - 10
    return days


def valid(days, year, label=""):
    n = (dt.date(year, 12, 31) - dt.date(year, 1, 1)).days + 1
    if len(days) != n:
        return False
    bad = [(k.isoformat(), t) for k, (t, _) in sorted(days.items())
           if not (240 <= t[1] <= 420 and t[0] < t[1] < t[2] < t[3] < t[4] < t[5] < t[6] <= 1320)]
    if bad:
        print(f"{label}: {len(bad)} invalid day(s), e.g. {bad[:3]}")
    return not bad


def main():
    years = [int(a) for a in sys.argv[1:]] or [dt.date.today().year]
    os.makedirs(OUT, exist_ok=True)
    zones = sorted({c[5] for c in CITIES if c[5]} | {z[0] for z in ZONES})
    try:  # JAKIM's own zone list (codes, state, area names) via the waktusolat.app mirror; used for page wording
        zl = get("https://api.waktusolat.app/zones")
        if isinstance(zl, list) and zl and all(isinstance(x, dict) and x.get("jakimCode") for x in zl):
            json.dump(zl, open(f"{OUT}/zones.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
            listed = {x["jakimCode"] for x in zl}
            print("zone list:", len(zl), "zones; not in our table:", sorted(listed - set(zones)) or "none", "; not in JAKIM list:", sorted(set(zones) - listed) or "none")
    except Exception as e:
        print("zone list unavailable:", repr(e))
    ok, bad = [], []
    this_year = dt.date.today().year
    for year in years:
        # a past year only serves the Hijri calendar (tools/hijri.py), whose column is national: one zone is enough.
        # past years go straight to the monthly mirror; this year and next try e-solat first.
        past = year < this_year
        sources = (("waktusolat.app (JAKIM)", waktusolat),) if past else (("JAKIM e-solat", esolat), ("waktusolat.app (JAKIM)", waktusolat))
        for z in (["WLY01"] if past else zones):
            days, src = None, None
            for name, fn in sources:
                try:
                    got = fix_typos(fn(z, year), f"{z} {year} {name}")
                    if valid(got, year, f"{z} {year} {name}"):
                        days, src = got, name
                        break
                    print(f"{z} {year}: {name} returned {len(got)} days, failed validation")
                except Exception as e:  # network / format change: try the next source
                    print(f"{z} {year}: {name} error {e!r}")
            if IMSAK_FIX.get(z):
                print(f"{z} {year}: imsak set to Subuh - 10 on {len(IMSAK_FIX[z])} day(s) where the feed differed, e.g. {IMSAK_FIX[z][:3]}")
                IMSAK_FIX[z] = []
            if not days:
                bad.append(f"{z}-{year}")
                continue
            keys = sorted(days)
            c = next((c for c in CITIES if c[5] == z), None) or next((("", "", "", q[3], q[4]) for q in ZONES if q[0] == z))
            odd = [k.isoformat() for k in keys if max(abs(a - b) for a, b in zip(days[k][0][2:], solat_day(k.year, k.month, k.day, c[3], c[4])[2:])) > 10]
            if odd:  # kept as published, but flagged for a human to look at
                print(f"{z} {year}: {len(odd)} day(s) differ from the calculation by >10 min: {odd[:5]}")
            json.dump({"z": z, "y": year, "src": src, "fetched": dt.date.today().isoformat(),
                       "t": [days[k][0] for k in keys], "h": [days[k][1] for k in keys]},
                      open(f"{OUT}/{z}-{year}.json", "w"), separators=(",", ":"))
            ok.append(f"{z}-{year}")
            time.sleep(0.5)
    print("written:", len(ok), "| failed:", bad or "none")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

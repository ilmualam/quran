"""Malay translation from QuranEnc.com (Encyclopedia of the Translations of the Noble Quran).

Writes QuranEnc's own copy of the Abdullah Muhammad Basmeih translation (key `malay_basumayyah`) into the
"translation" field of data-surah/surah-1..114.json, exactly as QuranEnc publishes it, and records the version in
tools/quranenc.json so every page can credit "QuranEnc.com, versi X" (their re-publishing terms: no change to the
text, name the publisher and source, state the version, keep to the latest version).

Arabic and Rumi are left untouched. The script refuses to write anything if an ayah is missing or empty.

Run:  python3 tools/quranenc_fetch.py            (fetch and write; prints how many ayat changed)
      python3 tools/quranenc_fetch.py --check    (only report the published version vs tools/quranenc.json; exit 1 if newer)
Afterwards: python3 tools/validate_quran.py --update   (the translation checksums change on purpose)
"""
import json
import os
import re
import sys
import time
import urllib.request

SCR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(SCR)
KEY = "malay_basumayyah"
API = "https://quranenc.com/api/v1"
META = f"{SCR}/quranenc.json"
UA = {"User-Agent": "ilmualam-quran-build (+https://quran.ilmualam.com/)"}


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.loads(r.read().decode("utf8"))
        except Exception as ex:  # network hiccup or 5xx: back off and retry
            if i == tries - 1:
                raise SystemExit(f"QuranEnc request failed: {url}: {ex}")
            time.sleep(3 * (i + 1))


def published():
    """The catalogue entry for KEY (version, last_update, title), or None if the list doesn't carry it."""
    for lang in ("ms", ""):
        lst = get(f"{API}/translations/list/{lang}" if lang else f"{API}/translations/list").get("translations", [])
        for t in lst:
            if t.get("key") == KEY:
                return {k: t.get(k) for k in ("key", "version", "last_update", "title", "language_iso_code")}
    return None


def main():
    check = "--check" in sys.argv
    pub = published()
    old = json.load(open(META, encoding="utf8")) if os.path.exists(META) else {}
    print("QuranEnc catalogue entry:", json.dumps(pub, ensure_ascii=False))
    if check:
        if pub and str(pub.get("version")) != str(old.get("version")):
            print(f"New QuranEnc version: {pub.get('version')} (site has {old.get('version')})")
            sys.exit(1)
        print("Site is on the latest QuranEnc version")
        return

    new, foot = {}, 0
    for n in range(1, 115):
        res = get(f"{API}/translation/sura/{KEY}/{n}").get("result", [])
        rows = {int(r["aya"]): r for r in res if str(r.get("sura")) == str(n)}
        new[n] = rows
        foot += sum(1 for r in res if (r.get("footnotes") or "").strip())
        time.sleep(0.3)  # polite: 114 requests, no stated rate limit

    changed, total, errs, samples = 0, 0, [], []
    data = {}
    for n in range(1, 115):
        path = f"{REPO}/data-surah/surah-{n}.json"
        d = json.load(open(path, encoding="utf8"))
        for v in d:
            r = new[n].get(v["id"])
            t = (r or {}).get("translation", "")
            t = t.strip() if isinstance(t, str) else ""
            if not t:
                errs.append(f"{n}:{v['id']}")
                continue
            total += 1
            if t != v["translation"]:
                changed += 1
                if len(samples) < 15:
                    samples.append((f"{n}:{v['id']}", v["translation"], t))
                v["translation"] = t
        if len(new[n]) != len(d):
            errs.append(f"surah {n}: QuranEnc has {len(new[n])} ayat, site has {len(d)}")
        data[path] = d
    if errs:
        sys.exit("Nothing written. Missing or empty from QuranEnc: " + ", ".join(errs[:30]))

    for path, d in data.items():
        open(path, "w", encoding="utf8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=4))
    meta = {"key": KEY, "version": (pub or {}).get("version") or old.get("version"),
            "last_update": (pub or {}).get("last_update") or old.get("last_update"),
            "title": (pub or {}).get("title") or old.get("title"),
            "fetched": time.strftime("%Y-%m-%d", time.gmtime()), "footnotes": foot}
    open(META, "w", encoding="utf8", newline="\n").write(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print(f"QuranEnc {KEY}: {total} ayat written, {changed} differ from the previous text, {foot} with footnotes")
    for ref, a, b in samples:
        print(f"--- {ref}\n  was: {a}\n  now: {b}")
    if any(re.search(r"\[\d+\]", v["translation"]) for d in data.values() for v in d):
        print("Note: some ayat carry footnote markers like [1]")


if __name__ == "__main__":
    main()

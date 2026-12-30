"""Path-based URLs of the surah pages, in one place. Every reference to a surah or an ayah links to the static page
(/surah-<slug>/#ayat-N), which crawlers can follow; the audio reader (/#surah-N) is only opened by buttons (listen()).
surl() in assets/js/alat.js and refa() in assets/js/nama.js build the same URLs; tools/validate_site.py checks every one."""
import re
from surahs import S


def slug(name):
    return "surah-" + re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")


SLUG = {n: slug(S[n][1]) for n in range(1, 115)}
assert len(set(SLUG.values())) == 114


def surah(s):
    return f"/{SLUG[s]}/"


def ayah(s, a):
    return f"/{SLUG[s]}/#ayat-{a}"


def listen(s, a=None, text="▶ Dengar", cls="dgr"):
    """Button that opens the audio reader (handled in assets/js/quran-home.js). A button, not a link: the reader needs
    JavaScript anyway, and crawlers would see 6,236 links to the home page."""
    lab = f' aria-label="Dengar {s}:{a} dalam pembaca"' if a else ""
    ref = f"{s}:{a}" if a else str(s)
    return f'<button class="{cls}" type="button" data-dengar="{ref}"{lab}>{text}</button>'

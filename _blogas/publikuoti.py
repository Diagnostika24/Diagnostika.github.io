#!/usr/bin/env python3
"""
Diagnostika24 blogo generatorius.

  _blogas/eile/*.md    – suplanuoti straipsniai (nematomi svetainėje)
  _blogas/irasai/*.md  – paskelbti straipsniai (šaltiniai)
  blogas/              – sugeneruoti HTML puslapiai (matomi svetainėje)

Paleidimas:  python _blogas/publikuoti.py
  1) eilės straipsnius, kurių `data` <= šiandien (Vilniaus laiku), perkelia į irasai/;
  2) iš naujo sugeneruoja blogas/*.html, blogas/index.html ir sitemap.xml.

Straipsnio failas – Markdown su antrašte:
---
pavadinimas: Dega „Check Engine“ lemputė: ką daryti?
aprasymas: Trumpas aprašymas Google paieškai (iki ~155 simbolių).
data: 2026-12-01
adresas: check-engine-lempute        (puslapio adresas: /blogas/check-engine-lempute.html)
tema: Gedimai                          (nebūtina)
---
Tekstas Markdown formatu: ## antraštės, **paryškinta**, [nuoroda](url), sąrašai, lentelės, > patarimas.

Priklausomybių nėra – veikia su paprastu Python 3.
"""
import datetime as dt
import html
import json
import os
import re
import shutil
import sys

try:
    from zoneinfo import ZoneInfo
    SIANDIEN = dt.datetime.now(ZoneInfo("Europe/Vilnius")).date()
except Exception:  # Windows be tzdata
    SIANDIEN = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=2)).date()

if os.environ.get("BLOGAS_DATA"):  # tik bandymams: apsimesti, kad šiandien kita diena
    SIANDIEN = dt.date.fromisoformat(os.environ["BLOGAS_DATA"])

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SAKNIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EILE = os.path.join(SAKNIS, "_blogas", "eile")
IRASAI = os.path.join(SAKNIS, "_blogas", "irasai")
SABLONAI = os.path.join(SAKNIS, "_blogas", "sablonai")
BLOGAS = os.path.join(SAKNIS, "blogas")
SVETAINE = "https://diagnostika24.lt"

# Statiniai puslapiai sitemap'ui
PUSLAPIAI = ["/", "/patikra-pries-pirkima.html", "/atvejai.html", "/vilnius/"]
# Puslapiai, kuriuose meniu įterpiamas tarp <!-- MENIU --> ir <!-- /MENIU -->
MENIU_PUSLAPIAI = ["index.html", "atvejai.html", "patikra-pries-pirkima.html", "vilnius/index.html"]
# Vilniaus puslapyje tie patys meniu punktai veda į jo paties blokus, kad lankytojas nepatektų į Kauno kainas
MENIU_NUORODOS = {
    "vilnius/index.html": {
        "/#paslaugos": "#paslaugos",
        "/#skaiciuokle": "#skaiciuokle",
        "/patikra-pries-pirkima.html": "#patikra",
        "/#zona": "#zona",
        "/#kontaktai": "#kontaktai",
        "/#atsiliepimai": "#atsiliepimai",
    },
}

PASKELBTI = set()  # paskelbtų straipsnių adresai (pildoma generuojant)

MENESIAI = ["sausio", "vasario", "kovo", "balandžio", "gegužės", "birželio", "liepos",
            "rugpjūčio", "rugsėjo", "spalio", "lapkričio", "gruodžio"]


def lt_data(d):
    return f"{d.year} m. {MENESIAI[d.month - 1]} {d.day} d."


# ---------- Markdown (paprastas, be priklausomybių) ----------

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)

    def nuoroda(m):
        tekstas, url = m.group(1), m.group(2).replace('"', "%22")
        # Nuoroda į dar nepaskelbtą straipsnį – rodom kaip tekstą, kol jis bus paskelbtas
        bm = re.match(r"^/blogas/([a-z0-9-]+)\.html", url)
        if bm and bm.group(1) not in PASKELBTI:
            return tekstas
        isorine = url.startswith("http") and not url.startswith(SVETAINE)
        extra = ' target="_blank" rel="noopener"' if isorine else ""
        return f'<a href="{url}"{extra}>{tekstas}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", nuoroda, t)
    return t


def slug(t):
    t = t.lower()
    for a, b in zip("ąčęėįšųūž", "aceeisuuz"):
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def markdown(md):
    eil = md.replace("\r\n", "\n").split("\n")
    out, i, turinys = [], 0, []
    while i < len(eil):
        s = eil[i]
        if not s.strip():
            i += 1
            continue
        m = re.match(r"^(#{2,4})\s+(.*)$", s)
        if m:
            lyg = len(m.group(1))
            tekstas = m.group(2).strip()
            aid = slug(tekstas)
            if lyg == 2:
                turinys.append((aid, tekstas))
            out.append(f'<h{lyg} id="{aid}">{inline(tekstas)}</h{lyg}>')
            i += 1
            continue
        if s.startswith("|"):
            bl = []
            while i < len(eil) and eil[i].startswith("|"):
                bl.append([c.strip() for c in eil[i].strip().strip("|").split("|")])
                i += 1
            galva, kunas = bl[0], [r for r in bl[1:] if not all(re.match(r"^:?-+:?$", c) for c in r)]
            h = "".join(f"<th>{inline(c)}</th>" for c in galva)
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in kunas)
            out.append(f'<div class="lentele"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            continue
        if s.startswith(">"):
            bl = []
            while i < len(eil) and eil[i].startswith(">"):
                bl.append(eil[i][1:].strip())
                i += 1
            out.append(f'<aside class="patarimas">{inline(" ".join(bl))}</aside>')
            continue
        if re.match(r"^\s*[-*]\s+", s) or re.match(r"^\s*\d+[.)]\s+", s):
            tvark = bool(re.match(r"^\s*\d+[.)]\s+", s))
            tag = "ol" if tvark else "ul"
            pat = r"^\s*\d+[.)]\s+" if tvark else r"^\s*[-*]\s+"
            items = []
            while i < len(eil) and (re.match(pat, eil[i]) or (eil[i].startswith("  ") and items)):
                if re.match(pat, eil[i]):
                    items.append(re.sub(pat, "", eil[i]))
                else:
                    items[-1] += " " + eil[i].strip()
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        bl = []
        while i < len(eil) and eil[i].strip() and not re.match(r"^(#{2,4}\s|\||>|\s*[-*]\s+|\s*\d+[.)]\s+)", eil[i]):
            bl.append(eil[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(bl))}</p>")
    return "\n".join(out), turinys


# ---------- Straipsniai ----------

def skaityti(kelias):
    with open(kelias, encoding="utf-8-sig") as f:
        tekstas = f.read().replace("\r\n", "\n")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", tekstas, re.S)
    if not m:
        raise SystemExit(f"Nėra antraštės (---) faile {kelias}")
    meta = {}
    for e in m.group(1).splitlines():
        if ":" in e:
            k, v = e.split(":", 1)
            meta[k.strip()] = v.strip()
    for k in ("pavadinimas", "aprasymas", "data", "adresas"):
        if not meta.get(k):
            raise SystemExit(f"Trūksta '{k}' faile {kelias}")
    meta["data"] = dt.date.fromisoformat(meta["data"])
    meta["adresas"] = slug(meta["adresas"])
    meta["md"] = m.group(2)
    meta["failas"] = kelias
    return meta


def perkelti_is_eiles():
    perkelta = []
    if not os.path.isdir(EILE):
        return perkelta
    for f in sorted(os.listdir(EILE)):
        if not f.endswith(".md"):
            continue
        kel = os.path.join(EILE, f)
        if skaityti(kel)["data"] <= SIANDIEN:
            shutil.move(kel, os.path.join(IRASAI, f))
            perkelta.append(f)
    return perkelta


def meniu():
    with open(os.path.join(SAKNIS, "_blogas", "meniu.html"), encoding="utf-8-sig") as f:
        return f.read().strip()


def atnaujinti_meniu():
    """Įrašo bendrą meniu (_blogas/meniu.html) į statinius puslapius."""
    m = meniu()
    for p in MENIU_PUSLAPIAI:
        kel = os.path.join(SAKNIS, p)
        pm = m
        for is_, i in MENIU_NUORODOS.get(p, {}).items():
            pm = pm.replace(f'href="{is_}"', f'href="{i}"')
        with open(kel, encoding="utf-8", newline="") as f:
            t = f.read()
        naujas, n = re.subn(r"<!-- MENIU -->.*?<!-- /MENIU -->",
                            lambda _: "<!-- MENIU -->\n" + pm + "\n<!-- /MENIU -->", t, count=1, flags=re.S)
        if n and naujas != t:
            with open(kel, "w", encoding="utf-8", newline="") as f:
                f.write(naujas)


def sablonas(vardas):
    with open(os.path.join(SABLONAI, vardas), encoding="utf-8") as f:
        return f.read().replace("{{MENIU}}", meniu())


def pildyti(t, **kv):
    for k, v in kv.items():
        t = t.replace("{{" + k + "}}", v)
    return t


def kortele(s):
    tema = f'<span class="tema">{html.escape(s.get("tema", ""))}</span>' if s.get("tema") else ""
    return (f'<a class="kortele" href="/blogas/{s["adresas"]}.html">'
            f'<div class="meta">{tema}<time datetime="{s["data"]}">{lt_data(s["data"])}</time></div>'
            f'<h3>{html.escape(s["pavadinimas"])}</h3>'
            f'<p>{html.escape(s["aprasymas"])}</p>'
            f'<span class="skaityti">Skaityti →</span></a>')


def generuoti():
    straipsniai = [skaityti(os.path.join(IRASAI, f)) for f in sorted(os.listdir(IRASAI)) if f.endswith(".md")]
    straipsniai = [s for s in straipsniai if s["data"] <= SIANDIEN]
    straipsniai.sort(key=lambda s: s["data"], reverse=True)

    adresai = [s["adresas"] for s in straipsniai]
    if len(adresai) != len(set(adresai)):
        raise SystemExit("Du straipsniai turi tą patį 'adresas'")
    PASKELBTI.clear()
    PASKELBTI.update(adresai)

    # Išvalom senus sugeneruotus straipsnius (paliekam blogas.css ir kt.)
    os.makedirs(BLOGAS, exist_ok=True)
    for f in os.listdir(BLOGAS):
        if f.endswith(".html"):
            os.remove(os.path.join(BLOGAS, f))

    t_str = sablonas("straipsnis.html")
    for s in straipsniai:
        turinys_html, turinys = markdown(s["md"])
        zodziai = len(re.findall(r"\w+", s["md"]))
        min_ = max(1, round(zodziai / 200))
        url = f"{SVETAINE}/blogas/{s['adresas']}.html"
        kiti = [k for k in straipsniai if k is not s][:3]
        kiti_html = ("<section class=\"kiti\"><h2>Daugiau straipsnių</h2><div class=\"korteles\">"
                     + "".join(kortele(k) for k in kiti) + "</div></section>") if kiti else ""
        toc = ("<nav class=\"turinys\" aria-label=\"Turinys\"><div class=\"turinys-pav\">Turinys</div><ol>"
               + "".join(f'<li><a href="#{a}">{inline(t)}</a></li>' for a, t in turinys)
               + "</ol></nav>") if len(turinys) >= 3 else ""
        schema = {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": s["pavadinimas"],
            "description": s["aprasymas"],
            "datePublished": s["data"].isoformat(),
            "dateModified": s.get("atnaujinta", s["data"].isoformat()),
            "inLanguage": "lt",
            "mainEntityOfPage": url,
            "image": f"{SVETAINE}/og-image.jpg",
            "author": {"@type": "Organization", "name": "Diagnostika24", "url": SVETAINE + "/"},
            "publisher": {"@type": "Organization", "name": "Diagnostika24",
                          "logo": {"@type": "ImageObject", "url": f"{SVETAINE}/logo.svg"}},
        }
        trupiniai = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Diagnostika24", "item": SVETAINE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blogas", "item": SVETAINE + "/blogas/"},
                {"@type": "ListItem", "position": 3, "name": s["pavadinimas"], "item": url},
            ],
        }
        puslapis = pildyti(
            t_str,
            PAVADINIMAS=html.escape(s["pavadinimas"]),
            APRASYMAS=html.escape(s["aprasymas"], quote=True),
            URL=url,
            DATA_ISO=s["data"].isoformat(),
            DATA=lt_data(s["data"]),
            MIN=str(min_),
            TEMA=html.escape(s.get("tema", "Patarimai")),
            TURINYS=toc,
            TEKSTAS=turinys_html,
            KITI=kiti_html,
            SCHEMA=json.dumps(schema, ensure_ascii=False, indent=2),
            TRUPINIAI=json.dumps(trupiniai, ensure_ascii=False, indent=2),
        )
        with open(os.path.join(BLOGAS, s["adresas"] + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(puslapis)

    sarasas = "".join(kortele(s) for s in straipsniai) or '<p class="tuscia">Straipsniai netrukus.</p>'
    with open(os.path.join(BLOGAS, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(pildyti(sablonas("sarasas.html"), KORTELES=sarasas))

    # sitemap.xml
    eil = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in PUSLAPIAI:
        eil.append(f"  <url><loc>{SVETAINE}{p}</loc></url>")
    if straipsniai:
        eil.append(f"  <url><loc>{SVETAINE}/blogas/</loc><lastmod>{straipsniai[0]['data']}</lastmod></url>")
    for s in straipsniai:
        eil.append(f"  <url><loc>{SVETAINE}/blogas/{s['adresas']}.html</loc>"
                   f"<lastmod>{s.get('atnaujinta', s['data'].isoformat())}</lastmod></url>")
    eil.append("</urlset>")
    with open(os.path.join(SAKNIS, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(eil) + "\n")
    return straipsniai


if __name__ == "__main__":
    os.makedirs(EILE, exist_ok=True)
    os.makedirs(IRASAI, exist_ok=True)
    perkelta = perkelti_is_eiles()
    atnaujinti_meniu()
    st = generuoti()
    laukia = sorted(f for f in os.listdir(EILE) if f.endswith(".md"))
    print(f"Šiandien: {SIANDIEN}")
    print(f"Paskelbta dabar: {', '.join(perkelta) or '–'}")
    print(f"Iš viso paskelbta: {len(st)}")
    print(f"Laukia eilėje: {', '.join(laukia) or '–'}")

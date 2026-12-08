#!/usr/bin/env python3
"""Noct : génère les pages HTML statiques de public/ (FR + EN).

Outil d'édition uniquement : le site livré est du HTML statique, sans build.
Usage : python3 _outils/generer_site.py   (depuis site/)
Les textes viennent de la page GitHub d'origine (_base-github) et des extraits validés.
"""
import json
from pathlib import Path

SITE = "https://noctgame.fr"
OUT = Path(__file__).resolve().parent.parent / "public"
LASTMOD = "2026-12-08"

DL_MAC = "https://github.com/Milo-lusseau/noct/releases/latest/download/Noct-Demo-Mac.zip"
DL_WIN = "https://github.com/Milo-lusseau/noct/releases/latest/download/Noct-Demo-Windows.zip"
RELEASES = "https://github.com/Milo-lusseau/noct/releases"
REPO = "https://github.com/Milo-lusseau/noct"
ITCH = "https://milo-lusseau.itch.io/noct"
ITCH_PROFILE = "https://milo-lusseau.itch.io"
PORTFOLIO = "https://milolusseau.com"
LINKEDIN = "https://www.linkedin.com/in/milo-lusseau"
GITHUB = "https://github.com/Milo-lusseau"
MAIL = "contact@noctgame.fr"

ROUTES = {
    "home": ("/", "/en/"),
    "univers": ("/univers/", "/en/world/"),
    "bestiaire": ("/bestiaire/", "/en/bestiary/"),
    "captures": ("/captures/", "/en/screenshots/"),
    "presse": ("/presse/", "/en/press/"),
    "legal": ("/mentions-legales/", "/en/legal/"),
}
NAV = ["univers", "bestiaire", "captures", "presse"]
LABEL = {
    "fr": {"home": "Accueil", "univers": "Univers", "bestiaire": "Bestiaire", "captures": "Captures", "presse": "Presse", "legal": "Mentions légales"},
    "en": {"home": "Home", "univers": "World", "bestiaire": "Bestiary", "captures": "Screenshots", "presse": "Press", "legal": "Legal notice"},
}

CUR = ' aria-current="page"'
LAZY = ' loading="lazy"'

def url(key, lang):
    return ROUTES[key][0 if lang == "fr" else 1]

def absu(path):
    return SITE + path

ICO_DL = ('<svg class="btn-ico" viewBox="0 0 8 8" width="24" height="24" aria-hidden="true" shape-rendering="crispEdges">'
          '<path fill="currentColor" d="M3 0h2v4h2v1H6v1H5v1H3V6H2V5H1V4h2z"/><path fill="currentColor" d="M0 7h8v1H0z"/></svg>')
ICO_PREV = '<svg viewBox="0 0 10 10" aria-hidden="true" shape-rendering="crispEdges"><path fill="currentColor" d="M4 1h2v1H5v1H4v1h6v2H4v1h1v1h1v1H4V8H3V7H2V6H1V4h1V3h1V2h1z"/></svg>'
ICO_NEXT = '<svg viewBox="0 0 10 10" aria-hidden="true" shape-rendering="crispEdges"><path fill="currentColor" d="M4 1h2v1h1v1h1v1h1v2H8v1H7v1H6v1H4V8h1V7h1V6H0V4h6V3H5V2H4z"/></svg>'
ICO_CLOSE = '<svg viewBox="0 0 10 10" aria-hidden="true" shape-rendering="crispEdges"><path fill="currentColor" d="M1 1h2v1h1v1h2V2h1V1h2v2H8v1H7v2h1v1h1v2H7V8H6V7H4v1H3v1H1V7h1V6h1V4H2V3H1z"/></svg>'
ICO_LOCK = '<svg class="lock" viewBox="0 0 12 12" aria-hidden="true" shape-rendering="crispEdges"><path fill="currentColor" d="M4 1h4v1h1v3h1v6H2V5h1V2h1zm0 2v2h4V3H8V2H4zm1 4v2h2V7z"/></svg>'

# ---------------------------------------------------------------- données

SHOTS = [  # fichier, l, h, png presse, légende FR, légende EN, alt FR, alt EN
    ("05-combat", 1372, 861, "noct-capture-01-combat.png",
     "Combat au Grand Carrousel", "Fight at the Great Carousel",
     "Combat contre le Maître des Manèges, au pied d’un grand carrousel de lumières, sous une lune pleine.",
     "Fighting the Carousel Master at the foot of a great carousel of lights, under a full moon."),
    ("04-ecran-titre", 1372, 860, "noct-capture-02-ecran-titre.png",
     "L’écran titre", "The title screen",
     "L’écran titre : le logo NOCT en lettres pixel sous une lune, au-dessus de montagnes et de sapins, avec le menu Continuer, Parties, Code secret, Options, Quitter.",
     "The title screen: the NOCT logo in pixel letters under a moon, above mountains and pine trees, with the in-game menu (Continue, Saves, Secret code, Options, Quit)."),
    ("02-horloge-hibou", 1372, 861, "noct-capture-03-horloge-hibou.png",
     "Les Nuits Blanches", "Sleepless Nights",
     "Dans un monde de nuit, des horloges arrêtées et un hibou ; le texte dit : « Tic. Tac. Le temps ne passe plus ici : chaque nuit blanche s’est arrêtée. »",
     "A night world of stopped clocks and an owl; the on-screen text reads (in French): “Tick. Tock. Time no longer passes here: every sleepless night has stopped.”"),
    ("06-horloge-saut", 1372, 861, "noct-capture-04-horloge-saut.png",
     "Plateformes à leviers", "Lever platforms",
     "Noct devant une plateforme de cuivre ; un message explique que ces plateformes ne bougent que lorsque tous les leviers sont actionnés.",
     "Noct in front of a copper platform; a message explains that these platforms only move once every lever has been pulled."),
    ("07-carte-du-reve", 823, 505, "noct-capture-05-carte-du-reve.png",
     "La carte du rêve", "The dream map",
     "La carte du rêve du chapitre 2 : la liste des lieux, de la Gare de l’Envers jusqu’au Grand Carrousel, et le tracé du chemin parcouru.",
     "The chapter 2 dream map: the list of places, from the Inside-Out Station to the Great Carousel, and the path travelled so far."),
    ("08-menu-pause", 823, 505, "noct-capture-06-menu-pause.png",
     "Le menu pause", "The pause menu",
     "Le menu pause : reprendre, journal des quêtes, carte et voyage, souvenirs, dernière lanterne, options, et le rappel de toutes les commandes clavier.",
     "The pause menu: resume, quest journal, map and travel, memories, last lantern, options, and a reminder of every keyboard control."),
]
SHOT = {s[0]: s for s in SHOTS}
KEYART_ALT = {
    "fr": "Illustration principale de Noct : sous une lune pleine, une immense ombre aux yeux bleus domine la petite âme lumineuse de Noct.",
    "en": "Noct key art: under a full moon, a towering shadow with blue eyes looms over Noct’s small glowing soul.",
}
AME_ALT = {
    "fr": "L’âme de Noct, un cercle pâle à demi consumé par des rayons dorés, comme une lune qui s’éclipse.",
    "en": "Noct’s soul: a pale circle half-consumed by golden rays, like a moon in eclipse.",
}

# slug, frames, idle, act, w, nom FR, nom EN, chapitre, ligne FR, ligne EN
BOSSES = [
    ("hurleur", 16, "0-7", "8-15", 3072, "Le Hurleur", "The Howler", 1,
     "Il crie ce que tu te tais.", "It screams what you keep quiet."),
    ("insomnie", 16, "0-7", "8-15", 3072, "L’Insomnie", "Insomnia", 1,
     "Un réveil qui refuse de sonner minuit.", "An alarm clock that refuses to strike midnight."),
    ("placard", 24, "0-9", "10-23", 4608, "Le Placard", "The Wardrobe", 1,
     "Ce qui attend derrière les portes, une fois la lumière éteinte.", "What waits behind the doors once the light goes out."),
    ("censeur", 12, "0-5", "6-11", 2304, "Le Censeur", "The Censor", 2,
     "Il barre les pages et garde le livre.", "It strikes out the pages and guards the book."),
    ("la-fanee", 12, "0-6", "7-11", 2304, "La Fanée", "The Withered One", 2,
     "Au fond de la serre, une fleur qui ne s’ouvre plus.", "Deep in the greenhouse, a flower that will not open again."),
    ("funambule", 16, "0-7", "8-15", 3072, "Le Funambule", "The Tightrope Walker", 2,
     "Il marche sur un fil, la ville à l’envers.", "It walks a wire over a city turned upside down."),
    ("maitre-des-maneges", 16, "0-6", "7-15", 3072, "Le Maître des Manèges", "The Carousel Master", 2,
     "Un carrousel, mille lumières, un seul maître.", "One carousel, a thousand lights, a single master."),
    ("oubli", 16, "0-7", "8-15", 3072, "L’Oubli", "Oblivion", 2,
     "Au bout de la digue, il efface jusqu’aux noms.", "At the end of the seawall, it erases even names."),
]
SECRETS = [("Le Grand Reflet", "The Great Reflection"), ("Le Gardien", "The Guardian")]

# ---------------------------------------------------------------- textes partagés

TX = {
 "fr": {
  "skip": "Aller au contenu", "nav": "Navigation principale", "menu": "Menu", "download": "Télécharger",
  "brand": "Noct, accueil", "lang_group": "Langue", "other_lang_label": "English version",
  "foot_made": "Conçu et développé par <strong>Milo Lusseau</strong> &amp; <strong>Rayane Taaroust</strong>.",
  "foot_milo": "Milo Lusseau :",
  "foot_site": "Le site", "foot_credits": "Crédits",
  "credits": [
    "Jeu réalisé avec Unity 6. Contrôleur de personnage inspiré de <em>Celeste Movement</em>, de Mix and Jam.",
    "Polices : Pixelify Sans et Newsreader, sous licence SIL Open Font (OFL).",
    "Cette démo est une version de travail (v0.3) : elle peut contenir des bugs et évoluera.",
  ],
  "versions": "Code et versions sur GitHub", "itch": "Noct sur itch.io",
  "lb": "Visionneuse d’images", "lb_prev": "Image précédente", "lb_next": "Image suivante", "lb_close": "Fermer",
  "crumbs": "Fil d’Ariane",
 },
 "en": {
  "skip": "Skip to content", "nav": "Main navigation", "menu": "Menu", "download": "Download",
  "brand": "Noct, home", "lang_group": "Language", "other_lang_label": "Version française",
  "foot_made": "Designed and developed by <strong>Milo Lusseau</strong> &amp; <strong>Rayane Taaroust</strong>.",
  "foot_milo": "Milo Lusseau:",
  "foot_site": "The site", "foot_credits": "Credits",
  "credits": [
    "Made with Unity 6. Character controller inspired by <em>Celeste Movement</em> by Mix and Jam.",
    "Fonts: Pixelify Sans and Newsreader, under the SIL Open Font License (OFL).",
    "This demo is a work-in-progress build (v0.3): it may contain bugs and will keep evolving.",
  ],
  "versions": "Code and releases on GitHub", "itch": "Noct on itch.io",
  "lb": "Image viewer", "lb_prev": "Previous image", "lb_next": "Next image", "lb_close": "Close",
  "crumbs": "Breadcrumb",
 },
}

# ---------------------------------------------------------------- JSON-LD

MILO_ID = "https://milolusseau.com/#person"
RAYANE_ID = SITE + "/#rayane-taaroust"
GAME_ID = SITE + "/#game"
SITE_ID = SITE + "/#website"

def person_milo():
    return {"@type": "Person", "@id": MILO_ID, "name": "Milo Lusseau", "url": PORTFOLIO,
            "sameAs": [LINKEDIN, GITHUB, ITCH_PROFILE]}

def person_rayane():
    return {"@type": "Person", "@id": RAYANE_ID, "name": "Rayane Taaroust"}

def website(lang):
    return {"@type": "WebSite", "@id": SITE_ID, "name": "Noct", "alternateName": "Noct : au-delà de la porte",
            "url": SITE + "/", "inLanguage": ["fr-FR", "en"], "publisher": {"@id": MILO_ID}}

def videogame(lang):
    fr = lang == "fr"
    return {
        "@type": "VideoGame", "@id": GAME_ID,
        "name": "Noct",
        "alternateName": "Noct : au-delà de la porte",
        "description": ("Jeu de plateforme 2D narratif en pixel art. Pour retrouver son corps, Noct doit traverser ses propres cauchemars. "
                        "Démo gratuite v0.3 (chapitres 1 et 2) pour Mac et Windows.") if fr else
                       ("A narrative 2D pixel-art platformer. To get his body back, Noct has to cross his own nightmares. "
                        "Free demo v0.3 (chapters 1 and 2) for Mac and Windows."),
        "genre": ["Plateforme", "Jeu narratif", "Pixel art"] if fr else ["Platformer", "Narrative game", "Pixel art"],
        "gamePlatform": ["Mac", "Windows"],
        "operatingSystem": "macOS (Apple Silicon, Intel), Windows 64 bits" if fr else "macOS (Apple Silicon, Intel), Windows 64-bit",
        "applicationCategory": "Game",
        "playMode": "SinglePlayer",
        "keywords": ("Noct, jeu de plateforme, pixel art, jeu narratif, jeu indépendant, Unity 6, démo gratuite, Mac, Windows" if fr else
                     "Noct, platformer, pixel art, narrative game, indie game, Unity 6, free demo, Mac, Windows"),
        "url": absu(url("home", lang)),
        "inLanguage": "fr-FR" if fr else "en",
        "image": absu("/assets/og.png"),
        "screenshot": [absu(f"/assets/img/{s[0]}.webp") for s in SHOTS],
        "author": [{"@id": MILO_ID}, {"@id": RAYANE_ID}],
        "creator": [{"@id": MILO_ID}, {"@id": RAYANE_ID}],
        "publisher": {"@id": MILO_ID},
        "copyrightYear": 2026,
        "softwareVersion": "0.3",
        "sameAs": [ITCH, REPO],
        "offers": {
            "@type": "Offer", "price": "0", "priceCurrency": "EUR",
            "availability": "https://schema.org/InStock",
            "url": absu(url("home", lang)) + ("#telecharger" if fr else "#download"),
            "category": "free",
        },
    }

def breadcrumb(key, lang):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Noct", "item": absu(url("home", lang))},
        {"@type": "ListItem", "position": 2, "name": LABEL[lang][key], "item": absu(url(key, lang))},
    ]}

def webpage(key, lang, name, desc):
    return {"@type": "WebPage", "@id": absu(url(key, lang)) + "#webpage", "url": absu(url(key, lang)), "name": name,
            "description": desc, "inLanguage": "fr-FR" if lang == "fr" else "en", "isPartOf": {"@id": SITE_ID},
            "about": {"@id": GAME_ID}}

def ld(graph):
    s = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + s.replace("</", "<\\/") + "\n</script>"

# ---------------------------------------------------------------- gabarit

def head(lang, key, title, desc, graph, preload_img=None, og_desc=None, noindex=False, path=None, alt_path=None):
    fr = lang == "fr"
    p = path or url(key, lang)
    out = [
        "<!doctype html>",
        f'<html lang="{"fr" if fr else "en"}">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{title}</title>",
        f'<meta name="description" content="{desc}">',
        '<meta name="theme-color" content="#12152b">',
        '<meta name="color-scheme" content="dark">',
        '<meta name="author" content="Milo Lusseau, Rayane Taaroust">',
    ]
    if noindex:
        out.append('<meta name="robots" content="noindex, follow">')
    else:
        out.append(f'<link rel="canonical" href="{absu(p)}">')
        if key:
            fr_u, en_u = absu(url(key, "fr")), absu(url(key, "en"))
            out += [f'<link rel="alternate" hreflang="fr" href="{fr_u}">',
                    f'<link rel="alternate" hreflang="en" href="{en_u}">',
                    f'<link rel="alternate" hreflang="x-default" href="{fr_u}">']
    og_d = og_desc or desc
    out += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Noct">',
        f'<meta property="og:locale" content="{"fr_FR" if fr else "en_US"}">',
        f'<meta property="og:locale:alternate" content="{"en_US" if fr else "fr_FR"}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{og_d}">',
        f'<meta property="og:url" content="{absu(p)}">',
        f'<meta property="og:image" content="{SITE}/assets/og.png">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        ('<meta property="og:image:alt" content="Logo NOCT en pixel art devant une lune pleine et une ombre géante aux yeux bleus. Démo gratuite, Mac et Windows.">' if fr else
         '<meta property="og:image:alt" content="The NOCT pixel-art logo in front of a full moon and a giant shadow with blue eyes. Free demo, Mac and Windows.">'),
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{og_d}">',
        f'<meta name="twitter:image" content="{SITE}/assets/og.png">',
        f'<meta name="twitter:image:alt" content="{"Logo NOCT en pixel art devant une lune pleine et une ombre géante aux yeux bleus." if fr else "The NOCT pixel-art logo in front of a full moon and a giant shadow with blue eyes."}">',
        '<link rel="icon" href="/favicon.ico" sizes="32x32">',
        '<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        '<link rel="preload" href="/assets/fonts/pixelify-sans.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/newsreader-text.woff2" as="font" type="font/woff2" crossorigin>',
    ]
    if preload_img:
        out.append(preload_img)
    out += ['<link rel="stylesheet" href="/assets/css/site.css">',
            '<script src="/assets/js/site.js" defer></script>']
    if graph:
        out.append(ld(graph))
    out.append("</head>")
    return "\n".join(out)

def site_header(lang, key, home=False):
    t = TX[lang]
    other = "en" if lang == "fr" else "fr"
    links = "".join(
        f'<li><a href="{url(k, lang)}"{CUR if k == key else ""}>{LABEL[lang][k]}</a></li>' for k in NAV)
    other_href = url(key or "home", other)
    cur = "FR" if lang == "fr" else "EN"
    oth = "EN" if lang == "fr" else "FR"
    dl_href = "#telecharger" if (home and lang == "fr") else "#download" if home else (url("home", lang) + ("#telecharger" if lang == "fr" else "#download"))
    solid = "" if home else " is-solid"
    return f"""<a class="skip" href="#contenu">{t["skip"]}</a>
<header class="site-header{solid}" data-header>
  <div class="bar">
    <a class="brand" href="{url("home", lang)}" aria-label="{t["brand"]}"><img src="/assets/brand/noct-logo.svg" alt="" width="84" height="22"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" data-menu><span class="bars" aria-hidden="true"><span></span></span>{t["menu"]}</button>
    <nav class="nav" id="site-nav" aria-label="{t["nav"]}">
      <ul>{links}</ul>
      <div class="lang" role="group" aria-label="{t["lang_group"]}"><span aria-current="true">{cur}</span><a href="{other_href}" hreflang="{other}" lang="{other}" aria-label="{t["other_lang_label"]}">{oth}</a></div>
    </nav>
    <a class="btn btn-small" href="{dl_href}">{t["download"]}</a>
  </div>
</header>"""

def site_footer(lang, key):
    t = TX[lang]
    other = "en" if lang == "fr" else "fr"
    nav = "".join(f'<li><a href="{url(k, lang)}">{LABEL[lang][k]}</a></li>' for k in ["home"] + NAV + ["legal"])
    nav += f'<li><a href="{url(key or "home", other)}" hreflang="{other}" lang="{other}">{t["other_lang_label"]}</a></li>'
    credits = "".join(f"<p>{c}</p>" for c in t["credits"])
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-sign">
        <a href="{url("home", lang)}" class="foot-logo" aria-label="{t["brand"]}"><img src="/assets/brand/noct-logo.svg" alt="" width="105" height="28" loading="lazy"></a>
        <p>{t["foot_made"]}</p>
        <p>{t["foot_milo"]} <a class="link" href="{PORTFOLIO}" rel="me">portfolio</a> · <a class="link" href="{LINKEDIN}" rel="me">LinkedIn</a> · <a class="link" href="{GITHUB}" rel="me">GitHub</a></p>
        <img class="milo" src="/assets/brand/milo-mot-creme.svg" width="96" height="43" alt="Milo Lusseau" loading="lazy">
      </div>
      <nav class="foot-nav" aria-labelledby="foot-nav-h">
        <h2 id="foot-nav-h">{t["foot_site"]}</h2>
        <ul>{nav}</ul>
      </nav>
      <div class="foot-credits">
        <h2>{t["foot_credits"]}</h2>
        {credits}
        <p><a class="link" href="{RELEASES}">{t["versions"]}</a> · <a class="link" href="{ITCH}">{t["itch"]}</a></p>
      </div>
    </div>
    <div class="foot-bottom">
      <p>© 2026 Milo Lusseau &amp; Rayane Taaroust</p>
      <p><a class="link" href="{url("legal", lang)}">{LABEL[lang]["legal"]}</a></p>
    </div>
  </div>
</footer>"""

def lightbox(lang):
    t = TX[lang]
    return f"""<dialog class="lightbox" id="lightbox" aria-label="{t["lb"]}">
  <div class="lb-frame"><img class="lb-img" alt="" width="1372" height="861"></div>
  <button class="lb-btn lb-prev" type="button" aria-label="{t["lb_prev"]}">{ICO_PREV}</button>
  <button class="lb-btn lb-next" type="button" aria-label="{t["lb_next"]}">{ICO_NEXT}</button>
  <button class="lb-btn lb-close" type="button" aria-label="{t["lb_close"]}">{ICO_CLOSE}</button>
  <p class="lb-count" aria-live="polite"></p>
</dialog>"""

def page_head(lang, key, h1, lead, extra="", aside=""):
    t = TX[lang]
    crumbs = (f'<nav class="crumbs" aria-label="{t["crumbs"]}"><ol><li><a href="{url("home", lang)}">{LABEL[lang]["home"]}</a></li>'
              f'<li aria-current="page">{LABEL[lang][key]}</li></ol></nav>')
    inner = f"""{crumbs}
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>{extra}"""
    if aside:
        inner = f'<div class="page-head-split"><div>{inner}</div>{aside}</div>'
    return f"""<section class="page-head" aria-labelledby="h1">
  <canvas class="stars" aria-hidden="true"></canvas>
  <div class="wrap">
      {inner.replace("<h1>", '<h1 id="h1">', 1)}
  </div>
</section>"""

def doc(lang, key, head_html, body, home=False, lb=False, body_class=""):
    cls = f' class="{body_class}"' if body_class else (' class="is-home"' if home else "")
    return "\n".join([
        head_html, f"<body{cls}>", site_header(lang, key, home),
        f'<main id="contenu">\n{body}\n</main>', site_footer(lang, key),
        lightbox(lang) if lb else "", "</body>", "</html>", ""])

def typo_fr(html):
    """Espaces insécables de la typographie française (guillemets, deux-points, etc.)."""
    nb = "\u00a0"
    for a, b in (("« ", "«" + nb), (" »", nb + "»"), (" :", nb + ":"), (" ;", nb + ";"), (" ?", nb + "?"), (" !", nb + "!")):
        html = html.replace(a, b)
    return html

def write(path, html):
    p = OUT / path.lstrip("/")
    if path.endswith("/"):
        p = p / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    if '<html lang="fr">' in html:
        html = typo_fr(html)
    p.write_text(html, encoding="utf-8")
    print("écrit", p.relative_to(OUT))

# ---------------------------------------------------------------- fragments réutilisés

def img_shot(name, alt, sizes, cls="shot", lazy=True):
    s = SHOT[name]
    full_w = s[1]
    return (f'<img class="{cls}" src="/assets/img/{name}.webp" srcset="/assets/img/{name}-sm.webp 720w, /assets/img/{name}.webp {full_w}w" '
            f'sizes="{sizes}" width="{s[1]}" height="{s[2]}"{LAZY if lazy else ""} decoding="async" alt="{alt}">').replace(' class=""', "")

def alt_of(name, lang):
    s = SHOT[name]
    return s[6] if lang == "fr" else s[7]

def dl_button(os_, lang, small_text, data_os=True):
    href = DL_MAC if os_ == "mac" else DL_WIN
    name = "Mac" if os_ == "mac" else "Windows"
    label = (f"Télécharger pour {name}" if lang == "fr" else f"Download for {name}")
    d = f' data-os="{os_}"' if data_os else ""
    return (f'<a class="btn btn-primary"{d} href="{href}">{ICO_DL}'
            f'<span class="btn-txt"><strong>{label}</strong><small>{small_text}</small></span></a>')

def chapters_full(lang, hlevel="h3"):
    fr = lang == "fr"
    h = hlevel
    if fr:
        c1 = dict(title="Chapitre 1 · Les Cauchemars",
                  p="Un prologue dans sa chambre, un didacticiel guidé par un reflet fantôme, puis six mondes à traverser. Chaque boss vaincu laisse un pouvoir sans lequel le suivant reste hors de portée.",
                  facts=[("Mondes", "Le Seuil, Le Miroir, Les Nuits Blanches, Les Eaux Dormantes, La Chambre, Le Vide"),
                         ("Boss", "Le Hurleur, Le Grand Reflet, L’Insomnie, Le Placard, Le Gardien"),
                         ("Pouvoirs", "Œil bleu (téléportation), Dash de lumière, Sablier (ralentir le temps), Onde de lumière")])
        c2 = dict(title="Chapitre 2 · Les Rêves Oubliés",
                  p="Depuis la Gare de l’Envers, cinq régions dont les Effacements ont vidé la mémoire. Il faut les parcourir, les défendre, et retrouver le nom effacé de celle qui veillait sur lui.",
                  facts=[("Régions", "La Bibliothèque et la Tour d’Encre, la Fête Foraine et le Grand Carrousel, la Ville Renversée, la Serre et le Grand Dôme, la Digue et le Phare"),
                         ("Boss", "Le Censeur, Le Maître des Manèges, Le Funambule, La Fanée, L’Oubli"),
                         ("Pouvoirs", "La Plume, l’Écho, l’Inversion, la Graine")])
        letters = ("Huit lettres à retrouver", "Huit lettres, toutes à retrouver", "Quêtes annexes, carte du rêve et journal pour ne pas perdre le fil.")
    else:
        c1 = dict(title="Chapter 1 · The Nightmares",
                  p="A prologue in his bedroom, a tutorial guided by a ghostly reflection, then six worlds to cross. Every boss you defeat leaves behind a power without which the next one stays out of reach.",
                  facts=[("Worlds", "The Threshold, The Mirror, Sleepless Nights, The Sleeping Waters, The Bedroom, The Void"),
                         ("Bosses", "The Howler, The Great Reflection, Insomnia, The Wardrobe, The Guardian"),
                         ("Powers", "Blue Eye (teleport), Light Dash, Hourglass (slow down time), Light Wave")])
        c2 = dict(title="Chapter 2 · The Forgotten Dreams",
                  p="From the Inside-Out Station, five regions whose memory has been emptied by the Erasures. You have to explore them, defend them, and recover the erased name of the one who watched over him.",
                  facts=[("Regions", "The Library and the Ink Tower, the Funfair and the Great Carousel, the Upside-Down City, the Greenhouse and the Great Dome, the Seawall and the Lighthouse"),
                         ("Bosses", "The Censor, The Carousel Master, The Tightrope Walker, The Withered One, Oblivion"),
                         ("Powers", "The Feather, the Echo, the Inversion, the Seed")])
        letters = ("Eight letters to find", "Eight letters, all still to be found", "Side quests, a dream map and a journal so you never lose the thread.")

    def facts(items):
        return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items) + "</dl>"
    slots = "".join("<li></li>" for _ in range(8))
    a1 = alt_of("02-horloge-hibou", lang)
    a2 = alt_of("05-combat", lang)
    return f"""<div class="chapter-grid">
      <article class="chapter chapter-1" id="{"chapitre-1" if fr else "chapter-1"}">
        {img_shot("02-horloge-hibou", a1, "(min-width: 900px) 560px, 92vw")}
        <{h}>{c1["title"]}</{h}>
        <p>{c1["p"]}</p>
        {facts(c1["facts"])}
      </article>
      <article class="chapter chapter-2" id="{"chapitre-2" if fr else "chapter-2"}">
        {img_shot("05-combat", a2, "(min-width: 900px) 560px, 92vw")}
        <{h}>{c2["title"]}</{h}>
        <p>{c2["p"]}</p>
        {facts(c2["facts"])}
        <div class="letters" data-letters>
          <p class="letters-label">{letters[0]}</p>
          <ol class="slots" aria-label="{letters[1]}">{slots}</ol>
          <p class="letters-note">{letters[2]}</p>
        </div>
      </article>
    </div>"""

def mechanics(lang):
    if lang == "fr":
        items = [
            ("Deux mondes", "Le réel et le rêve s’alternent d’une touche. Un même décor, deux façons de le traverser."),
            ("Lumière et ombre", "Noct change de forme à la volée. Il faut apprendre laquelle convient à quoi."),
            ("Un dash à la Celeste", "Dash, escalade, coyote time, saut mémorisé : le jeu pardonne les millisecondes et récompense le rythme."),
            ("Des pouvoirs qui ouvrent la suite", "Chaque boss vaincu donne un pouvoir obligatoire pour le suivant. Huit au total sur la démo."),
            ("Barnabé, marchand de songes", "Une boutique au milieu des cauchemars, et des tenues qui apportent un bonus, toujours avec une contrepartie."),
            ("Une musique née du code", "La musique et les voix sont entièrement générées en code, composées de façon procédurale. Les lanternes font office de points de passage."),
        ]
    else:
        items = [
            ("Two worlds", "Switch between reality and the dream at the press of a button. One setting, two ways to cross it."),
            ("Light and shadow", "Noct changes form on the fly. Part of the game is learning which one suits what."),
            ("A Celeste-style dash", "Dash, wall climbing, coyote time, jump buffering: the game forgives the milliseconds and rewards rhythm."),
            ("Powers that open the way", "Every boss you defeat grants a power you need for the next one. Eight in total in the demo."),
            ("Barnabé, dream merchant", "A shop in the middle of the nightmares, and outfits that give you a bonus, always at a price."),
            ("Music born from code", "The music and voices are entirely generated in code, composed procedurally. Lanterns act as checkpoints."),
        ]
    return "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in items)

def controls_table(lang):
    fr = lang == "fr"
    kb, pad = ("Clavier", "Manette Xbox") if fr else ("Keyboard", "Xbox controller")
    o = '<span class="or">ou</span>' if fr else '<span class="or">or</span>'
    arrows = f'<span class="grp" role="img" aria-label="{"les flèches" if fr else "arrow keys"}"><kbd>←</kbd><kbd>↑</kbd><kbd>↓</kbd><kbd>→</kbd></span>'
    move = (f'<span class="grp"><kbd>Z</kbd><kbd>Q</kbd><kbd>S</kbd><kbd>D</kbd></span> {o} <span class="grp"><kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd></span> {o} {arrows}')
    rows = [
        ("Se déplacer" if fr else "Move", move, "Stick gauche" if fr else "Left stick"),
        ("Sauter" if fr else "Jump", f'<kbd class="wide">{"Espace" if fr else "Space"}</kbd> {o} <kbd>C</kbd>', "A"),
        ("Dash", f"<kbd>K</kbd> {o} <kbd>X</kbd>", "X"),
        ("Attaquer" if fr else "Attack", f"<kbd>J</kbd> {o} <kbd>V</kbd>", "B"),
        ("Grimper" if fr else "Climb", f'<kbd>L</kbd> {o} <kbd class="wide">{"Maj" if fr else "Shift"}</kbd>', "RT"),
        ("Forme lumière / ombre" if fr else "Light / shadow form", f"<kbd>I</kbd> {o} <kbd>F</kbd>", "LB"),
        ("Monde réel / rêve" if fr else "Real / dream world", f"<kbd>O</kbd> {o} <kbd>G</kbd>", "LT"),
        ("Interagir" if fr else "Interact", "<kbd>E</kbd>", "Y"),
        ("Pause", f'<kbd class="wide">{"Échap" if fr else "Esc"}</kbd>', "Menu"),
    ]
    body = "".join(f'<tr><th scope="row">{a}</th><td data-label="{kb}">{b}</td><td data-label="{pad}"><span class="pad">{c}</span></td></tr>' for a, b, c in rows)
    return f"""<div class="table-wrap">
      <table class="keys">
        <thead><tr><th scope="col">Action</th><th scope="col">{kb}</th><th scope="col">{pad}</th></tr></thead>
        <tbody>{body}</tbody>
      </table>
    </div>"""

def cta_band(lang):
    fr = lang == "fr"
    h = "Jouez à la démo." if fr else "Play the demo."
    p = ("Gratuite, sans compte. Version 0.3, chapitres 1 et 2, pour Mac et Windows." if fr else
         "Free, no account needed. Version 0.3, chapters 1 and 2, for Mac and Windows.")
    href = url("home", lang) + ("#telecharger" if fr else "#download")
    btn = "Télécharger la démo" if fr else "Download the demo"
    return f"""<section class="section section-tight deep" aria-labelledby="h-cta">
  <div class="wrap cta-band">
    <div><h2 id="h-cta">{h}</h2><p>{p}</p></div>
    <a class="btn btn-primary" href="{href}">{ICO_DL}<span class="btn-txt"><strong>{btn}</strong><small>Mac · Windows</small></span></a>
  </div>
</section>"""

# ---------------------------------------------------------------- ACCUEIL

def page_home(lang):
    fr = lang == "fr"
    title = ("Noct, démo gratuite : jeu de plateforme narratif en pixel art" if fr else
             "Noct, free demo: a narrative pixel-art platformer")
    desc = ("Noct, « au-delà de la porte » : un jeu de plateforme 2D narratif en pixel art sur les cauchemars et les souvenirs. Démo gratuite (chapitres 1 et 2) pour Mac et Windows." if fr else
            "Noct (“beyond the door”): a narrative 2D pixel-art platformer about nightmares and memories. Free demo (chapters 1 and 2) for Mac and Windows.")
    og = ("Un jeune homme, ses cauchemars, une porte. Démo jouable (chapitres 1 et 2), gratuite, pour Mac et Windows." if fr else
          "A young man, his nightmares, a door. Playable demo (chapters 1 and 2), free, for Mac and Windows.")
    graph = [website(lang), person_milo(), person_rayane(), videogame(lang),
             webpage("home", lang, title, desc)]
    preload = ('<link rel="preload" as="image" type="image/webp" href="/assets/img/01-keyart-portrait.webp" '
               'imagesrcset="/assets/img/01-keyart-portrait-sm.webp 720w, /assets/img/01-keyart-portrait.webp 1600w" '
               'imagesizes="(min-width: 901px) 52vw, 100vw" fetchpriority="high">')
    h = head(lang, "home", title, desc, graph, preload, og)
    dl_id = "telecharger" if fr else "download"

    if fr:
        hero_lead = "Un jeu de plateforme narratif en pixel art. Pour retrouver son corps, Noct doit traverser ses propres cauchemars."
        badge = "Démo gratuite · Chapitres 1 et 2"
        share_p = "Noct se joue sur ordinateur (Mac ou Windows). Envoyez-vous la page pour le télécharger plus tard."
        share_btn = ("M’envoyer le lien", "Partager ou copier l’adresse")
        credit = "Un jeu de Milo Lusseau et Rayane Taaroust · démo v0.3"
        mac_small, win_small = "Apple Silicon et Intel · 56&nbsp;Mo", "Windows 64 bits · 48&nbsp;Mo"
    else:
        hero_lead = "A narrative pixel-art platformer. To get his body back, Noct has to cross his own nightmares."
        badge = "Free demo · Chapters 1 and 2"
        share_p = "Noct is played on a computer (Mac or Windows). Send yourself this page to download it later."
        share_btn = ("Send me the link", "Share or copy the address")
        credit = "A game by Milo Lusseau and Rayane Taaroust · demo v0.3"
        mac_small, win_small = "Apple Silicon and Intel · 56&nbsp;MB", "Windows 64-bit · 48&nbsp;MB"

    sub = '<span class="sub">au-delà de la porte</span>' if fr else '<span class="sub" lang="fr">au-delà de la porte</span>'
    hero = f"""<section class="hero" aria-labelledby="titre-noct">
  <canvas class="stars" aria-hidden="true"></canvas>
  <div class="hero-art" aria-hidden="true">
    <img src="/assets/img/01-keyart-portrait.webp" srcset="/assets/img/01-keyart-portrait-sm.webp 720w, /assets/img/01-keyart-portrait.webp 1600w" sizes="(min-width: 901px) 52vw, 100vw" width="1600" height="2000" alt="" fetchpriority="high">
  </div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="titre-noct" class="hero-title" data-enter="0">
        <img class="logo" src="/assets/brand/noct-logo.svg" width="504" height="132" alt="Noct">
        {sub}
      </h1>
      <p class="hero-lead" data-enter="1">{hero_lead}</p>
      <p class="badge" data-enter="2"><span class="pip" aria-hidden="true"></span>{badge}</p>
      <div class="cta" data-cta data-enter="3">
        {dl_button("mac", lang, mac_small)}
        {dl_button("win", lang, win_small)}
      </div>
      <p class="cta-alt" data-cta-alt data-enter="4" hidden></p>
      <div class="share" data-share data-enter="3" hidden>
        <p>{share_p}</p>
        <button class="btn btn-primary" type="button" data-share-btn><span class="btn-txt"><strong>{share_btn[0]}</strong><small>{share_btn[1]}</small></span></button>
        <p class="share-status" role="status" aria-live="polite" data-share-status></p>
      </div>
      <p class="hero-credit" data-enter="5">{credit}</p>
    </div>
  </div>
</section>"""

    if fr:
        story = ("Une nuit, son âme sort à moitié de son corps.",
                 "Noct fait des cauchemars. Pas de ceux qu’on oublie au petit déjeuner : ceux qui reviennent, qui connaissent sa chambre et ses peurs.",
                 ["Cette nuit-là, quelque chose cède. Son âme glisse hors de lui, franchit une porte et se retrouve dans un monde sombre, le portrait exact de tout ce qu’il redoute.",
                  "Pour regagner son corps, il devra vaincre les Cauchemars un à un et recueillir, sur leur passage, les fragments de souvenirs heureux qu’ils retiennent."],
                 "Lire l’histoire et découvrir l’univers")
        figs = [("chapitres jouables", 2), ("boss à affronter", 10), ("pouvoirs à gagner", 8), ("lettres à retrouver", 8)]
    else:
        story = ("One night, his soul slips halfway out of his body.",
                 "Noct has nightmares. Not the kind you forget by breakfast: the kind that come back, that know his bedroom and his fears.",
                 ["That night, something gives way. His soul slides out of him, steps through a door and lands in a dark world, the exact portrait of everything he dreads.",
                  "To get back into his body, he will have to defeat the Nightmares one by one and gather, along the way, the fragments of happy memories they hold."],
                 "Read the story and explore the world")
        figs = [("playable chapters", 2), ("bosses to face", 10), ("powers to earn", 8), ("letters to find", 8)]
    story_html = f"""<section class="section story" id="{"histoire" if fr else "story"}" aria-labelledby="h-histoire">
  <div class="wrap story-grid">
    <div class="story-text">
      <h2 id="h-histoire">{story[0]}</h2>
      <p class="lead">{story[1]}</p>
      {"".join(f"<p>{p}</p>" for p in story[2])}
      <a class="more" href="{url("univers", lang)}">{story[3]}</a>
    </div>
    <div class="story-art">
      <img class="emblem" src="/assets/img/ame.webp" width="520" height="413" loading="lazy" decoding="async" alt="{AME_ALT[lang]}">
    </div>
  </div>
  <div class="wrap">
    <dl class="figures">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in figs)}</dl>
  </div>
</section>"""

    if fr:
        ch = ("Deux chapitres, deux nuits.",
              [("Chapitre 1 · Les Cauchemars", "Un prologue dans sa chambre, un didacticiel guidé par un reflet fantôme, puis six mondes à traverser. Chaque boss vaincu laisse un pouvoir sans lequel le suivant reste hors de portée.", "02-horloge-hibou", "/univers/#chapitre-1", "Le chapitre 1 en détail"),
               ("Chapitre 2 · Les Rêves Oubliés", "Depuis la Gare de l’Envers, cinq régions dont les Effacements ont vidé la mémoire. Il faut les parcourir, les défendre, et retrouver le nom effacé de celle qui veillait sur lui.", "05-combat", "/univers/#chapitre-2", "Le chapitre 2 en détail")])
    else:
        ch = ("Two chapters, two nights.",
              [("Chapter 1 · The Nightmares", "A prologue in his bedroom, a tutorial guided by a ghostly reflection, then six worlds to cross. Every boss you defeat leaves behind a power without which the next one stays out of reach.", "02-horloge-hibou", "/en/world/#chapter-1", "Chapter 1 in detail"),
               ("Chapter 2 · The Forgotten Dreams", "From the Inside-Out Station, five regions whose memory has been emptied by the Erasures. You have to explore them, defend them, and recover the erased name of the one who watched over him.", "05-combat", "/en/world/#chapter-2", "Chapter 2 in detail")])
    cards = "".join(f"""
      <article class="chapter{" chapter-2" if i else ""}">
        {img_shot(n, alt_of(n, lang), "(min-width: 900px) 560px, 92vw")}
        <h3>{t}</h3>
        <p>{p}</p>
        <a class="more" href="{href}">{more}</a>
      </article>""" for i, (t, p, n, href, more) in enumerate(ch[1]))
    chapters = f"""<section class="section deep" id="{"chapitres" if fr else "chapters"}" aria-labelledby="h-chapitres">
  <div class="wrap">
    <h2 id="h-chapitres" class="center-h">{ch[0]}</h2>
    <div class="chapter-grid">{cards}
    </div>
  </div>
</section>"""

    # Bestiaire + captures (extraits)
    cast = "".join(
        f'<li><a href="{url("bestiaire", lang)}#{b[0]}"><img src="/assets/sprites/stills/{b[0]}.webp" width="192" height="128" loading="lazy" decoding="async" alt=""><span>{b[5] if fr else b[6]}</span></a></li>'
        for b in BOSSES)
    if fr:
        bh = ("Ceux qui vous attendent.", "Dix boss, deux chapitres. Huit se laissent approcher dans le bestiaire ; le Grand Reflet et le Gardien gardent leur secret.", "Ouvrir le bestiaire")
        sh = ("Captures du jeu.", "Six captures de la démo et l’illustration principale, en grand format.", "Voir toutes les captures")
    else:
        bh = ("The ones waiting for you.", "Ten bosses, two chapters. Eight of them can be seen up close in the bestiary; the Great Reflection and the Guardian keep their secret.", "Open the bestiary")
        sh = ("Screenshots.", "Six screenshots from the demo and the key art, in full size.", "See all screenshots")
    teaser_shots = "".join(
        f'<li><a href="{url("captures", lang)}" aria-label="{sh[2]} : {SHOT[n][4] if fr else SHOT[n][5]}">{img_shot(n, alt_of(n, lang), "(min-width: 900px) 360px, 92vw", cls="")}</a></li>'
        for n in ["04-ecran-titre", "06-horloge-saut", "07-carte-du-reve"])
    teasers = f"""<section class="section night" id="{"bestiaire" if fr else "bestiary"}" aria-labelledby="h-bestiaire">
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-bestiaire">{bh[0]}</h2>
      <div class="story-text"><p class="lead">{bh[1]}</p><a class="more" href="{url("bestiaire", lang)}">{bh[2]}</a></div>
    </div>
    <ul class="cast">{cast}</ul>
  </div>
</section>
<section class="section" id="{"captures" if fr else "screenshots"}" aria-labelledby="h-captures">
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-captures">{sh[0]}</h2>
      <div class="story-text"><p class="lead">{sh[1]}</p><a class="more" href="{url("captures", lang)}">{sh[2]}</a></div>
    </div>
    <ul class="shots teaser-shots">{teaser_shots}</ul>
  </div>
</section>"""

    if fr:
        ctl = ("Clavier ou manette.", "Branchez une manette Xbox, PlayStation ou Switch Pro : les boutons affichés dans le jeu s’adaptent. À défaut, tout se joue au clavier.",
               "Les pouvoirs gagnés en route ont leurs propres touches, rappelées dans le menu pause.")
    else:
        ctl = ("Keyboard or controller.", "Plug in an Xbox, PlayStation or Switch Pro controller: the on-screen button prompts adapt. Otherwise, everything plays on the keyboard.",
               "The powers you earn along the way have their own keys, listed in the pause menu.")
    controls = f"""<section class="section deep" id="{"commandes" if fr else "controls"}" aria-labelledby="h-commandes">
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-commandes">{ctl[0]}</h2>
      <p class="lead">{ctl[1]}</p>
    </div>
    {controls_table(lang)}
    <p class="controls-note">{ctl[2]}</p>
  </div>
</section>"""

    if fr:
        d = dict(h="Télécharger la démo.", lead="Gratuite, sans compte. Version 0.3, chapitres 1 et 2. Un fichier compressé à décompresser, sans installateur.",
                 mine="Pour votre appareil",
                 mac_meta="Apple Silicon et Intel · 56&nbsp;Mo", win_meta="Windows 64 bits · 48&nbsp;Mo",
                 mac_steps=["Décompressez l’archive d’un double-clic.", "Glissez <strong>Noct</strong> dans le dossier Applications.",
                            "Au premier lancement, macOS bloque l’app : elle n’est pas signée par Apple. Ouvrez <strong>Réglages Système › Confidentialité et sécurité</strong>, puis cliquez sur <strong>« Ouvrir quand même »</strong>. Le clic droit sur Noct › <strong>Ouvrir</strong> fait aussi l’affaire."],
                 win_steps=["Extrayez l’archive : le dossier <strong>Noct-Demo</strong> apparaît.", "Ouvrez-le et lancez <strong>Noct.exe</strong>, sans le démarrer depuis l’archive.",
                            "Si SmartScreen s’affiche, cliquez sur <strong>« Informations complémentaires »</strong>, puis <strong>« Exécuter quand même »</strong>."],
                 notes=[("Manette recommandée.", "Noct se joue aussi au clavier, mais c’est à la manette qu’il respire le mieux."),
                        ("Sauvegarde automatique.", "Le bouton Continuer vous ramène à la dernière lanterne."),
                        ("Une autre version ?", f'<a class="link" href="{RELEASES}">Toutes les versions</a> sont sur GitHub.')],
                 share="Noct se joue sur ordinateur, pas sur téléphone. Envoyez-vous cette page pour le télécharger depuis votre Mac ou votre PC.")
    else:
        d = dict(h="Download the demo.", lead="Free, no account needed. Version 0.3, chapters 1 and 2. A compressed file to unzip, no installer.",
                 mine="For your device",
                 mac_meta="Apple Silicon and Intel · 56&nbsp;MB", win_meta="Windows 64-bit · 48&nbsp;MB",
                 mac_steps=["Unzip the archive with a double-click.", "Drag <strong>Noct</strong> into your Applications folder.",
                            "On first launch, macOS blocks the app because it is not signed by Apple. Open <strong>System Settings › Privacy &amp; Security</strong>, then click <strong>“Open Anyway”</strong>. Right-clicking Noct › <strong>Open</strong> works too."],
                 win_steps=["Extract the archive: a <strong>Noct-Demo</strong> folder appears.", "Open it and run <strong>Noct.exe</strong> (don’t launch it from inside the archive).",
                            "If SmartScreen shows up, click <strong>“More info”</strong>, then <strong>“Run anyway”</strong>."],
                 notes=[("Controller recommended.", "Noct also plays on the keyboard, but it breathes best on a controller."),
                        ("Automatic saving.", "The Continue button takes you back to the last lantern."),
                        ("Looking for another build?", f'<a class="link" href="{RELEASES}">Every release</a> is on GitHub.')],
                 share="Noct is played on a computer, not on a phone. Send yourself this page to download it from your Mac or PC.")
    steps = lambda xs: '<ol class="steps">' + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"
    download = f"""<section class="section" id="{dl_id}" aria-labelledby="h-telecharger">
  <div class="wrap">
    <div class="download-head">
      <h2 id="h-telecharger">{d["h"]}</h2>
      <p class="lead">{d["lead"]}</p>
    </div>
    <div class="platforms" data-platforms>
      <article class="platform" data-os="mac">
        <header data-mine="{d["mine"]}"><h3>Mac</h3><p class="meta">{d["mac_meta"]}</p></header>
        {dl_button("mac", lang, "Noct-Demo-Mac.zip", data_os=False)}
        {steps(d["mac_steps"])}
      </article>
      <article class="platform" data-os="win">
        <header data-mine="{d["mine"]}"><h3>Windows</h3><p class="meta">{d["win_meta"]}</p></header>
        {dl_button("win", lang, "Noct-Demo-Windows.zip", data_os=False)}
        {steps(d["win_steps"])}
      </article>
    </div>
    <div class="notes">{"".join(f"<p><strong>{a}</strong> {b}</p>" for a, b in d["notes"])}</div>
    <div class="share share-block" data-share hidden>
      <p>{d["share"]}</p>
      <button class="btn btn-primary" type="button" data-share-btn><span class="btn-txt"><strong>{share_btn[0]}</strong><small>{share_btn[1]}</small></span></button>
      <p class="share-status" role="status" aria-live="polite" data-share-status></p>
    </div>
  </div>
</section>"""
    body = "\n".join([hero, story_html, chapters, teasers, controls, download])
    write(url("home", lang), doc(lang, "home", h, body, home=True))

# ---------------------------------------------------------------- UNIVERS

def page_univers(lang):
    fr = lang == "fr"
    key = "univers"
    if fr:
        title = "L’univers de Noct : histoire, chapitres et mécaniques"
        desc = "L’histoire de Noct, jeune homme mi-lumière mi-ombre perdu dans ses cauchemars, les deux chapitres de la démo (mondes, boss, pouvoirs, lettres) et les mécaniques de jeu."
        h1, lead = "L’univers de Noct", "Un jeune homme, ses cauchemars, une porte. Ce qu’il y a derrière, et comment on le traverse."
    else:
        title = "The world of Noct: story, chapters and mechanics"
        desc = "The story of Noct, a young man of light and shadow lost in his nightmares, the two chapters of the demo (worlds, bosses, powers, letters) and the game mechanics."
        h1, lead = "The world of Noct", "A young man, his nightmares, a door. What lies behind it, and how you get through."
    graph = [breadcrumb(key, lang), webpage(key, lang, title, desc)]
    h = head(lang, key, title, desc, graph)
    aside = f'<img class="emblem-sm" src="/assets/img/ame.webp" width="520" height="413" decoding="async" alt="{AME_ALT[lang]}">'
    ph = page_head(lang, key, h1, lead, aside=aside)

    if fr:
        st_h = "Une nuit, son âme sort à moitié de son corps."
        st = ["Noct est un jeune homme dont les cauchemars nuisent à sa santé mentale. Pas de ceux qu’on oublie au petit déjeuner : ceux qui reviennent, qui connaissent sa chambre et ses peurs.",
              "Une nuit, quelque chose cède. Son âme sort à moitié de son corps. Il ouvre une porte et découvre un monde sombre, le portrait exact de tout ce qu’il redoute.",
              "Les Cauchemars ont envahi le monde des rêves. Pour réintégrer son corps, Noct doit vaincre ces monstres intérieurs un à un, et recueillir sur leur passage les fragments de souvenirs heureux qu’ils retiennent.",
              "Noct parle de santé mentale, des peurs qu’on garde à l’intérieur, et de quelqu’un qui veille sur toi quand le sommeil ne vient pas."]
        duo_h = "Mi-lumière, mi-ombre."
        duo_lead = "Noct est un être mi-lumière mi-ombre. Il passe d’un monde à l’autre et d’une forme à l’autre, et chaque combinaison change la façon de jouer."
        worlds = ("Deux mondes", [("tone-real", "Le monde réel", "Plus sombre. Une plateforme classique, au sol ferme."),
                                   ("tone-dream", "Le monde des rêves", "Des plateformes mouvantes et une physique altérée.")])
        forms = ("Deux formes", [("tone-light", "La forme lumineuse", "Plus offensive."),
                                  ("tone-shadow", "La forme sombre", "Plus agile, plus évasive.")])
        ch_h, ch_more = "Deux chapitres, deux nuits.", "Voir les boss dans le bestiaire"
        mech_h = "Un platformer qui se joue sur deux tableaux."
        mech_lead = "Précis, lisible, généreux avec les erreurs de timing. Le reste est une question de regard : réel ou rêve, lumière ou ombre."
        pad_h, pad_p = "Clavier ou manette", "Branchez une manette Xbox, PlayStation ou Switch Pro : les boutons affichés dans le jeu s’adaptent. À défaut, tout se joue au clavier."
        pad_more = "Voir toutes les commandes"
    else:
        st_h = "One night, his soul slips halfway out of his body."
        st = ["Noct is a young man whose nightmares are wearing down his mental health. Not the kind you forget by breakfast: the kind that come back, that know his bedroom and his fears.",
              "One night, something gives way. His soul slips halfway out of his body. He opens a door and discovers a dark world, the exact portrait of everything he dreads.",
              "The Nightmares have overrun the world of dreams. To return to his body, Noct has to defeat these inner monsters one by one, and gather along the way the fragments of happy memories they hold.",
              "Noct is about mental health, the fears we keep inside, and someone who watches over you when sleep won’t come."]
        duo_h = "Half light, half shadow."
        duo_lead = "Noct is a being of half light and half shadow. He moves from one world to the other and from one form to the other, and every combination changes how you play."
        worlds = ("Two worlds", [("tone-real", "The real world", "Darker. Classic platforming on solid ground."),
                                  ("tone-dream", "The dream world", "Moving platforms and altered physics.")])
        forms = ("Two forms", [("tone-light", "Light form", "More offensive."),
                                ("tone-shadow", "Shadow form", "More agile, more evasive.")])
        ch_h, ch_more = "Two chapters, two nights.", "Meet the bosses in the bestiary"
        mech_h = "A platformer played on two levels."
        mech_lead = "Precise, readable, forgiving with timing mistakes. The rest is a matter of perspective: reality or dream, light or shadow."
        pad_h, pad_p = "Keyboard or controller", "Plug in an Xbox, PlayStation or Switch Pro controller: the on-screen button prompts adapt. Otherwise, everything plays on the keyboard."
        pad_more = "See every control"

    def duo(block):
        cells = "".join(f'<div><h4><span class="tone {c}" aria-hidden="true"></span>{n}</h4><p>{p}</p></div>' for c, n, p in block[1])
        return f'<div class="duo-block"><h3>{block[0]}</h3><div class="duo">{cells}</div></div>'

    story = f"""<section class="section story" id="{"histoire" if fr else "story"}" aria-labelledby="h-histoire">
  <div class="wrap">
    <div class="prose">
      <h2 id="h-histoire">{st_h}</h2>
      <p class="lead">{st[0]}</p>
      {"".join(f"<p>{p}</p>" for p in st[1:])}
    </div>
  </div>
</section>
<section class="section deep" id="{"lumiere-et-ombre" if fr else "light-and-shadow"}" aria-labelledby="h-duo">
  <div class="wrap">
    <div class="section-head"><h2 id="h-duo">{duo_h}</h2><p class="lead">{duo_lead}</p></div>
    <div class="duo-stack">{duo(worlds)}{duo(forms)}</div>
  </div>
</section>
<section class="section" id="{"chapitres" if fr else "chapters"}" aria-labelledby="h-chapitres">
  <div class="wrap">
    <h2 id="h-chapitres" class="center-h">{ch_h}</h2>
    {chapters_full(lang)}
    <p class="center-h"><a class="more" href="{url("bestiaire", lang)}">{ch_more}</a></p>
  </div>
</section>
<section class="section deep" id="{"mecaniques" if fr else "mechanics"}" aria-labelledby="h-jeu">
  <div class="wrap mech-grid">
    <div class="mech-side">
      <h2 id="h-jeu">{mech_h}</h2>
      <p class="lead">{mech_lead}</p>
      {img_shot("06-horloge-saut", alt_of("06-horloge-saut", lang), "(min-width: 900px) 520px, 92vw")}
    </div>
    <ul class="mech-list">{mechanics(lang)}
      <li><h3>{pad_h}</h3><p>{pad_p} <a class="link" href="{url("home", lang)}{"#commandes" if fr else "#controls"}">{pad_more}</a>.</p></li>
    </ul>
  </div>
</section>"""
    body = "\n".join([ph, story, cta_band(lang)])
    body = body.replace('<p class="center-h"><a class="more"', '<p class="center-h more-row"><a class="more"')
    write(url(key, lang), doc(lang, key, h, body))

# ---------------------------------------------------------------- BESTIAIRE

def page_bestiaire(lang):
    fr = lang == "fr"
    key = "bestiaire"
    if fr:
        title = "Bestiaire de Noct : les boss des chapitres 1 et 2"
        desc = "Le Hurleur, l’Insomnie, le Placard, le Censeur, la Fanée, le Funambule, le Maître des Manèges, l’Oubli : les boss de la démo de Noct, animés en pixel art."
        h1 = "Bestiaire"
        lead = "Huit des dix boss se laissent regarder ici. Touchez-en un pour le voir passer à l’attaque. Le Grand Reflet et le Gardien gardent leur secret."
        chs = [("Chapitre 1 · Les Cauchemars", "Cinq boss gardent les mondes du premier chapitre, du Seuil jusqu’au Vide.", 1),
               ("Chapitre 2 · Les Rêves Oubliés", "Cinq boss, un par région, de la Tour d’Encre jusqu’au Phare.", 2)]
        aria = "{name} : voir l’animation d’attaque"
        secret_line, chap = "Gardé secret. À découvrir dans la démo.", "Chapitre"
    else:
        title = "Noct bestiary: the bosses of chapters 1 and 2"
        desc = "The Howler, Insomnia, the Wardrobe, the Censor, the Withered One, the Tightrope Walker, the Carousel Master, Oblivion: the bosses of the Noct demo, animated in pixel art."
        h1 = "Bestiary"
        lead = "Eight of the ten bosses can be seen here. Tap one to watch it attack. The Great Reflection and the Guardian keep their secret."
        chs = [("Chapter 1 · The Nightmares", "Five bosses guard the worlds of the first chapter, from the Threshold to the Void.", 1),
               ("Chapter 2 · The Forgotten Dreams", "Five bosses, one per region, from the Ink Tower to the Lighthouse.", 2)]
        aria = "{name}: watch the attack animation"
        secret_line, chap = "Kept secret. Find out in the demo.", "Chapter"
    graph = [breadcrumb(key, lang), webpage(key, lang, title, desc)]
    h = head(lang, key, title, desc, graph)
    ph = page_head(lang, key, h1, lead)

    def card(b):
        slug, frames, idle, act, w, nfr, nen, c, lfr, len_ = b
        name = nfr if fr else nen
        alias = "" if fr else f'<span class="boss-alias" lang="fr">{nfr}</span>'
        line = f"{chap} {c}. {lfr if fr else len_}"
        return f"""<li id="{slug}">
        <button class="boss b-{slug}" type="button" aria-pressed="false" aria-label="{aria.format(name=name)}">
          <span class="stage"><span class="sprite" data-frames="{frames}" data-idle="{idle}" data-act="{act}"><img src="/assets/sprites/stills/{slug}.webp" data-sheet="/assets/sprites/{slug}.webp" width="192" height="128" decoding="async" alt=""></span></span>
          <span class="boss-name">{name}</span>{alias}
          <span class="boss-line">{line}</span>
        </button>
      </li>"""

    def locked(pair):
        name = pair[0] if fr else pair[1]
        alias = "" if fr else f'<span class="boss-alias" lang="fr">{pair[0]}</span>'
        return f"""<li>
        <div class="boss boss-locked">
          <span class="stage">{ICO_LOCK}</span>
          <span class="boss-name">{name}</span>{alias}
          <span class="boss-line">{chap} 1. {secret_line}</span>
        </div>
      </li>"""

    sections = []
    for title_c, p, n in chs:
        items = [card(b) for b in BOSSES if b[7] == n]
        if n == 1:
            # ordre du jeu : Hurleur, Grand Reflet, Insomnie, Placard, Gardien
            items = [items[0], locked(SECRETS[0]), items[1], items[2], locked(SECRETS[1])]
        sections.append(f"""<div class="boss-chapter">
    <h2>{title_c}</h2>
    <p>{p}</p>
    <ul class="boss-grid">{"".join(items)}</ul>
  </div>""")
    body = f"""{ph}
<section class="section night" aria-label="{h1}">
  <div class="wrap wrap-wide">
  {"".join(sections)}
  </div>
</section>
{cta_band(lang)}"""
    write(url(key, lang), doc(lang, key, h, body))

# ---------------------------------------------------------------- CAPTURES

def page_captures(lang):
    fr = lang == "fr"
    key = "captures"
    if fr:
        title = "Captures d’écran de Noct, jeu de plateforme en pixel art"
        desc = "Captures d’écran de la démo de Noct et illustration principale : combats de boss, Nuits Blanches, carte du rêve, menu pause, écran titre. Cliquez pour agrandir."
        h1 = "Captures"
        lead = "Six images tirées de la démo, chapitres 1 et 2, et l’illustration principale du jeu. Cliquez sur une image pour l’agrandir."
        ka_h, ka_p = "L’illustration principale", "Sous une lune pleine, l’ombre et la petite âme de Noct : l’image qui ouvre le jeu et ce site."
        sh_h = "Dans la démo"
        zoom = "Agrandir"
        press = ("Besoin des fichiers en PNG ?", "Toutes les images sont disponibles en haute définition dans le", "dossier de presse")
    else:
        title = "Noct screenshots: a pixel-art platformer"
        desc = "Screenshots from the Noct demo and the key art: boss fights, Sleepless Nights, the dream map, the pause menu, the title screen. Click to enlarge."
        h1 = "Screenshots"
        lead = "Six images from the demo, chapters 1 and 2, plus the game’s key art. Click any image to enlarge it."
        ka_h, ka_p = "The key art", "Under a full moon, the shadow and Noct’s small soul: the image that opens the game and this site."
        sh_h = "In the demo"
        zoom = "Enlarge"
        press = ("Need the PNG files?", "Every image is available in high resolution in the", "press kit")
    graph = [breadcrumb(key, lang), webpage(key, lang, title, desc),
             {"@type": "ImageGallery", "@id": absu(url(key, lang)) + "#gallery", "name": title, "about": {"@id": GAME_ID},
              "image": [{"@type": "ImageObject", "contentUrl": absu(f"/assets/img/{s[0]}.webp"), "width": s[1], "height": s[2],
                         "caption": s[4] if fr else s[5], "creator": {"@id": MILO_ID}, "copyrightNotice": "© 2026 Milo Lusseau & Rayane Taaroust"} for s in SHOTS]}]
    h = head(lang, key, title, desc, graph)
    ph = page_head(lang, key, h1, lead)
    ka_alt = KEYART_ALT[lang]
    keyart = f"""<div class="keyart-feature">
      <figure>
        <div class="frame"><button type="button" data-lightbox data-full="/assets/img/01-keyart-portrait.webp" data-w="1600" data-h="2000" data-alt="{ka_alt}" aria-label="{zoom} : {ka_h}">
          <img src="/assets/img/01-keyart-portrait.webp" srcset="/assets/img/01-keyart-portrait-sm.webp 720w, /assets/img/01-keyart-portrait.webp 1600w" sizes="(min-width: 900px) 480px, 92vw" width="1600" height="2000" decoding="async" alt="{ka_alt}">
        </button></div>
      </figure>
      <div class="prose"><h2>{ka_h}</h2><p class="lead">{ka_p}</p></div>
    </div>"""
    figs = "".join(f"""
      <figure>
        <div class="frame"><button type="button" data-lightbox data-full="/assets/img/{s[0]}.webp" data-w="{s[1]}" data-h="{s[2]}" data-alt="{s[6] if fr else s[7]}" aria-label="{zoom} : {s[4] if fr else s[5]}">
          {img_shot(s[0], s[6] if fr else s[7], "(min-width: 900px) 560px, 92vw", cls="")}
        </button></div>
        <figcaption><strong>{s[4] if fr else s[5]}</strong>{s[6] if fr else s[7]}</figcaption>
      </figure>""" for s in SHOTS)
    body = f"""{ph}
<section class="section section-tight" aria-labelledby="h-keyart">
  <div class="wrap">
    {keyart.replace("<h2>", '<h2 id="h-keyart">')}
  </div>
</section>
<section class="section deep" aria-labelledby="h-shots">
  <div class="wrap">
    <h2 id="h-shots" class="center-h">{sh_h}</h2>
    <div class="gallery-grid more-top">{figs}
    </div>
    <p class="controls-note center-h"><strong>{press[0]}</strong> {press[1]} <a class="link" href="{url("presse", lang)}">{press[2]}</a>.</p>
  </div>
</section>
{cta_band(lang)}"""
    write(url(key, lang), doc(lang, key, h, body, lb=True))

# ---------------------------------------------------------------- PRESSE

KIT = "/presse/noct-presskit.zip"
F = "/presse/fichiers/"

def factsheet_items(lang):
    fr = lang == "fr"
    if fr:
        return [
            ("Développeurs", "Milo Lusseau et Rayane Taaroust (France)"),
            ("Genre", "Plateforme 2D narratif, pixel art"),
            ("Moteur", "Unity 6"),
            ("Plateformes", "Mac (Apple Silicon et Intel), Windows 64 bits"),
            ("Statut", "En développement. Démo gratuite v0.3 (chapitres 1 et 2)"),
            ("Prix de la démo", "Gratuit"),
            ("Site", '<a class="link" href="https://noctgame.fr">noctgame.fr</a>'),
            ("Contact presse", f'<a class="link" href="mailto:{MAIL}">{MAIL}</a>'),
            ("Langues du site", "Français, anglais"),
        ]
    return [
        ("Developers", "Milo Lusseau and Rayane Taaroust (France)"),
        ("Genre", "Narrative 2D platformer, pixel art"),
        ("Engine", "Unity 6"),
        ("Platforms", "Mac (Apple Silicon and Intel), Windows 64-bit"),
        ("Status", "In development. Free demo v0.3 (chapters 1 and 2)"),
        ("Demo price", "Free"),
        ("Website", '<a class="link" href="https://noctgame.fr/en/">noctgame.fr</a>'),
        ("Press contact", f'<a class="link" href="mailto:{MAIL}">{MAIL}</a>'),
        ("Site languages", "French, English"),
    ]

def press_texts(lang):
    if lang == "fr":
        return dict(
            short="Noct, « au-delà de la porte », est un jeu de plateforme 2D narratif en pixel art. Pour retrouver son corps, Noct doit traverser ses propres cauchemars.",
            long=["Noct est un jeune homme dont les cauchemars nuisent à sa santé mentale. Une nuit, son âme sort à moitié de son corps ; il ouvre une porte et découvre un monde sombre, portrait de ses peurs. Les Cauchemars ont envahi le monde des rêves : pour réintégrer son corps, il doit vaincre ces monstres intérieurs et recueillir des fragments de souvenirs heureux.",
                  "Être mi-lumière mi-ombre, Noct passe du monde réel, plus sombre et en plateforme classique, au monde des rêves, fait de plateformes mouvantes et d’une physique altérée. Sa forme lumineuse est plus offensive, sa forme sombre plus agile et évasive.",
                  "La démo gratuite v0.3 contient deux chapitres : « Les Cauchemars », six mondes à traverser, et « Les Rêves Oubliés », cinq régions dont les Effacements ont vidé la mémoire. Noct parle de santé mentale, des peurs qu’on garde à l’intérieur, et de quelqu’un qui veille sur toi quand le sommeil ne vient pas."],
            features=["Deux chapitres jouables, dix boss, huit pouvoirs à gagner et huit lettres à retrouver.",
                      "Deux mondes, le réel et le rêve, qui s’alternent d’une touche.",
                      "Deux formes, lumière et ombre, à changer à la volée.",
                      "Un contrôle précis à la Celeste : dash, escalade, coyote time, saut mémorisé.",
                      "Chaque boss vaincu donne un pouvoir obligatoire pour le suivant.",
                      "Barnabé, marchand de songes, et des tenues qui apportent un bonus avec une contrepartie.",
                      "Musique et voix entièrement générées en code, composées de façon procédurale.",
                      "Quêtes annexes, carte du rêve et journal ; sauvegarde automatique aux lanternes.",
                      "Manette Xbox, PlayStation, Switch Pro ou clavier : les boutons affichés s’adaptent."],
        )
    return dict(
        short="Noct (“au-delà de la porte”, beyond the door) is a narrative 2D pixel-art platformer. To get his body back, Noct has to cross his own nightmares.",
        long=["Noct is a young man whose nightmares are wearing down his mental health. One night, his soul slips halfway out of his body; he opens a door and discovers a dark world, the portrait of his fears. The Nightmares have overrun the world of dreams: to return to his body, he has to defeat these inner monsters and gather fragments of happy memories.",
              "Half light and half shadow, Noct moves between the real world, darker and played as a classic platformer, and the dream world, made of moving platforms and altered physics. His light form is more offensive, his shadow form more agile and evasive.",
              "The free v0.3 demo contains two chapters: “The Nightmares”, six worlds to cross, and “The Forgotten Dreams”, five regions whose memory has been emptied by the Erasures. Noct is about mental health, the fears we keep inside, and someone who watches over you when sleep won’t come."],
        features=["Two playable chapters, ten bosses, eight powers to earn and eight letters to find.",
                  "Two worlds, reality and dream, switched at the press of a button.",
                  "Two forms, light and shadow, swapped on the fly.",
                  "Tight Celeste-style controls: dash, wall climbing, coyote time, jump buffering.",
                  "Every boss you defeat grants a power you need for the next one.",
                  "Barnabé, the dream merchant, and outfits that give a bonus at a price.",
                  "Music and voices entirely generated in code, composed procedurally.",
                  "Side quests, a dream map and a journal; automatic saving at lanterns.",
                  "Xbox, PlayStation, Switch Pro controller or keyboard: on-screen prompts adapt."],
    )

def kit_size():
    p = OUT / KIT.lstrip("/")
    if p.exists():
        return round(p.stat().st_size / 1_000_000, 1)
    return None

def page_presse(lang):
    fr = lang == "fr"
    key = "presse"
    tx = press_texts(lang)
    size = kit_size()
    size_s = (f"{str(size).replace('.', ',')} Mo" if fr else f"{size} MB") if size else ""
    pdf = "/presse/noct-fiche-presse.pdf" if fr else "/en/press/noct-press-sheet.pdf"
    if fr:
        title = "Dossier de presse de Noct : fiche, visuels, logos"
        desc = "Press kit de Noct, jeu de plateforme 2D narratif en pixel art : fiche technique, descriptions, fonctionnalités, captures et logos à télécharger, crédits et contact presse."
        h1 = "Dossier de presse"
        lead = "Tout ce qu’il faut pour parler de Noct : la fiche, les textes, les captures et les logos en haute définition, libres d’utilisation pour couvrir le jeu."
        b_kit, b_kit_s = "Télécharger le kit complet", f"ZIP · {size_s}" if size_s else "ZIP"
        b_pdf, b_pdf_s = "Fiche presse", "PDF · A4, 1 page"
        L = dict(fact="Fiche", short="Description courte", long="Description longue", feat="Fonctionnalités",
                 shots="Captures", shots_p="Chaque capture est disponible en PNG à sa définition d’origine.",
                 logos="Logo", logos_p="Le logo est dessiné au pixel. Pour l’agrandir sans flou, gardez un rendu « au plus proche voisin » ou utilisez le SVG.",
                 creme="Crème, pour fond sombre", sombre="Sombre, pour fond clair",
                 art="Illustrations", keyart="Illustration principale", keyart_s="PNG · 1600 × 2000", og="Visuel de partage", og_s="PNG · 1200 × 630",
                 colors="Couleurs", credits="Crédits", links="Liens", contact="Contact",
                 contact_p=f"Pour une interview ou toute question : <a class=\"link\" href=\"mailto:{MAIL}\">{MAIL}</a>.",
                 png="PNG", dl="Télécharger")
        credits = [("Conception et développement", "Milo Lusseau, Rayane Taaroust"),
                   ("Moteur", "Unity 6"),
                   ("Contrôleur de personnage", "Inspiré de <em>Celeste Movement</em>, de Mix and Jam"),
                   ("Musique et voix", "Générées en code, de façon procédurale"),
                   ("Polices", "Pixelify Sans et Newsreader (SIL Open Font License)")]
        links = [("Site officiel", "https://noctgame.fr"), ("Noct sur itch.io", ITCH), ("Code et versions (GitHub)", RELEASES),
                 ("Milo Lusseau, portfolio", PORTFOLIO), ("Milo Lusseau sur LinkedIn", LINKEDIN)]
        colors = [("c-indigo", "Indigo", "#12152B"), ("c-cream", "Crème", "#FFF3DC"), ("c-gold", "Or", "#F2C75C"), ("c-cyan", "Cyan", "#9FF0FF")]
    else:
        title = "Noct press kit: fact sheet, visuals, logos"
        desc = "Press kit for Noct, a narrative 2D pixel-art platformer: fact sheet, descriptions, features, downloadable screenshots and logos, credits and press contact."
        h1 = "Press kit"
        lead = "Everything you need to write about Noct: the fact sheet, the copy, and high-resolution screenshots and logos, free to use for coverage of the game."
        b_kit, b_kit_s = "Download the full kit", f"ZIP · {size_s}" if size_s else "ZIP"
        b_pdf, b_pdf_s = "Press sheet", "PDF · A4, 1 page"
        L = dict(fact="Fact sheet", short="Short description", long="Long description", feat="Features",
                 shots="Screenshots", shots_p="Every screenshot is available as a PNG at its original resolution.",
                 logos="Logo", logos_p="The logo is drawn pixel by pixel. To scale it without blur, use nearest-neighbour resampling or the SVG.",
                 creme="Cream, for dark backgrounds", sombre="Dark, for light backgrounds",
                 art="Artwork", keyart="Key art", keyart_s="PNG · 1600 × 2000", og="Social sharing image", og_s="PNG · 1200 × 630",
                 colors="Colours", credits="Credits", links="Links", contact="Contact",
                 contact_p=f"For an interview or any question: <a class=\"link\" href=\"mailto:{MAIL}\">{MAIL}</a>.",
                 png="PNG", dl="Download")
        credits = [("Design and development", "Milo Lusseau, Rayane Taaroust"),
                   ("Engine", "Unity 6"),
                   ("Character controller", "Inspired by <em>Celeste Movement</em> by Mix and Jam"),
                   ("Music and voices", "Generated procedurally in code"),
                   ("Fonts", "Pixelify Sans and Newsreader (SIL Open Font License)")]
        links = [("Official website", "https://noctgame.fr/en/"), ("Noct on itch.io", ITCH), ("Code and releases (GitHub)", RELEASES),
                 ("Milo Lusseau, portfolio", PORTFOLIO), ("Milo Lusseau on LinkedIn", LINKEDIN)]
        colors = [("c-indigo", "Indigo", "#12152B"), ("c-cream", "Cream", "#FFF3DC"), ("c-gold", "Gold", "#F2C75C"), ("c-cyan", "Cyan", "#9FF0FF")]
    graph = [breadcrumb(key, lang), webpage(key, lang, title, desc), person_milo(), person_rayane()]
    h = head(lang, key, title, desc, graph)
    actions = f"""
      <div class="actions">
        <a class="btn btn-primary" href="{KIT}" download>{ICO_DL}<span class="btn-txt"><strong>{b_kit}</strong><small>{b_kit_s}</small></span></a>
        <a class="btn btn-ghost" href="{pdf}" download>{b_pdf} · {b_pdf_s}</a>
      </div>"""
    ph = page_head(lang, key, h1, lead, extra=actions)
    fs = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in factsheet_items(lang))
    shots = "".join(f"""
          <li><figure>
            <div class="thumb">{img_shot(s[0], s[6] if fr else s[7], "(min-width: 900px) 360px, 92vw", cls="")}</div>
            <figcaption><strong>{s[4] if fr else s[5]}</strong></figcaption>
            <p class="dl-links"><a class="link" href="{F}{s[3]}" download>{L["png"]} · {s[1]} × {s[2]}</a><a class="link" href="/assets/img/{s[0]}.webp" download>WebP</a></p>
          </figure></li>""" for s in SHOTS)
    logo_tile = lambda v, label, sw: f"""
          <div class="logo-tile">
            <div class="swatch {sw}"><img src="{F}noct-logo-{v}.svg" width="504" height="132" loading="lazy" alt="{"Logo Noct, version" if fr else "Noct logo,"} {label.lower()}"></div>
            <p><strong>{label}</strong></p>
            <p class="dl-links"><a class="link" href="{F}noct-logo-{v}.svg" download>SVG</a><a class="link" href="{F}noct-logo-{v}@2x.png" download>PNG 2x · 1008 × 264</a><a class="link" href="{F}noct-logo-{v}@4x.png" download>PNG 4x · 2016 × 528</a></p>
          </div>"""
    body = f"""{ph}
<section class="section" aria-label="{h1}">
  <div class="wrap press-grid">
    <aside class="factsheet" aria-labelledby="h-fact">
      <h2 id="h-fact">{L["fact"]}</h2>
      <dl>{fs}</dl>
    </aside>
    <div class="press-main">
      <section class="press-block" aria-labelledby="h-short">
        <h2 id="h-short">{L["short"]}</h2>
        <p class="lead">{tx["short"]}</p>
      </section>
      <section class="press-block" aria-labelledby="h-long">
        <h2 id="h-long">{L["long"]}</h2>
        {"".join(f"<p>{p}</p>" for p in tx["long"])}
      </section>
      <section class="press-block" aria-labelledby="h-feat">
        <h2 id="h-feat">{L["feat"]}</h2>
        <ul class="bullets">{"".join(f"<li>{x}</li>" for x in tx["features"])}</ul>
      </section>
      <section class="press-block" id="{"captures" if fr else "screenshots"}" aria-labelledby="h-shots">
        <h2 id="h-shots">{L["shots"]}</h2>
        <p>{L["shots_p"]}</p>
        <ul class="dl-list">{shots}
        </ul>
      </section>
      <section class="press-block" id="logo" aria-labelledby="h-logos">
        <h2 id="h-logos">{L["logos"]}</h2>
        <p>{L["logos_p"]}</p>
        <div class="logo-tiles">{logo_tile("creme", L["creme"], "swatch-dark")}{logo_tile("sombre", L["sombre"], "swatch-light")}
        </div>
        <h3>{L["colors"]}</h3>
        <ul class="palette">{"".join(f'<li><i class="{c}" aria-hidden="true"></i><b>{n}</b><span>{x}</span></li>' for c, n, x in colors)}</ul>
      </section>
      <section class="press-block" aria-labelledby="h-art">
        <h2 id="h-art">{L["art"]}</h2>
        <ul class="dl-list">
          <li><figure>
            <div class="thumb"><img src="/assets/img/01-keyart-portrait-sm.webp" width="720" height="900" loading="lazy" decoding="async" alt="{KEYART_ALT[lang]}"></div>
            <figcaption><strong>{L["keyart"]}</strong></figcaption>
            <p class="dl-links"><a class="link" href="{F}noct-keyart.png" download>{L["keyart_s"]}</a></p>
          </figure></li>
          <li><figure>
            <div class="thumb"><img src="/assets/og.png" width="1200" height="630" loading="lazy" decoding="async" alt="{"Visuel de partage : logo NOCT, lune pleine et ombre géante aux yeux bleus." if fr else "Sharing image: NOCT logo, full moon and giant shadow with blue eyes."}"></div>
            <figcaption><strong>{L["og"]}</strong></figcaption>
            <p class="dl-links"><a class="link" href="{F}noct-visuel-1200x630.png" download>{L["og_s"]}</a></p>
          </figure></li>
        </ul>
      </section>
      <section class="press-block" aria-labelledby="h-credits">
        <h2 id="h-credits">{L["credits"]}</h2>
        <dl class="facts">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in credits)}</dl>
      </section>
      <section class="press-block" aria-labelledby="h-links">
        <h2 id="h-links">{L["links"]}</h2>
        <ul class="bullets">{"".join(f'<li><a class="link" href="{u}">{n}</a></li>' for n, u in links)}</ul>
      </section>
      <section class="press-block" aria-labelledby="h-contact">
        <h2 id="h-contact">{L["contact"]}</h2>
        <p>{L["contact_p"]}</p>
        <div class="kit">
          <a class="btn btn-primary" href="{KIT}" download>{ICO_DL}<span class="btn-txt"><strong>{b_kit}</strong><small>{b_kit_s}</small></span></a>
          <a class="btn btn-ghost" href="{pdf}" download>{b_pdf} · {b_pdf_s}</a>
        </div>
      </section>
    </div>
  </div>
</section>"""
    # Le keyart est en portrait : vignette au bon ratio
    body = body.replace('<div class="thumb"><img src="/assets/img/01-keyart-portrait-sm.webp"', '<div class="thumb"><img class="cover-top" src="/assets/img/01-keyart-portrait-sm.webp"')
    write(url(key, lang), doc(lang, key, h, body))

def page_fiche(lang):
    """Page A4 non indexée, source de la fiche PDF."""
    fr = lang == "fr"
    tx = press_texts(lang)
    path = "/presse/fiche/" if fr else "/en/press/sheet/"
    title = "Noct, fiche presse" if fr else "Noct, press sheet"
    fs = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in factsheet_items(lang))
    feats = "".join(f"<li>{x}</li>" for x in tx["features"])
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="/assets/css/fiche.css">
</head>
<body>
<main class="sheet">
  <header class="sheet-head">
    <div>
      <img class="sheet-logo" src="/assets/brand/noct-logo.svg" width="336" height="88" alt="Noct">
      <p class="sheet-sub" lang="fr">au-delà de la porte</p>
    </div>
    <p class="sheet-tag">{"Fiche presse · démo v0.3" if fr else "Press sheet · demo v0.3"}</p>
  </header>
  <div class="sheet-grid">
    <div class="sheet-main">
      <p class="sheet-lead">{tx["short"]}</p>
      {"".join(f"<p>{p}</p>" for p in tx["long"])}
      <h2>{"Fonctionnalités" if fr else "Features"}</h2>
      <ul class="sheet-list">{feats}</ul>
      <div class="sheet-shots">
        <img src="/assets/img/05-combat-sm.webp" width="720" height="452" alt="">
        <img src="/assets/img/02-horloge-hibou-sm.webp" width="720" height="452" alt="">
        <img src="/assets/img/06-horloge-saut-sm.webp" width="720" height="452" alt="">
      </div>
    </div>
    <aside class="sheet-side">
      <img class="sheet-art" src="/assets/img/01-keyart-portrait-sm.webp" width="720" height="900" alt="">
      <h2>{"Fiche" if fr else "Fact sheet"}</h2>
      <dl>{fs}</dl>
    </aside>
  </div>
  <footer class="sheet-foot">
    <p>© 2026 Milo Lusseau &amp; Rayane Taaroust</p>
    <p>{"Kit complet" if fr else "Full kit"} : noctgame.fr{"/presse/" if fr else "/en/press/"}</p>
  </footer>
</main>
</body>
</html>
"""
    if not fr:
        html = html.replace("Full kit :", "Full kit:")
    write(path, html)

# ---------------------------------------------------------------- MENTIONS LÉGALES

def page_legal(lang):
    fr = lang == "fr"
    key = "legal"
    if fr:
        title = "Mentions légales et confidentialité, noctgame.fr"
        desc = "Mentions légales du site officiel de Noct : éditeur, hébergeur, propriété intellectuelle et données personnelles (aucun cookie, aucun traçage)."
        h1, lead = "Mentions légales", "Qui publie ce site, où il est hébergé, et ce qu’il fait (ou plutôt ne fait pas) de vos données."
        secs = [
            ("Éditeur du site", f"""<dl>
          <div><dt>Éditeur</dt><dd>Milo Lusseau, particulier</dd></div>
          <div><dt>Contact</dt><dd><a class="link" href="mailto:{MAIL}">{MAIL}</a></dd></div>
          <div><dt>Directeur de la publication</dt><dd>Milo Lusseau</dd></div>
        </dl>
        <p>Conformément à l’article 6, III-2 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l’économie numérique (LCEN), l’éditeur, agissant à titre non professionnel, ne publie pas son adresse personnelle. Ses coordonnées ont été communiquées à l’hébergeur, qui les conserve.</p>"""),
            ("Hébergement", """<address>Hostinger International Ltd.<br>61 Lordou Vironos Street<br>6023 Larnaca, Chypre<br><a class="link" href="https://www.hostinger.fr">www.hostinger.fr</a></address>
        <p>Les fichiers de la démo proposés au téléchargement sont hébergés sur GitHub (GitHub, Inc.), dans les versions publiées du dépôt du jeu.</p>"""),
            ("Propriété intellectuelle", """<p>Le jeu Noct, ses textes, ses images, ses illustrations et ses animations sont © 2026 Milo Lusseau et Rayane Taaroust, tous droits réservés. Toute reproduction en dehors du cadre de la presse et de la présentation du jeu nécessite leur accord.</p>
        <p>Les visuels du <a class="link" href="/presse/">dossier de presse</a> peuvent être utilisés pour parler du jeu.</p>
        <p>Les polices Pixelify Sans et Newsreader sont distribuées sous licence SIL Open Font License (OFL) 1.1.</p>"""),
            ("Données personnelles et cookies", """<p>Ce site ne dépose aucun cookie, n’utilise aucun outil de mesure d’audience ni de traçage, et ne contient aucun formulaire. Aucune donnée personnelle n’est collectée par l’éditeur ; c’est pourquoi aucun bandeau de consentement ne s’affiche.</p>
        <p>Les polices sont hébergées sur ce même serveur : la consultation du site n’entraîne aucun appel à un service tiers comme Google Fonts.</p>
        <p>Comme tout hébergeur, Hostinger peut conserver des journaux techniques de connexion (adresse IP, date, page demandée) pour assurer la sécurité et le bon fonctionnement du service. Lorsque vous cliquez sur un bouton de téléchargement, le fichier vous est servi par GitHub, selon ses propres conditions.</p>
        <p>Pour toute question : <a class="link" href="mailto:contact@noctgame.fr">contact@noctgame.fr</a>.</p>"""),
        ]
    else:
        title = "Legal notice and privacy, noctgame.fr"
        desc = "Legal notice for the official Noct website: publisher, hosting, intellectual property and personal data (no cookies, no tracking)."
        h1, lead = "Legal notice", "Who publishes this site, where it is hosted, and what it does (or rather doesn’t do) with your data."
        secs = [
            ("Publisher", f"""<dl>
          <div><dt>Publisher</dt><dd>Milo Lusseau, private individual</dd></div>
          <div><dt>Contact</dt><dd><a class="link" href="mailto:{MAIL}">{MAIL}</a></dd></div>
          <div><dt>Publication director</dt><dd>Milo Lusseau</dd></div>
        </dl>
        <p>In accordance with article 6, III-2 of the French law n° 2004-575 of 21 June 2004 on confidence in the digital economy (LCEN), the publisher, acting in a non-professional capacity, does not publish his home address. His details have been provided to the host, which keeps them on file.</p>"""),
            ("Hosting", """<address>Hostinger International Ltd.<br>61 Lordou Vironos Street<br>6023 Larnaca, Cyprus<br><a class="link" href="https://www.hostinger.com">www.hostinger.com</a></address>
        <p>The demo files offered for download are hosted on GitHub (GitHub, Inc.), in the published releases of the game’s repository.</p>"""),
            ("Intellectual property", """<p>The game Noct, its text, images, artwork and animations are © 2026 Milo Lusseau and Rayane Taaroust, all rights reserved. Any reproduction outside press coverage and presentation of the game requires their permission.</p>
        <p>The visuals in the <a class="link" href="/en/press/">press kit</a> may be used to write about the game.</p>
        <p>The Pixelify Sans and Newsreader fonts are distributed under the SIL Open Font License (OFL) 1.1.</p>"""),
            ("Personal data and cookies", """<p>This site sets no cookies, uses no analytics or tracking tools, and has no forms. The publisher collects no personal data, which is why no consent banner is shown.</p>
        <p>Fonts are served from this same server: browsing the site makes no request to a third-party service such as Google Fonts.</p>
        <p>Like any host, Hostinger may keep technical connection logs (IP address, date, requested page) to keep the service secure and running. When you click a download button, the file is served to you by GitHub, under its own terms.</p>
        <p>Any question: <a class="link" href="mailto:contact@noctgame.fr">contact@noctgame.fr</a>.</p>"""),
        ]
    graph = [breadcrumb(key, lang), webpage(key, lang, title, desc)]
    h = head(lang, key, title, desc, graph)
    ph = page_head(lang, key, h1, lead)
    sections = "".join(f'<section aria-labelledby="l{i}"><h2 id="l{i}">{t}</h2>{c}</section>' for i, (t, c) in enumerate(secs))
    body = f"""{ph}
<section class="section section-tight" aria-label="{h1}">
  <div class="wrap"><div class="legal">{sections}</div></div>
</section>"""
    write(url(key, lang), doc(lang, key, h, body))

# ---------------------------------------------------------------- 404

def page_404():
    h = head("fr", None, "Page introuvable, Noct", "Cette page n’existe pas ou plus. Retour à l’accueil de Noct.", None, noindex=True, path="/404.html")
    body = f"""<section class="lost page-head" aria-labelledby="h1">
  <canvas class="stars" aria-hidden="true"></canvas>
  <div class="wrap">
    <img class="emblem" src="/assets/img/ame.webp" width="520" height="413" alt="">
    <h1 id="h1">Cette porte ne mène nulle part.</h1>
    <p class="lead">La page demandée n’existe pas, ou plus. Revenez sur vos pas.</p>
    <p class="lead" lang="en">This door leads nowhere: the page you asked for doesn’t exist.</p>
    <div class="cta">
      <a class="btn btn-primary" href="/"><span class="btn-txt"><strong>Retour à l’accueil</strong><small>noctgame.fr</small></span></a>
      <a class="btn btn-ghost" href="/en/" lang="en">English home page</a>
    </div>
  </div>
</section>"""
    html = typo_fr(doc("fr", None, h, body))
    (OUT / "404.html").write_text(html, encoding="utf-8")
    print("écrit 404.html")

# ---------------------------------------------------------------- fichiers SEO

def sitemap():
    rows = []
    for key, (fr_p, en_p) in ROUTES.items():
        for p in (fr_p, en_p):
            pri = "1.0" if key == "home" else "0.3" if key == "legal" else "0.8"
            rows.append(f"""  <url>
    <loc>{absu(p)}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <priority>{pri}</priority>
    <xhtml:link rel="alternate" hreflang="fr" href="{absu(fr_p)}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{absu(en_p)}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{absu(fr_p)}"/>
  </url>""")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    (OUT / "sitemap.xml").write_text(xml, encoding="utf-8")
    print("écrit sitemap.xml")

if __name__ == "__main__":
    for lang in ("fr", "en"):
        page_home(lang)
        page_univers(lang)
        page_bestiaire(lang)
        page_captures(lang)
        page_presse(lang)
        page_fiche(lang)
        page_legal(lang)
    page_404()
    sitemap()

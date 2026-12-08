"""Writes the site's 24 pages: home, terms, privacy and support in six languages.

Run from anywhere:  python3 site-gen/gen.py

The texts live next to this file: `src/<language>/<page>.html` holds the body of the terms,
privacy and support pages, `home_strings.py` the home page. Change a text there, in every
language, then run this script and commit the pages it rewrites. Do not edit the generated
pages by hand: the next run overwrites them.
"""
import os, re, sys
G = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(G)
LANGS = ["en", "es", "pt", "fr", "de", "it"]
NAMES = {"en": "English", "es": "Español", "pt": "Português", "fr": "Français", "de": "Deutsch", "it": "Italiano"}
T = {
 "en": dict(terms="Terms of Use", privacy="Privacy Policy", support="Support", terms_short="Terms",
            made="Made by All About the B LLC · Florida, USA", features="Features", pricing="Pricing", langs="Language"),
 "es": dict(terms="Términos de uso", privacy="Política de privacidad", support="Soporte", terms_short="Términos",
            features="Funciones", pricing="Precios", made="Hecho por All About the B LLC · Florida, EE. UU.", langs="Idioma",
            note='Esta página es una traducción. Si difiere de la <a href="../{page}.html">versión en inglés</a>, prevalece la versión en inglés.'),
 "pt": dict(terms="Termos de Uso", privacy="Política de Privacidade", support="Suporte", terms_short="Termos",
            features="Recursos", pricing="Preços", made="Feito pela All About the B LLC · Flórida, EUA", langs="Idioma",
            note='Esta página é uma tradução. Se ela divergir da <a href="../{page}.html">versão em inglês</a>, prevalece a versão em inglês.'),
 "fr": dict(terms="Conditions d’utilisation", privacy="Politique de confidentialité", support="Assistance", terms_short="Conditions",
            features="Fonctions", pricing="Tarifs", made="Créé par All About the B LLC · Floride, États-Unis", langs="Langue",
            note='Cette page est une traduction. Si elle diffère de la <a href="../{page}.html">version anglaise</a>, la version anglaise prévaut.'),
 "de": dict(terms="Nutzungsbedingungen", privacy="Datenschutzerklärung", support="Support", terms_short="Nutzungsbedingungen",
            features="Funktionen", pricing="Preise", made="Von All About the B LLC · Florida, USA", langs="Sprache",
            note='Diese Seite ist eine Übersetzung. Weicht sie von der <a href="../{page}.html">englischen Fassung</a> ab, gilt die englische Fassung.'),
 "it": dict(terms="Condizioni d’uso", privacy="Informativa sulla privacy", support="Supporto", terms_short="Condizioni",
            features="Funzioni", pricing="Prezzi", made="Realizzato da All About the B LLC · Florida, USA", langs="Lingua",
            note='Questa pagina è una traduzione. Se differisce dalla <a href="../{page}.html">versione inglese</a>, prevale la versione inglese.'),
}
MARK = '<img class="mark" src="{up}icon-180.png" width="30" height="30" alt="">'

def path(frm, to, page):
    """Relative link from a page in language `frm` to `page` in language `to`."""
    up = "" if frm == "en" else "../"
    folder = "" if to == "en" else to + "/"
    if frm == to: return f"{page}.html"
    return f"{up}{folder}{page}.html"

for lang in LANGS:
    t = T[lang]; up = "" if lang == "en" else "../"
    for page in ["terms", "privacy", "support"]:
        body = open(f"{G}/src/{lang}/{page}.html", encoding="utf-8").read().rstrip("\n")
        if lang != "en":
            note = f'  <div class="notice translation-note">{t["note"].format(page=page)}</div>'
            body, n = re.subn(r'(<p class="updated">.*?</p>\n)', lambda m: m.group(1) + note + "\n", body, count=1)
            assert n == 1, (lang, page)
        alts = "\n".join(
            f'  <link rel="alternate" hreflang="{l}" href="https://softcue.app/{"" if l == "en" else l + "/"}{page}.html">' for l in LANGS)
        nav = f'      <a href="index.html#features">{t["features"]}</a>\n      <a href="index.html#pricing">{t["pricing"]}</a>\n      <a href="support.html">{t["support"]}</a>'
        switch = "\n".join(
            (f'      <span aria-current="true">{NAMES[l]}</span>' if l == lang
             else f'      <a href="{path(lang, l, page)}" lang="{l}" hreflang="{l}">{NAMES[l]}</a>') for l in LANGS)
        html = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t[page]} — SoftCue</title>
  <meta name="theme-color" content="#0A0A0A">
{alts}
  <link rel="icon" href="{up}icon-64.png" type="image/png">
  <link rel="apple-touch-icon" href="{up}icon-180.png">
  <link rel="stylesheet" href="{up}styles.css">
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">
      {MARK.format(up=up)}
      SoftCue
    </a>
    <nav class="nav">
{nav}
    </nav>
  </div>
</header>

<main class="doc">
{body}
</main>

<footer>
  <div class="wrap">
    <div>{t["made"]}</div>
    <div class="links">
      <a href="support.html">{t["support"]}</a>
      <a href="privacy.html">{t["privacy"]}</a>
      <a href="terms.html">{t["terms_short"]}</a>
    </div>
    <nav class="langs" aria-label="{t["langs"]}">
{switch}
    </nav>
  </div>
</footer>

</body>
</html>
'''
        out = f"{SITE}/{'' if lang == 'en' else lang + '/'}{page}.html"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)
        print("wrote", out)

# ---- home page ----
UNLOCK_PRICE = {'en': '$14.99', 'es': '$14.99', 'pt': 'US$ 14,99', 'fr': '14,99&nbsp;$', 'de': '14,99&nbsp;$', 'it': '14,99&nbsp;$'}
sys.path.insert(0, G)
from home_strings import H
GLYPH1 = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#E8FF47" stroke-width="1.8" stroke-linecap="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M7 10h10M7 14h6"/></svg>'
GLYPH3 = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#E8FF47" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="14" rx="3"/><circle cx="12" cy="13" r="3.5"/><path d="M9 6l1.2-2h3.6L15 6"/></svg>'
GLYPH4 = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#E8FF47" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg>'
ARROW = '<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M3 9h12M9 3l6 6-6 6" stroke="#0A0A0A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
for lang in LANGS:
    t = T[lang]; h = H[lang]; up = "" if lang == "en" else "../"
    url = "https://softcue.app/" + ("" if lang == "en" else lang + "/")
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="https://softcue.app/{"" if l == "en" else l + "/"}">' for l in LANGS)
    switch = "\n".join(
        (f'      <span aria-current="true">{NAMES[l]}</span>' if l == lang
         else f'      <a href="{path(lang, l, "index")}" lang="{l}" hreflang="{l}">{NAMES[l]}</a>') for l in LANGS)
    strip = lambda s: re.sub(r"<[^>]+>", " ", s).replace("&nbsp;", " ").replace("  ", " ")
    lis = "\n".join(f"            <li>{x}</li>" for x in h["u_li"])
    mock = "\n".join(f"          <p>{x}</p>" for x in h["mock"])
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{h["title"]}</title>
  <meta name="description" content="{strip(h["desc"])}">
  <meta property="og:title" content="{strip(h["og_title"])}">
  <meta property="og:description" content="{strip(h["og_desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="website">
  <meta name="theme-color" content="#0A0A0A">
{alts}
  <link rel="icon" href="{up}icon-64.png" type="image/png">
  <link rel="apple-touch-icon" href="{up}icon-180.png">
  <link rel="stylesheet" href="{up}styles.css">
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">
      {MARK.format(up=up)}
      SoftCue
    </a>
    <nav class="nav">
      <a href="#features">{t["features"]}</a>
      <a href="#pricing">{t["pricing"]}</a>
      <a href="support.html">{t["support"]}</a>
    </nav>
  </div>
</header>

<main>
  <section class="hero" style="border-top:none">
    <div class="wrap">
      <div>
        <div class="eyebrow">{h["eyebrow"]}</div>
        <h1>{h["h1"]}</h1>
        <p class="lede">{h["lede"]}</p>
        <div class="actions">
          <a class="btn btn-primary" href="#pricing">
            {ARROW}
            {h["cta"]}
          </a>
          <span class="soon">{h["soon"]}</span>
        </div>
      </div>
      <div class="phone" aria-hidden="true">
        <div class="feed"></div>
        <div class="timer"><i></i>00:42</div>
        <div class="script">
{mock}
        </div>
        <div class="readline"></div>
        <div class="fade"></div>
        <div class="rec"><i></i></div>
      </div>
    </div>
  </section>

  <section id="features">
    <div class="wrap">
      <p class="section-title">{h["f_title"]}</p>
      <h2>{h["f_h2"]}</h2>
      <div class="grid grid-four">
        <div class="card">
          <div class="glyph">
            {GLYPH1}
          </div>
          <h3>{h["c1_h"]}</h3>
          <p>{h["c1_p"]}</p>
        </div>
        <div class="card">
          <div class="glyph">✦</div>
          <h3>{h["c2_h"]}</h3>
          <p>{h["c2_p"]}</p>
        </div>
        <div class="card">
          <div class="glyph">
            {GLYPH3}
          </div>
          <h3>{h["c3_h"]}</h3>
          <p>{h["c3_p"]}</p>
        </div>
        <div class="card">
          <div class="glyph">
            {GLYPH4}
          </div>
          <h3>{h["c4_h"]}</h3>
          <p>{h["c4_p"]}</p>
        </div>
      </div>
    </div>
  </section>

  <section id="pricing">
    <div class="wrap">
      <p class="section-title">{h["p_title"]}</p>
      <h2>{h["p_h2"]}</h2>
      <div class="pricing">
        <div class="price-card featured">
          <div class="section-title" style="color:#E8FF47">{h["u_name"]}</div>
          <div class="price">{UNLOCK_PRICE[lang]} <small>{h["u_unit"]}</small></div>
          <p style="color:var(--muted);margin:0">{h["u_p"]}</p>
          <ul>
{lis}
          </ul>
        </div>
        <div class="price-card">
          <div class="section-title">{h["a_name"]}</div>
          <div class="price">{h["a_from"]} <small>{h["a_unit"]}</small></div>
          <p style="color:var(--muted);margin:0 0 10px">{h["a_p"]}</p>
          <div class="tier-row"><span>{h["std"]}</span><span>{h["std_v"]}</span></div>
          <div class="tier-row"><span>{h["pre"]}</span><span>{h["pre_v"]}</span></div>
          <div class="tier-row"><span>{h["free"]}</span><span>{h["free_v"]}</span></div>
          <p class="price-note">{h["photo_note"]}</p>
        </div>
      </div>
      <p class="price-note">{h["price_note"]}</p>
    </div>
  </section>

  <section id="who">
    <div class="wrap">
      <p class="section-title">{h["w_title"]}</p>
      <h2>{h["w_h2"]}</h2>
      <p style="color:var(--muted);max-width:640px;font-size:17px;margin:0">{h["w_p"]}</p>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div>
      <div style="color:var(--text);font-weight:600">SoftCue</div>
      <div>{t["made"]}</div>
      <div><a href="mailto:support@softcue.app">support@softcue.app</a></div>
    </div>
    <div class="links">
      <a href="support.html">{t["support"]}</a>
      <a href="privacy.html">{t["privacy"]}</a>
      <a href="terms.html">{t["terms_short"]}</a>
    </div>
    <nav class="langs" aria-label="{t["langs"]}">
{switch}
    </nav>
  </div>
</footer>

</body>
</html>
"""
    out = f"{SITE}/{'' if lang == 'en' else lang + '/'}index.html"
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out)

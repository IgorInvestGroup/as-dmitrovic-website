#!/usr/bin/env python3
"""Generate the three redesign concepts into public/. Root site files are not touched."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
SITE = "https://igorinvestgroup.github.io/as-dmitrovic-website"

PAGES = [
    ("", "pocetna", "Početna"),
    ("usluge", "usluge", "Usluge"),
    ("o-nama", "o-nama", "O nama"),
    ("galerija", "galerija", "Galerija"),
    ("recenzije", "recenzije", "Recenzije"),
    ("kontakt", "kontakt", "Kontakt"),
]

SERVICES = [
    ("Autolimarija", "Popravka karoserije putničkih vozila."),
    ("Farbanje vozila", "Farbanje putničkih vozila u sklopu limarskih radova."),
    ("Poliranje vozila", "Poliranje vozila nakon farbanja ili kao posebna usluga."),
    ("Automehanika", "Održavanje i popravka putničkih motornih vozila."),
    ("Dijagnostika", "Dijagnostika kvara pre dogovora o popravci."),
    ("Autoelektrika", "Pregled i popravka električnih instalacija na vozilu."),
]

REVIEWS = [
    ("Fer cene, dobra usluga i tačnost. Preporuka.", "Milan Krstović"),
    ("Odličan auto servis. Sjajna usluga.", "Vladimir Djordjevic"),
    ("Najbolji!", "Dejan Bogojevic"),
    (
        "Već dve decenije održavaju naše privatne automobile, to govori sve. Punto star 25 godina uvek radi besprekorno zahvaljujući njihovim uslugama.",
        "Svetlana Vranjkovic",
    ),
]

VARIANTS = {
    1: {
        "slug": "varijanta-1",
        "name": "Radionica",
        "theme": "#071628",
        "title_home": "Autoservis Dmitrović ŽD | Sremski Karlovci",
        "desc": "Porodični auto servis u Sremskim Karlovcima. Limarija, farbanje, automehanika i autoelektrika. Ovlašćeni Shell servis.",
    },
    2: {
        "slug": "varijanta-2",
        "name": "Svetla",
        "theme": "#f5c400",
        "title_home": "Autoservis Dmitrović ŽD | Sremski Karlovci",
        "desc": "Autoservis DMITROVIĆ ŽD u Sremskim Karlovcima. Izaberite uslugu i pozovite radionicu. Ocena 4,8 na Google-u.",
    },
    3: {
        "slug": "varijanta-3",
        "name": "Studio",
        "theme": "#0b2a5b",
        "title_home": "Autoservis Dmitrović ŽD | Sremski Karlovci",
        "desc": "Ovlašćeni Shell servis u Sremskim Karlovcima. Limarija, farbanje, mehanika i elektrika. Termin se dogovara telefonom.",
    },
}

PAGE_META = {
    "pocetna": ("{title_home}", "{desc}"),
    "usluge": (
        "Usluge | Autoservis Dmitrović ŽD",
        "Autolimarija, farbanje, poliranje, automehanika, dijagnostika, autoelektrika, ulja i delovi.",
    ),
    "o-nama": (
        "O nama | Autoservis Dmitrović ŽD",
        "Porodični servis koji vode Dalibor Dmitrović i Žiko Dmitrović. Ovlašćeni Shell servis u Sremskim Karlovcima.",
    ),
    "galerija": (
        "Galerija | Autoservis Dmitrović ŽD",
        "Fotografije radionice Autoservis Dmitrović ŽD u Sremskim Karlovcima.",
    ),
    "recenzije": (
        "Recenzije | Autoservis Dmitrović ŽD",
        "Google ocena 4,8 na osnovu 145 recenzija. Citati kupaca i video radionice.",
    ),
    "kontakt": (
        "Kontakt | Autoservis Dmitrović ŽD",
        "Mitropolita Stratimirovića 154, Sremski Karlovci. Telefon, radno vreme i zahtev za termin.",
    ),
}


def asset(depth, path):
    return ("../" * (depth + 1)) + path


def local(depth, path):
    return ("../" * depth) + path


def page_href(depth, slug):
    if slug == "":
        return "./" if depth == 0 else "../"
    if depth == 0:
        return f"{slug}/"
    return f"../{slug}/"


def json_ld(canonical):
    return f"""    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@type": "AutoRepair",
        "name": "Autoservis \\"DMITROVIĆ ŽD\\" d.o.o.",
        "url": "{canonical}",
        "telephone": ["+381212982396", "+381638875289", "+381638531926"],
        "email": "dmitrovic.dalibor@yahoo.com",
        "image": "{SITE}/images/radionica-spolja.jpg",
        "address": {{
          "@type": "PostalAddress",
          "streetAddress": "Mitropolita Stratimirovića 154",
          "postalCode": "21205",
          "addressLocality": "Sremski Karlovci",
          "addressCountry": "RS"
        }},
        "geo": {{
          "@type": "GeoCoordinates",
          "latitude": 45.194298,
          "longitude": 19.9501064
        }},
        "openingHoursSpecification": [{{
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
          "opens": "08:00",
          "closes": "17:00"
        }}],
        "aggregateRating": {{
          "@type": "AggregateRating",
          "ratingValue": "4.8",
          "reviewCount": "145",
          "bestRating": "5"
        }}
      }}
    </script>"""


def head(variant, depth, page_id, canonical):
    meta = VARIANTS[variant]
    title, desc = PAGE_META[page_id]
    title = title.format(**meta)
    desc = desc.format(**meta)
    logo = asset(depth, "images/logo-dmitrovic.svg")
    css = local(depth, "stil.css")
    return f"""<!DOCTYPE html>
<html lang="sr-Latn">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <meta name="theme-color" content="{meta["theme"]}" />
    <meta name="robots" content="index, follow" />
    <link rel="canonical" href="{canonical}" />
    <link rel="icon" href="{logo}" type="image/svg+xml" />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="sr_RS" />
    <meta property="og:site_name" content="Autoservis DMITROVIĆ ŽD" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:image" content="{SITE}/images/og.jpg" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="stylesheet" href="{css}" />
{json_ld(canonical)}
  </head>"""


def header(variant, depth, page_id):
    logo = asset(depth, "images/logo-dmitrovic.svg")
    home = page_href(depth, "")
    links = []
    for slug, pid, label in PAGES:
        current = ' aria-current="page"' if pid == page_id else ""
        links.append(f'          <a href="{page_href(depth, slug)}"{current}>{label}</a>')
    nav = "\n".join(links)
    return f"""    <a class="skip" href="#sadrzaj">Preskoči na sadržaj</a>
    <header class="site-header">
      <div class="wrap header-inner">
        <a class="brand" href="{home}">
          <img src="{logo}" width="800" height="520" alt="Zvanični logo Autoservis Dmitrović ŽD" />
        </a>
        <nav class="nav" id="nav" aria-label="Glavna navigacija">
{nav}
        </nav>
        <div class="header-actions">
          <a class="btn btn-call header-call" href="tel:+381638875289">Pozovite</a>
          <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Meni</button>
        </div>
      </div>
    </header>"""


def footer(depth):
    return f"""    <footer class="site-footer">
      <div class="wrap footer-grid">
        <div>
          <strong>Autoservis „DMITROVIĆ ŽD“ d.o.o.</strong>
          <p>Održavanje i popravka putničkih motornih vozila.</p>
          <p>PIB 109015257 · MB 21111694</p>
        </div>
        <div>
          <p>Mitropolita Stratimirovića 154<br />21205 Sremski Karlovci</p>
          <p>
            <a href="tel:+381212982396">+381 21 298 23 96</a><br />
            <a href="tel:+381638875289">063 887 52 89</a><br />
            <a href="tel:+381638531926">063 853 19 26</a>
          </p>
        </div>
        <div>
          <p>Pon–pet 08:00–17:00<br />Subota i nedelja zatvoreno</p>
          <p><a href="mailto:dmitrovic.dalibor@yahoo.com">dmitrovic.dalibor@yahoo.com</a></p>
          <p><a href="https://www.facebook.com/groups/123198724359685" rel="noopener noreferrer" target="_blank">Facebook</a></p>
        </div>
      </div>
    </footer>
    <div class="dock" role="region" aria-label="Brzi kontakt">
      <p class="dock-status" data-status>Radno vreme: pon–pet 08:00–17:00</p>
      <div class="dock-actions">
        <a class="dock-call" href="tel:+381638875289">Pozovi</a>
        <a href="viber://chat?number=%2B381638875289">Viber</a>
        <a href="https://wa.me/381638875289" rel="noopener noreferrer">WhatsApp</a>
        <a class="dock-book" href="{page_href(depth, "kontakt")}#termin">Termin</a>
      </div>
    </div>
    <dialog class="lightbox" id="lightbox">
      <form method="dialog">
        <button class="lightbox-close" aria-label="Zatvori fotografiju">Zatvori</button>
      </form>
      <img id="lightbox-img" alt="" />
    </dialog>
    <script src="{asset(depth, "varijante/app.js")}" defer></script>
  </body>
</html>
"""


def photo(depth, webp, jpg, w, h, alt, eager=False):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f"""<picture>
              <source type="image/webp" srcset="{asset(depth, "images/" + webp)}" />
              <img src="{asset(depth, "images/" + jpg)}" width="{w}" height="{h}" alt="{alt}" {loading} />
            </picture>"""


def cta_row(depth):
    return f"""<div class="cta-row">
              <a class="btn btn-call" href="tel:+381638875289">Pozovite 063 887 52 89</a>
              <a class="btn btn-book" href="{page_href(depth, "kontakt")}#termin">Zakažite termin</a>
            </div>"""


def home_v1(depth):
    return f"""      <section class="hero">
        <div class="wrap hero-grid">
          <div class="hero-copy">
            <p class="eyebrow">Sremski Karlovci · Ovlašćeni Shell servis</p>
            <h1>Servis kome se vraćate.</h1>
            <p class="lead">Limarija, farbanje, automehanika i autoelektrika. Jedan poziv je dovoljan za termin.</p>
            {cta_row(depth)}
            <p class="rating"><strong>4,8</strong> · 145 Google recenzija</p>
          </div>
          <figure class="hero-photo">
            {photo(depth, "radionica-spolja.webp", "radionica-spolja.jpg", 879, 703, "Radionica Autoservis Dmitrović ŽD, Sremski Karlovci", True)}
          </figure>
        </div>
      </section>
      <section class="facts wrap" aria-label="Osnovni podaci">
        <p><strong>Shell</strong><span>Ovlašćeni servis</span></p>
        <p><strong>Porodični</strong><span>Dalibor i Žiko Dmitrović</span></p>
        <p><strong>08–17</strong><span>Ponedeljak–petak</span></p>
      </section>"""


def home_v2(depth):
    buttons = []
    for i, (name, _) in enumerate(SERVICES):
        selected = "true" if i == 0 else "false"
        buttons.append(
            f'            <button type="button" role="tab" aria-selected="{selected}" data-service="{i}">{name}</button>'
        )
    tabs = "\n".join(buttons)
    return f"""      <section class="hero wrap">
        <p class="eyebrow">Sremski Karlovci</p>
        <h1>Šta treba vašem autu?</h1>
        <p class="lead">Izaberite uslugu. Zatim pozovite ili zakažite termin. Cenu dogovaramo u radionici.</p>
        {cta_row(depth)}
      </section>
      <section class="picker wrap" data-picker aria-label="Izbor usluge">
        <div class="picker-tabs" role="tablist" aria-label="Usluge">
{tabs}
        </div>
        <div class="picker-panel" role="tabpanel">
          <p class="eyebrow">Izabrana usluga</p>
          <h2 id="picker-title">Autolimarija</h2>
          <p id="picker-text">Popravka karoserije putničkih vozila.</p>
          <a class="btn btn-call" id="picker-call" href="tel:+381638875289">Pozovite za ovu uslugu</a>
        </div>
      </section>
      <figure class="home-photo wrap">
        {photo(depth, "radionica-spolja.webp", "radionica-spolja.jpg", 879, 703, "Radionica Autoservis Dmitrović ŽD sa ulice", True)}
        <figcaption>Mitropolita Stratimirovića 154 · ocena 4,8 na Google-u</figcaption>
      </figure>"""


def home_v3(depth):
    return f"""      <section class="hero wrap">
        <p class="eyebrow">Ovlašćeni Shell servis</p>
        <h1>Mirna radionica.<br />Jasan dogovor.</h1>
        <p class="lead">Održavanje i popravka putničkih vozila u Sremskim Karlovcima.</p>
        {cta_row(depth)}
      </section>
      <section class="bento wrap" aria-label="Brzi pregled">
        <figure class="tile tile-photo">
          {photo(depth, "radionica-spolja.webp", "radionica-spolja.jpg", 879, 703, "Ulaz u radionicu Dmitrović ŽD", True)}
        </figure>
        <article class="tile tile-call">
          <p class="eyebrow">Termin</p>
          <h2>Pozovite radionicu</h2>
          <a class="btn btn-call" href="tel:+381638875289">063 887 52 89</a>
          <a class="text-link" href="{page_href(depth, "kontakt")}#termin">Ili pošaljite zahtev</a>
        </article>
        <article class="tile">
          <p class="eyebrow">Google</p>
          <p class="big">4,8</p>
          <p>145 recenzija</p>
        </article>
        <article class="tile">
          <p class="eyebrow">Radno vreme</p>
          <p class="big">08–17</p>
          <p data-status>Pon–pet · vikend zatvoreno</p>
        </article>
        <blockquote class="tile tile-quote">
          <p>„Fer cene, dobra usluga i tačnost. Preporuka.“</p>
          <footer>Milan Krstović</footer>
        </blockquote>
      </section>"""


def services_page(variant, depth):
    if variant == 2:
        buttons = []
        for i, (name, _) in enumerate(SERVICES):
            selected = "true" if i == 0 else "false"
            buttons.append(
                f'            <button type="button" role="tab" aria-selected="{selected}" data-service="{i}">{name}</button>'
            )
        tabs = "\n".join(buttons)
        body = f"""        <div class="picker" data-picker>
          <div class="picker-tabs" role="tablist" aria-label="Usluge">
{tabs}
          </div>
          <div class="picker-panel" role="tabpanel">
            <h2 id="picker-title">Autolimarija</h2>
            <p id="picker-text">Popravka karoserije putničkih vozila.</p>
            <a class="btn btn-call" href="tel:+381638875289">Pozovite za ovu uslugu</a>
          </div>
        </div>"""
    else:
        items = "\n".join(
            f"""          <article class="service">
            <h2>{name}</h2>
            <p>{text}</p>
          </article>"""
            for name, text in SERVICES
        )
        body = f'        <div class="service-list">\n{items}\n        </div>'
    return f"""      <section class="page wrap">
        <p class="eyebrow">Usluge</p>
        <h1>Šta radimo</h1>
        <p class="lead">Za cenu i termin pozovite radionicu. Cene nisu navedene jer nisu javno objavljene.</p>
{body}
        <aside class="note">
          <h2>Ulja, delovi i oprema</h2>
          <p>Kao ovlašćeni Shell servis prodajemo ulja, delove i dodatnu opremu.</p>
          <a class="btn btn-call" href="tel:+381212982396">Pitajte za dostupnost</a>
        </aside>
      </section>"""


def about_page(depth):
    return f"""      <section class="page wrap split">
        <div>
          <p class="eyebrow">O nama</p>
          <h1>Porodični servis</h1>
          <p class="lead">Autoservis „DMITROVIĆ ŽD“ d.o.o. vode direktori Dalibor Dmitrović i Žiko Dmitrović.</p>
          <p>Kupci pišu da im servis već dve decenije održava privatne automobile. Radionica je na adresi Mitropolita Stratimirovića 154.</p>
          <ul class="plain-list">
            <li>Ovlašćeni Shell servis</li>
            <li>Limarija, farbanje, poliranje, mehanika, dijagnostika i elektrika</li>
            <li>Prodaja ulja, delova i dodatne opreme</li>
            <li>Ulaz pristupačan kolicima</li>
          </ul>
        </div>
        <figure>
          {photo(depth, "tabla-nocu.webp", "tabla-nocu.jpg", 1400, 1050, "Tabla servisa sa spiskom usluga i Shell oznakom")}
        </figure>
      </section>"""


def gallery_page(depth):
    shots = [
        ("radionica-spolja.webp", "radionica-spolja.jpg", 879, 703, "Radionica sa ulice", "wide"),
        ("vozilo-na-dizalici.webp", "vozilo-na-dizalici.jpg", 900, 1200, "Vozilo na dizalici", ""),
        ("unutrasnjost.webp", "unutrasnjost.jpg", 860, 1529, "Unutrašnjost radionice", ""),
        ("tabla-nocu.webp", "tabla-nocu.jpg", 1400, 1050, "Tabla servisa uveče", "wide"),
    ]
    buttons = []
    for webp, jpg, w, h, alt, extra in shots:
        cls = f"shot {extra}".strip()
        buttons.append(
            f"""          <button class="{cls}" type="button" data-full="{asset(depth, "images/" + jpg)}" data-alt="{alt}">
            {photo(depth, webp, jpg, w, h, alt)}
            <span>{alt}</span>
          </button>"""
        )
    grid = "\n".join(buttons)
    return f"""      <section class="page wrap">
        <p class="eyebrow">Galerija</p>
        <h1>Radionica</h1>
        <p class="lead">Dodirnite fotografiju da je uvećate.</p>
        <div class="gallery">
{grid}
        </div>
      </section>"""


def reviews_page(depth):
    quotes = "\n".join(
        f"""          <blockquote>
            <p>„{text}“</p>
            <footer>{author}</footer>
          </blockquote>"""
        for text, author in REVIEWS
    )
    poster = photo(depth, "video-poster.webp", "video-poster.jpg", 1280, 560, "Kadar iz videa radionice")
    return f"""      <section class="page wrap">
        <p class="eyebrow">Recenzije</p>
        <h1>4,8 od 5</h1>
        <p class="lead">145 Google recenzija. Citati ispod su sa profila servisa.</p>
        <div class="reviews">
{quotes}
        </div>
        <div class="video-block">
          <h2>Pogled u radionicu</h2>
          <button class="video-play" type="button" data-video="G7xvWO7yUMs" aria-label="Pusti video o servisu">
            {poster}
            <span>Pusti video</span>
          </button>
        </div>
      </section>"""


def contact_page():
    options = "\n".join(f'                <option>{name}</option>' for name, _ in SERVICES)
    return f"""      <section class="page wrap contact">
        <div>
          <p class="eyebrow">Kontakt</p>
          <h1>Pozovite ili dođite</h1>
          <p class="status" data-status>Radno vreme: pon–pet 08:00–17:00</p>
          <p class="phones">
            <a href="tel:+381212982396">+381 21 298 23 96</a>
            <a href="tel:+381638875289">063 887 52 89</a>
            <a href="tel:+381638531926">063 853 19 26</a>
          </p>
          <p>Mitropolita Stratimirovića 154<br />21205 Sremski Karlovci</p>
          <p>Pon–pet 08:00–17:00<br />Subota i nedelja zatvoreno</p>
          <p><a href="mailto:dmitrovic.dalibor@yahoo.com">dmitrovic.dalibor@yahoo.com</a></p>
          <p class="quick">
            <a href="viber://chat?number=%2B381638875289">Viber</a>
            <a href="https://wa.me/381638875289" rel="noopener noreferrer">WhatsApp</a>
            <a href="https://www.google.com/maps/search/?api=1&query=Mitropolita+Stratimirovi%C4%87a+154%2C+Sremski+Karlovci" rel="noopener noreferrer" target="_blank">Mapa</a>
          </p>
          <button class="map-load" type="button" id="map-load">Prikaži mapu</button>
          <div id="map-slot" hidden></div>
        </div>
        <form class="form" id="termin-form" novalidate>
          <h2 id="termin">Zakažite termin</h2>
          <p class="form-note">Dugme otvara email program sa porukom na dmitrovic.dalibor@yahoo.com. Poruku treba poslati iz tog programa. Ako se ne otvori, pozovite 063 887 52 89.</p>
          <label>Ime i prezime <input name="ime" type="text" autocomplete="name" required /></label>
          <label>Telefon <input name="telefon" type="tel" autocomplete="tel" required /></label>
          <label>Marka i model <input name="vozilo" type="text" required /></label>
          <label>Usluga
            <select name="usluga" required>
              <option value="">Izaberite uslugu</option>
{options}
              <option>Ulja, delovi i oprema</option>
              <option>Drugo</option>
            </select>
          </label>
          <label>Željeni datum <input name="datum" type="date" required /></label>
          <label>Poruka <textarea name="poruka" rows="3"></textarea></label>
          <p class="form-error" id="form-error" hidden></p>
          <p class="form-ok" id="form-ok" hidden></p>
          <button class="btn btn-call" type="submit">Pošaljite zahtev emailom</button>
        </form>
      </section>"""


def body_for(variant, depth, page_id):
    if page_id == "pocetna":
        return {1: home_v1, 2: home_v2, 3: home_v3}[variant](depth)
    if page_id == "usluge":
        return services_page(variant, depth)
    if page_id == "o-nama":
        return about_page(depth)
    if page_id == "galerija":
        return gallery_page(depth)
    if page_id == "recenzije":
        return reviews_page(depth)
    return contact_page()


def canonical_for(slug, page_slug):
    base = f"{SITE}/{slug}/"
    return base if page_slug == "" else f"{base}{page_slug}/"


def write_page(variant, page_slug, page_id):
    meta = VARIANTS[variant]
    depth = 0 if page_slug == "" else 1
    canonical = canonical_for(meta["slug"], page_slug)
    html = "\n".join(
        [
            head(variant, depth, page_id, canonical),
            f'  <body class="v{variant}" data-variant="{variant}">',
            header(variant, depth, page_id),
            '    <main id="sadrzaj">',
            body_for(variant, depth, page_id),
            "    </main>",
            footer(depth),
        ]
    )
    folder = PUBLIC / meta["slug"] if page_slug == "" else PUBLIC / meta["slug"] / page_slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(html, encoding="utf-8")


def write_index():
    folder = PUBLIC / "varijante"
    folder.mkdir(parents=True, exist_ok=True)
    html = f"""<!DOCTYPE html>
<html lang="sr-Latn">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Tri predloga sajta | Autoservis Dmitrović ŽD</title>
    <meta name="description" content="Tri koncepta novog sajta za Autoservis Dmitrović ŽD. Izaberite jedan za razgovor sa vlasnicima." />
    <meta name="robots" content="noindex, follow" />
    <link rel="canonical" href="{SITE}/varijante/" />
    <link rel="icon" href="../images/logo-dmitrovic.svg" type="image/svg+xml" />
    <link rel="stylesheet" href="./index.css" />
  </head>
  <body>
    <main class="wrap">
      <img class="logo" src="../images/logo-dmitrovic.svg" width="800" height="520" alt="Zvanični logo Autoservis Dmitrović ŽD" />
      <p class="eyebrow">Predlog za vlasnike</p>
      <h1>Tri koncepta sajta</h1>
      <p class="lead">Isti podaci, tri različita izgleda. Svaki koncept ima posebne stranice i radi na telefonu.</p>
      <ol class="choices">
        <li>
          <a href="../varijanta-1/">
            <strong>1 · Radionica</strong>
            <span>Tamnoplava osnova i žuti akcenti. Veliki naslov, fotografija i traka za poziv i termin koja ostaje pri dnu.</span>
          </a>
        </li>
        <li>
          <a href="../varijanta-2/">
            <strong>2 · Svetla</strong>
            <span>Žuta osnova i plavi tekst. Na početnoj birate uslugu, pa odmah vidite šta radimo i kako da pozovete.</span>
          </a>
        </li>
        <li>
          <a href="../varijanta-3/">
            <strong>3 · Studio</strong>
            <span>Plavi prelivi i žuti detalji. Početna je složena kao nekoliko jasnih pločica: fotografija, poziv, ocena i radno vreme.</span>
          </a>
        </li>
      </ol>
      <p><a class="back" href="../">Trenutni sajt</a></p>
    </main>
  </body>
</html>
"""
    (folder / "index.html").write_text(html, encoding="utf-8")


def main():
    for variant in (1, 2, 3):
        for page_slug, page_id, _ in PAGES:
            write_page(variant, page_slug, page_id)
    write_index()
    print("generated variants")


if __name__ == "__main__":
    main()

# Autoservis „DMITROVIĆ ŽD“ — marketing sajt

Statički sajt na srpskom (latinica) za Autoservis „DMITROVIĆ ŽD“ d.o.o., Sremski Karlovci.

## Pokretanje

```bash
npm install
npm run dev
```

Produkcijski build:

```bash
npm ci
npm run build
npm run preview
```

| | |
| --- | --- |
| Build command | `npm run build` |
| Output folder | `dist` |
| Node | 22 |

## Deploy na statički host

Sajt je statički. Posle `npm run build` objavljuje se sadržaj foldera `dist`.

**Vercel:** importujte repo. Framework Preset: Other. Build Command: `npm run build`. Output Directory: `dist`. Fajl `vercel.json` već sadrži ove vrednosti.

**Netlify:** Build command: `npm run build`. Publish directory: `dist`. Fajl `netlify.toml` već sadrži ove vrednosti.

**GitHub Pages:** workflow `.github/workflows/pages.yml` gradi sajt i objavljuje `dist` sa grane `main`. Izvor Pages treba da bude GitHub Actions. Javna adresa: https://igorinvestgroup.github.io/as-dmitrovic-website/

Canonical, Open Graph i sitemap već pokazuju na tu adresu.

Tri predloga redizajna stoje pored trenutnog sajta i ne menjaju početnu stranicu:

- https://igorinvestgroup.github.io/as-dmitrovic-website/varijante/
- https://igorinvestgroup.github.io/as-dmitrovic-website/varijanta-1/
- https://igorinvestgroup.github.io/as-dmitrovic-website/varijanta-2/
- https://igorinvestgroup.github.io/as-dmitrovic-website/varijanta-3/

Stranice koncepata se generišu sa `python3 scripts/generate-variants.py`.

## Šta je namerno ostavljeno

- Cene nisu navedene jer nisu javno poznate.
- Forma za termin otvara `mailto:` ka `dmitrovic.dalibor@yahoo.com`. Nema serverskog slanja dok se ne poveže email servis.
- U galeriji su dva mesta za fotografije koje vlasnici mogu kasnije da dodaju.
- PIB i matični broj su iz javnog registra firme.

## Podaci

Adresa, telefoni, email, radno vreme, usluge, Google ocena i citati recenzija uneti su prema proverenim javnim izvorima (Google Maps, tabla servisa, registar).

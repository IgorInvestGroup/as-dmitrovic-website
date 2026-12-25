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

**GitHub Pages:** u podešavanjima repoa uključite Pages i kao izvor izaberite GitHub Actions. Workflow `.github/workflows/pages.yml` gradi sajt i objavljuje `dist` sa grane `main`. Relativne putanje omogućavaju da sajt radi i na `https://<user>.github.io/<repo>/`.

Posle objave ažurirajte `og:image`, `twitter:image` i canonical na punu javnu adresu sajta.

## Šta je namerno ostavljeno

- Cene nisu navedene jer nisu javno poznate.
- Forma za termin otvara `mailto:` ka `dmitrovic.dalibor@yahoo.com`. Nema serverskog slanja dok se ne poveže email servis.
- U galeriji su dva mesta za fotografije koje vlasnici mogu kasnije da dodaju.
- PIB i matični broj su iz javnog registra firme.

## Podaci

Adresa, telefoni, email, radno vreme, usluge, Google ocena i citati recenzija uneti su prema proverenim javnim izvorima (Google Maps, tabla servisa, registar).

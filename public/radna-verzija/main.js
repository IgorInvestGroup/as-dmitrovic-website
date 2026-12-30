const nav = document.querySelector("#nav");
const menuBtn = document.querySelector(".menu-btn");
const form = document.querySelector("#termin-form");
const formError = document.querySelector("#form-error");
const formOk = document.querySelector("#form-ok");
const statusEl = document.querySelector("#open-status");
const mapLoad = document.querySelector("#map-load");
const mapSlot = document.querySelector("#map-slot");
const lightbox = document.querySelector("#lightbox");
const lightboxImg = document.querySelector("#lightbox-img");
const dateInput = form?.querySelector('input[name="datum"]');
const heroVideo = document.querySelector(".hero-video");
const heroToggle = document.querySelector(".hero-toggle");
const heroSection = document.querySelector(".hero");
let heroPausedByUser = false;
let heroRetryArmed = false;

function setHeroToggle(playing) {
  if (!heroToggle) return;
  heroToggle.textContent = playing ? "Pauza" : "Pusti";
  heroToggle.setAttribute("aria-label", playing ? "Pauziraj pozadinski video" : "Pusti pozadinski video");
}

function startHeroVideo() {
  if (!heroVideo) return;
  const mobile = window.matchMedia("(max-width: 767px)").matches;
  const wanted = mobile ? "hero-720.mp4" : "hero-1080.mp4";
  heroVideo.muted = true;
  heroVideo.defaultMuted = true;
  heroVideo.playsInline = true;
  heroVideo.autoplay = true;
  heroVideo.preload = "auto";
  if (!heroVideo.currentSrc.includes(wanted)) {
    heroVideo.src = `./${wanted}?v=2`;
  }

  const showPlaying = () => {
    if (heroPausedByUser || heroVideo.paused) return;
    heroSection?.classList.add("is-playing");
    setHeroToggle(true);
  };

  const armRetry = () => {
    if (heroRetryArmed || heroPausedByUser) return;
    heroRetryArmed = true;
    setHeroToggle(false);
    const retry = () => {
      heroRetryArmed = false;
      window.removeEventListener("scroll", retry);
      window.removeEventListener("click", retry);
      window.removeEventListener("mousemove", retry);
      playHero();
    };
    window.addEventListener("scroll", retry, { passive: true });
    window.addEventListener("click", retry);
    window.addEventListener("mousemove", retry);
  };

  const playHero = () => {
    if (heroPausedByUser) return;
    heroVideo.muted = true;
    const play = heroVideo.play();
    if (play) play.then(showPlaying).catch(armRetry);
    else showPlaying();
  };

  heroVideo.addEventListener("playing", showPlaying);
  playHero();

  heroToggle?.addEventListener("click", () => {
    if (heroVideo.paused) {
      heroPausedByUser = false;
      playHero();
    } else {
      heroPausedByUser = true;
      heroVideo.pause();
      setHeroToggle(false);
    }
  });
}

startHeroVideo();

function setMenu(open) {
  nav?.classList.toggle("is-open", open);
  menuBtn?.setAttribute("aria-expanded", String(open));
  menuBtn?.setAttribute("aria-label", open ? "Zatvori meni" : "Otvori meni");
}

menuBtn?.addEventListener("click", () => {
  setMenu(!nav.classList.contains("is-open"));
});

document.querySelector(".brand")?.addEventListener("click", (event) => {
  event.preventDefault();
  setMenu(false);
  window.scrollTo({ top: 0, behavior: "smooth" });
});

nav?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => setMenu(false));
});

function belgradeNow() {
  const parts = new Intl.DateTimeFormat("en-GB", {
    timeZone: "Europe/Belgrade",
    weekday: "short",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
  }).formatToParts(new Date());
  const get = (type) => parts.find((part) => part.type === type)?.value;
  return {
    weekday: get("weekday"),
    minutes: Number(get("hour")) * 60 + Number(get("minute")),
  };
}

function updateStatus() {
  if (!statusEl) return;
  const { weekday, minutes } = belgradeNow();
  const weekdayOpen = ["Mon", "Tue", "Wed", "Thu", "Fri"].includes(weekday);
  const open = weekdayOpen && minutes >= 8 * 60 && minutes < 17 * 60;
  statusEl.hidden = false;
  statusEl.classList.toggle("is-open", open);
  statusEl.classList.toggle("is-closed", !open);
  statusEl.textContent = open
    ? "Sada smo otvoreni · do 17:00"
    : "Sada smo zatvoreni · radimo pon–pet 08:00–17:00";
}

updateStatus();

if (dateInput) {
  const today = new Date();
  const iso = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
    .toISOString()
    .slice(0, 10);
  dateInput.min = iso;
}

function fieldValue(name) {
  return form.elements[name].value.trim();
}

form?.addEventListener("submit", (event) => {
  event.preventDefault();
  formError.hidden = true;
  formOk.hidden = true;

  const data = {
    ime: fieldValue("ime"),
    telefon: fieldValue("telefon"),
    vozilo: fieldValue("vozilo"),
    usluga: fieldValue("usluga"),
    datum: fieldValue("datum"),
    poruka: fieldValue("poruka"),
  };

  if (!data.ime || !data.telefon || !data.vozilo || !data.usluga || !data.datum) {
    formError.hidden = false;
    formError.textContent = "Popunite ime, telefon, vozilo, uslugu i željeni datum.";
    return;
  }

  const chosen = new Date(`${data.datum}T12:00:00`);
  const day = chosen.getDay();
  if (day === 0 || day === 6) {
    formError.hidden = false;
    formError.textContent = "Subotom i nedeljom ne radimo. Izaberite dan od ponedeljka do petka.";
    return;
  }

  const subject = `Zahtev za termin — ${data.ime}`;
  const body = [
    "Zahtev za termin sa sajta Autoservis Dmitrović ŽD",
    "",
    `Ime: ${data.ime}`,
    `Telefon: ${data.telefon}`,
    `Vozilo: ${data.vozilo}`,
    `Usluga: ${data.usluga}`,
    `Željeni datum: ${data.datum}`,
    `Poruka: ${data.poruka || "—"}`,
  ].join("\n");

  const href = `mailto:dmitrovic.dalibor@yahoo.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  formOk.hidden = false;
  formOk.textContent =
    "Otvara se email program sa popunjenim zahtevom. Pošaljite poruku da bismo je primili. Ako se program ne otvori, pišite na dmitrovic.dalibor@yahoo.com.";
  window.location.href = href;
});

mapLoad?.addEventListener("click", () => {
  const iframe = document.createElement("iframe");
  iframe.title = "Mapa: Autoservis Dmitrović ŽD, Sremski Karlovci";
  iframe.loading = "lazy";
  iframe.referrerPolicy = "no-referrer-when-downgrade";
  iframe.src =
    "https://maps.google.com/maps?q=Mitropolita%20Stratimirovi%C4%87a%20154%2C%2021205%20Sremski%20Karlovci&z=16&output=embed";
  mapSlot.hidden = false;
  mapSlot.append(iframe);
  mapLoad.remove();
});

document.querySelectorAll(".video-play").forEach((button) => {
  button.addEventListener("click", () => {
    const id = button.getAttribute("data-video");
    const iframe = document.createElement("iframe");
    iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1`;
    iframe.title = "Video: Autoservis Dmitrović ŽD";
    iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
    iframe.allowFullscreen = true;
    button.replaceWith(iframe);
  });
});

document.querySelectorAll(".shot[data-full]").forEach((shot) => {
  shot.addEventListener("click", () => {
    lightboxImg.src = shot.getAttribute("data-full");
    lightboxImg.alt = shot.getAttribute("data-alt") || "";
    lightbox.showModal();
  });
});

lightbox?.addEventListener("click", (event) => {
  if (event.target === lightbox) lightbox.close();
});

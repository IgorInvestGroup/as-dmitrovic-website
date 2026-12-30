const nav = document.querySelector("#nav");
const menuBtn = document.querySelector(".menu-btn");
const form = document.querySelector("#termin-form");
const formError = document.querySelector("#form-error");
const formOk = document.querySelector("#form-ok");
const mapLoad = document.querySelector("#map-load");
const mapSlot = document.querySelector("#map-slot");
const lightbox = document.querySelector("#lightbox");
const lightboxImg = document.querySelector("#lightbox-img");
const dateInput = form?.querySelector('input[name="datum"]');

const SERVICES = [
  ["Autolimarija", "Popravka karoserije putničkih vozila."],
  ["Farbanje vozila", "Farbanje putničkih vozila u sklopu limarskih radova."],
  ["Poliranje vozila", "Poliranje vozila nakon farbanja ili kao posebna usluga."],
  ["Automehanika", "Održavanje i popravka putničkih motornih vozila."],
  ["Dijagnostika", "Dijagnostika kvara pre dogovora o popravci."],
  ["Autoelektrika", "Pregled i popravka električnih instalacija na vozilu."],
];

function setMenu(open) {
  nav?.classList.toggle("is-open", open);
  menuBtn?.setAttribute("aria-expanded", String(open));
  if (menuBtn) menuBtn.textContent = open ? "Zatvori" : "Meni";
  document.body.classList.toggle("menu-open", open);
}

menuBtn?.addEventListener("click", () => {
  setMenu(!nav.classList.contains("is-open"));
});

nav?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => setMenu(false));
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") setMenu(false);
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
  const { weekday, minutes } = belgradeNow();
  const weekdayOpen = ["Mon", "Tue", "Wed", "Thu", "Fri"].includes(weekday);
  const open = weekdayOpen && minutes >= 8 * 60 && minutes < 17 * 60;
  const text = open
    ? "Sada otvoreno · do 17:00"
    : "Sada zatvoreno · pon–pet 08:00–17:00";
  document.querySelectorAll("[data-status]").forEach((el) => {
    el.textContent = text;
    el.classList.toggle("is-open", open);
    el.classList.toggle("is-closed", !open);
  });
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

  formOk.hidden = false;
  formOk.textContent =
    "Otvara se email program sa popunjenim zahtevom. Pošaljite poruku da bismo je primili.";
  window.location.href = `mailto:dmitrovic.dalibor@yahoo.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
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

document.querySelectorAll("[data-picker]").forEach((picker) => {
  const title = picker.querySelector("#picker-title");
  const text = picker.querySelector("#picker-text");
  const tabs = [...picker.querySelectorAll("[data-service]")];
  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const index = Number(tab.getAttribute("data-service"));
      const service = SERVICES[index];
      if (!service) return;
      tabs.forEach((item) => item.setAttribute("aria-selected", String(item === tab)));
      title.textContent = service[0];
      text.textContent = service[1];
      picker.classList.remove("is-swap");
      void picker.offsetWidth;
      picker.classList.add("is-swap");
    });
  });
});

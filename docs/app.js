let DICT = {};
const VER = "v1.6";

const detectLang = () => {
  const saved = localStorage.getItem("spock_lang");
  if (saved && ["ru", "en", "it"].includes(saved)) return saved;
  const nav = (navigator.language || "ru").slice(0, 2).toLowerCase();
  return ["en", "it"].includes(nav) ? nav : "ru";
};

const applyLang = (lang) => {
  localStorage.setItem("spock_lang", lang);
  document.documentElement.lang = lang;
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === lang);
  });
  const pack = (DICT[lang] && Object.keys(DICT[lang]).length) ? DICT[lang] : (DICT.ru || {});
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const val = pack[el.dataset.i18n];
    if (val) el.textContent = val;
  });
};

fetch("i18n_landing.json")
  .then((r) => r.json())
  .then((data) => {
    DICT = data;
    applyLang(detectLang());
  })
  .catch(() => {});

document.querySelectorAll(".lang-btn").forEach((btn) => {
  btn.addEventListener("click", () => applyLang(btn.dataset.lang));
});

const REL = ["https://github.com", "5336862-stack", "spock-word", "releases", "latest"].join("/");
const isMobile = /Android|iPhone|iPad/i.test(navigator.userAgent);

["btnApk", "btnApk2"].forEach((id) => {
  const el = document.getElementById(id);
  if (el) {
    el.href = `${REL}/download/spock-word-${VER}.apk`;
    if (!isMobile) el.classList.add("alt");
  }
});

["btnWin", "btnWin2"].forEach((id) => {
  const el = document.getElementById(id);
  if (el) {
    el.href = `${REL}/download/spock-word-${VER}-windows.zip`;
    if (!isMobile) el.classList.remove("alt");
  }
});

const bRel = document.querySelector(".sub-link");
if (bRel) bRel.href = REL;

const q = new URLSearchParams(location.search);
if (q.get("uid")) {
  const box = document.getElementById("passportBox");
  box.style.display = "block";
  box.textContent = `🔑 Оазис Паспорт активен • ID: ${q.get("uid")} (источник: ${q.get("ref") || "oasis"})`;
}

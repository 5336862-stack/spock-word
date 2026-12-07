const I18N = {
  ru: { oasis:"Оазис", h1:"Оазис регулярного творчества и соэволюции с ИИ", sub:"Единая экосистема приложений с общим кошельком МФО и ключом восстановления: тренируйте интеллект, создавайте музыку и побеждайте прокрастинацию.", apps_title:"1. Витрина семейства Оазис", cw_t:"Спок-Ворд", cw_d:"Интеллектуальная игра на 360 карточек: ловите галлюцинации ИИ, угадывайте термины «Наизнанку» и проверяйте орфографию в «Спок-опросе».", cw_apk:"📱 Скачать для Android (APK)", cw_win:"💻 Скачать для Windows (ZIP)", cw_rel:"Все файлы релиза v1.5 ↗", mb_t:"МузБокс", mb_d:"Генеративная музыкальная студия семейства. Тратьте накопленные в Спок-Ворде МФО по единому 6-словному ключу восстановления.", mb_btn:"Единый кошелёк МФО", pdk_t:"Постоянно Действующий Конкурс", pdk_d:"Пространство творческой дисциплины: залог за регулярность шагов, прозрачная математика возврата и объективная оценка ИИ.", pdk_btn:"Открыть симулятор ↓", calc_t:"2. Симулятор Дисциплины (Calculus)", calc_d:"Внесите залог как доказательство серьёзности намерений. Возврат за каждый шаг зависит от вашей регулярности:", lbl_dep:"Ваш залог ($)", lbl_steps:"Кол-во шагов", lbl_idx:"Индекс дисциплины (0.1 – 1.0)", res_step:"Возврат за 1 шаг:", res_tot:"Итоговый возврат за цикл:" },
  en: { oasis:"Oasis", h1:"Oasis of Regular Creativity & AI Co-Evolution", sub:"Unified app family with a shared MFI wallet and recovery key: train your mind, create music, and beat procrastination.", apps_title:"1. Oasis Family Showcase", cw_t:"Spock-Word", cw_d:"360-card brain game: catch AI hallucinations, play Inverted definitions, and test your literacy in Spelling Poll.", cw_apk:"📱 Download for Android (APK)", cw_win:"💻 Download for Windows (ZIP)", cw_rel:"All v1.5 release files ↗", mb_t:"MusicBox", mb_d:"Generative audio studio. Spend MFI earned in Spock-Word using your unified 6-word recovery key.", mb_btn:"Unified MFI Wallet", pdk_t:"Perpetual Creative Contest", pdk_d:"Creative discipline space: milestone deposit, transparent refund math, and objective AI evaluation.", pdk_btn:"Open Simulator ↓", calc_t:"2. Discipline Simulator (Calculus)", calc_d:"Place a deposit as proof of commitment. Refund per step depends on your consistency:", lbl_dep:"Your Deposit ($)", lbl_steps:"Number of Steps", lbl_idx:"Discipline Index (0.1 – 1.0)", res_step:"Refund per 1 step:", res_tot:"Total Cycle Refund:" },
  it: { oasis:"Oasi", h1:"Oasi di creatività regolare e coevoluzione con l'IA", sub:"Ecosistema unico con portafoglio MFI condiviso e chiave di recupero: allena la mente, crea musica e vinci la procrastinazione.", apps_title:"1. Vetrina Famiglia Oasi", cw_t:"Spock-Word", cw_d:"Gioco da 360 carte: scopri gli errori dell'IA, gioca a Inverso e verifica la tua ortografia.", cw_apk:"📱 Scarica per Android (APK)", cw_win:"💻 Scarica per Windows (ZIP)", cw_rel:"Tutti i file release v1.5 ↗", mb_t:"MusicBox", mb_d:"Studio musicale generativo. Spendi gli MFI guadagnati in Spock-Word con la stessa chiave di recupero.", mb_btn:"Portafoglio Unico MFI", pdk_t:"Concorso Permanente (PDK)", pdk_d:"Spazio di disciplina creativa: deposito a tappe, matematica trasparente e valutazione IA.", pdk_btn:"Apri Simulatore ↓", calc_t:"2. Simulatore di Disciplina (Calculus)", calc_d:"Versa un deposito come prova di impegno. Il rimborso per tappa dipende dalla tua regolarità:", lbl_dep:"Tuo Deposito ($)", lbl_steps:"Numero di Tappe", lbl_idx:"Indice Disciplina (0.1 – 1.0)", res_step:"Rimborso per 1 tappa:", res_tot:"Rimborso Totale Ciclo:" }
};

const setLang = (l) => {
  const d = I18N[l] || I18N.ru;
  document.querySelectorAll("[data-i18n]").forEach(el => { if (d[el.dataset.i18n]) el.textContent = d[el.dataset.i18n]; });
};
document.getElementById("langSel").addEventListener("change", e => setLang(e.target.value));

const REL = ["https://github.com", "5336862-stack", "spock-word", "releases", "latest"].join("/");
const bApk = document.getElementById("btnApk"), bWin = document.getElementById("btnWin"), bRel = document.querySelector(".sub-link");
if (bApk) bApk.href = `${REL}/download/spock-word.apk`;
if (bWin) bWin.href = `${REL}/download/spock-word-windows.zip`;
if (bRel) bRel.href = REL;
if (!/Android/i.test(navigator.userAgent) && bApk && bWin) { bApk.classList.add("alt"); bWin.classList.remove("alt"); }

const recalc = () => {
  const dep = Math.max(0, +document.getElementById("dep").value || 0);
  const st = Math.max(1, +document.getElementById("steps").value || 1);
  const ix = Math.min(1, Math.max(0, +document.getElementById("idx").value || 0));
  const tot = dep * ix;
  document.getElementById("outStep").textContent = "$" + (tot / st).toFixed(2);
  document.getElementById("outTot").textContent = "$" + tot.toFixed(2);
};
["dep", "steps", "idx"].forEach(id => document.getElementById(id).addEventListener("input", recalc));

const q = new URLSearchParams(location.search);
if (q.get("uid")) {
  const box = document.getElementById("passportBox");
  box.style.display = "block";
  box.textContent = `🔑 Оазис Паспорт активен • ID: ${q.get("uid")} (источник: ${q.get("ref") || "oasis"})`;
}

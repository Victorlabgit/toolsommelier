// La page d'accueil : les films et ce qu'ils font gagner, l'entretien d'exemple, les prix.
{
  const calme = matchMedia("(prefers-reduced-motion:reduce)").matches, doux = calme ? "auto" : "smooth";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], dodo = ms => new Promise(r => setTimeout(r, ms));
  const nb = n => Number(n).toLocaleString("fr-FR"), euros = n => nb(n) + "\u00a0€", net = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const fr = s => String(s).replace(/'/g, "\u2019").replace(/ ([€?!:;»%])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (h\b|min\b|\d{3})/g, "$1\u00a0$2");
  document.documentElement.classList.add("js");

  // ------------ les films
  const scene = $("#accueil"), bande = $("#bande"), puces = $$(".puce"), [fond] = eclairer($$(".lumiere[data-c]").filter(c => !c.closest(".ecran")));
  const ecran = f => f && $(".ecran", f), teintes = f => $(".lumiere", f).dataset.c.split(",").map(rvb);
  let films = $$(".film", bande), actif = -1, verrou = 0, visible = false;
  const monter = b => { // le gain se compte sous les yeux
    if (!b || calme) return; const but = +b.dataset.g, d = performance.now(); b.style.minWidth = b.offsetWidth + "px";
    const pas = ms => { const p = Math.min(1, Math.max(0, ms - d) / 700), x = but * (1 - (1 - p) ** 3); b.textContent = nb(p < 1 ? Math.round(x * 2) / 2 : but) + "\u00a0h"; if (p < 1) requestAnimationFrame(pas); }; requestAnimationFrame(pas);
  };
  const activer = i => {
    if (i === actif) return;
    const avant = films[actif], f = films[i]; if (avant) { avant.classList.remove("actif"); figer(ecran(avant)); if ($("iframe", avant)) arreter(); }
    actif = i; f.classList.add("actif"); scene.dataset.encre = f.dataset.encre; if (visible) vivre(ecran(f)); if (avant) monter($("[data-g]", f));
    if (window.lampe) { fond.vise = teintes(f); fond.e = f.dataset.encre === "noir" ? -1 : 1; } else scene.style.background = getComputedStyle(f).getPropertyValue("--f");
    puces.forEach(p => { const o = p.dataset.f === f.dataset.f; p.setAttribute("aria-pressed", o); if (o) p.parentElement.scrollTo({ left: p.offsetLeft - p.parentElement.clientWidth / 2 + p.offsetWidth / 2, behavior: doux }); });
  };
  const aller = (i, vite = false) => { i = (i + films.length) % films.length; verrou = performance.now() + (vite || calme ? 60 : 1100); activer(i); bande.scrollTo({ left: films[i].offsetLeft - (bande.clientWidth - films[i].offsetWidth) / 2, behavior: vite ? "auto" : doux }); };
  const montrer = () => { const r = ecran(films[actif]).getBoundingClientRect(); if (innerWidth < 760 || r.top > innerHeight * .8) bande.scrollIntoView({ block: "center", behavior: doux }); };
  let suite = 0;
  bande.addEventListener("scroll", () => { if (suite || performance.now() < verrou) return; suite = requestAnimationFrame(() => { suite = 0; const m = bande.scrollLeft + bande.clientWidth / 2; let b = 0, d = 1e9; films.forEach((f, i) => { const e = Math.abs(f.offsetLeft + f.offsetWidth / 2 - m); if (e < d) { d = e; b = i; } }); activer(b); }); }, { passive: true });
  bande.addEventListener("pointerdown", () => { verrou = 0; });
  $("#avant").addEventListener("click", () => aller(actif - 1)); $("#apres").addEventListener("click", () => aller(actif + 1));
  bande.addEventListener("keydown", e => { if (e.key === "ArrowLeft" || e.key === "ArrowRight") { e.preventDefault(); aller(actif + (e.key === "ArrowLeft" ? -1 : 1)); } });
  bande.addEventListener("click", e => { const l = e.target.closest(".lire"); if (!l) return; e.preventDefault(); const i = films.indexOf(l.closest(".film")); if (i !== actif) return aller(i); jouer(ecran(films[i])); try { window.umami?.track("film", { outil: films[i].dataset.f }); } catch {} });
  new IntersectionObserver(x => { visible = x[0].isIntersecting; (visible ? vivre : figer)(ecran(films[actif])); }, { threshold: .15 }).observe(bande);

  // ------------ « On perd du temps à … » : l'IA répond sur une carte, avec le film de l'outil
  const champ = $("#besoin"), rate = $("#rate"), bouton = $("#voeu .btn"), FILM = { opusclip: "opus", elevenlabs: "eleven" }, LIENS = JSON.parse(bande.dataset.liens), noter = (n, d) => { try { window.umami?.track(n, d); } catch {} }, MARQUE = "#12344f,#2d7fb8,#e8663c,#9fb35a"; let idee = Math.max(0, puces.findIndex(p => p.getAttribute("aria-pressed") === "true"));
  const choisir = p => { rate.textContent = ""; aller(films.findIndex(f => f.dataset.f === p.dataset.f)); montrer(); };
  puces.forEach(p => p.addEventListener("click", () => choisir(p)));
  const proche = dit => { let b = -1, h = 1; const mots = net(dit).split(/[^a-z0-9]+/).filter(x => x.length > 2); films.forEach((f, i) => { const m = f.dataset.mots.split(" "); let s = 0; for (const x of mots) s += Math.max(0, ...m.map(k => k === x ? 3 : x.length > 3 && k.length > 3 && (k.startsWith(x) || x.startsWith(k)) ? 2 : 0)); if (s > h) { h = s; b = i; } }); return b; };
  const repondre = v => {
    const cle = v.outil && (FILM[v.outil.cle] ?? v.outil.cle); arreter(); figer(ecran(films[actif])); $("#mienne")?.remove(); films = $$(".film", bande);
    const source = [...films, ...$$(".tuile template").map(t => t.content.firstElementChild)].find(f => f.dataset.f === cle), f = (source ?? films[0]).cloneNode(true), ec = ecran(f);
    f.id = "mienne"; f.className = "film"; f.dataset.f = "mienne"; f.dataset.mots = ""; $$(".vue,.etiquette", f).forEach(x => x.remove());
    if (!source) { // pas de film pour cet outil : son nom en grand, sur les couleurs de la marque
      f.dataset.encre = "blanc"; ec.className = "ecran sansfilm"; delete ec.dataset.v; delete ec.dataset.i; MARQUE.split(",").forEach((c, i) => [f, ec].forEach(x => x.style.setProperty("--" + "fabc"[i], c)));
      ec.innerHTML = `<canvas class="lumiere" data-c="${MARQUE}" data-e="2" aria-hidden="true"></canvas><span class="carton" aria-hidden="true"></span>`; $(".carton", ec).textContent = v.outil ? v.outil.nom : "Gardez une personne";
    }
    const icone = $(".icone", f); if (!source) { icone.className = "icone"; icone.textContent = (v.outil?.nom ?? "?")[0].toUpperCase(); if (v.outil?.site) { const im = new Image(); im.alt = ""; im.onerror = () => im.remove(); im.src = `https://www.google.com/s2/favicons?domain=${encodeURIComponent(v.outil.site)}&sz=128`; icone.append(im); } }
    const fiche = $(".fiche", f), direct = v.outil && LIENS[v.outil.cle]; let lien = source && $(".liens", source)?.cloneNode(true);
    if (!lien && direct) { lien = document.createElement("span"); lien.className = "liens"; lien.innerHTML = `<a class="essai" target="_blank" rel="sponsored nofollow noopener" data-umami-event="affiliate-click" data-umami-event-spot="essai"></a>`; const a = lien.firstChild; a.href = direct; a.dataset.umamiEventTool = v.outil.nom; a.textContent = "Essayer " + v.outil.nom; }
    ec.insertAdjacentHTML("beforeend", `<p class="etiquette"><b data-g="${+v.gain}">${nb(v.gain)}\u00a0h</b> ${v.gain > 1 ? "gagnées par semaine" : v.gain ? "gagnée par semaine" : "à gagner ici"}</p>`);
    fiche.innerHTML = `<div class="qui"><div><p class="nom"></p><p class="avis"></p></div></div><p class="pourquoi"></p><p class="gain"><b>${euros(v.valeur)}</b><span>de travail rendu par an</span></p>`; $(".qui", fiche).prepend(icone);
    $(".nom", fiche).textContent = fr(v.tache); $(".avis", fiche).textContent = v.outil ? "Avec " + v.outil.nom : "Sans outil";
    const mot = document.createElement("small"), h = nb(v.heures) + "\u00a0h"; mot.textContent = fr(v.sur ? `Aujourd'hui, ${h} par semaine d'après votre phrase. ` : `Vous n'avez pas dit combien de temps ça prend : l'IA a compté ${h} par semaine. `);
    $(".pourquoi", fiche).append(fr(v.pourquoi), mot, ...(lien ? [lien] : [])); noter("essai-tache", { outil: v.outil?.nom ?? "aucun" });
    bande.prepend(f); films = $$(".film", bande); films.forEach(x => x.classList.remove("actif")); actif = -1; allumer($(".lumiere", f)); aller(0); monter($("[data-g]", f)); montrer();
    rate.textContent = fr(v.gain ? `${v.tache} : ${nb(v.gain)} h ${v.gain > 1 ? "gagnées" : "gagnée"} par semaine avec ${v.outil.nom}.` : `${v.tache} : une personne le fait mieux.`); $("#suite").textContent = v.gain ? "Faire pareil avec toute l\u2019équipe" : "Réserver un diagnostic";
  };
  $("#voeu").addEventListener("submit", async e => {
    e.preventDefault(); const dit = champ.value.trim(), connu = dit ? puces.find(p => net(p.textContent) === net(dit)) : puces[idee]; rate.textContent = "";
    if (connu) return choisir(connu);
    if (dit.length < 4) { rate.textContent = fr("Dites-en un peu plus : la tâche, et le temps qu'elle prend."); champ.focus(); return; }
    const mot = bouton.innerHTML; champ.blur(); bouton.disabled = true; bouton.textContent = "L\u2019IA lit…"; rate.textContent = "Elle cherche le bon outil et calcule le temps gagné…";
    try {
      const r = await fetch((window.SERVEUR ?? "") + "/api/essayer", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ phrase: "On perd du temps à " + dit }) }), v = await r.json().catch(() => ({}));
      if (r.ok) repondre(v);
      else { const i = r.status === 429 || r.status > 499 ? proche(dit) : -1; if (i >= 0) { aller(i); montrer(); } rate.textContent = fr(i < 0 ? v.erreur ?? "L'IA ne répond pas pour l'instant. Réessayez dans une minute." : r.status === 429 ? "Notre IA a assez travaillé pour aujourd'hui. Voici l'outil le plus proche." : "Notre IA est occupée. Voici l'outil le plus proche."); }
    } catch { rate.textContent = "Pas de réseau. Vérifiez votre connexion, puis réessayez."; }
    bouton.disabled = false; bouton.innerHTML = mot;
  });
  if (!calme) (async () => { for (;;) { await dodo(2800); if (document.hidden || document.activeElement === champ || champ.value) continue; idee = (idee + 1) % puces.length; const t = innerWidth < 760 ? puces[idee].textContent : puces[idee].dataset.dit; for (let j = 1; j <= t.length; j++) { champ.placeholder = t.slice(0, j); await dodo(30); } } })();

  // ------------ l'entretien d'exemple
  const demo = $("#demo"), dits = $$(".dial li", demo), rangs = $$(".tache", demo), total = $(".total b", demo); let tour = 0;
  const lancer = async () => {
    const moi = ++tour; let h = 0;
    demo.classList.add("joue"); [...dits, ...rangs].forEach(x => x.classList.remove("dit")); total.textContent = "0\u00a0h"; await dodo(250);
    for (const li of dits) {
      if (moi !== tour) return; li.classList.add("dit"); demo.dataset.parle = li.className.startsWith("ia") ? "ia" : "lui"; await dodo(450 + li.textContent.length * 20); if (moi !== tour) return;
      if (li.dataset.l) { const r = rangs[+li.dataset.l]; r.classList.add("dit"); const but = h + +r.dataset.h; while (h < but) { h++; total.textContent = h + "\u00a0h"; await dodo(110); } await dodo(350); }
    }
    demo.dataset.parle = "";
  };
  if (calme) $("#rejouer").hidden = true; else { $("#rejouer").addEventListener("click", lancer); const o = new IntersectionObserver(e => { if (e[0].isIntersecting) { o.disconnect(); lancer(); } }, { threshold: .25 }); o.observe(demo); }
  { const m = $(".mesures"), o = new IntersectionObserver(e => { if (e[0].isIntersecting) { o.disconnect(); m.classList.add("vu"); } }, { threshold: .2 }); o.observe(m); }

  // ------------ le calcul (45 semaines, 44,70 € de l'heure) et les prix
  const sal = $("#sal"), heu = $("#heu"), tailles = $$(".taille"), lire = c => { const p = +c.step || 1; return Math.min(+c.max, Math.max(+c.min, Math.round((+c.value || +c.min) / p) * p)); };
  const compter = () => {
    const n = lire(sal), h = lire(heu), v = Math.round(n * h * 45 * 44.7 / 100) * 100, j = tailles.findIndex(t => n <= +t.dataset.max), prix = +tailles[j].dataset.prix;
    $$(".cout").forEach(x => { x.textContent = euros(v); }); tailles.forEach((t, i) => t.setAttribute("aria-pressed", i === j)); $("#prix-diag").textContent = euros(prix); $("#coute").style.setProperty("--p", Math.min(100, prix / v * 100) + "%");
    $("#rappel").textContent = `${n > 1 ? n + " salariés gagnent" : "vous gagnez"} ${nb(h)} ${h >= 2 ? "heures" : "heure"} par semaine`; $("#prendre").textContent = "Réserver à " + euros(prix);
    if (n !== 24 || $("[data-reserver]").href.includes("?")) $$("[data-reserver]").forEach(a => { a.href = "/reserver?n=" + n; }); // la réservation reprend la taille choisie
  };
  [sal, heu].forEach(c => { c.addEventListener("input", () => c.value && compter()); c.addEventListener("change", () => { c.value = lire(c); compter(); }); });
  $$(".regle button").forEach(b => b.addEventListener("click", () => { const c = $("#" + b.dataset.pour), v = lire(c), s = +b.dataset.sens, pas = c === heu ? .5 : v + (s < 0 ? -1 : 0) < 20 ? 1 : v + (s < 0 ? -1 : 0) < 100 ? 5 : 10; c.value = Math.min(+c.max, Math.max(+c.min, pas < 5 ? v + s * pas : s > 0 ? (Math.floor(v / pas) + 1) * pas : (Math.ceil(v / pas) - 1) * pas)); compter(); }));
  tailles.forEach(t => t.addEventListener("click", () => { sal.value = t.dataset.n; compter(); }));
  $("#calcul").addEventListener("submit", e => e.preventDefault());

  // ------------ le lien d'un commercial : on retient son code jusqu'à la réservation
  { const a = new URLSearchParams(location.search).get("a"); if (a) try { localStorage.setItem("agent", a.slice(0, 20)); } catch {} }

  // ------------ départ
  const depart = films.findIndex(f => f.dataset.f === scene.dataset.depart), places = () => $$(".bande .ecran .lumiere").forEach(allumer);
  places(); aller(depart, true); compter();
  let large = innerWidth; addEventListener("resize", () => { if (innerWidth === large) return; large = innerWidth; aller(actif, true); places(); });
  if (document.fonts) document.fonts.ready.then(() => aller(actif, true));
}

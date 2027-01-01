// Aides communes aux pages de l'outil.
const SITE = "https://toolsommelier.com", SERVEUR = window.SERVEUR ?? ""; // les pages publiques vivent sur le .com, le serveur sur Cloudflare
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const el = (nom, attributs = {}, ...dedans) => {
  const e = document.createElement(nom);
  for (const [k, v] of Object.entries(attributs)) { if (v === null || v === undefined || v === false) continue; if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else if (k === "class") e.className = v; else e.setAttribute(k, v === true ? "" : v); }
  e.append(...dedans.flat().filter(x => x !== null && x !== undefined && x !== false)); return e;
};
const remplir = (e, ...x) => e.replaceChildren(...x.flat().filter(y => y !== null && y !== undefined && y !== false));
const fr = s => String(s).replace(/'/g, "\u2019").replace(/ ([€?!:;»%])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (h\b|min\b|\d{3})/g, "$1\u00a0$2");
const euros = n => Number(n).toLocaleString("fr-FR") + "\u00a0€";
const heures = n => Number(n).toLocaleString("fr-FR") + "\u00a0h";
const jour = d => d ? new Date(d).toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric" }) : "";
const cleDePage = () => decodeURIComponent(location.pathname.split("/")[2] ?? "");
async function api(chemin, corps, tetes) {
  let r; try { r = await fetch(SERVEUR + "/api/" + chemin, corps ? { method: "POST", headers: { "content-type": tetes ? "text/plain" : "application/json", ...tetes }, body: tetes ? corps : JSON.stringify(corps) } : { cache: "no-store" }); } catch { throw new Error("Pas de réseau. Vérifiez votre connexion, puis réessayez."); }
  const o = await r.json().catch(() => ({})); if (!r.ok) { const e = new Error(fr(o.erreur ?? "Une erreur est survenue. Réessayez dans un instant.")); e.statut = r.status; throw e; } return o;
}
// Le mot de passe ne quitte jamais le navigateur : on envoie une empreinte longue à calculer, liée à l'adresse mail.
const empreinte = async (mail, passe) => {
  const e = new TextEncoder(), k = await crypto.subtle.importKey("raw", e.encode(passe.normalize("NFKC")), "PBKDF2", false, ["deriveBits"]);
  const b = await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: e.encode("toolsommelier.com|" + mail.trim().toLowerCase()), iterations: 300000 }, k, 256);
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("");
};
const copier = async (texte, bouton) => { const avant = bouton.textContent; try { await navigator.clipboard.writeText(texte); bouton.textContent = "Copié"; } catch { bouton.textContent = "Copie impossible"; } setTimeout(() => { bouton.textContent = avant; }, 1800); };

// Un tableau qui se lit aussi sur téléphone : là, chaque ligne devient une petite fiche.
const tableau = (tetes, lignes) => {
  for (const tr of lignes) [...tr.children].forEach((td, i) => { if (i && tetes[i][0] && td.textContent) td.dataset.t = tetes[i][0]; });
  return el("table", { class: "rangs" }, el("thead", {}, el("tr", {}, tetes.map(([t, c]) => el("th", { class: c }, t)))), el("tbody", {}, lignes));
};

// Le plan, tel que le patron le lit.
const EFFORTS = { simple: "moins d'une heure à installer", moyen: "une demi-journée à installer", long: "plusieurs jours à installer" };
// « gratuit : 1 000 crédits par mois » → « Gratuit : 1 000 crédits par mois » ; « sur leur site » → « Prix sur leur site »
const prixDe = g => /^(gratuit|version|essai)/.test(g) ? g.charAt(0).toUpperCase() + g.slice(1) + (g === "essai" ? " gratuit, puis payant" : "") : "Prix " + g;
function dessinerPlan(plan, ou, cocher) {
  const fois = plan.prix ? Math.floor(plan.valeur / plan.prix) : 0, voile = el("canvas", { class: "lumiere", "data-c": "#123a29,#e2664a,#cf8468,#1a7a50", "data-e": "2", "aria-hidden": "true" });
  const suivi = el("p", { class: "suivi", role: "status" }), compter = () => { const g = plan.lignes.filter(l => l.fait).reduce((s, l) => s + l.gain, 0), n = plan.lignes.find(l => !l.fait); suivi.textContent = fr(!g ? "Cochez chaque outil installé : le compte des heures gagnées s'affiche ici." : `${heures(Math.round(g * 10) / 10)} déjà gagnées chaque semaine. ` + (n ? `La suite : ${n.nom.charAt(0).toLowerCase() + n.nom.slice(1)}, avec ${n.outil}.` : "Tout est installé.")); };
  const caseFaite = (l, i) => el("label", { class: "faite" }, el("input", { type: "checkbox", checked: Boolean(l.fait), onchange: async e => { const c = e.target; l.fait = c.checked; compter(); try { await cocher(i, c.checked); } catch { c.checked = l.fait = !c.checked; compter(); } } }), el("span", {}, "C\u2019est installé"));
  remplir(ou,
    el("section", { class: "bilan" }, voile,
      el("p", { class: "gros" }, heures(plan.gain)),
      el("p", { class: "sous" }, fr(`à gagner chaque semaine, soit ${euros(plan.valeur)} de travail par an.`)),
      plan.resume ? el("p", { class: "mot" }, fr(plan.resume)) : null,
      el("p", { class: "mot" }, plan.tenu ? fr(fois >= 2 ? `Le temps à gagner en un an vaut ${fois} fois le prix du diagnostic.` : "Le temps à gagner en un an vaut plus que le prix du diagnostic.") : fr("Pour l'instant, ces outils vous feraient gagner peu de temps."))),
    el("div", { class: "debut" }, el("h2", {}, "Par quoi commencer"), cocher ? suivi : null),
    el("div", { class: "lignes" }, plan.lignes.map((l, i) => el("article", { class: "ligne" },
      el("span", { class: "rang", "aria-hidden": "true" }, String(i + 1)),
      el("h3", { class: "titre" }, fr(l.nom)),
      el("p", { class: "gain" }, heures(l.gain), el("small", {}, fr(`sur ${heures(l.heures)} par semaine`))),
      el("div", { class: "corps" },
        el("p", {}, fr(l.pourquoi)),
        el("p", { class: "avec" }, el("a", { href: l.url, target: "_blank", rel: "noopener nofollow" }, l.outil), el("span", { class: "gris" }, fr(`${EFFORTS[l.effort] ?? ""}. ${prixDe(l.gratuit)}.`))),
        l.etapes.length ? el("details", { open: i === 0 }, el("summary", {}, "Comment l\u2019installer"), el("ol", {}, l.etapes.map(e => el("li", {}, fr(e))))) : null,
        cocher ? caseFaite(l, i) : null)))),
    plan.garder.length ? el("section", { class: "garder" }, el("h2", {}, "Ce qu\u2019il vaut mieux garder"), el("ul", {}, plan.garder.map(g => el("li", {}, el("b", {}, fr(g.nom)), el("span", { class: "gris" }, fr(g.raison)))))) : null,
    el("p", { class: "total" }, fr(`Le calcul : ${plan.nb} ${plan.nb > 1 ? "entretiens" : "entretien"}, ${heures(plan.heures)} de tâches répétitives relevées par semaine, dont ${heures(plan.gain)} qu'un outil peut prendre. 45 semaines par an, 44,70 € de l'heure : le coût moyen du travail en France en 2025, selon l'Insee. Aucun outil ne nous paie pour figurer ici. Vérifiez les prix sur le site de chaque outil avant de vous abonner.`)));
  compter(); eclairer([voile]);
}

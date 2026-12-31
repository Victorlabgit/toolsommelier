// Les films officiels : ils vivent à l'écran, se lisent sur place, et un clic sur une vignette ouvre la salle.
{
  const calme = matchMedia("(prefers-reduced-motion:reduce)").matches, S = (s, r = document) => r.querySelector(s), T = (s, r = document) => [...r.querySelectorAll(s)];
  window.arreter = () => T(".ecran iframe").forEach(i => { i.closest(".ecran").classList.remove("lu"); i.remove(); });
  window.jouer = ec => {
    if (!ec.dataset.v) return; arreter();
    const i = document.createElement("iframe"), dans = ec.closest("dialog");
    i.src = `https://www.youtube-nocookie.com/embed/${ec.dataset.v}?autoplay=1&rel=0&playsinline=1&hl=fr&cc_lang_pref=fr&cc_load_policy=1`;
    i.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen"; i.allowFullscreen = true; i.referrerPolicy = "strict-origin-when-cross-origin"; i.title = S(".lire", ec).getAttribute("aria-label");
    ec.append(i); ec.classList.add("lu");
    const r = ec.getBoundingClientRect(); if (!dans && (r.bottom > innerHeight || r.top < 80)) ec.scrollIntoView({ block: "center", behavior: calme ? "auto" : "smooth" });
  };
  window.allumer = c => { if (window.lampe) lampe(c, c.dataset.c.split(",").map(rvb), 6, T(".ecran .lumiere").indexOf(c) * 5.3, +(c.dataset.e || 0)); };

  // Avant la lecture, trois vraies images du film s'enchaînent. Ce sont des photos : YouTube ne dépose rien.
  window.vivre = (ec, pas = 2300) => {
    if (calme || !ec?.dataset.i || ec.vie) return;
    const devant = S(".lire,.triangle", ec), pile = [...ec.dataset.i].map(n => {
      const src = `https://i.ytimg.com/vi/${ec.dataset.v}/maxres${n}.jpg`, deja = S(`.vue[src="${src}"]`, ec); if (deja) return deja;
      const im = new Image(); im.className = "vue"; im.alt = ""; im.onerror = () => im.remove(); im.src = src; devant.before(im); return im;
    });
    let k = 0;
    ec.vie = setInterval(() => {
      const p = pile.filter(x => x.isConnected && x.naturalWidth > 200); if (!p.length || document.hidden || ec.classList.contains("lu")) return;
      k = (k + 1) % (p.length + 2); if (!k) return; // l'affiche reste deux fois plus longtemps que les autres images
      if (k <= p.length) { p.forEach(x => x.classList.remove("sec")); p[k - 1].classList.add("vu"); } // chaque image se pose sur la précédente
      else p.forEach((x, i) => { x.classList.toggle("sec", i < p.length - 1); x.classList.remove("vu"); }); // puis la dernière s'efface sur l'affiche
    }, pas);
  };
  window.figer = ec => { if (!ec?.vie) return; clearInterval(ec.vie); ec.vie = 0; T(".vue", ec).forEach(x => x.classList.remove("vu", "sec")); };

  const salle = S("#salle"), place = S("#salle-film"), mur = S(".mur");
  if (salle) {
    T(".tuile").forEach(t => {
      const ec = S(".ecran", t);
      t.addEventListener("click", () => { arreter(); place.innerHTML = S("template", t).innerHTML; salle.showModal(); allumer(S(".lumiere", place)); jouer(S(".ecran", place)); });
      t.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") vivre(ec, 750); }); t.addEventListener("pointerleave", () => figer(ec));
    });
    salle.addEventListener("close", () => { arreter(); place.innerHTML = ""; });
    salle.addEventListener("click", e => { if (e.target === salle || e.target.closest(".fermer")) salle.close(); });
    place.addEventListener("click", e => { const l = e.target.closest(".lire"); if (l) { e.preventDefault(); jouer(l.closest(".ecran")); } });
    const voir = () => T(".tuile .lumiere").forEach(allumer); voir();
    S("#tous").addEventListener("click", e => { const n = T(".tuile").findIndex(t => !t.offsetParent); mur.classList.add("tout"); e.currentTarget.remove(); voir(); T(".tuile")[n]?.focus({ preventScroll: true }); });
  }
}

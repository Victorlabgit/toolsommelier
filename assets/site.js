/* The Tool Sommelier: menu, home page recommendation, quiz, journal filter, following bar. No dependency, no cookie. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
  var track = function (n, d) { try { if (window.umami) umami.track(n, d); } catch (e) {} };

  // menu: closes on a link, outside, or Escape
  var menu = $(".menu");
  if (menu) {
    document.addEventListener("click", function (e) { if (menu.open && (!menu.contains(e.target) || e.target.closest("nav a"))) menu.open = false; });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.open) { menu.open = false; $("summary", menu).focus(); } });
  }

  // following bar: only while no other main button is on screen
  var bar = $(".bar"), first = $(".card .btn.ink,.versus .btn.ink,.mini .btn.ink");
  if (bar && first && "IntersectionObserver" in window) {
    var seen = new Set(), passed = false;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.isIntersecting ? seen.add(e.target) : seen.delete(e.target); if (e.target === first) passed = !e.isIntersecting && e.boundingClientRect.top < 0; });
      bar.hidden = !passed || seen.size > 0;
    }, { rootMargin: "0px 0px -70px 0px" });
    $$(".card .btn.ink,.mini .btn.ink,.pick .btn.ink,article .btn.ink,.ask-band,footer").forEach(function (b) { io.observe(b); });
  }

  // table of contents: where am I?
  var toc = $$(".toc a");
  if (toc.length && "IntersectionObserver" in window) {
    var to = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) toc.forEach(function (a) { a.classList.toggle("here", a.hash === "#" + e.target.id); }); });
    }, { rootMargin: "-100px 0px -70% 0px" });
    toc.forEach(function (a) { var t = document.getElementById(a.hash.slice(1)); if (t) to.observe(t); });
  }

  // journal filter
  var f = $("#filter");
  if (f) {
    f.hidden = false;
    f.addEventListener("click", function (e) {
      var b = e.target.closest("[data-f]"); if (!b) return;
      $$("[data-f]", f).forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      $$("#notes li").forEach(function (li) { li.hidden = !!b.dataset.f && li.dataset.area !== b.dataset.f; });
    });
  }

  var raw = $("#pair-data"); if (!raw) return;
  var D = JSON.parse(raw.textContent);
  /* Fixed rules (quiz.py): guide order first, then the answers. Which links pay us is not an input. */
  function rank(a) {
    var job = D.jobs[a.job], n = job.tools.length;
    var s = job.tools.map(function (t, i) { return { tool: t[0], why: [t[1]], score: (n - i) * 2 }; });
    D.bonuses.forEach(function (b) {
      if ((b[0] === a.job || b[0] === "*") && a[b[2]] === b[3]) s.forEach(function (x) { if (x.tool === b[1]) { x.score += b[4]; if (b[5]) x.why.push(b[5]); } });
    });
    return s.sort(function (x, y) { return y.score - x.score; }).filter(function (x) { return x.score > 0; }).slice(0, 3);
  }

  // home: pick a job, get the tool (same markup as card() in build.py)
  var served = $("#served");
  if (served) {
    $(".order").addEventListener("click", function (e) {
      var c = e.target.closest("[data-job]"); if (!c || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      $$("[data-job]").forEach(function (x) { x === c ? x.setAttribute("aria-current", "true") : x.removeAttribute("aria-current"); });
      var job = c.dataset.job, top = rank({ job: job }), g = "/" + D.jobs[job].guide + ".html", n = top[0].tool, t = D.tools[n];
      served.innerHTML = '<div class="pic">' + D.pics[job] + '</div><div class="body"><div class="who">' + t.b + '<div><p class="tag">Our pick</p><p class="name">' + n + '</p></div></div><p class="why">' + top[0].why[0] +
        '</p><p class="free"><b>Free option:</b> ' + t.free + '.</p><p class="act">' + t.a + '<a href="' + g + '">Read the comparison</a></p><div class="also"><p>' + (top.length > 1 ? "Also good" : "The only one we list for this job") + "</p>" +
        top.slice(1).map(function (x) { return '<a href="' + g + '">' + D.tools[x.tool].b + x.tool + "</a>"; }).join("") + '<a class="tune" href="/which-ai-tool.html?job=' + job + '">Match my budget and team</a></div></div>';
      if (!calm && served.animate) {
        $(".scene", served).animate([{ transform: "scale(1.06)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 380, easing: "cubic-bezier(.2,.8,.2,1)" });
        $(".body", served).animate([{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }], { duration: 300, delay: 60, easing: "ease-out", fill: "backwards" });
      }
      track("home-order", { job: job });
      if (innerWidth <= 940) scrollTo({ top: served.getBoundingClientRect().top + scrollY - 80, behavior: calm ? "auto" : "smooth" });
    });
  }

  // quiz: one question at a time
  var form = $("#quiz"); if (!form) return;
  var out = $("#quiz-result"), qs = $$(".q", form), back = $("[data-back]", form), next = $("[data-next]", form), send = $("[type=submit]", form), err = $(".err", form), at = 0;
  var keys = qs.map(function (q) { return q.dataset.k; }), url = new URLSearchParams(location.search);
  function answers() { var a = {}; new FormData(form).forEach(function (v, k) { a[k] = v; }); return a; }
  function show(i) {
    at = i; err.hidden = true;
    qs.forEach(function (q, j) { q.classList.toggle("now", j === i); });
    $(".progress i").style.width = (i / qs.length * 100) + "%";
    back.hidden = i === 0; next.hidden = i === qs.length - 1; send.hidden = i !== qs.length - 1;
  }
  function near() { if (innerWidth < 700) scrollTo({ top: form.getBoundingClientRect().top + scrollY - 88, behavior: calm ? "auto" : "smooth" }); }
  function done(i) { return !!$("input:checked", qs[i]); }
  function go() { if (!done(at)) { err.textContent = "Pick an answer to continue."; err.hidden = false; return; } if (at < qs.length - 1) { show(at + 1); near(); } else finish(true); }
  function finish(tell) {
    var a = answers(), top = rank(a), g = D.jobs[a.job].guide;
    out.innerHTML = '<p class="tag">Your result</p><h2 tabindex="-1">' + top[0].tool + (top.length > 1 ? ", then " + top.slice(1).map(function (x) { return x.tool; }).join(" and ") : "") + "</h2>" +
      top.map(function (x, i) {
        var t = D.tools[x.tool];
        return '<div class="rec"><div class="who">' + t.b + '<div><p class="tag">' + (i ? "Also good" : "Our pick for you") + "</p><h3>" + x.tool + "</h3></div></div><ul>" +
          x.why.map(function (w) { return "<li>" + w + "</li>"; }).join("") + '</ul><p class="free"><b>Free option:</b> ' + t.free + ".</p>" + t.a + "</div>";
      }).join("") +
      '<p class="after"><a class="btn line" href="/' + g + '.html">Read the full comparison</a><button class="btn line" type="button" data-copy>Copy the link to this result</button><button class="btn line" type="button" data-again>Start again</button></p>';
    form.hidden = true; out.hidden = false;
    history.replaceState(null, "", "?" + keys.map(function (k) { return k + "=" + a[k]; }).join("&"));
    out.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" }); $("h2", out).focus({ preventScroll: true });
    if (tell) track("tool-quiz-done", { job: a.job, budget: a.budget, lang: a.lang, volume: a.volume, team: a.team, top: top.map(function (s) { return s.tool; }).join(", ") });
  }
  out.addEventListener("click", function (e) {
    if (e.target.closest("[data-again]")) { form.reset(); out.hidden = true; form.hidden = false; history.replaceState(null, "", location.pathname); show(0); near(); }
    var c = e.target.closest("[data-copy]");
    if (c) navigator.clipboard.writeText(location.href).then(function () { c.textContent = "Link copied"; }, function () { c.textContent = "Copy it from the address bar"; });
  });
  form.classList.add("steps");
  // a tap or a click moves on; arrow keys only change the answer, Next moves on
  form.addEventListener("click", function (e) { if (e.target.matches("input[type=radio]") && e.detail > 0 && at < qs.length - 1) setTimeout(go, 170); });
  form.addEventListener("change", function () { err.hidden = true; });
  back.onclick = function () { show(Math.max(0, at - 1)); near(); }; next.onclick = go;
  form.addEventListener("submit", function (e) { e.preventDefault(); go(); });
  form.noValidate = true;
  var n = 0;
  keys.forEach(function (k, i) { var v = url.get(k), r = v && $$("input", qs[i]).filter(function (x) { return x.value === v; })[0]; if (r) { r.checked = true; if (n === i) n = i + 1; } });
  if (n === qs.length) { show(n - 1); finish(false); } else { show(n); if (n) near(); }
})();

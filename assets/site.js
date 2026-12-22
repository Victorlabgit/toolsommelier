/* The Tool Sommelier: menu, home page order, quiz, journal filter, following bar. No dependency, no cookie. */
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
  var bar = $(".bar"), first = $(".pour .btn.ink");
  if (bar && first && "IntersectionObserver" in window) {
    var seen = new Set(), passed = false;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.isIntersecting ? seen.add(e.target) : seen.delete(e.target); if (e.target === first) passed = !e.isIntersecting && e.boundingClientRect.top < 0; });
      bar.hidden = !passed || seen.size > 0;
    }, { rootMargin: "0px 0px -70px 0px" });
    $$(".pour .btn.ink,.pick .btn.ink,article .btn.ink,.ask-band,footer").forEach(function (b) { io.observe(b); });
  }

  // table of contents: where am I?
  var toc = $$(".toc a");
  if (toc.length && "IntersectionObserver" in window) {
    var to = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) toc.forEach(function (a) { a.classList.toggle("here", a.hash === "#" + e.target.id); }); });
    }, { rootMargin: "-100px 0px -70% 0px" });
    toc.forEach(function (a) { var t = document.getElementById(a.hash.slice(1)); if (t) to.observe(t); });
  }

  // shelves that do not fit: two buttons for people without a trackpad
  if (matchMedia("(pointer:fine)").matches) $$(".shelf").forEach(function (sh) {
    if (sh.scrollWidth <= sh.clientWidth + 4) return;
    var box = document.createElement("div"), arrow = function (d, l) { return '<button type="button" aria-label="' + l + '"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2"><path d="' + d + '"/></svg></button>'; };
    box.className = "slide"; box.innerHTML = arrow("M11 3 5 9l6 6", "Previous bottles") + arrow("m7 3 6 6-6 6", "More bottles");
    var b = $$("button", box), upd = function () { b[0].disabled = sh.scrollLeft < 4; b[1].disabled = sh.scrollLeft + sh.clientWidth > sh.scrollWidth - 4; };
    b.forEach(function (x, i) { x.onclick = function () { sh.scrollBy({ left: (i ? 1 : -1) * sh.clientWidth * .7, behavior: calm ? "auto" : "smooth" }); }; });
    sh.addEventListener("scroll", upd, { passive: true }); upd(); $("header", sh.parentNode).appendChild(box);
  });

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

  // home: pick a job, get the bottle
  var served = $("#served"), trio = $("#trio");
  if (served) {
    var pourJob = function (job) {
      var top = rank({ job: job }), g = D.jobs[job].guide, t = D.tools[top[0].tool];
      var html = '<div><p class="tag">Our first pour</p><p class="name">' + top[0].tool + '</p></div><div><p class="who">' + top[0].why[0] +
        '</p><p class="free"><b>Free option:</b> ' + t.free + '.</p><p class="act">' + t.a + '<a href="/' + g + '.html">Read the comparison</a></p></div><div class="also">' +
        (top.length > 1 ? "<p>Also worth a taste</p>" : "<p>The only one we list for this job</p>") + top.slice(1).map(function (x) { return '<a href="/' + g + '.html">' + x.tool + "</a>"; }).join("") +
        '<a class="tune" href="/which-ai-tool.html?job=' + job + '">Tune it to my budget and team</a></div>';
      var bottles = top.map(function (x) { return D.tools[x.tool].b; }).join("");
      served.innerHTML = html;
      if (calm || !trio.animate) { trio.innerHTML = bottles; return; }
      Promise.all([].map.call(trio.children, function (b, i) {
        return b.animate([{ transform: "none", opacity: 1 }, { transform: "translateY(26px)", opacity: 0 }], { duration: 150, delay: i * 30, easing: "ease-in", fill: "forwards" }).finished;
      })).then(function () {
        trio.innerHTML = bottles;
        [].forEach.call(trio.children, function (b, i) {
          b.animate([{ transform: "translateY(-46px)", opacity: 0 }, { transform: "translateY(3px)", opacity: 1, offset: .75 }, { transform: "none", opacity: 1 }], { duration: 420, delay: i * 80, easing: "cubic-bezier(.3,.7,.3,1)", fill: "backwards" });
        });
      }).catch(function () { trio.innerHTML = bottles; });
    };
    $(".order").addEventListener("click", function (e) {
      var c = e.target.closest("[data-job]"); if (!c || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      $$("[data-job]").forEach(function (x) { x === c ? x.setAttribute("aria-current", "true") : x.removeAttribute("aria-current"); });
      pourJob(c.dataset.job); track("home-order", { job: c.dataset.job });
      if (innerWidth <= 760) { var y = trio.getBoundingClientRect().top + scrollY - 84; scrollTo({ top: y, behavior: calm ? "auto" : "smooth" }); }
      else { var o = $(".act", served).getBoundingClientRect().bottom + 24 - innerHeight; if (o > 0) scrollBy({ top: o, behavior: calm ? "auto" : "smooth" }); }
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
    out.innerHTML = '<p class="tag">Your pairing</p><h2 tabindex="-1">' + top[0].tool + (top.length > 1 ? ", then " + top.slice(1).map(function (x) { return x.tool; }).join(" and ") : "") + "</h2>" +
      top.map(function (x, i) {
        var t = D.tools[x.tool];
        return '<div class="rec">' + t.b + '<div><p class="tag">' + (i ? "Also worth a taste" : "Our first pour for you") + "</p><h3>" + x.tool + "</h3><ul>" +
          x.why.map(function (w) { return "<li>" + w + "</li>"; }).join("") + '</ul><p class="free"><b>Free option:</b> ' + t.free + ".</p>" + t.a + "</div></div>";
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

"""Visual system of The Tool Sommelier (22/12/2026).

Two things only: a TILE per tool (its initial on its own colour; no vendor logo is reproduced) and a SCENE per job
(what you get: a voice track, meeting notes, a draft). Everything is automatic: a new tool added to LINKS (build.py)
and to a guide (content.py) gets its tile, its place on the home page and its buttons by itself.
"""
import html

# id, short name, title on the home page, one-liner, main guide
AREAS = [
    ("voice", "Voice", "Voice and audio", "Voiceovers, cloning, dubbing, podcasts, listening.", "best-ai-voice-generators"),
    ("video", "Video", "Video", "Presenters, prompt-to-video, translation, courses.", "best-ai-video-generators"),
    ("meetings", "Meetings", "Meetings and transcripts", "Notes, summaries and transcripts of what was said.", "best-ai-meeting-note-takers"),
    ("writing", "Writing", "Writing and SEO", "Marketing copy, everyday writing, content that ranks.", "best-ai-writing-tools"),
    ("work", "Work", "Automation, support and slides", "The tools that run in the background, or on the big screen.", "best-ai-automation-tools"),
]
CATEGORY_AREA = {"Voice & audio": "voice", "Voice": "voice", "Video": "video", "Productivity": "meetings", "Meetings": "meetings",
                 "Writing": "writing", "SEO": "writing"}          # any other category goes to "work"
GUIDE_AREA = {"best-ai-tools-for-course-creators": "video"}        # exceptions, by slug
TOPIC = {"best-ai-transcription-software-for-interviews": "interviews", "best-ai-seo-content-tools": "SEO optimization",
         "best-ai-video-translation-tools": "translation", "best-ai-chatbots-for-customer-support": "support at scale",
         "best-ai-presentation-makers": "AI slides", "best-ai-tools-for-podcasters": "podcast editing",
         "best-ai-website-builders": "AI websites",
         "best-invideo-ai-alternatives": "scripts and articles",
         "best-ai-grammar-checkers": "grammar checks",
         "best-ai-clip-makers": "clipping any video",
         "best-ai-help-desk-software": "AI help desks"}

ACCENTS = ["#b3203c", "#1f6650", "#d8952a", "#27508f", "#7b2f63", "#0f7680", "#c2502b", "#2a2230"]
INK = "#22141a"


# ---------------------------------------------------------------- pictures: what you get, drawn in code
# One scene per job. They show the KIND of result (a voice track, meeting notes, a draft), never a vendor's screen.
TINT = {"voice": ("#ffd9c9", "#b3203c"), "video": ("#cfe0fb", "#27508f"), "meetings": ("#cdeadb", "#1f6650"),
        "writing": ("#ffe7a6", "#96590a"), "work": ("#e0d8fb", "#5a44a8")}
SCENE_AREA = {"voiceover": "voice", "edit": "voice", "listen": "voice", "presenter": "video", "faceless": "video", "translate": "video",
              "meetings": "meetings", "transcribe": "meetings", "writing": "writing", "auto": "work", "chat": "work", "slides": "work"}
AREA_SCENE = {"voice": "voiceover", "video": "presenter", "meetings": "meetings", "writing": "writing", "work": "auto"}
GUIDE_SCENE = {"best-ai-tools-for-podcasters": "edit", "best-ai-video-translation-tools": "translate", "best-ai-tools-for-youtube-creators": "faceless",
               "best-ai-transcription-software-for-interviews": "transcribe", "best-ai-chatbots-for-customer-support": "chat",
               "best-ai-presentation-makers": "slides", "best-ai-help-desk-software": "chat"}
TOOL_SCENE = {"Descript": "edit", "Riverside": "edit", "Async": "edit", "Speechify": "listen", "InVideo AI": "faceless", "Pictory": "faceless",
              "Rask AI": "translate", "Sonix": "transcribe", "Happy Scribe": "transcribe", "Fin": "chat", "Tidio": "chat", "Chatbase": "chat",
              "ChatBot": "chat", "Fliki": "faceless", "Gamma": "slides", "Plus AI": "slides", "Beautiful.ai": "slides", "Pitch": "slides",
              "Zendesk": "chat", "Freshdesk": "chat", "Help Scout": "chat", "Zoho Desk": "chat"}
WAVE = [14, 26, 40, 22, 52, 66, 38, 58, 30, 46, 70, 54, 28, 42, 62, 36, 20, 48, 68, 44, 26, 56, 34, 18, 40, 60, 46, 24, 50, 32, 16, 38, 54, 28, 12]


def _t(x, y, s, size=17, w=600, fill=INK, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}"{extra}>{s}</text>'


def _box(x, y, w, h, r=12, fill="#fff", extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{extra}/>'


def _wave(x, y, n, c, played, step=9.4, k=1.0):
    return "".join(f'<rect class="w" style="--i:{i % 9}" x="{x + i * step:.1f}" y="{y - WAVE[i % 35] * k / 2:.1f}" width="5" height="{WAVE[i % 35] * k:.1f}" rx="2.5" '
                   f'fill="{c}"{"" if i < played else " opacity=\'.32\'"}/>' for i in range(n))


def _play(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><path d="M{x - r * .28:.1f} {y - r * .42:.1f}v{r * .84:.1f}l{r * .74:.1f}-{r * .42:.1f}z" fill="#fff"/>'


def _face(x, y, s, shirt):
    """Head and shoulders, drawn around (x, y) = chin."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 74c0-40 26-56 62-56s62 16 62 56z" fill="{shirt}"/><path d="M-13 4h26v22q-13 12-26 0z" fill="#d99c78"/>'
            '<path d="M-28-34c0-24 12-36 28-36s28 12 28 36c0 26-12 42-28 42s-28-16-28-42z" fill="#eeb793"/>'
            '<path d="M-32-30c-6-34 12-52 34-52 20 0 36 14 31 50-6-6-8-16-10-22-14 6-34 6-44 2-6 6-9 12-11 22z" fill="#3a2320"/>'
            '<circle cx="-10" cy="-30" r="2.6" fill="#22141a"/><circle cx="10" cy="-30" r="2.6" fill="#22141a"/><ellipse class="talk" cx="0" cy="-9" rx="8" ry="4.4" fill="#8d2f33"/></g>')


def _scene(name):
    bg, c = TINT[SCENE_AREA[name]]
    grey = "#e9e2de"
    if name == "voiceover":
        return (_box(36, 32, 408, 88) + _box(141, 46, 128, 28, 6, bg) + _t(58, 67, "Welcome to lesson one of the course.", 19) +
                _t(58, 97, "Today, we start with the basics.", 19, fill="#8b7a7d") + _play(66, 178, 28, c) + _wave(112, 178, 35, c, 13))
    if name == "edit":
        cut = lambda x, w: f'<path d="M{x} 0h{w}" stroke="{c}" stroke-width="3"/>'
        return (_box(36, 32, 408, 92) + _t(58, 71, "So,", 20) + _t(92, 71, "um,", 20, fill="#b9a8a8") + _t(136, 71, "today we meet the founder,", 20) +
                _t(58, 103, "you know,", 20, fill="#b9a8a8") + _t(157, 103, "who built it from scratch.", 20) +
                f'<g class="cut"><g transform="translate(0 65)">{cut(90, 38)}</g><g transform="translate(0 97)">{cut(56, 94)}</g></g>' +
                _wave(44, 180, 10, c, 10) + f'<path d="M150 142v76M206 142v76" stroke="{c}" stroke-width="2" stroke-dasharray="5 5"/>' +
                f'<g opacity=".25">{_wave(158, 180, 5, INK, 5)}</g>' + _wave(216, 180, 24, c, 24))
    if name == "listen":
        lines = "".join(_box(62, y, w, 9, 4, grey) for y, w in ((62, 236), (82, 250), (142, 246), (162, 180)))
        return (_box(36, 24, 302, 192) + _t(62, 50, "Chapter 4", 17, 700) + lines + _box(56, 100, 266, 30, 6, bg) + _t(63, 121, "The storm had passed by noon.", 16.5) +
                f'<circle cx="396" cy="92" r="40" fill="{c}"/><path d="M385 75v34l29-17z" fill="#fff"/>' + _box(360, 152, 72, 34, 17) + _t(396, 175, "1.5x", 17, 700, c, ' text-anchor="middle"') +
                _box(62, 192, 250, 6, 3, grey) + _box(62, 192, 120, 6, 3, c))
    if name == "presenter":
        return (_box(52, 24, 376, 192, 14) + _box(62, 34, 356, 150, 8, "#dfe9fb") + _box(272, 56, 128, 90, 8) + _t(286, 82, "Day one", 16, 700) +
                "".join(_box(286, y, w, 8, 4, grey) for y, w in ((94, 98), (110, 84), (126, 60))) +
                f'<svg x="62" y="34" width="356" height="150" viewBox="62 34 356 150">{_face(168, 128, 1.02, c)}</svg>' +
                _box(96, 152, 288, 26, 6, INK, ' opacity=".86"') + _t(240, 170, "Hi, and welcome to the team.", 15, 600, "#fff", ' text-anchor="middle"') +
                _box(70, 198, 340, 6, 3, grey) + _box(70, 198, 130, 6, 3, c) + f'<circle cx="200" cy="201" r="7" fill="{c}"/>')
    if name == "faceless":
        fr = lambda x, inner: f'<g transform="translate({x} 100)"><rect width="126" height="104" rx="10" fill="#fff"/><svg x="6" y="6" width="114" height="92" viewBox="0 0 114 92">{inner}</svg></g>'
        hexa = lambda x, y, f: f'<path d="M{x} {y - 17}l15 8.5v17l-15 8.5-15-8.5v-17z" fill="{f}"/>'
        return (_box(36, 28, 408, 50, 25) + _t(62, 60, "A 30-second video about bees", 19) + f'<rect class="caret" x="339" y="41" width="2.5" height="25" fill="{c}"/>' +
                f'<circle cx="418" cy="53" r="17" fill="{c}"/><path d="M418 61V46m-6 6 6-7 6 7" stroke="#fff" stroke-width="2.6" fill="none"/>' +
                fr(36, '<rect width="114" height="92" rx="6" fill="#bfe3f5"/><circle cx="84" cy="24" r="12" fill="#ffd55e"/><path d="M0 66q30-24 60-8t54-10v44H0z" fill="#5fa463"/><path d="M0 78q40-14 114 0v14H0z" fill="#3f8450"/>') +
                fr(177, '<rect width="114" height="92" rx="6" fill="#ffc94d"/>' + "".join(hexa(x, y, f) for x, y, f in ((27, 30, "#f0a21a"), (58, 30, "#ffe08a"), (89, 30, "#f0a21a"), (42.5, 57, "#ffe08a"), (73.5, 57, "#f0a21a")))) +
                fr(318, '<rect width="114" height="92" rx="6" fill="#f7d3dc"/><g fill="#e0607e">' + "".join(f'<ellipse cx="57" cy="27" rx="10" ry="18" transform="rotate({a} 57 44)"/>' for a in range(0, 360, 60)) + '</g><circle cx="57" cy="44" r="11" fill="#ffd55e"/>') +
                _play(240, 152, 21, c))
    if name == "translate":
        b = lambda i, x, y, w, s: f'<g class="say" style="--i:{i}">{_box(x, y, w, 40, 20)}{_t(x + w / 2, y + 27, s, 18, 700, INK, " text-anchor=\'middle\'")}</g>'
        return (f'<circle cx="240" cy="112" r="82" fill="#fff"/><clipPath id="disc"><circle cx="240" cy="112" r="74"/></clipPath><g clip-path="url(#disc)"><rect x="160" y="30" width="160" height="160" fill="#dfe9fb"/>{_face(240, 126, 1.06, c)}</g>' +
                b(0, 38, 34, 98, "Hello") + b(1, 344, 30, 96, "Hola") + b(2, 22, 120, 116, "Bonjour") + b(3, 336, 116, 122, "Guten Tag") + _wave(150, 212, 20, c, 9, 9.4, .42))
    if name == "meetings":
        av = "".join(f'<circle cx="{366 + i * 24}" cy="62" r="17" fill="{f}" stroke="#fff" stroke-width="3"/>' for i, f in enumerate(("#d8952a", "#27508f", "#b3203c")))
        ok = lambda y: f'<circle cx="74" cy="{y}" r="11" fill="{c}"/><path d="M69 {y}l4 4 7-8" stroke="#fff" stroke-width="2.6" fill="none"/>'
        return (_box(36, 26, 408, 190) + _t(60, 69, "Tuesday call", 23, 400, INK, ' font-family="Gloock,Georgia,serif"') + av + f'<path d="M60 92h360" stroke="{grey}" stroke-width="2"/>' +
                ok(121) + _t(98, 127, "Launch moves to March 3") + ok(155) + _t(98, 161, "Ana sends the budget by Friday") + ok(189) + _t(98, 195, "Next call on Thursday, 10 am"))
    if name == "transcribe":
        row = lambda y, t, who, f, s: _t(58, y, t, 14, 600, "#8b7a7d") + _box(108, y - 18, 62, 26, 13, f) + _t(139, y, who, 13.5, 700, "#fff", ' text-anchor="middle"') + _t(182, y, s, 16.5)
        return (_box(36, 26, 408, 134) + row(64, "00:12", "Host", c, "How did it all start?") + row(100, "00:15", "Guest", "#d8952a", "In a garage, with two desks") + _t(182, 124, "and a very old printer.", 16.5) + _wave(58, 190, 39, c, 16, 9.5, .7))
    if name == "writing":
        chip = lambda x, w, s, on=0: _box(x, 178, w, 34, 17, c if on else "#fff") + _t(x + w / 2, 200, s, 15, 700, "#fff" if on else INK, ' text-anchor="middle"')
        return (_box(36, 26, 408, 134) + _t(60, 68, "Spring sale: three days left", 24, 400, INK, ' font-family="Gloock,Georgia,serif"') + f'<rect class="caret" x="357" y="47" width="2.5" height="27" fill="{c}"/>' +
                _t(60, 102, "Your cart is still here, and so is 20% off.", 17, 500, "#5d4b50") + _t(60, 130, "Come back before Sunday night.", 17, 500, "#5d4b50") +
                chip(36, 92, "Shorter") + chip(138, 104, "Friendlier", 1) + chip(252, 116, "More formal"))
    if name == "auto":
        n = lambda x, y, w, s, f, tc=INK: _box(x, y, w, 52, 12, f) + _t(x + w / 2, y + 32, s, 17, 700, tc, ' text-anchor="middle"')
        return (f'<path id="wire" d="M146 66h60q24 0 24 24v14q0 24 24 24h50M230 104v30q0 24-24 24h-24" fill="none" stroke="{c}" stroke-width="3"/>' +
                f'<circle class="run" r="7" fill="{c}"/>' + n(36, 40, 124, "New lead", "#fff") + n(290, 100, 154, "Update the CRM", c, "#fff") + n(48, 136, 150, "Write a reply", "#fff") + n(290, 34, 110, "", "none"))
    if name == "chat":
        return (_box(150, 30, 294, 52, 24) + _t(174, 62, "Where is my order?", 18) + _box(36, 98, 330, 82, 24, c) + _t(60, 131, "It left our warehouse this", 18, 600, "#fff") + _t(60, 157, "morning. Here is the link.", 18, 600, "#fff") +
                "".join(f'<circle class="dotc" style="--i:{i}" cx="{52 + i * 18}" cy="206" r="5.5" fill="{c}"/>' for i in range(3)))
    if name == "slides":
        th = lambda y, f: _box(36, y, 76, 50, 7, f) + _box(44, y + 9, 40, 6, 3, grey if f == "#fff" else "#fff") + _box(44, y + 21, 56, 5, 2.5, grey if f == "#fff" else "#cfc5ee")
        bars = "".join(f'<rect x="{306 + i * 32}" y="{176 - h}" width="21" height="{h}" rx="4" fill="{c}" opacity="{o}"/>' for i, (h, o) in enumerate(((34, .35), (52, .5), (74, .72), (100, 1))))
        return (th(30, c) + th(92, "#fff") + th(154, "#fff") + _box(130, 30, 314, 174, 12) + _t(152, 76, "Our best", 25, 400, INK, ' font-family="Gloock,Georgia,serif"') + _t(152, 105, "quarter yet", 25, 400, INK, ' font-family="Gloock,Georgia,serif"') +
                _box(152, 124, 120, 8, 4, grey) + _box(152, 142, 96, 8, 4, grey) + _box(152, 160, 108, 8, 4, grey) + bars)
    raise KeyError(name)


def scene(name):
    bg, _ = TINT[SCENE_AREA[name]]
    return f'<svg class="scene" viewBox="0 0 480 240" preserveAspectRatio="xMidYMid slice" style="background:{bg}" aria-hidden="true">{_scene(name)}</svg>'


class Catalog:
    """Everything the templates need to know about tools and guides, derived from content.py and LINKS."""

    def __init__(self, articles, links):
        self.articles, self.links = articles, links
        self.tool_area, self.best = {}, {}
        for a in articles:
            if a["category"] in ("Head-to-head", "Pricing"):
                continue
            for p in a["picks"]:
                self.tool_area.setdefault(p["tool"], self._cat_area(a))
        for _ in range(2):  # tools only seen in a head-to-head take the area of the tool they face
            for a in articles:
                known = [self.tool_area[p["tool"]] for p in a["picks"] if p["tool"] in self.tool_area]
                for p in a["picks"]:
                    if known:
                        self.tool_area.setdefault(p["tool"], known[0])
        for a in articles:  # freshest card of each tool: the most recently checked page wins, guides before duels
            rank = (a.get("checked") or "", a["category"] != "Head-to-head")
            for p in a["picks"]:
                if p["tool"] not in self.best or rank > self.best[p["tool"]][0]:
                    self.best[p["tool"]] = (rank, p)
        self.order = {t: i for i, t in enumerate(links)}

    def _cat_area(self, a):
        return GUIDE_AREA.get(a["slug"]) or CATEGORY_AREA.get(a["category"], "work")

    def area(self, a):
        """Area of an article."""
        if a["category"] == "Head-to-head":
            return self.tool_area.get(a["picks"][0]["tool"], "work")
        if a.get("plans"):
            return self.tool_area.get(a["plans"]["tool"], "work")
        return self._cat_area(a)

    def card(self, tool, prefer=None):
        """The pick dict to quote for a tool: from the preferred article if it has one, else the freshest."""
        for a in ([prefer] if prefer else []):
            for p in a["picks"]:
                if p["tool"] == tool:
                    return p
        return self.best.get(tool, (None, None))[1]

    def tile(self, tool):
        """App-style tile: the tool's initial on its own colour."""
        c = ACCENTS[self.order.get(tool, 0) % len(ACCENTS)]
        return f'<span class="tile" style="--c:{c}" aria-hidden="true">{html.escape(tool[0].upper() if tool[1:2] != "8" else "n8")}</span>'

    def scene_of(self, tool):
        return TOOL_SCENE.get(tool) or AREA_SCENE[self.tool_area.get(tool, "work")]

    def scene_for(self, a):
        """Which picture goes on top of an article."""
        if a["slug"] in GUIDE_SCENE:
            return GUIDE_SCENE[a["slug"]]
        if a["category"] == "Head-to-head":
            second = a["picks"][1]["tool"]
            return self.scene_of(second) if second in TOOL_SCENE else self.scene_of(a["picks"][0]["tool"])
        return self.scene_of(a["plans"]["tool"]) if a.get("plans") else AREA_SCENE[self._cat_area(a)]

    def shelf(self, area, main):
        """Tools of an area, in the order of its guides (main guide first): (tool, label, href)."""
        guides = [a for a in self.articles if a["category"] not in ("Head-to-head", "Pricing") and self.area(a) == area]
        guides.sort(key=lambda a: a["slug"] != main)
        out, seen = [], set()
        for a in guides:
            for p in a["picks"]:
                if p["tool"] in seen or self.tool_area[p["tool"]] != area:
                    continue
                seen.add(p["tool"])
                label = p["label"]
                if "overall" in label.lower() and a["slug"] != main:
                    label = f"Best for {TOPIC[a['slug']]}" if a["slug"] in TOPIC else "Also good"
                out.append((p["tool"], label, a["slug"]))
        return out


def cta_text(tool, free):
    """Button copy that never promises more than the card says."""
    f = (free or "").lower()
    if f.startswith("yes") or f.startswith("free to try"):
        return f"Try {tool} free"
    if "free trial" in f and not f.startswith("free tools"):
        return f"See {tool}'s free trial"
    return f"Visit {tool}"


def short_title(a):
    """Short line for lists: 'The best AI voice generators, paired to…' -> 'Best AI voice generators'."""
    t = a["h1"].split(", paired")[0].split(":")[0]
    if t.startswith("The best "):
        t = "Best " + t[9:]
    return t.replace(" explained", "")

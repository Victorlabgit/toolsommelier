"""Visual system of The Tool Sommelier (22/12/2026).

Every tool is a bottle: the SHAPE tells the area (voice, video, meetings, writing, work), the LABEL carries
the tool's name. No vendor logo or trademark is reproduced. Everything here is automatic: a new tool added to
LINKS (build.py) and to a guide (content.py) gets its bottle, its place on the shelf and its buttons by itself.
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
         "best-ai-presentation-makers": "AI slides", "best-ai-tools-for-podcasters": "podcast editing"}

SHAPES = {  # area -> silhouette, label box (y, height), glass colour
    "voice": ("M40 10h20v72c0 22 24 22 24 48v196q0 8-8 8H24q-8 0-8-8V130c0-26 24-26 24-48z", (152, 150), "#1c3b2c"),
    "video": ("M40 10h20v66c0 40 28 44 28 96v154q0 8-8 8H20q-8 0-8-8V172c0-52 28-56 28-96z", (182, 128), "#43101c"),
    "meetings": ("M41 14h18v54c0 44 29 52 29 104v152q0 10-9 10H21q-9 0-9-10V172c0-52 29-60 29-104z", (186, 124), "#25301a"),
    "writing": ("M42 6h16v70c0 50 22 66 22 120v130q0 8-8 8H28q-8 0-8-8V196c0-54 22-70 22-120z", (178, 134), "#5b3212"),
    "work": ("M39 62h22v34c0 9 27 9 27 32v198q0 8-8 8H20q-8 0-8-8V128c0-23 27-23 27-32z", (148, 156), "#9a5a1b"),
}
CAPS = {
    "voice": '<path d="M39 8h22v58H39z"/><path d="M38 4h24v9H38z"/>',
    "video": '<path d="M39 8h22v46H39z"/><path d="M38 4h24v9H38z"/>',
    "meetings": '<path d="M40 14h20v52c0 16 5 26 9 34q-19 10-38 0c4-8 9-18 9-34z"/><path d="M36 2q14-5 28 0l-3 15H39z"/>',
    "writing": '<path d="M41 4h18v62H41z"/><path d="M40 1h20v8H40z"/>',
    "work": '<path d="M37 56h26v12H37z"/><path d="M39 32h22v24H39z"/>',
}
ACCENTS = ["#b3203c", "#1f6650", "#d8952a", "#27508f", "#7b2f63", "#0f7680", "#c2502b", "#2a2230"]
CREAM, INK = "#fbf4ea", "#22141a"


def sprite():
    """Shared SVG symbols, once per page."""
    s = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
         '<linearGradient id="vol"><stop offset="0" stop-color="#000" stop-opacity=".42"/><stop offset=".13" stop-color="#fff" stop-opacity=".1"/>'
         '<stop offset=".24" stop-color="#fff" stop-opacity=".3"/><stop offset=".36" stop-color="#fff" stop-opacity=".04"/>'
         '<stop offset=".7" stop-color="#000" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>'
         '<linearGradient id="lab"><stop offset="0" stop-color="#000" stop-opacity=".2"/><stop offset=".22" stop-color="#fff" stop-opacity=".18"/>'
         '<stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".26"/></linearGradient>')
    for a, (d, (y, h), glass) in SHAPES.items():
        s += (f'<clipPath id="k-{a}"><path d="{d}"/></clipPath><symbol id="b-{a}" viewBox="0 0 100 340">'
              f'<g clip-path="url(#k-{a})"><path d="M0 0h100v340H0z" fill="{glass}"/><path d="M0 0h100v340H0z" fill="url(#vol)"/>'
              f'<path d="M0 {y}h100v{h}H0z" fill="var(--paper)"/><path d="M0 {y + h - 9}h100v3H0z" fill="var(--line)"/><path d="M0 {y + 6}h100v3H0z" fill="var(--line)"/>'
              f'<path d="M0 {y}h100v{h}H0z" fill="url(#lab)"/></g>'
              f'<g fill="var(--foil)">{CAPS[a]}</g><g fill="url(#vol)">{CAPS[a]}</g></symbol>')
    return s + "</defs></svg>"


def _width(text):
    w = 0
    for c in text:
        w += .3 if c in "il.;j'" else .36 if c in "tfr " else .86 if c in "mwMW" else .66 if c.isupper() else .54
    return w


class Cellar:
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

    def bottle(self, tool, cls=""):
        area = self.tool_area.get(tool, "work")
        i = self.order.get(tool, 0)
        accent, style = ACCENTS[i % len(ACCENTS)], (i // len(ACCENTS) + i) % 3
        paper, ink, line = [(CREAM, accent, accent), (accent, CREAM, "#e9c98a"), (CREAM, INK, accent)][style]
        y, h = SHAPES[area][1]
        size = min(27, (h - 30) / _width(tool))
        foil = accent if style != 1 else "#d9b36c"
        return (f'<svg class="bottle {cls}" viewBox="0 0 100 340" aria-hidden="true" style="--paper:{paper};--line:{line};--foil:{foil}">'
                f'<use href="#b-{area}"/><text transform="translate(50 {y + h / 2:.0f}) rotate(-90)" text-anchor="middle" dominant-baseline="central" '
                f'font-size="{size:.1f}" fill="{ink}">{html.escape(tool)}</text></svg>')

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
                    label = f"Best for {TOPIC[a['slug']]}" if a["slug"] in TOPIC else "Worth a taste"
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
    """Line of the wine list: 'The best AI voice generators, paired to…' -> 'Best AI voice generators'."""
    t = a["h1"].split(", paired")[0].split(":")[0]
    if t.startswith("The best "):
        t = "Best " + t[9:]
    return t.replace(" explained", "")

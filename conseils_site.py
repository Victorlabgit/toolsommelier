"""Met en page les Conseils (conseils.py) avec le modèle du nouveau site (neuf/modele-article.html). Appelé par build.py."""
import datetime, html, json, pathlib, re

from conseils import CONSEILS

ROOT = pathlib.Path(__file__).parent
# fond, a, b, c : les couleurs de la carte et du bandeau
TEINTES = {
    "reception": ("#0d3b42", "#2c8b93", "#f27a3c", "#f8dcc2"), "fathom": ("#05212e", "#0a6c8d", "#2bc6f5", "#d3f4ff"), "make": ("#33086c", "#8a2ce9", "#e63fd8", "#5a20d8"),
    "runway": ("#12344f", "#4d95c8", "#d3cf45", "#b9533a"), "synthesia": ("#1b1f6e", "#4a5cf0", "#c3a6ff", "#ffb7a3"), "eleven": ("#143d2c", "#f27b5c", "#ffd2c0", "#1a7a50"),
    "tidio": ("#0a3bcb", "#4d8bff", "#c3d9ff", "#16247a"), "marque": ("#12344f", "#2d7fb8", "#e8663c", "#9fb35a"), "dubbing": ("#1c5a2a", "#78cf4c", "#cdf2e8", "#2c8c3e"), "heygen": ("#1a2835", "#3b90cc", "#e47a72", "#6fc493"),
}
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()


def jour(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{'1er' if d.day == 1 else d.day} {MOIS[d.month - 1]} {d.year}"


def typo(h):
    """Typographie française, dans le texte seulement."""
    def f(m):
        x = m.group(1).replace("'", "\u2019")
        x = re.sub(r" ([€$?!:;»%])", "\u00a0\\1", x)
        x = re.sub(r"« ", "«\u00a0", x)
        return ">" + re.sub(r"(\d) (\d{3}|h\b|min\b|s\b)", "\\1\u00a0\\2", x) + "<"
    bouts = re.split(r"(<(?:style|script)\b.*?</(?:style|script)>)", h, flags=re.S)
    return "".join(b if i % 2 else re.sub(r">([^<]+)<", f, b) for i, b in enumerate(bouts))


def carte(c):
    f, a, b, _ = TEINTES[c["teinte"]]
    tag = f'<span>{c["gagne"][0]} par semaine</span>' if c.get("gagne") else ""
    return f'<a class="carte" href="/conseils/{c["slug"]}" style="--f:{f};--a:{a};--b:{b}"><span class="fond" aria-hidden="true">{tag}</span><b>{c["titre"]}</b><small>{c["description"]}</small></a>'


def verifier():
    vus, avant = set(), None
    for c in CONSEILS:
        assert re.fullmatch(r"[a-z0-9-]+", c["slug"]) and c["slug"] not in vus, c["slug"]
        assert len(c["seo"]) <= 60, (c["slug"], "seo", len(c["seo"]))
        assert 110 <= len(c["description"]) <= 160, (c["slug"], "description", len(c["description"]))
        assert c["teinte"] in TEINTES and c["teinte"] != avant, (c["slug"], "teinte")
        assert "—" not in c["corps"] + c["bref"] and not re.search(r"rembours", c["corps"] + c["bref"], re.I), (c["slug"], "tiret long ou promesse de remboursement")
        vus.add(c["slug"]); avant = c["teinte"]


def pages(site, link):
    """{chemin du fichier: contenu}. link(nom, texte, spot=) vient de build.py : liens affiliés compris."""
    verifier()
    modele = (ROOT / "neuf/modele-article.html").read_text(encoding="utf8")
    lien = lambda t: re.sub(r"\{\{outil:([^|}]+)(?:\|([^}]+))?\}\}", lambda m: link(m[1], m[2], spot="conseils"), t)
    def poser(chemin, seo, description, corps, schema):
        h = modele
        for k, v in {"SEO": html.escape(seo), "DESCRIPTION": html.escape(description), "CHEMIN": chemin, "SCHEMA": f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>', "CORPS": corps}.items():
            h = h.replace("{{" + k + "}}", v)
        assert "{{" not in h, chemin
        return typo(h)
    suite = ('<section class="suite-a"><h2>Et vos autres heures perdues ?</h2><p>Une IA interroge vos salariés, trouve les tâches à confier à un outil et vous écrit le plan. Prix fixe, dès 990 €.</p>'
             '<div><a class="btn clair" href="/reserver" data-umami-event="reserver" data-umami-event-spot="conseils">Réserver un diagnostic</a><a class="btn fil" href="/">Essayer avec une tâche</a></div></section>')
    sortie = {}
    for c in CONSEILS:
        teintes = TEINTES[c["teinte"]]
        gagne = f'<p class="gagne"><b>{c["gagne"][0]}</b> gagnées par semaine</p>' if c.get("gagne") else ""
        source = f'Le gain affiché en haut est estimé par notre IA pour cet exemple : {c["gagne"][1]}. ' if c.get("gagne") else ""
        autres = [x for x in CONSEILS if x is not c][:3]
        corps = (f'<p class="fil"><a href="/conseils/">Conseils</a><span>{jour(c["date"])}</span><span>{c["lecture"]} minutes de lecture</span></p><h1>{c["titre"]}</h1>'
                 f'<div class="bref" style="--f:{teintes[0]}"><canvas class="lumiere" data-c="{",".join(teintes)}" data-e="2" aria-hidden="true"></canvas>{gagne}{c["bref"]}</div>'
                 f'<div class="texte">{lien(c["corps"])}<h2>Vos questions</h2>{"".join(f"<h3>{q}</h3><p>{r}</p>" for q, r in c["faq"])}'
                 f'<p class="note-liens">{source}Certains liens nous rapportent une commission si vous vous abonnez. Elle ne change ni votre prix, ni notre avis.</p></div>{suite}'
                 + (f'<section class="autres"><h2>À lire aussi</h2><div class="cartes">{"".join(map(carte, autres))}</div></section>' if autres else ""))
        url = f'{site}/conseils/{c["slug"]}'
        sortie[f'conseils/{c["slug"]}.html'] = poser(f'conseils/{c["slug"]}', c["seo"], c["description"], corps, {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": c["titre"], "description": c["description"], "datePublished": c["date"], "dateModified": c["date"], "inLanguage": "fr", "mainEntityOfPage": url, "author": {"@type": "Organization", "name": "Tool Sommelier", "url": site + "/"}, "publisher": {"@type": "Organization", "name": "Tool Sommelier"}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": site + "/"}, {"@type": "ListItem", "position": 2, "name": "Conseils", "item": site + "/conseils/"}, {"@type": "ListItem", "position": 3, "name": c["titre"], "item": url}]}]})
    sortie["conseils/index.html"] = poser("conseils/", "Conseils pour gagner du temps avec l'IA | Tool Sommelier", "Une tâche qui vous prend du temps, l'outil qui peut la faire, son prix et la marche à suivre. Des conseils courts pour les patrons de petites entreprises.",
        f'<h1>Une tâche de moins à la fois.</h1><p style="margin-top:18px;font-size:clamp(19px,1.7vw,23px);max-width:34em">Chaque conseil part d\'une tâche qui vous prend du temps. Il dit quel outil peut la faire, combien ça coûte, et quand garder une personne.</p><div class="cartes" style="margin-top:clamp(28px,4vw,60px)">{"".join(map(carte, CONSEILS))}</div>{suite}',
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Conseils", "url": site + "/conseils/", "inLanguage": "fr"})
    return sortie


STYLE = re.compile(r"(\.cartes\{.*?)</style>", re.S)


def accueil():
    """Les trois derniers conseils, posés sur la page d'accueil avant les questions."""
    css = STYLE.search((ROOT / "neuf/modele-article.html").read_text(encoding="utf8")).group(1).replace(".suite-a .btn{width:100%}", "")
    return typo(f'<style>.conseils{{padding:clamp(80px,10vw,160px) var(--marge) 0}}.conseils .tous{{margin-top:clamp(24px,3vw,44px)}}{css}</style><section class="conseils" id="conseils"><div class="large"><h2>Commencez par une tâche.</h2><div class="cartes" style="margin-top:clamp(28px,3.6vw,56px)">{"".join(map(carte, CONSEILS[:3]))}</div><p class="tous"><a class="btn trait" href="/conseils/">Tous les conseils</a></p></div></section>')

# Tool Sommelier : fichier de reprise (mis à jour le 31/12/2026)

> **Depuis le 31/12/2026**, toolsommelier.com vend un diagnostic IA aux petites et moyennes entreprises françaises. Le site est en français.
> - Accueil, réservation, exemple, commerciaux, pages légales : dossier `neuf/`, copié du dépôt privé qui fabrique le site. Ne jamais le modifier ici.
> - Articles : `conseils.py`, un par jour, le plus récent en tête, une tâche de petite entreprise à la fois. Mise en page : `conseils_site.py`. Adresse : `/conseils/<slug>`.
> - Les pages anglaises ci-dessous restent en ligne, sans nouvel article. Leur accueil est passé de `/` à `/en`.
> - Construire : `python3 build.py`.

# Les pages anglaises (état du 08/12/2026)

> Fichier public (dépôt et GitHub Pages) : aucun nom de personne, aucun mot de passe, jeton ou clé.

## Objectif
Site d'affiliation en anglais qui compare des outils IA (voix, vidéo, réunions, écriture) : https://toolsommelier.com. Revenus par liens affiliés et trafic Google ; newsletter « The Weekly Pairing ».

## État actuel
- Site statique : `build.py` (rendu, LINKS, sitemap, RSS, llms.txt, IndexNow), `content.py` (guides, ARTICLES), `blog.py` (Journal, POSTS). GitHub Pages depuis `main` (racine, `.nojekyll`).
- Pages : 6 guides « best… », comparatifs (Synthesia vs HeyGen, Fireflies vs Otter, tl;dv vs Fireflies, ElevenLabs vs Murf, Fireflies vs Fathom, Jasper vs Rytr, ElevenLabs vs Speechify), Journal quotidien, How we pick, Disclosure, Privacy, Legal.
- Mesure : Umami (site `ad65cc86-b768-4880-a7d9-c9a12f0486d1`, événements `affiliate-click` / `outbound-click`, propriété `tool`) + Google Analytics après consentement (barre cookies, 29/11).
- Search Console et Bing Webmaster vérifiés, sitemap envoyé. Trafic encore très faible (lancement novembre 2026).

## Présentation (22/12/2026)
- `design.py` : système visuel. Deux éléments : une pastille par outil (son initiale sur sa couleur, aucun logo de marque) et une image par besoin (`scene`) qui montre le RÉSULTAT obtenu (voix off, vidéo avec présentateur, compte rendu, texte…), jamais l'écran d'un éditeur. Pas de bouteilles ni de décor de vin (refusés par le propriétaire le 22/12). Un nouvel outil ajouté à LINKS et à un guide a sa pastille, sa place sur l'accueil et ses boutons automatiquement.
- Image d'une nouvelle page : choisie par domaine ; pour en imposer une autre, `GUIDE_SCENE` (par slug) ou `TOOL_SCENE` (par outil).
- `assets/site.js` : choix du besoin sur l'accueil, quiz une question à la fois, filtre du Journal, barre qui suit. `assets/style.css` : Gloock (titres) + Manrope (texte).
- Texte des boutons : `cta_text()` lit le champ `free` du pick. « Yes… » → « Try X free » ; « free trial » → « See X's free trial » ; sinon « Visit X ». Le champ `free` doit donc rester exact.
- Nouveau guide dont le premier pick est « Best overall » : ajouter son sujet dans `TOPIC` (design.py). Nouvelle catégorie d'article : la rattacher dans `CATEGORY_AREA`.
- Phrase « In N of our M guides, the tool we pour first pays us nothing » : calculée à chaque build à partir de LINKS (`"aff"`).
- Newsletter : `NEWSLETTER_ON = False` dans build.py (jamais envoyée) ; le quiz la remplace.
- Umami : propriété `spot` sur les clics sortants (hero, table, pick, bar, plans, post, home, quiz) ; événement `home-order` (métier choisi sur l'accueil).

## Affiliations
- Actives (LINKS `"aff": True`) : ElevenLabs, Murf AI, InVideo AI, Synthesia (`?via=toolsommelier`, Rewardful), Fireflies.ai (`?fpr=toolsommelier`, FirstPromoter), tl;dv (Cello), Rytr (`?via=toolsommelier`, Rewardful, email confirmé le 29/11).
- InVideo AI : accepté le 03/12/2026 (Impact) ; lien https://invideo.sjv.io/m4YLj1 en ligne le 08/12 (pick du guide best-ai-video-generators + mention dans best-ai-tools-for-youtube-creators).
- En attente : Speechify (formulaire, réponse par email).
- Refusés / fermés : VEED (29/11, critère 1 000 pages vues/mois ; recandidater plus tard), Pictory, Writesonic, réseau PartnerStack (27/11), Jasper (pas de programme public).
- Murf AI : accepté le 02/12/2026 (PartnerStack), lien get.murf.ai en ligne. Descript : toujours via PartnerStack, recandidater au réseau à partir du 11/12/2026 (corriger le nom d'équipe « rThe Tool Sommelier »).

## Décisions prises
- Buffer abandonné le 28/11 : plus de « post du jour ». Posts préparés chaque semaine dans le dépôt `Victorlabgit/mon-qg` (social/file.json) ; Facebook + Instagram publiés par un robot API Meta (GitHub Actions) à partir du 07/12, LinkedIn programmé via le navigateur.
- Comptes rendus des tâches dans le dossier Drive « Tool Sommelier — journal des tâches » (`1YuMM2sjQeTiGVZU_nIFy23Jqash7W16b`) ; un seul message le soir (récap).
- Pas d'envoi d'emails en masse à des personnes non inscrites.

## Règles
- Anonymat : uniquement la marque, aucun nom de personne (site, réseaux, liens affiliés au nom `toolsommelier`).
- Le propriétaire fait lui-même : mots de passe, codes, connexions, CAPTCHA, acceptation de conditions, OAuth, PayPal/paiements.
- Contenu : sources officielles, jamais de prix, chiffres ou tests inventés ; trafic annoncé honnêtement.
- Liens affiliés en `rel="sponsored nofollow noopener"` + mention « Contains affiliate links. Disclosure ».
- Après chaque modification : `python3 build.py`, supprimer `__pycache__`, commit (avec les fichiers générés), push, vérifier en ligne.
- Ne jamais supprimer `googlebe370e82df618218.html` ni la balise `impact-site-verification` du modèle dans build.py, ni le fichier de clé IndexNow.
- Navigateur intégré partagé avec d'autres marques (Ateliers W, My Pharma IA, jefaismesheures, J'AIME) : vérifier le compte actif avant d'agir.

## Comptes utiles (sans identifiants secrets)
- Domaine IONOS ; contact@toolsommelier.com redirigé par ImprovMX vers le Gmail perso du propriétaire ; domaine authentifié chez Brevo (non utilisé).
- beehiiv : publication `pub_c9909524-4002-4000-8a87-f04ed232f533`, formulaire `355046cc-7ca6-4d5c-a011-d2f49d56e5b0` (double opt-in).
- Réseaux : Instagram @toolsommelier, page Facebook 61597053747157, page LinkedIn 147035173.
- Portails affiliés : synthesia.getrewardful.com, affiliates.rytr.me, portail FirstPromoter Fireflies, Cello (tl;dv), app.impact.com (InVideo).
- IndexNow : clé publique `6569fc83f4f3f0dc3af02b621d2590d1`.

## Série comparative et comparateur (décision du 17/12/2026)
- Pages « X vs Y », « X alternatives », « X pricing explained » pour les outils affiliés actifs : prix et fonctions lus sur les pages officielles, champ `"checked"` (date ISO) affiché en haut et sous les tableaux. Pages pricing : `"picks": []` + bloc `"plans"` (voir `render_plans` dans build.py). Exemples publiés le 17/12 : synthesia-vs-invideo, best-elevenlabs-alternatives, elevenlabs-pricing. Suite de la série et revérification mensuelle des prix : voir le QG (ops/marques/tool-sommelier.md).
- Comparateur `/which-ai-tool.html` : règles dans `quiz.py` (ordre des picks des guides + bonus selon les réponses, jamais la commission), événement Umami `tool-quiz-done`. Lien dans le menu et sur l'accueil.

## Tâches programmées
Depuis le 02/12/2026, tout passe par le QG (dépôt `Victorlabgit/mon-qg`, dossier `ops/`, qui fait foi) : tâche « Matin » (article du jour, page comparative lun/mar/jeu/sam, guide dim/mer/ven), « Suivi » 18 h (commentaires FB/IG, réponses d'affiliation par Gmail), « Séance PC » lun et jeu 14 h (indexation, IndexNow, LinkedIn, affiliations, rapport du lundi), « Soir » (récap). Fiche de la marque : `ops/marques/tool-sommelier.md`. Les anciennes tâches Tool Sommelier sont désactivées. Newsletter « The Weekly Pairing » désactivée (aucun abonné).

## Reste à faire
1. Synthesia : connexion au portail Rewardful impossible ; au 30/11, toujours aucun email de réinitialisation ni de confirmation depuis le 29/11 (seul un fil « Please confirm your email address » du 26/11 existe). Au 08/12 : toujours rien de nouveau, et le message à hello@getrewardful.com (rédigé le 30/11) n'est pas parti ; envoi par le propriétaire depuis contact@toolsommelier.com.
2. Umami : se reconnecter avec le compte contact@toolsommelier.com dans le navigateur intégré (il était sur le compte Ateliers W).
3. Emailing des 286 contacts pro : choisir la boîte d'envoi (Zoho gratuit sur domaine secondaire recommandé, ou SMTP ImprovMX).
4. Idées non lancées : obtention de liens (≈20 sites), Meta Ads ciblées audiovisuel/gaming, partage du lien newsletter (WhatsApp, Discord, LinkedIn).

## Problèmes connus
- La tâche comparatif a affirmé à tort que Jasper avait un programme d'affiliation (29/11).
- Le compte rendu Drive « Article du blog » du 28/11 était vide (l'article était bien publié).
- Les tâches qui utilisent le navigateur exigent l'ordinateur allumé avec l'app Claude ouverte.

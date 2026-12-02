# The Tool Sommelier — fichier de reprise (mis à jour le 30/11/2026)

> Fichier public (dépôt et GitHub Pages) : aucun nom de personne, aucun mot de passe, jeton ou clé.

## Objectif
Site d'affiliation en anglais qui compare des outils IA (voix, vidéo, réunions, écriture) : https://toolsommelier.com. Revenus par liens affiliés et trafic Google ; newsletter « The Weekly Pairing ».

## État actuel
- Site statique : `build.py` (rendu, LINKS, sitemap, RSS, llms.txt, IndexNow), `content.py` (guides, ARTICLES), `blog.py` (Journal, POSTS). GitHub Pages depuis `main` (racine, `.nojekyll`).
- Pages : 6 guides « best… », comparatifs (Synthesia vs HeyGen, Fireflies vs Otter, tl;dv vs Fireflies, ElevenLabs vs Murf, Fireflies vs Fathom, Jasper vs Rytr, ElevenLabs vs Speechify), Journal quotidien, How we pick, Disclosure, Privacy, Legal.
- Mesure : Umami (site `ad65cc86-b768-4880-a7d9-c9a12f0486d1`, événements `affiliate-click` / `outbound-click`, propriété `tool`) + Google Analytics après consentement (barre cookies, 29/11).
- Search Console et Bing Webmaster vérifiés, sitemap envoyé. Trafic encore très faible (lancement novembre 2026).

## Affiliations
- Actives (LINKS `"aff": True`) : ElevenLabs, Synthesia (`?via=toolsommelier`, Rewardful), Fireflies.ai (`?fpr=toolsommelier`, FirstPromoter), tl;dv (Cello), Rytr (`?via=toolsommelier`, Rewardful, email confirmé le 29/11).
- En attente : InVideo AI (Impact, « In Review »), Speechify (formulaire, réponse par email).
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

## Tâches programmées (Europe/Paris)
| Nom | Rôle |
|---|---|
| Tool Sommelier — article de blog du jour (9 h 41) | Un article du Journal + IndexNow (plus de demande Search Console, sitemap suffit) |
| Tool Sommelier — page comparative (lun/mar/jeu/sam 16 h 43) | Une page « X vs Y » + indexation Google et IndexNow |
| The Tool Sommelier — suivi des nouvelles affiliations (lun/mer/ven 18 h 47) | InVideo, Speechify uniquement (VEED et Jasper retirés du prompt le 30/11) ; intègre les liens acceptés |
| Tool Sommelier — nouveau guide SEO (dim/mer/ven 20 h 17) | Un guide « best… » |
| Tool Sommelier — réponses aux commentaires (21 h 37) | Réponses sur nos posts ; s'arrête tout de suite si les notifications sont vides |
| Tool Sommelier — newsletter « The Weekly Pairing » (jeu 8 h 13) | Édition hebdo via beehiiv (si abonnés) |
| Tool Sommelier — rapport du lundi (9 h 07) | Rapport hebdo dans Drive |
| Tool Sommelier — récap du soir (21 h 53) | Message unique au propriétaire |
| Réseaux sociaux — production hebdo / contrôle quotidien | Toutes marques, dépôt mon-qg |
| Rappel — recandidater au réseau PartnerStack (11/12) | Rappel unique |
Désactivées : « The Tool Sommelier – post du jour », « suivi des validations d'affiliation ».
Économies du 30/11 : 40 → 26 passages/semaine ; toutes les tâches lisent les pages en texte (captures seulement en dernier recours). Le modèle reste Opus : il ne peut être changé que depuis l'app Claude (tâches liées au PC).

## Reste à faire
1. Synthesia : connexion au portail Rewardful impossible ; au 30/11, toujours aucun email de réinitialisation ni de confirmation depuis le 29/11 (seul un fil « Please confirm your email address » du 26/11 existe). Message à hello@getrewardful.com rédigé le 30/11, en attente de validation puis d'envoi par le propriétaire.
2. Umami : se reconnecter avec le compte contact@toolsommelier.com dans le navigateur intégré (il était sur le compte Ateliers W).
3. Emailing des 286 contacts pro : choisir la boîte d'envoi (Zoho gratuit sur domaine secondaire recommandé, ou SMTP ImprovMX).
4. Idées non lancées : obtention de liens (≈20 sites), Meta Ads ciblées audiovisuel/gaming, partage du lien newsletter (WhatsApp, Discord, LinkedIn).

## Problèmes connus
- La tâche comparatif a affirmé à tort que Jasper avait un programme d'affiliation (29/11).
- Le compte rendu Drive « Article du blog » du 28/11 était vide (l'article était bien publié).
- Les tâches qui utilisent le navigateur exigent l'ordinateur allumé avec l'app Claude ouverte.

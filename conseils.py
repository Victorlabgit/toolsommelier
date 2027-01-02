"""Conseils : les articles en français de toolsommelier.com, pour les patrons de petites et moyennes entreprises.

Ligne du 31/12/2026 (décision du propriétaire) : on écrit pour un patron de 1 à 249 salariés qui n'y connaît rien en IA.
Un article = une tâche qui fait perdre du temps (téléphone, devis, relances, comptes rendus, plannings, mails, formation…),
ce qu'un outil peut y faire, ce que ça coûte, comment s'y prendre, et quand garder une personne.
Le plus récent va EN TÊTE de CONSEILS. Puis : python3 build.py

Champs
  slug         adresse : /conseils/<slug> (minuscules, tirets)
  titre        le grand titre, une phrase qu'un patron pourrait dire
  seo          balise title, les mots que les gens tapent d'abord, 60 caractères au plus
  description  120 à 160 caractères
  date         AAAA-MM-JJ
  lecture      minutes de lecture
  teinte       une clé de TEINTES (conseils_site.py), jamais deux fois de suite la même
  gagne        facultatif : ("2,75 h", "la phrase d'exemple") ; seulement une réponse de l'IA du site (toolsommelier.com, « On perd du temps à… »), jamais un chiffre écrit à la main
  bref         la réponse en deux ou trois phrases (HTML)
  corps        HTML. {{outil:Nom}} ou {{outil:Nom|texte}} fait un lien vers l'outil (affilié quand il existe ; noms = clés de LINKS dans build.py)
  faq          liste de (question, réponse), deux à quatre

Règles : phrases courtes, « vous », aucun jargon. Prix et limites lus le jour même sur la page officielle, avec la date dans le texte.
Jamais de test, d'avis, de client ou de chiffre inventé. Pas de décor de vin. Aucun nom de personne.
"""

CONSEILS = [
{
"slug": "relancer-les-factures-impayees",
"titre": "Relancer les impayés me prend trois heures par semaine",
"seo": "Relance facture impayée : passer à la relance automatique",
"description": "Votre logiciel de factures peut relancer vos clients à dates fixes. Les réglages, le prix pour un cas réel, les pièges, et quand appeler soi-même.",
"date": "2027-01-02",
"lecture": 4,
"teinte": "dubbing",
"gagne": ("2 h", "relancer les factures impayées, trois heures par semaine"),
"bref": "<p>Laissez votre logiciel de factures relancer à votre place : un rappel juste avant l'échéance, puis des e-mails à dates fixes tant que rien n'est payé. Gardez pour vous les appels, les clients en désaccord et la lettre de mise en demeure.</p>",
"corps": """
<h2>Ce que fait la relance automatique</h2>
<p>Vous écrivez une fois vos messages et leur calendrier. Ensuite, chaque facture en retard reçoit le bon message au bon moment. {{outil:Pennylane}}, un logiciel de factures et de comptabilité, décrit ainsi le sien sur sa page d'aide :</p>
<ul>
<li>vous choisissez la date du premier e-mail, par exemple deux jours avant l'échéance, puis l'écart entre deux relances ;</li>
<li>la facture est jointe à chaque e-mail ;</li>
<li>les relances s'arrêtent dès que le paiement reçu est rattaché à la facture ;</li>
<li>une étape peut attendre votre accord avant de partir : c'est l'option « Avec validation ».</li>
</ul>
<p>Votre logiciel actuel a peut-être déjà cette fonction : cherchez « relances » dans ses réglages avant de changer quoi que ce soit.</p>

<h2>Un calendrier simple</h2>
<table><thead><tr><th>Quand</th><th>Quoi</th><th>Ton</th></tr></thead><tbody>
<tr><td>2 jours avant l'échéance</td><td>Un rappel, facture jointe</td><td>Aimable</td></tr>
<tr><td>3 jours après</td><td>Première relance</td><td>Simple : « sauf erreur de notre part »</td></tr>
<tr><td>15 jours après</td><td>Deuxième relance</td><td>Ferme, avec les pénalités prévues</td></tr>
<tr><td>30 jours après</td><td>Un appel, par vous</td><td>Direct</td></tr></tbody></table>
<p>Un assistant comme {{outil:ChatGPT}} ou {{outil:Microsoft Copilot|Copilot}} écrit ces trois messages en quelques minutes. Décrivez-lui le ton voulu, sans nom de client : il n'a pas besoin de vos données pour écrire un modèle.</p>

<h2>Le prix pour un cas réel</h2>
<p>Prenons une entreprise où une personne passe trois heures par semaine à relancer. Notre IA estime qu'un outil comme Pennylane peut en rendre deux, soit environ 4 000 € de travail par an. C'est une estimation : tout dépend du nombre de clients qui paient en retard.</p>
<p>Sur la page officielle de Pennylane, lue le 2 janvier 2027, les relances automatiques commencent avec l'offre Essentiel pour les très petites entreprises : 49 € hors taxes par mois, pour deux utilisateurs et jusqu'à 2 400 factures par an, sans engagement. L'offre Basique, à 29 €, ne les comprend pas.</p>
<table><thead><tr><th>Votre cas</th><th>Calcul</th><th>Coût par an, hors taxes</th></tr></thead><tbody>
<tr><td>Vous passez à Pennylane Essentiel</td><td>49 € × 12</td><td>588 €</td></tr>
<tr><td>Vous avez déjà Pennylane Basique</td><td>20 € de plus par mois × 12</td><td>240 €</td></tr></tbody></table>
<p>Dans les deux cas, la dépense reste loin sous les 4 000 € estimés. La page annonce 15 jours d'essai gratuit : servez-vous-en pour compter vos vraies relances.</p>

<h2>Trois vérifications avant d'activer</h2>
<ol>
<li>Chaque client a une adresse e-mail sur sa fiche, celle de sa comptabilité si possible. Sans adresse, rien ne part.</li>
<li>Votre banque est reliée au logiciel, ou quelqu'un y note les paiements reçus. Sinon, un client qui a payé reçoit quand même la relance.</li>
<li>Vos factures portent la date d'échéance et l'indemnité forfaitaire de 40 € pour frais de recouvrement. D'après <a href="https://entreprendre.service-public.gouv.fr/vosdroits/F23211" rel="noopener">service-public.fr</a>, lu le 2 janvier 2027, le délai de paiement doit figurer sur la facture, et entre professionnels cette indemnité s'applique « à chaque facture qui n'a pas été payée dans les délais ».</li>
</ol>
<p>Un piège à connaître : chez Pennylane, un paiement partiel n'est pas déduit, et la relance réclame le montant total. Mettez alors la facture en pause et appelez.</p>

<h2>Quand garder une personne</h2>
<p>Un client conteste le travail, traverse une passe difficile ou vous a prévenu d'un retard : mettez sa facture en pause et prenez le téléphone. Une relance automatique en plein désaccord abîme la relation. Faites de même avec vos plus gros clients.</p>
<p>Si rien ne bouge, la mise en demeure, la lettre qui exige officiellement le paiement, vient de vous : en recommandé avec accusé de réception, en termes clairs. Pour une somme jusqu'à 5 000 €, un commissaire de justice, l'ancien huissier, peut ensuite proposer à votre client une procédure simplifiée, qu'il est libre d'accepter. Les étapes sont décrites sur <a href="https://entreprendre.service-public.gouv.fr/vosdroits/F38586" rel="noopener">service-public.fr</a>.</p>

<h2>Quand ne rien changer</h2>
<p>Vous envoyez dix factures par mois et vos clients paient à l'heure ? Un rappel dans votre agenda suffit. Et si vous changez de logiciel de factures cette année, attendez de l'avoir choisi : la relance automatique sera l'un de vos critères.</p>
""",
"faq": [
 ("Mes clients vont-ils mal le prendre ?", "Pas si le ton reste courtois. Un rappel avant l'échéance ressemble à un service, pas à un reproche. Pour un client avec qui vous discutez d'un problème, mettez la relance en pause."),
 ("Puis-je réclamer les 40 € dans la relance ?", "Entre professionnels, oui. D'après service-public.fr, cette indemnité s'applique à chaque facture payée en retard, et elle doit être prévue dans vos conditions générales de vente. Citez-la dans la deuxième relance, puis décidez de l'exiger ou non."),
],
},
{
"slug": "par-ou-commencer-avec-l-ia",
"titre": "J'ai dix salariés : par où commencer avec l'IA ?",
"seo": "Intégrer l'IA dans une PME : par où commencer",
"description": "Une tâche, trois volontaires, un mois : la méthode pour essayer l'IA à dix salariés, ce que ça coûte avec le calcul, et quand ne rien changer.",
"date": "2027-01-01",
"lecture": 4,
"teinte": "marque",
"gagne": ("15 h", "écrire les mails aux clients, dix salariés, une demi-heure par jour chacun"),
"bref": "<p>Commencez par une tâche, pas par un outil : celle qui revient chaque semaine et prend du temps à plusieurs personnes. Essayez-la un mois avec deux ou trois volontaires, mesurez le temps gagné, puis décidez.</p>",
"corps": """
<h2>Par quelle tâche commencer</h2>
<p>Pendant une semaine, demandez à chacun de noter ce qui lui prend du temps et revient souvent. Dans cette liste, gardez la tâche qui coche trois cases :</p>
<ul>
<li>elle revient toutes les semaines ;</li>
<li>elle occupe plusieurs personnes, ou une personne plusieurs heures ;</li>
<li>une erreur se voit avant de coûter quelque chose : un brouillon de mail se relit avant l'envoi.</li>
</ul>
<p>Écrire des mails, faire le <a href="/conseils/compte-rendu-de-reunion-automatique">compte rendu d'une réunion</a> ou ne plus <a href="/conseils/ne-plus-recopier-les-devis">recopier les devis</a> sont de bons départs.</p>

<h2>Essayer petit, en cinq étapes</h2>
<ol>
<li>Choisissez une seule tâche, et deux ou trois volontaires : ceux qui la font le plus.</li>
<li>Avant tout outil, notez le temps qu'elle leur prend en une semaine.</li>
<li>Écrivez la règle de décision avant de commencer : on garde si le temps baisse et que la qualité ne baisse pas.</li>
<li>Essayez quatre semaines, avec un point de quinze minutes chaque vendredi : ce qui a marché, ce qui a raté.</li>
<li>À la fin, vous élargissez, vous changez d'outil ou vous arrêtez. Les trois sont de bonnes réponses.</li>
</ol>
<p>Pendant l'essai, retirez des textes les noms et coordonnées des clients et des salariés : un prochain conseil dira ce qu'on peut confier à une IA.</p>

<h2>Ce que ça coûte pour dix personnes</h2>
<p>Regardez d'abord ce que vous payez déjà. Si vous avez Microsoft 365, {{outil:Microsoft Copilot|Copilot Chat}} est « inclus sans frais supplémentaires avec les abonnements Microsoft 365 éligibles ». Si vous avez {{outil:Google Workspace}}, l'assistant Gemini est compris dans Gmail dès la première offre. Nous avons lu ces deux pages officielles le 1er janvier 2027.</p>
<p>Sinon, prenons dix salariés qui écrivent chacun des mails aux clients une demi-heure par jour : 25 heures par semaine en tout. Notre IA estime qu'un assistant comme ChatGPT peut en rendre 15, soit environ 30 200 € de travail par an. C'est une estimation : votre essai donnera le vrai chiffre.</p>
<p>Sur sa page officielle, lue le 1er janvier 2027, {{outil:ChatGPT|ChatGPT Business}}, la version pour les entreprises, coûte 20 $ par personne et par mois en payant à l'année, 25 $ en payant au mois.</p>
<table><thead><tr><th>Étape</th><th>Calcul</th><th>Coût</th></tr></thead><tbody>
<tr><td>L'essai : 3 personnes, 1 mois, payé au mois</td><td>3 × 25 $</td><td>75 $</td></tr>
<tr><td>Toute l'équipe pendant un an, payé au mois</td><td>10 × 25 $ × 12</td><td>3 000 $</td></tr>
<tr><td>Toute l'équipe pendant un an, payé à l'année</td><td>10 × 20 $ × 12</td><td>2 400 $</td></tr></tbody></table>
<p>Si votre essai confirme ne serait-ce que le tiers de ce gain, dix places coûtent bien moins que le temps rendu. Lequel choisir entre ChatGPT, Claude, Copilot et Mistral : ce sera le sujet d'un prochain conseil.</p>

<h2>Quand ne rien changer</h2>
<p>Si la tâche prend moins d'une heure par semaine à toute l'équipe, gardez vos habitudes : l'installation vous coûtera plus que le gain. Attendez aussi si personne ne fait la tâche deux fois de la même façon. Écrivez d'abord la bonne façon, sinon l'outil copiera le désordre.</p>
<p>Et gardez une personne pour tout ce qui engage l'entreprise : un prix, un délai, une réponse à un client mécontent, une décision sur un salarié. L'IA écrit le brouillon, quelqu'un relit et signe.</p>
""",
"faq": [
 ("Faut-il un informaticien ?", "Non. Un assistant comme ChatGPT s'utilise dans le navigateur ou sur le téléphone, comme une messagerie. Vous créez l'espace de l'entreprise, puis vous y invitez les volontaires."),
 ("Un salarié utilise déjà ChatGPT de son côté : que faire ?", "Demandez-lui de vous montrer ce qu'il en fait : ce sera sans doute votre premier volontaire. Faites-le ensuite passer sur l'espace de l'entreprise, où, d'après la page officielle, les données ne servent pas par défaut à entraîner les modèles d'OpenAI."),
 ("Et si l'essai ne donne rien ?", "Vous aurez payé un mois pour trois personnes, et vous saurez que cette tâche ne s'y prête pas. Passez à la deuxième de votre liste, ou arrêtez là : c'est aussi une réponse."),
],
},
{
"slug": "repondre-au-telephone-avec-une-ia",
"titre": "Et si une IA répondait au téléphone à votre place ?",
"seo": "Répondre au téléphone avec une IA : le guide pour PME",
"description": "Une IA peut décrocher, renseigner vos clients et prendre un rendez-vous. Ce qu'elle fait, son prix pour dix appels par jour, et quand garder une personne.",
"date": "2026-12-31",
"lecture": 4,
"teinte": "reception",
"gagne": ("2,75 h", "dix appels par jour pour les mêmes questions, cinq minutes à chaque fois"),
"bref": "<p>Oui, pour les appels simples : vos horaires, vos prix, un rendez-vous, où en est mon dossier. Pour une réclamation ou un gros devis, gardez une personne.</p>",
"corps": """
<h2>Ce que l'IA sait faire au téléphone</h2>
<p>{{outil:ElevenLabs|Reception}} est le standard par IA d'ElevenLabs. Nous avons lu sa page officielle le 31 décembre 2026. Elle annonce que l'IA peut :</p>
<ul>
<li>décrocher à toute heure, le week-end aussi ;</li>
<li>répondre avec les informations de votre site : services, horaires, prix ;</li>
<li>prendre un rendez-vous selon vos disponibilités ;</li>
<li>noter un message et signaler une urgence ;</li>
<li>passer l'appel à la bonne personne, selon des règles que vous écrivez avec vos mots.</li>
</ul>
<p>Vous choisissez quand elle intervient : à chaque appel, ou seulement si personne n'a décroché. Pour commencer, prenez la deuxième option.</p>

<h2>Le prix pour dix appels par jour</h2>
<p>Ces outils se paient à la minute, alors faites le compte avant de choisir. Dix appels de cinq minutes, 22 jours par mois, font 1 100 minutes.</p>
<table><thead><tr><th>Offre</th><th>Minutes comprises</th><th>Prix par mois</th></tr></thead><tbody>
<tr><td>Basic</td><td>75</td><td>29 $</td></tr>
<tr><td>Plus</td><td>275</td><td>79 $</td></tr>
<tr><td>Premium</td><td>1 000</td><td>199 $</td></tr></tbody></table>
<p>Une minute en plus coûte 0,40 $. Si l'IA prend tous vos appels, l'offre Premium revient à 239 $ par mois. Si elle en prend la moitié, l'offre Plus revient à 189 $. La page annonce 14 jours d'essai gratuit : servez-vous-en pour mesurer vos vraies minutes.</p>

<h2>Ce que vous y gagnez</h2>
<p>Dix appels de cinq minutes prennent un peu plus de quatre heures par semaine. Notre IA estime qu'un tel standard peut en rendre 2,75, soit environ 5 500 € de travail par an. C'est une estimation : elle suppose que vos clients posent souvent les mêmes questions.</p>

<h2>L'installer sans se tromper</h2>
<ol>
<li>Pendant une semaine, notez la question de chaque appel. Les dix plus fréquentes suffisent.</li>
<li>Vérifiez que votre site y répond. L'outil lit vos pages : une erreur chez vous devient une erreur au téléphone.</li>
<li>Gardez votre numéro et renvoyez les appels depuis les réglages de votre opérateur. Le numéro fourni est américain, et la page prévient qu'il y a une étape de plus hors des États-Unis.</li>
<li>Commencez par les appels manqués. Élargissez quand vous êtes rassuré.</li>
<li>Appelez-vous. Posez une question piège, demandez à parler à quelqu'un, raccrochez au milieu.</li>
</ol>

<h2>Quand garder une personne</h2>
<p>Un client mécontent, un devis important, une urgence : l'IA doit passer la main tout de suite. Écrivez cette règle avant toutes les autres. Dites aussi dès le début de l'appel que c'est une IA qui répond : le règlement européen sur l'IA demande que les gens en soient informés.</p>
""",
"faq": [
 ("Faut-il changer de numéro ?", "Non. Vous gardez le vôtre et vous renvoyez les appels vers l'outil, depuis les réglages de votre opérateur."),
 ("Mes clients vont-ils raccrocher ?", "Certains, sans doute. Laissez-leur toujours le choix de parler à quelqu'un, et regardez pendant l'essai combien d'appels finissent sans réponse."),
],
},
{
"slug": "compte-rendu-de-reunion-automatique",
"titre": "Et si personne n'écrivait plus les comptes rendus ?",
"seo": "Compte rendu de réunion automatique : 3 outils comparés",
"description": "Fathom, tl;dv et Fireflies écrivent le compte rendu pendant la visio. Ce que chaque version gratuite comprend vraiment, et laquelle prendre à quelques-uns.",
"date": "2026-12-31",
"lecture": 4,
"teinte": "fathom",
"gagne": ("2 h", "six réunions en visio par semaine, une demi-heure à écrire après chacune"),
"bref": "<p>Un outil rejoint la visio, écoute, puis vous envoie le résumé. Pour commencer sans payer, Fathom est le plus généreux. Il ne vous reste qu'à relire.</p>",
"corps": """
<h2>Comment ça marche</h2>
<p>Vous reliez l'outil à votre agenda. Il entre dans la réunion Zoom, Google Meet ou Teams comme un participant de plus, il enregistre et il écrit tout ce qui se dit. À la fin, vous recevez un résumé et le texte complet, où l'on peut chercher un mot.</p>

<h2>Ce que les versions gratuites comprennent</h2>
<p>Toutes s'appellent « gratuites », mais elles ne donnent pas la même chose. Voici ce qu'affichent les pages officielles, lues entre le 24 et le 31 décembre 2026.</p>
<table><thead><tr><th>Outil</th><th>Gratuit</th><th>Payant à partir de</th></tr></thead><tbody>
<tr><td>{{outil:Fathom}}</td><td>Enregistrements et textes illimités, résumé simple. Le résumé avancé et la liste des actions sont payants.</td><td>20 $ par mois et par personne</td></tr>
<tr><td>{{outil:tl;dv}}</td><td>Le résumé de 10 réunions, 40 enregistrements par semaine, données gardées trois mois au plus.</td><td>29 € par mois et par personne</td></tr>
<tr><td>{{outil:Fireflies.ai}}</td><td>3 réunions par défaut pour un compte ouvert depuis le 1er septembre 2026.</td><td>18 $ par mois et par personne</td></tr></tbody></table>
<p>Les prix sont ceux d'un paiement au mois. Les trois outils comprennent le français.</p>

<h2>Lequel prendre</h2>
<ul>
<li><b>Vous voulez essayer cette semaine :</b> Fathom. Rien à payer, pas de compteur.</li>
<li><b>Vous vous réunissez aussi en salle ou sur un chantier :</b> tl;dv. Sa page annonce les enregistrements illimités depuis le téléphone.</li>
<li><b>Vos échanges passent d'une langue à l'autre :</b> Fireflies, dont l'offre Business gère plusieurs langues dans la même réunion.</li>
</ul>

<h2>Trois règles avant d'enregistrer</h2>
<ol>
<li>Prévenez tout le monde au début, et arrêtez si quelqu'un refuse.</li>
<li>Relisez avant d'envoyer. L'IA se trompe sur les noms propres, les chiffres et les sous-entendus.</li>
<li>Réglez qui reçoit le résumé. Certains outils l'envoient à tous les invités, clients compris.</li>
</ol>

<h2>Quand écrire vous-même</h2>
<p>Un entretien avec un salarié, une négociation, un sujet de santé : n'enregistrez pas. Trois lignes de votre main valent mieux qu'un texte complet que vous ne maîtrisez plus.</p>
""",
"faq": [
 ("Faut-il installer quelque chose sur chaque ordinateur ?", "Non. Une seule personne relie l'outil à son agenda, et il rejoint les réunions tout seul."),
 ("Peut-on enregistrer sans le dire ?", "Non. Prévenez toujours les participants, à l'oral et dans l'invitation. C'est leur voix et ce sont leurs données."),
],
},
{
"slug": "ne-plus-recopier-les-devis",
"titre": "Arrêtez de recopier vos devis dans Excel",
"seo": "Ne plus recopier ses devis dans Excel : la méthode",
"description": "Un devis signé peut remplir votre tableau et préparer la facture tout seul. Les étapes avec Make, le piège de la version gratuite, et quand ne rien changer.",
"date": "2026-12-31",
"lecture": 4,
"teinte": "make",
"gagne": ("3,5 h", "les devis signés recopiés dans Excel puis dans le logiciel de factures, une heure par jour"),
"bref": "<p>Le client signe, une ligne s'ajoute dans votre tableau et la facture se prépare. Un outil comme Make fait le lien entre vos logiciels, sans une ligne de code.</p>",
"corps": """
<h2>Ce qui se passe quand c'est automatique</h2>
<p>Votre logiciel de devis prévient {{outil:Make}} qu'un devis vient d'être signé. Make ajoute la ligne dans Excel ou Google Sheets, crée la facture en brouillon et vous envoie un message. Personne n'a rien retapé, donc personne ne s'est trompé d'un zéro.</p>

<h2>Cinq étapes</h2>
<ol>
<li>Cherchez le nom de votre logiciel de devis dans la liste des applications de Make. S'il n'y est pas, regardez chez {{outil:Zapier}}.</li>
<li>Écrivez sur une feuille ce qui va où : le nom du client dans la colonne A, le montant dans la colonne D.</li>
<li>Construisez le lien avec un seul devis, un faux.</li>
<li>Pendant une semaine, laissez tourner et continuez à recopier. Comparez les deux tableaux chaque soir.</li>
<li>Quand ils disent la même chose cinq jours de suite, arrêtez de recopier.</li>
</ol>

<h2>Le piège de la version gratuite</h2>
<p>La page officielle de Make, lue le 31 décembre 2026, annonce 1 000 crédits gratuits par mois, avec deux automatisations actives. Chaque action coûte un crédit. Chaque vérification aussi, même quand il n'y a rien de nouveau.</p>
<table><thead><tr><th>Réglage</th><th>Crédits par mois, sans un seul devis</th></tr></thead><tbody>
<tr><td>Vérifier tous les quarts d'heure</td><td>2 880 : le gratuit ne suffit pas</td></tr>
<tr><td>Vérifier toutes les heures</td><td>720</td></tr>
<tr><td>Être prévenu à chaque signature</td><td>0</td></tr></tbody></table>
<p>Choisissez donc le déclenchement instantané si votre logiciel le propose. Avec trois actions derrière, un devis coûte alors quatre crédits : le gratuit couvre environ 250 devis par mois. Au-delà, la première offre payante est affichée à 12 $ par mois.</p>

<h2>Ce que vous y gagnez</h2>
<p>Pour une heure de recopie par jour, notre IA estime le gain à 3,5 heures par semaine, soit environ 7 000 € de travail par an. Le reste du temps sert à vérifier et à traiter les cas à part.</p>

<h2>Quand ne rien changer</h2>
<p>Vous faites trois devis par semaine ? Recopiez-les, ce sera plus rapide que d'installer quoi que ce soit. Vous changez de logiciel cette année ? Attendez de l'avoir choisi. Et si chaque devis a une forme différente, commencez par faire un modèle.</p>
""",
"faq": [
 ("Faut-il savoir programmer ?", "Non. On relie des cases à l'écran. Comptez une demi-journée la première fois, et gardez une feuille qui explique ce que fait chaque étape."),
 ("Et si l'automatisation tombe en panne ?", "Make garde l'historique de chaque passage et signale les erreurs. Vérifiez votre tableau une fois par semaine, comme vous vérifiez votre banque."),
],
},
]

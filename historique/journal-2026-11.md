# Journal des interventions — archive de novembre 2026

Entrées anciennes déplacées depuis `JOURNAL_INTERVENTIONS.md` le 28 novembre 2026 (texte inchangé, même ordre : les plus récentes en tête). Le journal courant ne garde que les 15 dernières entrées.

## 2026-11-30 — Claude — Audit d'interface : corrections de la page de présentation (dégel ponctuel)

- **Demande / Autorisation** : Franck, 22 h 08 : « Fais un dégel ponctuel et corrige » (après l'audit d'interface de la page, rendu réel à 1920, 1366, iPad et téléphone).
- **Contrôle préalable** : `main` à `e352969`, site gelé ; branche `claude/audit-interface-site` créée depuis `origin/main`.
- **Réalisation** : `vitrine/page.css` seul (aucun changement de texte ni de structure) : pied de page en `--doux` (contraste 3,3:1 → 5,6:1) ; boutons pause des vidéos, bouton de l'ouverture, boutons, onglets des tableaux, lien « Glacis » de la barre, liens du pied de page et adresses de contact portés à 44 px ; bloc « Windows 10 ou 11… » de la carte d'installation sur papier opaque (les lignes Seyès ne le traversent plus) ; pas estompés de « La journée » de 28 % à 50 % d'opacité.
- **Validation** : `python -m unittest discover -s outils/tests` : 62 tests, OK ; captures à 390 et 1366 px relues ; aucun débordement horizontal ; contrôle de contraste et de zones tactiles refait.
- **Livraison / état** : `SITE-GELE.md` retiré dans les envois `4ed4b6a` et `50e0787` sur `main` ; action 46514062872 réussie (le premier envoi, arrêté par le test de longueur du journal, n'a rien mis en ligne) ; site regelé aussitôt.

## 2026-11-29 — Claude — Lisible par un débutant (groupe A) : vocabulaire du site et rangement du journal — branche `claude/vocabulaire-site`

- **Demande / Autorisation** : Franck, 20 h 36 : « Fais le lot a » (lots D1, D2 et D5 du plan « lisible par un débutant », `docs/LISIBILITE_DEBUTANT.md` du dépôt source ; le lot D1 prévoit un vocabulaire partagé avec le site, le lot D2 le cliquet du journal). Aucune réunion dans `main`, aucun dégel.
- **Contrôle préalable** : branche créée depuis `origin/main` (`b39bf6d`) ; site gelé.
- **Périmètre / chevauchements** : `DOCUMENTATION.md` (§ 7 nouveau, renvoi dans l'en-tête, ligne de l'outil au tableau du § 1), `outils/ranger-journal.py` (nouveau, même outil que dans le dépôt source), `outils/tests/test_documentation.py` (test du journal à 15 entrées), ce journal et `historique/journal-2026-11.md`. Aucun fichier servi.
- **Réalisation** : § 7 « Vocabulaire » (14 mots du site : action, déploiement, wrangler, secret, signature, fiche, empreinte, canal, coquille, gel et dégel, référence du site, captures, cliquet, avance rapide), les mots de Git renvoyés au glossaire du dépôt source ; journal rangé par l'outil (15 entrées gardées).
- **Validation** : `python -m unittest discover -s outils/tests` : 62 tests (61 avant), OK ; `black --check outils` ; `outils/verifier-documentation.py` : 163 chemins cités, 0 introuvable ; `outils/reference-site.py` (rien de servi ne change).
- **Livraison / état** : branche poussée, puis **réunie dans `main` par avance rapide, sans dégel** (Franck, 21 h 15 : « Réunis puis lot B ») ; rien n'est mis en ligne (site gelé).

## 2026-11-29 — Claude — Lot B : toutes les couleurs de `page.css` ramenées aux variables — branche `claude/couleurs-page`

- **Demande / Autorisation** : Franck, 29 novembre 2026, 10 h 57 : « Réunis et fais le lot B ». Le lot A est réuni dans `main` (avance rapide, 4d043f2, sans dégel) ; le lot B n'est pas réuni : la branche est seulement poussée.
- **Contrôle préalable** : branche `claude/couleurs-page` créée depuis `origin/main` (4d043f2) ; site gelé. Action du lot A relue : `forme` réussie, jobs « Application Windows » arrêtés à « Site gelé ? », `publier` ignoré, comme prévu.
- **Périmètre / chevauchements** : `vitrine/page.css`, `outils/tests/test_page.py`, `outils/references/site.json`, `DOCUMENTATION.md`, `AUDIT_LISIBILITE.md`, journal. Aucun autre fichier servi.
- **Réalisation** : les 52 couleurs écrites en dur hors de `:root` (38 différentes) sont remplacées valeur pour valeur par 24 variables ajoutées à `:root` : blanc, noir, crème, givre, brume et gris d'appoint (en composantes `--…-rvb` quand une transparence en a besoin), quelques bleus, et les huit gris du cadre d'écran (`--alu-1` à `--alu-8`). Aucune couleur n'a changé de valeur. Plafonds du test abaissés à 0 (couleurs et couleurs différentes) ; un `!important` reste permis.
- **Validation** : captures de la page à trois largeurs avant et après (`outils/captures-page.py`) : 54 images comparées, toutes identiques (au bruit près) ; `prettier --check` sur `page.css` et `page.js` ; `black --check outils` ; 61 tests ; `reference-site.py` : seul `page.css` différait, référence réécrite puis « 63 fichiers identiques » ; `verifier-documentation.py` repassé. Plus aucune couleur écrite avec des chiffres hors de `:root` (recomptée avec la règle du test).
- **Livraison / état** : branche poussée, non réunie dans `main`. Visible en ligne au prochain dégel seulement (la feuille servie change, pas le rendu).

## 2026-11-29 — Claude — Lot A : « bêta » sur le site, `chiffres.py` découpé, restes retirés — branche `claude/menage-site`

- **Demande / Autorisation** : Franck, 29 novembre 2026, 10 h 39 : « Fais le A » (lot A de la réévaluation du dépôt). Pas de demande de réunion ni de publication : poussé sur la branche seulement.
- **Contrôle préalable** : branche `claude/menage-site` créée depuis `origin/main` (b00ac87) ; site gelé ; état propre.
- **Périmètre / chevauchements** : `outils/regles.py`, `outils/chiffres.py`, `outils/fabriquer-appli.py`, `outils/signer.py`, tests, `vitrine/page.js`, `index.html` (un repère de chiffres), `.github/workflows/` (les deux), `SITE-GELE.md`, journal, documentation, audit. Rien de déposé par un autre dépôt.
- **Réalisation** : (1) **« essai » devient « bêta »** comme dans Glacis depuis le 28 novembre : `version_courte` (« 6.0 · bêta 30 »), `page.js`, pastille « Version bêta » écrite par `chiffres.py`, repère de la page, documentation ; les noms techniques (`essai`, `appli/essai/`) ne changent pas. (2) **`chiffres.py` découpé** : la plus longue fonction passe de 65 à 28 lignes ; 12 tests de plus. (3) **Action** : le Python écrit dans l'étape « Ranger et contrôler » est devenu `fabriquer-appli.py --controler` (3 tests) ; la liste d'anciennes branches de l'action de nettoyage, entièrement périmée, est retirée. (4) **`.nojekyll`** (reste de GitHub Pages) n'est plus fabriqué. (5) **404** : `test_page.py` vérifie que sa palette reste celle de `page.css` et qu'elle ne gagne pas de couleur. (6) Titre du journal et en-tête de `SITE-GELE.md` mis à jour.
- **Non fait, exprès** : la date du `sitemap.xml` (22 novembre) : à écrire au jour du dégel, pas avant.
- **Validation** : `chiffres.py` ancien et nouveau lancés sur une copie du site avec un faux installateur : page écrite **identique à l'octet près** ; 61 tests ; la palette de la 404 est mise en échec à la main (un bleu changé, un papier changé, une couleur ajoutée : trois échecs au bon endroit) ; script de l'action de nettoyage lancé en mode « non » (liste seulement) ; `reference-site.py` : seuls écarts, `index.html` (un repère), `page.js` (deux textes) et `.nojekyll` retiré, puis nouvelle référence écrite et deux constructions identiques ; `black`, `prettier --check`, `actionlint`, `pyflakes`, `verifier-documentation.py` (160 chemins). Non fait : captures de la page (aucun rendu ne change tant que la bêta est en ligne, le texte du lien vient de `latest.json`) ; le lien « Télécharger … bêta » n'a pas été vu dans un navigateur.
- **Livraison / état** : poussé sur `claude/menage-site` seulement ; `main` inchangé (b00ac87) ; rien publié. Le texte « bêta » ne sera visible sur glacis-classe.fr qu'au prochain dégel.

## 2026-11-29 — Claude — Lot S5 bis : `prettier --check` et plafond des couleurs posés, S5 réuni dans `main` (sans dégel)

- **Demande / Autorisation** : Franck, 29 novembre 2026, 10 h 03 : « Pose les contrôles manquants, et réunis ». Pas de dégel demandé ni utilisé : aucun fichier servi ne change ; l'envoi sur `main` s'arrête au contrôle « Site gelé ? » de l'action, comme pour S2.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` à 611c092 (S5), `main` à 9783a64 (ancêtre) ; site gelé ; état propre.
- **Périmètre / chevauchements** : `outils/prettier/` (nouveau), `outils/tests/test_page.py` (nouveau), `.github/workflows/publier.yml` (travail `forme`), `.gitignore`, `DOCUMENTATION.md`, `AUDIT_LISIBILITE.md`, journal. Aucun fichier servi par le site ni déposé par un autre dépôt.
- **Réalisation** : (1) `prettier --check vitrine/page.css vitrine/page.js` dans le travail `forme` : Prettier 3.10.1 installé par `npm ci --ignore-scripts` depuis `outils/prettier/package-lock.json` (empreinte du paquet fixée), même Node 24 et même action `setup-node` (désignée par son commit) que le reste de l'action. (2) `outils/tests/test_page.py` : plafond des couleurs écrites en dur hors de `:root` dans `page.css` (52, dont 38 différentes), un `!important`, aucune couleur dans `page.js` ; il demande d'abaisser le plafond quand le compte baisse. Les tests passent de 41 à 45.
- **Correction du bilan** : mon entrée précédente et le § 9 de l'audit comptaient les transparences `rgba(var(--…))` comme des couleurs en dur (« 100 → 100 ») ; recompté avec les mêmes règles avant (`d8dd5de`) et après : **81 → 52** couleurs en dur hors `:root`, 58 → 38 différentes, 28 transparences par variable (0 avant). § 9 corrigé.
- **Validation** : 45 tests ; le plafond est mis en échec à la main (couleur ajoutée : échec ; couleur retirée : échec « abaisser le plafond » ; `!important` ajouté : échec ; `rgba(var(--…))` ajouté : permis) ; `black --check outils` (23 fichiers) ; `prettier --check` avec le paquet de `outils/prettier/` (conforme) ; `actionlint` ; `verifier-documentation.py` ; `reference-site.py` (64 fichiers identiques). Non fait : `chiffres.py` n'est pas touché (ses fonctions `compter` et `main` restent longues, § 9.2).
- **Livraison / état** : réuni dans `main` par avance rapide (S5 et S5 bis, 9783a64 → 1f3ea77), sans dégel ; action 46245726472 : travail `forme` réussi (black, **Prettier pour la première fois**, 45 tests), « Application Windows » arrêtée à « Site gelé ? », `publier` non lancé ; rien de nouveau en ligne, site toujours gelé.

## 2026-11-29 — Claude — Lot S5 : bilan de l'audit de lisibilité — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck, 29 novembre 2026, 9 h 28 : « Fais s5 ». Pas de demande de publication : poussé sur la branche seulement, rien sur `main`, aucun dégel.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` = `main` (9783a64) ; site gelé (`SITE-GELE.md` présent) ; état propre.
- **Périmètre / chevauchements** : `AUDIT_LISIBILITE.md` (§ 9 ajouté, en-tête et état des lots à jour), journal et archive (la plus ancienne entrée, du 21 novembre, passe dans `historique/journal-2026-11.md` : 15 entrées). Aucun fichier servi par le site ni déposé par un autre dépôt.
- **Réalisation** : mesures finales avec les mêmes scripts jetables que l'audit, repassés aussi sur `d8dd5de` pour comparer ligne à ligne ; tableau avant/après des 12 critères, reste à faire, déroulé réel des lots. **Constats nouveaux** : `prettier --check` et le compte des couleurs en dur, prévus au § 6, ne sont pas dans l'action (la page peut redevenir illisible sans alerte) ; couleurs de la feuille : voir la correction de l'entrée suivante (comptage erroné dans cette entrée : « 100 → 100 ») ; `chiffres.py` : `compter` (60 lignes) et `main` (65) sont les plus longues fonctions des scripts ; deux chiffres du § 3 (270 couleurs, 125 différentes) venaient d'un comptage plus large et sont remplacés par un recomptage.
- **Validation** : 41 tests réussis (0,02 s), `black --check outils` (22 fichiers conformes), Prettier 3.10.1 sur `page.css` et `page.js` (conformes), `reference-site.py` (64 fichiers identiques), `verifier-documentation.py` (157 chemins, 0 introuvable). Non faits : captures de la page (inutiles, rien de servi ne change) ; critère 10 non chronométré par une personne extérieure (lu par moi seulement).
- **Livraison / état** : poussé sur `claude/audit-lisibilite-site` ; `main` inchangé (9783a64) ; rien publié.

## 2026-11-29 — Claude — Corrections après S3 et publication de S3 (dégel ponctuel)

- **Demande / Autorisation** : Franck, 29 novembre 2026, 9 h 22 : « Fais les corrections nécessaires et publie ». Les corrections changent ce que la page affiche (section « les applis ») et ne valent qu'au déploiement : dégel ponctuel, comme pour S4.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` à 97f4ab4 (S3) ; `main` à 98b1520, ancêtre de la branche ; site gelé.
- **Réalisation** : `outils/chiffres.py` lit outils, rituels et applis dans `window.Glacis` par la page ouverte dans Chrome (depuis le lot 13 du dépôt source, ces noms n'étaient plus lisibles : nombres figés et section « les applis » cachée, sans avertissement), avec lecture du texte de la page en secours et un avertissement si outils ou rituels manquent ; commentaire de `_headers` à jour (`PAGES` dans `outils/regles.py`) ; `outils/tests/test_chiffres.py` (4 tests) ; `outils/verifier-documentation.py` admet l'absence de `SITE-GELE.md` pendant un dégel.
- **Incidents** : (1) le premier envoi du dégel (6f80499, action 46242473604) a été **arrêté par les nouveaux tests avant toute signature** : le contrôle des chemins cités refusait `SITE-GELE.md` absent ; rien n'a été mis en ligne. (2) Ma première correction (5d25ed0, action 46242550271) a été envoyée alors que les tests échouaient encore : leur code de retour était masqué par un `| tail` dans la commande ; même arrêt, rien en ligne. Corrigé en 9570c70, tests vérifiés avec et sans `SITE-GELE.md`, commande avec `set -o pipefail`.
- **Validation** : avant l'envoi : `chiffres.py` sur une copie du site (« applis = 2, outils = 17, rituels = 6 » : Échecs, Labo des signes, déjà dans la page d'essai 6.0.0-beta.30), section relue en image sur ordinateur et téléphone, 41 tests, `captures-page.py --politique`, `reference-site.py` (seul `_headers` change, nouvelle référence écrite). Action 46242573402 réussie : 41 tests, `versions.json` signé (essai 6.0.0-beta.30), installateur signé et vérifié, « chiffres : … applis = 2 », « Deployment complete ».
- **Livraison / état** : publié sur glacis-classe.fr ; site regelé aussitôt (ligne dans `SITE-GELE.md`) ; `main` = `claude/audit-lisibilite-site`.

## 2026-11-28 — Claude — Lot S3 : scripts lisibles, films de nouveau possibles, tests rapides — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck, 23 h 13 : « Vas y » (lot S3). Pas de demande de publication : poussé sur la branche seulement.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` = `main` (98b1520) ; site gelé ; état propre.
- **Périmètre / chevauchements** : scripts de `outils/` et `outils/vitrine/`, workflow `publier.yml` (étapes de tests), documentation. Aucun fichier servi par le site ni déposé par un autre dépôt ; le commentaire de `_headers` qui cite encore `outils/signer.py` pour `PAGES` est laissé (le changer modifierait `_site`) : à corriger au prochain dégel.
- **Réalisation** : `outils/regles.py`, règles partagées écrites une fois (ordre des versions, numéros à trois nombres et courts, dossiers de l'application par canal, liste `PAGES`, lecture de `_headers`), employées par `signer.py`, `signer-appli.py`, `fabriquer-appli.py`, `chiffres.py`, `captures-page.py` (qui ne relit plus `signer.py` par expression régulière) ; `filmer.py` découpé en `film.py` (moteur, `self`, une instruction par ligne, calculs purs `duree_du_pas`, `lissage`, `cadre_autour`, `commande_ffmpeg`), `scenarios.py` (les quinze scénarios, `hasard_fixe`) et `filmer.py` (lancement, `--liste`, noms inconnus refusés) ; `captures.py`, `ranger.py` et `boucles.py` réécrits avec `main()`, imports explicites, `Boucle` nommée ; une description pour chaque fonction de `outils/` (aucune ne manque) ; `outils/tests/` : 37 tests sans réseau ni navigateur, lancés par le travail `forme` et par `publier` avant la signature (un échec arrête tout). **Les films étaient impossibles** depuis la restructuration de Glacis (lot 13 du dépôt source : les modules ne sont plus visibles que par `window.Glacis`, et `Navigation` désignait l'objet du navigateur) : `outils/vitrine/vitrine.js`, repris de `tests/vitrine.js` du dépôt source, est injecté dans chaque page filmée ou capturée.
- **Validation** : `reference-site.py` : 64 fichiers identiques (Python 3.13, et Python 3.12 comme l'action) ; tests : 37 réussis sous Python 3.12 avec les seuls paquets de `outils/exigences.txt` ; `black --check`, `pyflakes`, `actionlint`, `verifier-documentation.py` (157 chemins, 0 introuvable). Films : les quinze passent en brouillon avec l'ancien code corrigé du seul accès aux modules et avec le nouveau. Deux tournages du même code diffèrent déjà à l'image (une bulle du tutoriel placée à un moment différent) : l'identité est donc prouvée sur les **ordres donnés au navigateur** (mouvements de souris, pas d'horloge, codes évalués, images prises), relevés pour l'ancien et le nouveau moteur : identiques pour 13 films ; pour `assistant` et `balancenb`, seuls quelques mouvements diffèrent, d'au plus un quart de pixel, parce que la page a renvoyé une position à peine différente. `captures.py` : mêmes ordres, `icones.json` identique ; `ranger.py` (complet et partiel) et `boucles.py` sur les mêmes entrées : `vitrine/` et tuiles identiques ; `fabriquer-appli.py --plan` (même clé de cache) et `--preparer` (`construction/` identique) ; `chiffres.py` : même page écrite. Non couvert : `signer-appli.py` en vrai (outil Tauri absent ici ; sa vérification des signatures est couverte par 8 tests avec des signatures fabriquées).
- **Constat, non corrigé** : `chiffres.py` ne retrouve plus outils, rituels ni applis dans la page (même cause, lot 13 : `OUTILS`, `RITUELS` et `const APPLIS_INTEGREES` ne sont plus visibles) ; les valeurs déjà écrites restent (17 outils, 6 rituels), sans avertissement. À corriger en lisant `window.Glacis`, sur décision de Franck.
- **Livraison / état** : poussé sur `claude/audit-lisibilite-site` seulement ; `main` inchangé (98b1520) ; rien publié.

## 2026-11-28 — Claude — Lot S2 : mise en forme des scripts et vérification dans l'action (publié sans dégel)

- **Demande / Autorisation** : Franck, 22 h 42 : « Publie S2 ». Le lot ne change rien de ce que sert le site : pas de dégel demandé ni utilisé ; l'envoi sur `main` s'arrête au contrôle « Site gelé ? » de l'action, comme les envois de journal précédents.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` = `main` (b9accc4) ; site gelé ; état du dépôt propre.
- **Périmètre / chevauchements** : les 12 scripts Python de `outils/` (9 reformatés, 3 déjà conformes), `pyproject.toml`, `outils/exigences-forme.txt`, `.git-blame-ignore-revs`, workflow `publier.yml` (nouveau travail `forme`), documentation. Aucun fichier servi par le site ni déposé par un autre dépôt.
- **Réalisation** : `black` 26.5.1, 120 colonnes, Python 3.12, en un commit de mise en forme seule (1e047f0), noté dans `.git-blame-ignore-revs` ; travail `forme` de l'action (`black --check outils`, paquets à versions et empreintes fixées), indépendant : il ne bloque pas la publication.
- **Validation** : empreinte de l'arbre syntaxique de chaque script comparée avant et après (docstrings normalisées) : aucun des 12 scripts ne change de sens ; tous compilent sous la syntaxe de Python 3.12 ; `reference-site.py` : 64 fichiers identiques ; `chiffres.py --montrer` et `fabriquer-appli.py --plan` donnent les mêmes résultats ; `actionlint` sans remarque ; paquets de `exigences-forme.txt` installés avec `--require-hashes` dans un environnement vierge, `black --check` : 12 fichiers conformes. **Non faisable ici** : le contrôle prévu « `filmer.py` donne les mêmes images » : le scénario `ouverture` s'arrête, avant comme après la mise en forme, sur `Navigation.epinglee is not a function` (les scénarios visent une fonction absente de la page d'essai déposée, 6.0.0-beta.30) ; à reprendre au lot S3 et à la sortie de la version stable.
- **Incident** : en cherchant l'aide de `filmer.py` et de `ranger.py`, je les ai lancés sans option (ils n'en ont pas) ; `git status` et `reference-site.py` montrent qu'aucun fichier suivi n'a changé.
- **Livraison / état** : poussé sur `main` (avance rapide, 493d7f0) et sur `claude/audit-lisibilite-site` ; action : travail `forme` réussi sur GitHub (installation à empreintes fixées, « 12 files would be left unchanged »), travaux de publication arrêtés au contrôle « Site gelé ? » comme prévu ; rien n'est en ligne de nouveau, `SITE-GELE.md` intact.

## 2026-11-28 — Claude — Lot S4 publié (dégel ponctuel)

- **Demande / Autorisation** : Franck, 22 h 38 : « Publie » (réponse à la proposition de dégel ponctuel pour le lot S4).
- **Contrôle préalable** : `main` à d8dd5de, ancêtre de la branche `claude/audit-lisibilite-site` (avance rapide) ; branche à a849554 (lots S0, S1 et S4, journal compris).
- **Réalisation** : `SITE-GELE.md` retiré dans l'envoi e15194b sur `main` (avance rapide, sans forçage) ; action 46192656538 réussie (applications Windows essai et stable, publier ; `_headers` : 1 script en ligne autorisé ; `versions.json` signé : essai 6.0.0-beta.30 ; installateur d'essai signé et vérifié ; « Deployment complete ») ; site regelé aussitôt (596e410, ligne ajoutée dans `SITE-GELE.md`). Aucun nouvel essai.
- **Validation** : Cloudflare (connecteur) : déploiement de production 01dfd52b, commit e15194b, réussi. Page en ligne ouverte dans le navigateur : en-tête CSP de `/` avec la seule empreinte de la ligne d'amorce ; `vitrine/page.css` (218 règles) et `vitrine/page.js` chargés ; police, couleurs, lien « Télécharger Glacis 6.0 · essai 30 pour Windows » et ouverture jouée ; console : aucune violation, seule erreur le 404 attendu de `appli/latest.json` (pas de version stable). Cloudflare ajoute de lui-même `cdn-cgi/…/email-decode.min.js`, autorisé par `'self'`.
- **Livraison / état** : publié sur glacis-classe.fr ; `main` = `claude/audit-lisibilite-site` ; site gelé.

## 2026-11-28 — Claude — Lot S4 : la page de présentation en trois fichiers (prêt, non publié) — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck (28 novembre 2026, 21 h 50) : « Fais S4 ». La mise en ligne demande un dégel ponctuel du site : **pas demandé**, donc rien n'est publié ; `SITE-GELE.md` est intact.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` à 7bcb3da (lot S1) ; `main` à d8dd5de, inchangé ; série de captures « avant » prise avant toute modification.
- **Périmètre / chevauchements** : page de présentation (`index.html`, nouveaux `vitrine/page.css` et `vitrine/page.js`), `_headers`, `outils/signer.py`, outils de contrôle et documentation ; aucun fichier déposé par un autre dépôt.
- **Réalisation** : style et script sortis de `index.html` (seule la ligne d'amorce y reste) ; chemins de la feuille ramenés au dossier `vitrine/` ; Prettier 3.10.1 avec les réglages du dépôt source (`.prettierrc.json`) ; couleurs de la palette utilisées en transparence écrites par variables en composantes (`rgba(var(--encre-rvb), 0.3)`) : 81 couleurs écrites en dur hors `:root` → 52 (blancs, noirs et couleurs uniques gardés) ; `signer.py` : une seule liste `PAGES` (copie dans `_site` et politique de contenu de chaque adresse, écrite une fois sous `__PAGE__` dans `_headers`) ; `captures-page.py` : page sans script dans chaque série, `--politique` (sert `_site` avec ses en-têtes comme Cloudflare et relève violations et erreurs), image du film d'ouverture fixée avant les captures (la page affiche, selon le moment, son image d'attente ou sa première image : écart déjà présent entre deux prises de l'ancienne page, la page n'est pas modifiée sur ce point) ; documentation (« Ajouter une page » réduite à `PAGES` et au plan du site).
- **Validation** : captures de l'ancienne page (copie du dépôt à 7bcb3da, même outil) et de la nouvelle : 54 images identiques au bruit près (3 largeurs : page entière, 16 vues, sans script) ; deux prises de la nouvelle page identiques entre elles ; `--politique` : aucune violation ni erreur, animations et mouvements réduits, et une vraie violation est bien relevée (essai sans `'self'`) ; essai d'une seconde page dans `PAGES` sur une copie : adresses `/coulisses` et `/coulisses.html` écrites, script en ligne autorisé par empreinte ; `_site` : seuls `index.html`, `_headers`, `vitrine/page.css`, `vitrine/page.js` changent, deux constructions identiques, nouvelle référence écrite ; `chiffres.py --montrer` : mêmes réécritures sur l'ancien et le nouveau site ; `prettier --check`, `black --check`, `outils/verifier-documentation.py` (145 chemins, 0 introuvable). Non couvert : l'installateur et ses signatures (inchangés par ce lot), le comportement réel de Cloudflare (à relire après la mise en ligne : en-tête CSP de `/` et absence d'erreur dans la console).
- **Livraison / état** : poussé sur `claude/audit-lisibilite-site` seulement ; rien sur `main`, rien publié. Mise en ligne : sur une phrase de Franck demandant le dégel (réunir la branche dans `main` en retirant `SITE-GELE.md`, attendre l'action, remettre le fichier aussitôt).

## 2026-11-28 — Claude — Lot S1 : documentation au présent — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck (28 novembre 2026, 19 h 01 puis « Continue ») : documentation réécrite maintenant ; lots un par un, sans publication.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` à partir de `main` (d8dd5de) ; `main` inchangé ; site toujours gelé (`SITE-GELE.md` présent).
- **Périmètre / chevauchements** : seulement documentation, archives et un script de contrôle ; aucun fichier servi par le site, aucun fichier déposé par un autre dépôt.
- **Réalisation** : `DOCUMENTATION.md` réécrite au présent (Cloudflare Pages, Node 24, canal stable non obligatoire, Store retiré mais `applis.json` encore servi, Remplaçant hors 6.0, adresses de l'installateur d'essai, section « Ajouter une page au site », vérification sur glacis-classe.fr, règle 10) ; son § 0 déplacé dans `historique/PASSAGE_A_GLACIS.md` ; `README.md` : tableau « Qui écrit quoi » ; `AGENTS.md` : mention de l'IA corrigée (décision du 15 novembre 2026), consigne sur les fichiers déposés ; journal ramené à 15 entrées (102 anciennes dans `historique/journal-2026-11.md`, texte inchangé) ; nouveau `outils/verifier-documentation.py` (chemins cités = chemins existants, ou déclarés fabriqués, d'un autre dépôt ou à créer) ; `AUDIT_LISIBILITE.md` : lot S1 marqué fait.
- **Fichiers** : `DOCUMENTATION.md`, `README.md`, `AGENTS.md`, `AUDIT_LISIBILITE.md`, `JOURNAL_INTERVENTIONS.md`, `historique/PASSAGE_A_GLACIS.md`, `historique/journal-2026-11.md`, `outils/verifier-documentation.py`.
- **Validation** : `python outils/reference-site.py` : 62 fichiers identiques à la référence (d8dd5de) ; `python outils/verifier-documentation.py` : 140 chemins cités, 0 introuvable, et un chemin faux ajouté à titre d'essai est bien refusé ; `black -l 120` sur le nouveau script. Faits relus dans le dépôt source (retrait du Store, Remplaçant, écriture des `entrees/`) ; les mentions `outils/icones-illustrees.js` et `vendor/polices/` des anciennes versions ne sont pas vérifiées ici (dépôt source) : `vendor/polices/` est conservée comme origine des polices.
- **Livraison / état** : poussé sur `claude/audit-lisibilite-site` seulement ; rien publié, rien sur `main`.

## 2026-11-28 — Claude — Audit de lisibilité du dépôt et lot S0 (références) — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck, 19 h 01 : « 1. Oui 2. Oui 3. Maintenant 4. Je vais refaire les films au moment de la sortie de la version stable. Donc choisis en conséquence. Pars pour S0 » (déposer l'audit sur une branche, sortir le style et le script de la page avant « Dans les coulisses », réécrire la documentation maintenant, remise en forme complète de `filmer.py`). **Aucune publication demandée** ; le site reste gelé.
- **Contrôle préalable** : `main` public à `d8dd5de` (site regelé après la bêta 6.0.0-beta.30), aucune autre branche ni demande de fusion ; `SITE-GELE.md` présent. L'action ne se lance que sur `main` et `claude/fabrication-*` : cette branche ne déclenche rien. Ce qui n'est pas observable : l'état de glacis-classe.fr en ligne (non consulté).
- **Périmètre / chevauchements** : fichiers ajoutés seulement, aucun fichier existant modifié hormis `.gitignore` (une ligne) et ce journal ; pages, fiches, coquille, `_headers` et scripts de publication intacts.
- **Réalisation** : `AUDIT_LISIBILITE.md` (audit du dépôt, avec les décisions de Franck) ; `outils/reference-site.py` (construit `_site` comme l'action avec une clé de test, note l'empreinte de chacun des 62 fichiers dans `outils/references/site.json`, compare, vérifie la stabilité) ; `outils/captures-page.py` (page entière et vues d'écran par section et par étape de la journée, à 1 440, 820 et 390 px, en mouvements réduits, comparaison au bruit de décodage près) ; `.gitignore` : `outils/references/_travail/`. Les deux scripts suivent les règles visées par l'audit (un `main()`, une instruction par ligne, en-tête, `black -l 120`).
- **Validation** : `reference-site.py --stabilite` : 62 fichiers, deux constructions identiques ; un changement de titre de `index.html` est bien signalé (code 1), puis page restaurée. `captures-page.py` : deux séries de 51 images identiques au bruit près (écart maximal de 8 sur 255) ; un rectangle de 60 × 30 pixels ajouté à une copie est détecté (code 1). Vue d'une étape de la journée relue à l'œil. Non couvert : fabrication et signature de l'installateur Windows, `outils/chiffres.py`.
- **Livraison / état** : local, puis poussé sur `claude/audit-lisibilite-site` ; non réuni dans `main`. Les images de captures ne sont pas livrées (`_travail/` ignoré) : reprendre une série « avant » au début de chaque lot. Lots suivants (S1, S4, S2, S3, S5) : chacun sur une phrase de Franck ; S4 demande un dégel ponctuel du site.

## 2026-11-27 — Claude — Bêta 6.0.0-beta.30 sur le canal d'essai de l'application (dégel ponctuel)

- **Demande / Autorisation** : Franck, 17 h 25 : « Je veux avoir la maj sur le canal d'essai de l'application (je n'y ai actuellement pas accès depuis mon appli). Laisse le site gelé tel qu'il est. » ; choix confirmé : dégel ponctuel, page de présentation inchangée, regel aussitôt.
- **Réalisation** : pages d'essai, `versions.json`, `latest.json` et installateur d'essai de la bêta 6.0.0-beta.30 (fenêtres harmonisées) ; `index.html` et tout ce qui sert à la présentation du site : inchangés. Source : dépôt privé, `essai` au commit `53ae9ac`.
- **Validation** : suite complète du dépôt source (127 scénarios, « Tout est bon. », un scénario réussi à la relance).
- **Livraison / état** : `SITE-GELE.md` retiré dans l'envoi `d524d00` ; action 46039609143 réussie (installateur `Glacis_6.0.0-beta.30_x64-setup-essai.exe` fabriqué, `versions.json` signé : essai 6.0.0-beta.30) ; site regelé aussitôt.

## 2026-11-22 — Claude — Icônes PNG et ICO pour les moteurs de recherche (dégel ponctuel)

- **Demande / Autorisation** : Franck, 22 h 23 : « Publie l'icone » (icône absente du résultat Google).
- **Réalisation** : `icone-192.png` et `favicon.ico` (16, 32, 48 px) tirés de `icone.svg` (rsvg-convert) ; déclarés dans `index.html` (l'icône Apple pointe sur le PNG) ; ajoutés à la liste des fichiers copiés par `outils/signer.py`.
- **Validation** : relecture du diff ; aucun test fonctionnel.
- **Livraison / état** : dégel ponctuel (`SITE-GELE.md` retiré dans cet envoi, remis après la mise en ligne).

## 2026-11-22 — Claude — Mentions légales, données et gratuité sur la page de présentation (dégel ponctuel)

- **Demande / Autorisation** : Franck, 17 h 43 : « Publie et change le "combien ça coute ?" qui peut porter à confuson. Trouves une formulation plus appropriée et directe » (après la relecture du site par un autre assistant).
- **Contrôle préalable** : `main` à `9b75f13` (site regelé) ; aucune autre branche active observée. Coordonnées de l'hébergeur vérifiées sur le site de Cloudflare (101 Townsend St, San Francisco, +1 (650) 319-8930) ; formats du dossier vérifiés dans `docs/reference/DONNEES.md` du dépôt source (JSON, export Excel).
- **Réalisation** : questions : « Combien ça coûte ? » devient « Glacis est-il gratuit ? » (oui, sans achat, abonnement, publicité ni version payante) ; nouvelle question « Et si Glacis s'arrêtait un jour ? » ; réponse sur les données complétée (fichiers ouverts lisibles sans Glacis, sauvegarde par copie du dossier) ; « Le code source sera publié avec la version 6.0 » ; section « Mentions légales et données personnelles » (éditeur, hébergeur, propriété intellectuelle, mesure d'audience sans cookie de suivi, contact) et lien dans le pied de page. Aucun script touché.
- **Validation** : relecture du diff ; page relue par un analyseur HTML ; aucun test fonctionnel.
- **Livraison / état** : dégel ponctuel (`SITE-GELE.md` retiré dans cet envoi sur `main`, remis aussitôt après la mise en ligne) ; aucun nouvel essai.

## 2026-11-22 — Claude — Fichiers pour les moteurs de recherche (dégel ponctuel)

- **Demande / Autorisation** : Franck, 16 h 41 : « Publie les fichiers pour les moteurs de recherche ».
- **Contrôle préalable** : `main` à `8eb45a5` (site regelé après la mention de marque) ; aucune autre branche active observée.
- **Réalisation** : `robots.txt` (tout autorisé sauf `/appli/`, adresse du plan du site) ; `sitemap.xml` (page d'accueil) ; balise `canonical` dans `index.html` (adresse officielle, contre les doublons des prévisualisations `pages.dev`) ; `outils/signer.py` copie ces deux fichiers dans le site. Les aperçus de partage (Open Graph) existaient déjà.
- **Validation** : relecture du diff ; `sitemap.xml` relu par un analyseur XML ; aucun script de la page touché.
- **Livraison / état** : dégel ponctuel (`SITE-GELE.md` retiré dans cet envoi sur `main`, remis aussitôt après la mise en ligne) ; aucun nouvel essai.
- **Résultat** : action 45039713776 réussie sur `a341866` (« versions.json signé », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete ») ; `SITE-GELE.md` remis (`[skip ci]`). Fichiers en ligne non relus depuis cet environnement.

## 2026-11-22 — Claude — Marque Glacis : mention sur la page de présentation et dans le README (non publiée)

- **Demande / Autorisation** : Franck a déposé la marque GLACIS à l'INPI (22 novembre 2026, n° 5323435), puis, 10 h 55 : « procède aux changements utiles sur mon site, à ma licence GPL et au depot ». Pas de phrase de dégel : le site reste gelé.
- **Contrôle préalable** : `main` à `2f53589` (garde du site gelé) ; aucune autre branche active observée.
- **Réalisation** : `index.html`, section « Un logiciel libre » : paragraphe sur la marque ; pied de page : « Glacis™ – Ma classe, marque déposée » ; `README.md` : ligne « Marque ». Aucun script de la page touché (empreintes de la politique de contenu inchangées).
- **Validation** : relecture et contrôle du diff ; aucun test fonctionnel.
- **Livraison / état** : branche `claude/marque-glacis` poussée, **non envoyée sur `main`** : la mise en ligne attend le dégel ou une phrase de Franck ; glacis-classe.fr inchangé.
- **Publication** : Franck, 11 h 10 : « Publie la mention de marque ». Dégel ponctuel : `SITE-GELE.md` retiré dans l'envoi sur `main`, puis remis aussitôt après la mise en ligne (aucun nouvel essai : le canal d'essai reste 6.0.0-beta.28).
- **Résultat** : action 45011178325 réussie sur `9cdf17f` (applications : fabrication réutilisée ; « versions.json signé », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete ») ; `SITE-GELE.md` remis dans l'envoi suivant (`[skip ci]`). La page en ligne n'a pas pu être relue depuis cet environnement.

## 2026-11-21 — Claude — Page de présentation publiée : accroche en deux temps, chiffres vérifiés, boucles, applis, questions

- **Demande / Autorisation** : Franck, 21 novembre, 13 h 01 : « on choisit l'accroche en deux temps. Vérifie les chiffres, et mets en ligne ».
- **Contrôle préalable** : `main` à `91d2fce` (inchangé depuis la maquette) ; branche `claude/vitrine-maquette` (`1ba490c`) partie de `main`, envoi en avance rapide.
- **Chiffres vérifiés** sur la page publiée (essai 6.0.0-beta.28, `essai/Glacis.html`) : 17 outils (`OUTILS`), 6 rituels (`RITUELS` et liste de l'écran Rituels : calcul mental, Flash Maths, explorer un nombre, lecture flash, mot et phrase du jour, problèmes), 2 applis rangées dans la page (`APPLIS_INTEGREES` : Échecs 1.2.0, Labo des signes 1.0.0) ; installateur de l'essai 28 : 3 837 Kio d'après le journal de fabrication, soit 3,7 Mo comme Windows l'affiche ; aucune donnée d'élève envoyée en ligne. Libellé corrigé : « outils à sortir au tableau » (minuteur, chronomètre et calendrier ne se manipulent pas) ; réponse « Pour quels niveaux ? » ramenée à ce qui est sûr (rituels et tableau de numération). Les chiffres ne viennent plus d'un fichier à écrire par le dépôt source : `outils/chiffres.py` compte outils et rituels en ouvrant la page publiée dans Chrome sans fenêtre et lit les applis dans la page (`vitrine/donnees/` retiré) ; section « les applis » cachée tant qu'aucune appli.
- **Réalisation** : `data-accroche="deux"` par défaut ; `DOCUMENTATION.md` § 1 bis et `outils/vitrine/LISEZ-MOI.md` (boucles.py) à jour.
- **Validation** : `outils/chiffres.py` sur une copie du site avec le Chromium de Playwright (17 et 6 comptés dans la page, 2 applis, lien et empreinte écrits ; Chrome absent ou en échec : avertissement, valeurs gardées) ; page servie avec la politique de contenu de `_headers` : 1440 × 900 et 1366 × 768 (accroche en deux temps, voile, film), mouvements réduits, sans script (vrai lien de téléchargement) ; aucune erreur hors le 404 attendu de `appli/latest.json`.
- **Livraison / état** : publiée sur `main` (`77600f3`) ; action 44902155795 réussie ; étape des chiffres sans avertissement (« canal = essai, version = 6.0 · essai 28, poids = 3,7, applis = 2, outils = 17, rituels = 6 », comptés dans la page par le Chrome de la machine de GitHub) ; « _headers : 2 script(s) en ligne autorisé(s) », « Deployment complete » ; Cloudflare Pages : déploiement de production `77600f3`, succès. La page en ligne n'a pas pu être relue d'ici (adresse hors d'atteinte des outils de lecture).

## 2026-11-21 — Claude — Site gelé : plus aucun essai publié sur glacis-classe.fr

- **Demande / Autorisation** : Franck, 21 novembre, 13 h 43 : « je ne veux plus que les prochains essais apparaissent sur le site internet : on le gèle tel quel. »
- **Contrôle préalable** : `main` à `c2909dd` (journal de la page publiée `77600f3`) ; dernière action 44902155795 réussie (`77600f3`), aucune action en cours ; aucune pull request ouverte. Dépôt source : essai 6.0.0-beta.29 réuni dans `essai`, pas publié ; il ne le sera pas.
- **Réalisation** : `SITE-GELE.md` (décision, état figé, règle de dégel) ; `.github/workflows/publier.yml` : étape « Site gelé ? » en tête du travail Windows (sur `main`) et du travail de publication : si `SITE-GELE.md` existe, échec avant toute fabrication, signature ou mise en ligne ; `AGENTS.md` et `DOCUMENTATION.md` § 4 (règle 0).
- **Validation** : relecture et contrôle du diff ; `publier.yml` relu par un analyseur YAML ; aucun test fonctionnel. Envoi marqué `[skip ci]` : aucune action lancée, le site n'est pas redéployé.
- **Livraison / état** : envoyé sur `main` par avance rapide ; glacis-classe.fr inchangé (production `77600f3`).

## 2026-11-21 — Claude — Maquette du site : accroche au tableau, chiffres, boucles des outils, applis (non publiée)

- **Demande / Autorisation** : Franck, 21 novembre, 12 h 33 : maquette inspirée de la page de l'iPad Air, sans comparaison des éditions ; « lors de la sortie de la version stable on ne parle que d'elle et de son poids et […] toutes les données soient mises à jour avec la publication » ; « le voile recouvre le dessus de la brosse » ; 12 h 35 : voir l'accroche « juste avant l'animation du voile qui tombe ». Aucune publication demandée.
- **Contrôle préalable** : `main` à `91d2fce` (essai 6.0.0-beta.28 publié) ; branche `claude/vitrine-maquette` depuis `main`. Dépôt source : `essai` à `042b15c` (6.0.0-beta.29 réuni, publication en attente ; le Store disparaît, applis intégrées : Échecs 1.2.0, Labo des signes 1.0.0).
- **Réalisation** : `index.html` : l'auget (brosse, feutres) passe devant le voile et l'écran ; l'accroche s'écrit au tableau en deux lignes puis le voile tombe dessus et elle s'efface avant que Glacis s'imprime (variante `data-accroche="deux"` : « en un Glacis. » arrive quand le voile se pose) ; bandeau « en chiffres » (17 outils, 6 rituels, poids de l'installateur, 0 donnée d'élève en ligne ; les nombres comptent jusqu'à leur valeur, sauf mouvements réduits) ; section « les outils » : quatre boucles courtes à la place des onglets ; section « les applis » ; carte « Léger » : poids repéré. `outils/chiffres.py` et son étape dans `publier.yml` ; `outils/vitrine/boucles.py` et `vitrine/boucles/` ; `vitrine/donnees/essai.json` (exemple : comptes de la page 6.0.0-beta.28 dans la classe de démonstration, applis de `essai`) ; `DOCUMENTATION.md` § 1 bis.
- **Validation** : `outils/chiffres.py` sur une copie du site (installateur factice de 3 929 500 octets : « 3,7 Mo ») et sur une simulation de version stable (canal stable retenu, poids de son installateur, avertissement pour `vitrine/donnees/stable.json` absent) ; page servie en local avec la politique de contenu de `_headers` (empreintes calculées comme `outils/signer.py`) : aucune erreur ni refus (seul le 404 attendu de `appli/latest.json`) ; Chromium (WebGL logiciel) à 1440 × 900 et 1366 × 768 : accroche, voile, brosse devant, film ; variante en deux temps ; boucles qui jouent quand elles sont visibles ; mouvements réduits (voile posé, chiffres fixes) ; sans script. `boucles.py` relancé : fichiers identiques.
- **Livraison / état** : branche `claude/vitrine-maquette` poussée, rien sur `main` ; maquette d'un seul tenant montrée à Franck. Reste avant publication : choix de la variante, écriture de `vitrine/donnees/<canal>.json` par la publication du dépôt source.
- **Suite (21 novembre, 12 h 51) : retours de deux assistants qui ont lu le site**, transmis par Franck. Vérifiés un à un sur la page publiée. Réels : « Bientôt disponible » dans la page telle qu'on la lit sans script (le lien n'était écrit que par le script) ; titre lu « Glacis –Ma classe » (espace manquante après le tiret masqué) ; films lus comme des chemins de fichiers ; pas de configuration ni de mot sur macOS et Linux ; avertissement de Windows présenté comme un contournement ; pas de code source public (export vers La Forge prévu). Non fondés : « Gratuit* » (aucun astérisque), balises meta lues comme du texte (en-tête correct), `alt` vides (seulement sur les images en double et l'icône voisine du nom, comme il se doit), captures en double (une version pour grand écran, une pour téléphone), chiffres collés aux noms d'outils (dessins déjà `aria-hidden`), PC sous Zorin OS (abandonné en octobre 2026). Corrigé sur la branche : `outils/chiffres.py` écrit aussi le lien de téléchargement et l'empreinte SHA-256 de l'installateur dans la page (repères `TELECHARGER`, `EMPREINTE`) ; espace dans le titre ; texte de repli (la description) dans chaque film ; configuration (Windows 10 ou 11, 64 bits, sans droits d'administrateur, 1366 × 768 au moins ; macOS et Linux à l'étude) ; avertissement de Windows expliqué ; section « questions » (6 questions, à valider par Franck). Validation : page servie avec la politique de contenu, avec et sans script (le vrai lien dans les deux cas), aucune erreur.

## 2026-11-21 — Claude — Essai 6.0.0-beta.28 publié (thème « Automne »)

- **Demande / Autorisation** : Franck, 21 novembre, 10 h 54 (« C'est mieux comme ça. Implémente ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à jour de `origin/main` ; dépôt source : `essai` à `bbdbfed`, garde de publication satisfaite (l'essai 6.0.0-beta.27 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` ; commit `9e2941a`, envoyé sur `main` par avance rapide.
- **Validation** : action `44895144007` réussie : « versions.json signé : essai 6.0.0-beta.28 », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `b31352a7`, production, `9e2941a`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-21 — Claude — Essai 6.0.0-beta.27 publié (thèmes de saison peints à l'aquarelle)

- **Demande / Autorisation** : Franck, 21 novembre, 9 h 51 (« Refais les thèmes puis implémente les tous nativement à Glacis ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `420ee11` (titre de la page de présentation, autre conversation), copie locale avancée sans conflit ; dépôt source : `essai` à `5f29e95`, garde de publication satisfaite (l'essai 6.0.0-beta.26 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `4d55ee0`, envoyé sur `main` par avance rapide.
- **Validation** : action `44890505781` réussie : « versions.json signé : essai 6.0.0-beta.27 », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `b1e64ffb`, production, `4d55ee0`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-21 — Claude — Page de présentation : « Conçu par un enseignant, pour la classe. »

- **Demande / Autorisation** : Franck, 21 novembre, 9 h 47 : « "Conçu en classe" ce qui est faux et peut attribuer les droits à l'éducation nationale. Modifie vite en "Conçu par un enseignant, pour la classe." »
- **Contrôle préalable** : `main` à `7752a57` (essai 6.0.0-beta.26 publié) ; branche `claude/credit-fin` depuis `main`.
- **Réalisation** : `index.html`, titre de la section « un logiciel libre » : « Conçu en classe, par un enseignant. » devient « Conçu par un enseignant, pour la classe. » Aucune autre occurrence dans le dépôt.
- **Validation** : relecture et contrôle du diff (une ligne, aucun script touché, empreintes inchangées).
- **Livraison / état** : publiée sur `main` (`6cc10d3`) ; action 44886560804 réussie (« Deployment complete ») ; Cloudflare Pages : déploiement de production `6cc10d3`, succès.

## 2026-11-21 — Claude — Essai 6.0.0-beta.26 publié (raccourcis modifiables, couleurs des paquets, impression agrandie)

- **Demande / Autorisation** : Franck, 20 novembre, 23 h 26 (raccourcis clavier modifiables dans les Réglages, paquets qui gardent les couleurs de leurs éléments, zone imprimable des tableaux maximisée) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `18f00fd` (essai 6.0.0-beta.25 publié, autre conversation), copie locale à jour ; dépôt source : `essai` à `c4941ab`, garde de publication satisfaite (l'essai 6.0.0-beta.25, `e9d3f2f`, est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `a01d67c`, envoyé sur `main` par avance rapide.
- **Validation** : action `44841931539` réussie : « versions.json signé : essai 6.0.0-beta.26 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.26_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » (déploiement `4b2bb0c3` de Cloudflare Pages, lu dans le journal de l'action ; non relu par le connecteur Cloudflare).
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.25 publié (thèmes de saison livrés avec Glacis)

- **Demande / Autorisation** : Franck, 20 novembre, 22 h 57 (« Incorpore les dans l'appli » : « Saint-Nicolas », « Noël au coin du feu », « Hiver ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `9589625` (page de présentation, autre conversation), copie locale avancée sans conflit ; dépôt source : `essai` à `e9d3f2f`, garde de publication satisfaite (l'essai 6.0.0-beta.24 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `ae9f206`, envoyé sur `main` par avance rapide.
- **Validation** : action `44829726233` réussie : « versions.json signé : essai 6.0.0-beta.25 », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `28458d54`, production, `ae9f206`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Page de présentation : voile de tissu et nouvelle accroche

- **Demande / Autorisation** : Franck, 20 novembre, 23 h 17 (« un voile transparent (comme un drap) qui se dépose sur le tableau blanc »), 23 h 25 (accroche « Tout ce qu'il faut au tableau, en un Glacis. »), 23 h 28 (retirer l'explication du glacis : « comme quand on explique une blague ») ; mise en ligne : « Publie » (23 h 29), après maquette.
- **Contrôle préalable** : `main` à `2846692` (essai 6.0.0-beta.24 publié) ; branche `claude/ouverture-voile` depuis `main`.
- **Réalisation** : `index.html` : la plaque de verre laisse place à un voile de tissu calculé en direct (WebGL : grille de 64 × 36 mailles, descente, grands plis, ondulation vers l'ourlet, bulle d'air qui se dégonfle, bords collés d'abord, ombre portée légère ; sans WebGL, un voile simple descend ; mouvements réduits : voile déjà posé) ; l'écran de Glacis s'y imprime puis le film `ouverture` démarre (inchangé) ; légende de définition du glacis retirée ; accroche « Tout ce qu'il faut au tableau, en un Glacis. » ; `DOCUMENTATION.md` § 1 bis.
- **Validation** : page servie en local avec la politique de contenu du site (empreintes calculées comme `outils/signer.py`) : aucun refus, aucune erreur ; Chrome (rendu WebGL logiciel) à 1440 px : voile, écran d'accueil puis film ; mouvements réduits : voile posé, film en attente ; sans script : le film seul avec ses commandes. Maquette validée par étapes (images fixes du voile à chaque étape de sa chute).
- **Livraison / état** : envoyée sur `main` ; résultat de l'action dans l'entrée suivante.

## 2026-11-20 — Claude — Essai 6.0.0-beta.24 publié (thème de Noël livré avec Glacis)

- **Demande / Autorisation** : Franck, 20 novembre, 21 h 42 (« Intégré à l'appli mais laisse la possibilité de mettre des fichiers à importer ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `79a2090` (vitrine, autre conversation) ; dépôt source : `essai` à `b0c0d75`, garde de publication satisfaite (l'essai 6.0.0-beta.23, `b9bf9d1`, est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `d59a613`, envoyé sur `main` par avance rapide.
- **Validation** : action `44819567115` réussie : « versions.json signé : essai 6.0.0-beta.24 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.24_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `37876762`, production, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Page de présentation : nouvelle ouverture (tableau blanc, voile, film « tout au même endroit »)

- **Demande / Autorisation** : Franck a validé la maquette (« Nickel l'intro », puis « Nickel » pour le film « tout au même endroit ») et demandé « fais ces étapes » ; mise en ligne : « Publie » (Franck, 20 novembre, 21 h 06).
- **Contrôle préalable** : `main` à `a8c6a31` (essai 6.0.0-beta.23 publié) ; branche créée depuis `main`, puis replacée dessus.
- **Réalisation** : en haut de `index.html`, l'ouverture remplace le film `document` : un tableau blanc dessiné (cadre, auget, feutres), un voile de verre qui descend du haut et s'y plaque, puis l'écran d'accueil de Glacis s'y dépose et le film `ouverture` démarre (style et script `.ouv`, noms préfixés `ouv` ; légende « glacis » puis « tout au même endroit » ; « Revoir » ; bouton lecture/pause ; mouvements réduits : rien ne bouge ; sans script : le film seul avec ses commandes). L'ancien écran du haut et son mouvement au défilement sont retirés. `filmer.py` : scénario `ouverture` (classe de démonstration avec `&depart`, navigation épinglée, appel, problème, numération, minuteur réduit, Atelier, Préparer, Accueil) et adresse propre à un film ; `ranger.py` : affiche de `ouverture` = sa première image, films nommés rangés seuls ; `DOCUMENTATION.md` § 1 bis et `outils/vitrine/LISEZ-MOI.md` (quinze films ; `document` gardé de côté, hors de la page).
- **Fichiers** : `index.html`, `vitrine/films/ouverture.mp4` et `.webp`, `outils/vitrine/filmer.py`, `ranger.py`, `LISEZ-MOI.md`, `DOCUMENTATION.md`.
- **Validation** : film tourné depuis `essai/Glacis.html` (6.0.0-beta.23 publié) : 681 images, 22,7 s, aucune erreur de page ; planche relue (prénoms fictifs, aucun message d'erreur). Page servie en local avec la politique de contenu du site (empreintes des scripts calculées comme `outils/signer.py`) : aucun refus ; contrôles de `signer.py` (script avec attributs, gestionnaire en ligne) : rien. Lecture réelle dans Chrome à 1440, 1366 et 390 px : voile, écran d'accueil, film, fin avec bouton lecture ; mouvements réduits et sans script vérifiés. Seule erreur : `appli/latest.json` absent en local (fabriqué par l'action).
- **Livraison / état** : **en ligne** : `claude/ouverture-vitrine` envoyée sur `main` par avance rapide (`ef989e8`) ; action `44808364067` réussie (« _headers : 2 script(s) en ligne autorisé(s) par empreinte », « versions.json signé : essai 6.0.0-beta.23 », « Deployment complete ») ; Cloudflare Pages : déploiement `979a2e3e`, production (glacis-classe.fr), commit `ef989e8`, succès ; page relue en ligne dans le navigateur intégré : l'ouverture se joue, le film `ouverture.mp4` démarre, la légende « tout au même endroit » arrive, plus d'ancien film en haut.

## 2026-11-20 — Claude — Essai 6.0.0-beta.23 publié (classe de démonstration avec l'écran d'accueil gardé)

- **Demande / Autorisation** : Franck, 20 novembre, 19 h 29 : « fais ces étapes » (option `&depart` dans Glacis, film d'ouverture refait avec les outils du site, ouverture intégrée à la page) ; publication sur le canal d'essai : règle permanente. La nouvelle ouverture de la page reste sur la branche `claude/ouverture-vitrine` (mise en ligne sur sa phrase).
- **Contrôle préalable** : `main` à `74b4383` ; dépôt source : `essai` à `b9bf9d1`, garde de publication satisfaite (l'essai 6.0.0-beta.22 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `f4c0ec2`, envoyé sur `main` par avance rapide (la page de présentation n'y change pas).
- **Validation** : action `44798926250` réussie : « versions.json signé : essai 6.0.0-beta.23 », « applis.json signé », installateur `Glacis_6.0.0-beta.23_x64-setup-essai.exe` fabriqué et signé, « Deployment complete » ; déploiement non relu par le connecteur Cloudflare.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.22 publié (canevas commun des applis, Labo des signes)

- **Demande / Autorisation** : Franck, 20 novembre, 17 h 35 (Labo des signes dans Glacis, même canevas pour toutes les applis), 17 h 41 (aucune voix de synthèse) et 17 h 56 (« L'option A est la plus intuitive. Je valide ! ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `21a7a1f` ; dépôt source : `essai` à `62c3a07`, garde de publication satisfaite (l'essai 6.0.0-beta.21, `c038463`, est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `eda8d7c`, envoyé sur `main` par avance rapide.
- **Validation** : action `44793109457` réussie : « versions.json signé : essai 6.0.0-beta.22 », « applis.json signé : echecs 1.1.0 (essai) » (catalogue de l'ancien Store, inchangé), « Glacis_6.0.0-beta.22_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `979870e6`, production, commit `eda8d7c`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.21 publié (thèmes plus sûrs)

- **Demande / Autorisation** : Franck, 20 novembre, 18 h 11 (« Oui corrige d'abord » : défauts du moteur de thèmes) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `ca69bde` ; dépôt source : `essai` à `c038463`, garde de publication satisfaite (l'essai 6.0.0-beta.20, `04d6c5f`, est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `01106a5`, envoyé sur `main` par avance rapide.
- **Validation** : action `44786861999` réussie : « versions.json signé : essai 6.0.0-beta.21 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.21_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `a1b1829c`, production, commit `01106a5`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.20 publié (applis à en-tête unique, boîte à outils en tiroir)

- **Demande / Autorisation** : Franck, 20 novembre, 14 h 45 et 14 h 55 (en-tête unique et croix rouge pour les applis ; boîte à outils en languette puis en tiroir) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `aa6abed` ; dépôt source : `essai` à `04d6c5f`, garde de publication satisfaite.
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `34bc9f6`, envoyé sur `main` par avance rapide.
- **Validation** : action `44756203519` réussie : « versions.json signé : essai 6.0.0-beta.20 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.20_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `5aa5a0df`, production, commit `34bc9f6`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.19 publié (accueil : chargement et aperçus de fichier)

- **Demande / Autorisation** : Franck, 20 novembre, 13 h 10 (écran d'accueil figé dans l'aperçu de l'iPad) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `092d4c4` ; dépôt source : `essai` à `d42b609`, garde de publication satisfaite.
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `647fe1c`, envoyé sur `main` par avance rapide.
- **Validation** : action `44739928125` réussie : « versions.json signé : essai 6.0.0-beta.19 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.19_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `f2a0b66d`, production, commit `647fe1c`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.18 publié (l'Atelier, logo de la boîte à outils)

- **Demande / Autorisation** : Franck, 20 novembre, 11 h 23 (« Je n'ai pas vu l'atelier avec son logo intégré », « La boîte à outils doit avoir un logo et une languette bien différenciée ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `38bba78` ; dépôt source : `essai` à `2079241`, garde de publication satisfaite.
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `ca3a0b0`, envoyé sur `main` par avance rapide.
- **Validation** : action `44727581855` réussie : « versions.json signé : essai 6.0.0-beta.18 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.18_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `6749403b`, production, commit `ca3a0b0`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.17 publié (démarrage sur tablette, Explorer simplifié, boîte à outils à gauche)

- **Demande / Autorisation** : Franck, 20 novembre, 9 h 37 (« Glacis HTML bloque sur le bouton commencer ») et 9 h 42 ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `9e51713` ; dépôt source : `essai` à `13adfb1`, garde de publication satisfaite.
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `d85c155`, envoyé sur `main` par avance rapide.
- **Validation** : action `44713263546` réussie : « versions.json signé : essai 6.0.0-beta.17 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.17_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `ca7decd1`, production, commit `d85c155`, succès. Le blocage signalé sur l'iPad et sur Android n'a pas été reproduit : cet essai porte des parades et un message à l'accueil, pas une correction prouvée.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.16 publié (applis intégrées et boîte à outils)

- **Demande / Autorisation** : lot 4 des demandes de Franck du 19 novembre (23 h 46), « Vas-y » le 20 novembre (7 h 52) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `aef99f5` ; dépôt source : `essai` à `8015dd0`, garde de publication satisfaite.
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source (`essai/Glacis.html`, `essai/Glacis - Remplaçant.html`, `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json`) ; commit `ba30cb6`, envoyé sur `main` par avance rapide. Le dossier `applis/` n'est pas modifié : Glacis n'a plus de Store à partir de cet essai (les applis sont dans la page), le catalogue `applis.json` reste servi pour les versions antérieures.
- **Validation** : action `44697934620` réussie : « versions.json signé : essai 6.0.0-beta.16 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.16_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `e4414b5d`, production, commit `ba30cb6`, succès. Les fichiers du site n'ont pas été relus un à un.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.15 publié (Préparer, emploi du temps et cours double)

- **Demande / Autorisation** : lots 1 à 3 des demandes de Franck du 19 novembre (23 h 46), « un par un puis un test unique » ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `85e79a3` ; dépôt source : `essai` à `3aba99b`, garde de publication satisfaite.
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source (`essai/Glacis.html`, `essai/Glacis - Remplaçant.html`, `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json`) ; commit `34cc120`, envoyé sur `main` par avance rapide.
- **Validation** : action `44689933653` réussie : « versions.json signé : essai 6.0.0-beta.15 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.15_x64-setup-essai.exe signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `11bb1f7e`, production, commit `34cc120`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-19 — Claude — Page « introuvable » (`404.html`) : un vrai 404 pour les adresses inconnues

- **Demande / Autorisation** : captures des statistiques Cloudflare envoyées par Franck à 18 h 58, dans la suite de « Fais 2 et 4 » (sécurité du site).
- **Constat** : un analyseur de vulnérabilités (« TLM-Audit-Scanner/2.0 », une adresse aux Pays-Bas, 4 491 requêtes le 18 novembre) a cherché des fichiers secrets (`/live/.env`, `/web.config`, `/cache/laravel.log`…) : réponse **200**, car sans `404.html` Cloudflare Pages renvoie la page d'accueil pour toute adresse inconnue. Rien n'a fuité (le site ne contient aucun de ces fichiers), mais l'application, qui attend un 404 pour `appli/latest.json` tant qu'aucune version stable n'existe (essai 6.0.0-beta.14, case des essais décochée), recevait la page d'accueil à la place.
- **Réalisation** : `404.html` (page sobre aux couleurs de Glacis, sans script, `noindex`), copiée par `outils/signer.py`.
- **Livraison / état** : action `44583037419` réussie ; URL Scanner sur le site en ligne : `/live/.env` et `/appli/latest.json` répondent **404**.

## 2026-11-19 — Claude — Sécurité du site : HTTPS durci (zone Cloudflare) et en-têtes de sécurité (`_headers`)

- **Demande / Autorisation** : Franck, 18 h 49 : « Fais 2 et 4 » (réglages HTTPS de la zone, en-têtes de la page), après le bilan de sécurité du site ; DMARC (point 3) laissé de côté : Franck veut pouvoir envoyer des courriels depuis le domaine.
- **Contrôle préalable** : `main` à `9fc79ad` ; zone `glacis-classe.fr` (offre gratuite) : TLS minimal 1.0, HTTPS non forcé, HSTS absent, SSL « Full » ; DNSSEC actif ; analyse URL Scanner de Cloudflare : aucun verdict, aucun cookie.
- **Réalisation** : zone (API, 18 h 50) : TLS minimal 1.2, « Always Use HTTPS », SSL « Full (strict) », HSTS 6 mois avec sous-domaines (sans preload) et nosniff. `_headers` : `X-Frame-Options: DENY`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`, `Referrer-Policy`, `nosniff` partout ; politique de contenu sur `/` et `/index.html` (scripts de la page par empreinte, mesure d'audience Cloudflare, rien d'autre) ; `outils/signer.py` (`entetes()`) calcule les empreintes à chaque publication et refuse un script en ligne avec attributs ou un gestionnaire d'événement dans une balise.
- **Validation** : après les réglages de zone, URL Scanner : 200, TLS 1.3, `max-age=15552000; includeSubDomains`. `signer.py` sur une copie avec une clé jetable : 2 scripts autorisés par empreinte ; page servie localement avec la politique de contenu dans Chromium (1366 et 390 px) : aucune violation, polices chargées, 15 films présents (lecture identique sans la politique).
- **Livraison / état** : `main` `02969c8`, action `44581616221` réussie (« _headers : 2 script(s) en ligne autorisé(s) par empreinte », « Deployment complete ») ; URL Scanner sur le site en ligne : 200, politique de contenu, `X-Frame-Options: DENY`, HSTS, `Permissions-Policy` et `Cross-Origin-Opener-Policy` présents, aucune violation dans la console.

## 2026-11-19 — Claude — Essai 6.0.0-beta.14 publié ; l'essai suit la stable (`outils/signer.py`, `outils/signer-appli.py`)

- **Demande / Autorisation** : Franck, 11 h 28 : « Empêche la recherche de mise à jour d'essai sauf en cochant une case. Trouve un moyen pour que ce soit toujours la version stable qui soit priorisée » ; 12 h 10 : « L'objectif étant aussi que ceux qui ont actuellement la version essai prise sur le site puisse avoir directement la stable quand elle sort et qu'un collègue ne reste pas coincé avec les versions d'essai ». Publication d'essai : autorisation permanente (`AGENTS.md` de `Ma-classe`).
- **Contrôle préalable** : `main` distant à `933de75` (journal de la vitrine), avance rapide de `publication` ; aucune action en cours.
- **Réalisation** : pages et application 6.0.0-beta.14 sur le canal d'essai (`build/publier-version.py`, `build/publier-appli.py --canal essai`, commit source `d8f637a` de `essai`). **L'essai suit la stable** : `signer.py` (fonction `cle`, ordre des versions de l'application ; `essai_suit_stable`) annonce la version stable sur le canal d'essai de `versions.json` et de chaque appli de `applis.json` quand elle est au moins aussi récente ; `signer-appli.py` fait de même pour `_site/appli/essai/latest.json` après la signature. Sans version stable (aujourd'hui), rien ne change. But : les essais 6.0.0-beta.12 et 13 ne lisent que le canal d'essai ; ils recevront la 6.0 dès sa sortie. `DOCUMENTATION.md` § publication.
- **Validation** : `signer.py` lancé sur une copie du dépôt avec une clé jetable : sans stable, « versions.json signé : essai 6.0.0-beta.13 » inchangé ; avec une stable 6.0.0 simulée, canal d'essai = 6.0.0 (`stable/Glacis.html`) et appli Échecs simulée 9.0.0 sur ses deux canaux ; `essai_suit_stable` de `signer-appli.py` : rien sans stable, fiche stable recopiée quand elle est plus récente, essai 6.1.0-beta.1 plus récent gardé ; ordre des versions vérifié (6.0.0 > 6.0.0-rc.1 > 6.0.0-beta.13 > 6.0.0-beta.2, 6.0 = 6.0.0). Côté `Ma-classe` : suite complète 106 sur 106 sur la page numérotée.
- **Livraison / état** : `main` `788b7c0`, action `44516422153` **réussie** (« versions.json signé : essai 6.0.0-beta.14 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.14_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete ») ; Cloudflare : déploiement `43c387fe`, production, succès. Aucune version stable : la règle « l'essai suit la stable » n'a encore rien changé.

## 2026-11-19 — Claude — Vitrine refaite publiée sur glacis-classe.fr (réunion de `claude/vitrine-2`)

- **Demande / Autorisation** : Franck, 10 h 27 : « Publie la vitrine. »
- **Contrôle préalable** : `main` distant à `7b0c5ee` (journal de l'essai 6.0.0-beta.13), contenu dans `claude/vitrine-2` (`25a292b`) : avance rapide, sans forçage ; aucune pull request ; aucune action en cours (dernière : `44493706315`, réussie).
- **Réalisation** : réunion de la refonte (entrée suivante) et de cette entrée ; aucune page, fiche, coquille ni paquet de l'application modifié : l'essai 6.0.0-beta.13 et Échecs 1.1.0 restent tels quels.
- **Validation** : contrôles de la page : entrée suivante. Action `44496683216` **réussie** : « versions.json signé : essai 6.0.0-beta.13 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.13_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Uploaded 35 files (14 already uploaded) », « Deployment complete ». Cloudflare (connecteur) : déploiement de production `571b642a`, branche `main`, commit `14bb735`, « deploy success », alias `glacis-classe.fr` et `www.glacis-classe.fr`. Non relu de l'extérieur (l'outil de lecture rend une copie ancienne de la page d'accueil et refuse les autres fichiers).
- **Livraison / état** : `main` `14bb735` ; `claude/vitrine-2` et `claude/site-vitrine` identiques à des états réunis, à supprimer par Franck (action « Nettoyer les branches »).

## 2026-11-19 — Claude — Vitrine refaite selon les remarques de Franck : quatorze nouveaux films (`claude/vitrine-2`, site non publié)

- **Demande / Autorisation** : Franck, 8 h 16 : « A refaire : la partie "Les tableaux" (casser un paquet, puis refaire un paquet de 10 ; une règle sortie et un trait tracé ; Lignages à la place d'Écriture ; soustraction par dégroupement avec la représentation, sans explication) ; rituels : les problèmes, manipuler, visualiser, corriger ; la première partie, "un truc plus Whaou", par exemple l'intégration d'un fichier dans le cahier journal ; la personnalisation de l'accueil ; l'assistant ; l'appel et la cantine plutôt que le tirage au sort ; les outils à mettre en avant, en montrant qu'on peut les réduire : Minuteur, balance des nombres, droite graduée, fraction et cuisenaire » ; 8 h 20 : « Je trouve aussi trop présent l'onglet flottant sur la version mobile », « Celui pour télécharger ». Aucune phrase de publication du site : branche et aperçu privé.
- **Contrôle préalable** : `main` à `6394de5` au départ, puis `edc5f49` (essai 6.0.0-beta.13, entrée suivante) ; aucune pull request ; branche partie de `origin/main` et reposée sur `edc5f49`.
- **Périmètre / chevauchements** : `index.html`, `vitrine/films/`, `vitrine/images/`, `outils/vitrine/`, `DOCUMENTATION.md` ; aucune page, fiche, coquille ni paquet de l'application.
- **Réalisation**
  - **Ouverture** : nouvelle accroche (« Votre journée de classe, prête d'un clic. ») et film `document` : dans Préparer › Le jour, une fiche PDF est jointe à la séance de maths ; sur l'Accueil, à 10 h 30, un clic l'ouvre, puis « Plein cadre » la met au tableau.
  - **La journée** : le pas « Les élèves » (tirage au sort) est remplacé par « L'appel et la cantine » (film `appel` dans l'écran épinglé) ; nouveau chapitre « Votre accueil » (film `accueil` : taille d'une carte, horloge et date ajoutées puis échangées).
  - **Les rituels** : film `problemes` (trois objets mis de côté, schéma en barres, illustration, correction).
  - **Les tableaux** : quatre films, `numeration` (une dizaine cassée, puis dix unités entourées qui refont un paquet), `geometrie` (règle sortie, déplacée, trait bleu tracé le long du bord, règle écartée), `operations` (342 − 165 par dégroupement, illustration affichée, explications masquées), `lignages` (taille de la réglure, tableau, cahier, feuille) ; l'onglet « Écriture » est retiré.
  - **Les outils** : cinq films en plein écran de l'application, chacun réduit en bas de l'écran à la fin (le minuteur est rouvert) : `minuteur`, `balancenb`, `droite`, `fractions`, `reglettes` ; balance à plateaux et monnaie retirées de la page.
  - **L'assistant** : nouveau chapitre et film `assistant` (ouverture au survol, tutoriels de l'écran, trois pas d'un tutoriel).
  - **Téléphone** : la barre du haut ne flotte plus (elle reste en haut de la page), sans fond, « Télécharger » en simple lien.
  - **Fabrique** : `filmer.py` réécrit (14 scénarios ; choix d'un fichier sans montrer la fenêtre du système, tracé, points d'un dessin SVG, mode `BROUILLON`, `GLACIS_PAGE`) ; `ranger.py` (affiche prise à une fraction de la durée, médias retirés supprimés) ; `exemples/` (fiche PDF « Compléments à 10 » faite pour la démonstration).
- **Images** : pris sur la page construite de l'essai 6.0.0-beta.13 (même source que `essai/Glacis.html` publié), classe de démonstration, prénoms fictifs ; aucune image retouchée ni générée. `vitrine/` : 7,5 Mo (films de 94 à 853 Ko, chargés seulement quand ils arrivent à l'écran).
- **Validation** : page servie en local et pilotée dans Chromium, 25 contrôles verts deux fois (dont : film de l'appel joué puis arrêté dans l'écran épinglé, passage automatique des onglets, clavier, bouton pause, 17 tuiles, mouvements réduits, barre non flottante à 390 px et partie avec la page) ; aucune erreur JavaScript ; seule réponse en erreur `appli/latest.json` (pas de version stable) ; pas de défilement horizontal à 390, 1366, 1440 et 1920 px ; chaque film relu sur planche d'images. **Non vérifié** : Safari, Firefox, un vrai téléphone.
- **Livraison / état** : poussé sur `claude/vitrine-2` ; aperçu privé mis à jour ; publication du site sur une phrase de Franck.

## 2026-11-19 — Claude — Essai 6.0.0-beta.13 publié (pages et application)

- **Demande / Autorisation** : Franck, 8 h 16 : quatre retouches du logiciel (Piano de lecture retiré, soustraction par dégroupement, piles lisibles dans l'illustration des opérations, erreur d'enregistrement dans les rituels) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `6394de5`, aucune pull request, aucune action en cours ; dépôt source : `essai` à `2bd678f`, contenant l'essai publié précédent (garde de `publier-version.py` passée sans `--forcer`).
- **Réalisation** : `build/publier-version.py` et `build/publier-appli.py --canal essai` depuis le dépôt source : `essai/Glacis.html`, `essai/Glacis - Remplaçant.html`, `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json` ; coquille inchangée ; la page de présentation n'est pas touchée (sa refonte est sur `claude/vitrine-2`).
- **Validation** : action `44493706315` réussie : « versions.json signé : essai 6.0.0-beta.13 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.13_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Uploaded 6 files (31 already uploaded) », « Deployment complete ». Cloudflare (connecteur) : déploiement de production `71c2c2cc`, commit `edc5f49`, « deploy success », alias `glacis-classe.fr` et `www.glacis-classe.fr`. Non relu de l'extérieur. Tests de l'application : journal du dépôt source (104 scénarios verts sur 106 dans la suite, les deux autres corrigés et repassés seuls).
- **Livraison / état** : `main` `edc5f49` ; essai proposé d'office aux postes qui suivent les essais.

## 2026-11-19 — Claude — Nouvelle page de présentation publiée sur glacis-classe.fr (réunion de `claude/site-vitrine`)

- **Demande / Autorisation** : Franck, 1 h 04 : « Publie » (après « Je valide » à 0 h 59, sur la maquette et ses tuiles corrigées).
- **Contrôle préalable** : `main` distant à `490ea60`, contenu dans `claude/site-vitrine` (`7670552`) : avance rapide, sans forçage ; aucune pull request ; aucune action en cours (dernière : `44415823662`, réussie).
- **Réalisation** : réunion des deux commits de la maquette (page, films, captures, polices, fabrique `outils/vitrine/`, copie de `vitrine/` par `outils/signer.py`) et de cette entrée ; aucune page, fiche, coquille ni paquet de l'application modifié : l'essai 6.0.0-beta.12 et Échecs 1.1.0 restent tels quels.
- **Validation** : contrôles de la page et répétition à blanc de `signer.py` : voir les deux entrées suivantes. Action `44426166717` **réussie** (travaux « Application Windows » repris du cache, « publier » réussi) : « versions.json signé : essai 6.0.0-beta.12 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.12_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Uploaded 29 files (8 already uploaded) », « Deployment complete ». Cloudflare (connecteur) : déploiement de production `bee3bbe2`, branche `main`, commit `1cdee99`, état « deploy success », alias `glacis-classe.fr` et `www.glacis-classe.fr` ; zone sans règle de page ni règle de cache (niveau de cache par défaut : les pages HTML ne sont pas gardées). **Non relu de l'extérieur** : l'outil de lecture de l'environnement de travail rend encore l'ancienne page d'accueil (copie en cache de l'outil, vraisemblablement) et refuse les autres fichiers du site ; le shell n'a pas accès au site (refus du mandataire). À confirmer par Franck dans un navigateur (actualiser).
- **Livraison / état** : `main` `1cdee99` ; site en ligne sur https://glacis-classe.fr ; `claude/site-vitrine` identique à `main`, à supprimer par Franck (action « Nettoyer les branches »).

## 2026-11-19 — Claude — Page de présentation : tuiles des outils en vectoriel (`claude/site-vitrine`, rien de publié)

- **Demande / Autorisation** : Franck, 0 h 59 : « Je valide. Petit détail, le détourage des icônes qui apparaissent à la section outil n'est pas très propre. » Pas de phrase de publication : `main` et le site inchangés.
- **Contrôle préalable** : `claude/site-vitrine` à `360821a` ; `main` à `490ea60` ; aucune pull request.
- **Cause** : les tuiles étaient des photos prises dans la fenêtre Outils ; leurs coins gardaient le fond crème opaque de la fenêtre, d'où un liseré clair autour de l'arrondi sur le fond du site.
- **Réalisation** : `captures.py icones` relève dans le menu Outils le nom, les deux couleurs et le dessin SVG de chaque tuile (aucun identifiant, contrôlé) ; `ranger.py` les écrit dans `index.html` (repères `<!--TUILES-->`), redessinées avec les règles de tuile de Glacis (dégradé éclairci à 85 %, arrondi 23 %, liserés, reflets, ombre teintée ; mélanges de couleurs précalculés) ; chiffres des tuiles dans la police Glacis Lecture, comme dans l'application ; 17 images `vitrine/images/outil-*.webp` retirées. `numeration.mp4` refait à l'identique par la fabrique du dépôt (même scénario, relu sur planche).
- **Validation** : capture des tuiles à 3 fois la résolution, bords nets sans liseré ; contrôles de la page repassés (aucun « ERR », aucune erreur JavaScript, seule réponse en erreur `appli/latest.json`, attendue).
- **Livraison / état** : poussé sur `claude/site-vitrine` ; aperçu privé mis à jour.

## 2026-11-19 — Claude — Maquette de la nouvelle page de présentation, animée, avec de vraies images de Glacis (`claude/site-vitrine`, rien de publié)

- **Demande / Autorisation** : Franck, 19 novembre, 0 h 21 : « J'aimerais juste qu'on revoit cette vitrine qu'est le site pour que les visiteurs aient un réel aperçu, voir des animations pour présenter l'appli. Un peu à la manière des présentations sur Apple. » Aucune phrase de publication : maquette sur une branche, `main` et le site inchangés.
- **Contrôle préalable** : `main` à `490ea60` (identique à `claude/glacis-site`) ; aucune pull request dans les deux dépôts ; aucune action en cours. Dépôt source : `essai` `7dfe084` (6.0.0-beta.12), `build/inventaire.py` : aucune branche non inscrite, seul chantier « En cours » : `claude/ma-classe-passerelle` (écartée par Franck) ; rien n'y est modifié. Non observable : un travail local non poussé d'un autre intervenant.
- **Périmètre / chevauchements** : `index.html` (réécrit), `outils/signer.py` (une ligne : copie de `vitrine/`), `DOCUMENTATION.md` (§ 1 et nouveau § 1 bis), `.gitignore` ; nouveaux dossiers `vitrine/` et `outils/vitrine/`. Aucune page, fiche, coquille ni paquet publié n'est touché.
- **Réalisation**
  - **Page** (`index.html`, 46 Ko, aucune dépendance extérieure) : barre en capsule de verre ; en-tête avec l'écran de Glacis qui se redresse au défilement et un reflet en biais (le « glacis ») ; chapitres La journée (texte qui défile, écran épinglé, quatre images), Les rituels, Les tableaux et Les outils (onglets en pilules qui passent seuls au suivant jusqu'au premier clic), grille des 17 outils, Vos données (cartes de verre), Télécharger sur une feuille de cahier (même lecture de `appli/latest.json` puis `appli/essai/latest.json` qu'avant), « Vous utilisiez Ma classe ? » replié, Un logiciel libre (texte de Franck sur l'aide de l'IA conservé mot pour mot). Polices de Glacis (Glacis Lecture, Marelle) servies par le site, avec leurs licences OFL. Thème clair seulement (les images de l'application sont claires).
  - **Images** (`vitrine/`, 2,8 Mo) : six films MP4 (journée, rituels, numération, balance, monnaie, réglettes ; 135 à 331 Ko, 9 à 14 s) et sept captures, pris dans la **vraie application** de l'essai 6.0.0-beta.12 ouverte en classe de démonstration (`essai/Glacis.html?classe-demo`, prénoms fictifs) ; aucune image retouchée ni générée, un point bleu montre les clics ; tuiles des outils photographiées dans le menu Outils.
  - **Fabrique** (`outils/vitrine/` : `filmer.py`, `captures.py`, `ranger.py`, `commun.py`, `LISEZ-MOI.md`) : films pris image par image avec l'horloge de la page pilotée (30 images par seconde), à relancer après une nouvelle version.
  - **Accessibilité** : sans JavaScript, tout est visible (commandes vidéo du navigateur) ; « réduire les animations » : rien ne bouge, films à l'arrêt avec bouton lecture ; bouton pause sur chaque film ; onglets au clavier.
- **Validation** : page servie en local et pilotée dans Chromium, 20 contrôles verts deux fois de suite (écran du haut redressé au défilement, films qui jouent visibles et s'arrêtent hors champ, pas de la journée, passage automatique des onglets puis arrêt au premier clic, clavier, bouton pause, lien « Télécharger Glacis 6.0 · essai 12 pour Windows » lu dans la fiche, 17 tuiles, toutes les images chargées, mouvements réduits) ; aucune erreur JavaScript ; seule réponse en erreur : `appli/latest.json` absent (pas encore de version stable, comme avant) ; pas de défilement horizontal à 390, 1366, 1440 et 1920 px ; captures regardées à 390, 1440 et 1920 px et sans JavaScript ; chaque film relu sur planche d'images. `outils/signer.py` répété à blanc avec une clé jetable : « versions.json signé : essai 6.0.0-beta.12 », « applis.json signé : echecs 1.1.0 (essai) », `_site/vitrine/` présent (43 fichiers), `_site/index.html` identique. `outils/vitrine/filmer.py numeration` et `captures.py accueil` relancés depuis le dépôt (276 images, 137 Ko). **Non vérifié** : Safari, Firefox et un vrai téléphone ; le déploiement Cloudflare (rien n'est envoyé sur `main`) ; les en-têtes de cache des films.
- **Livraison / état** : poussé sur `claude/site-vitrine` ; aperçu privé remis à Franck. À décider par lui avant toute publication : accroches et textes, thème clair seul, mention « environ 3 Mo », choix des films.

## 2026-11-18 — Claude — Rangement de l'installateur quand un seul canal est fabriqué (action 44414904869 en échec)

- **Constat** : action `44414904869` (commit `1235593`) : installateur `Glacis_6.0.0-beta.12_x64-setup-essai.exe` fabriqué (3 177 441 octets), `versions.json` et `applis.json` signés, mais **« manquant dans appli/essai/ »** à la signature : avec un seul installateur téléchargé (plus de canal stable), `actions/download-artifact` le pose directement dans `paquets/`, sans le sous-dossier `appli-essai`. Rien n'a été mis en ligne (le site garde la page d'attente).
- **Correction** : `outils/fabriquer-appli.py --placer` cherche l'installateur dans `paquets/appli-<canal>/` puis dans `paquets/` ; essayé à blanc (installateur factice rangé dans `_site/appli/essai/`). La fabrication est en cache : la nouvelle action la réutilise.
- **Livraison / état** : `main` `b569f4f` ; action `44415823662` **réussie** : fabrication reprise du cache, « versions.json signé : essai 6.0.0-beta.12 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.12_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Success! Uploaded 11 files », « Deployment complete » ; Cloudflare : déploiement de production `b9e96382` (branche `main`, commit `b569f4f`), domaines `glacis-classe.fr` et `www.glacis-classe.fr` actifs. Page d'accueil du site lue de l'extérieur (titre et sections) ; `latest.json` et l'installateur pas lisibles depuis l'environnement de travail (adresse refusée) : non relus.

## 2026-11-18 — Claude — Premier essai de Glacis publié sur glacis-classe.fr : 6.0.0-beta.12 et Échecs 1.1.0

- **Demande / Autorisation** : Franck, 23 h 11 : « Les secrets Cloudflare sont créés dans ma-classe-versions et glacis-classe.fr est actif sur le projet Pages. Choix validés, passerelle non. Tu peux lancer l'étape 3 : réunir le renommage dans essai, suite complète, publier Glacis en essai sur glacis-classe.fr, puis Échecs 1.1.0. »
- **Contrôle préalable** : `main` à `3e2bd45`, aucune pull request, aucune action en cours ; branche `claude/glacis-site` (`ba6af89`) réunie ici par avance rapide. Source : `Ma-classe` `essai` `de28282` (6.0.0-beta.12) ; `Applis-classe` `main` `e291299` (Échecs 1.1.0).
- **Réalisation** : retrait de tout ce qui appartenait à « Ma classe » (`stable/`, `essai/`, `appli/`, `coquille/`, `entrees/`) ; `publier-version.py` et `publier-appli.py --canal essai` (pages `Glacis.html`, `Glacis - Remplaçant.html`, coquille, `appli/essai/latest.json` vers `https://glacis-classe.fr/appli/essai/Glacis_6.0.0-beta.12_x64-setup-essai.exe`) ; Store : `publier.py echecs` (1.1.0, essai), `--retirer evar` et `--retirer dizaines-unites` (décision de Franck : seule Échecs est reprise) ; action : la signature de l'application tourne aussi quand seul le canal d'essai existe (`hashFiles` sur les deux fiches) ; README et consignes au nom de Glacis.
- **Validation** : suite complète de Ma-classe (deux moitiés parallèles) : 105 sur 106, `outils` en échec sous cette charge puis vert deux fois seul ; répétition à blanc ici (`signer.py` avec une clé jetable : « versions.json signé : essai 6.0.0-beta.12 », « applis.json signé : echecs 1.1.0 (essai) » ; `fabriquer-appli.py essai --plan` : à fabriquer ; `stable --plan` : rien).
- **Livraison / état** : envoyé sur `main` (avance rapide, sans forçage) ; action « Publier les mises à jour » : voir l'entrée suivante.

## 2026-11-18 — Claude — Passage à Glacis préparé : site sur glacis-classe.fr (`claude/glacis-site`, rien de publié)

- **Demande / Autorisation** : Franck, 18 novembre : « Les mises à jour et la page de présentation passent sur glacis-classe.fr (Cloudflare Pages) » ; « Publier seulement sur une phrase explicite de Franck ». Aucun envoi sur `main`.
- **Contrôle préalable** : `main` à `3e2bd45` ; aucune pull request ; dernière action (`44381803860`) en échec à `configure-pages` (GitHub Pages désactivé). Cloudflare (lecture seule) : projet Pages `glacis-classe` en envoi direct, branche de production `main` ; domaines `glacis-classe.fr` et `www.glacis-classe.fr` encore « pending ».
- **Réalisation** : action de publication : mise en ligne par `wrangler pages deploy` (outil fixé dans `outils/deploiement/`, secrets `CLOUDFLARE_API_TOKEN` et `CLOUDFLARE_ACCOUNT_ID` à créer) à la place de GitHub Pages ; `outils/signer.py` : canal stable facultatif, copie de `index.html`, `icone.svg`, `_headers` ; `outils/fabriquer-appli.py` : balise `glacis-version` acceptée ; page de présentation de Glacis (`index.html`, `icone.svg`) ; `DOCUMENTATION.md` § 0 (tableau avant / après, ordre des opérations).
- **Validation** : YAML de l'action relu par un analyseur (trois travaux, étapes de mise en ligne en fin de « publier ») ; `npm ci --ignore-scripts` puis `wrangler --version` (4.164.0) dans `outils/deploiement/` ; page de présentation ouverte dans Chromium sans erreur JavaScript, capture regardée. **Non essayé** : l'action elle-même (elle ne tourne que sur `main`), la mise en ligne, la fabrication d'un installateur « Glacis_… ».
- **Livraison / état** : poussé sur `claude/glacis-site` ; `main` et le site inchangés.

## 2026-11-18 — Claude — Essai 6.0.0-beta.11 « Vers Glacis » (site bloqué par GitHub Pages)

- **Demande / Autorisation** : Franck : « Oui, publier l'essai » (réunion des branches terminées : contenus neutres, crédits et licences, export La Forge, thème Glacis seul).
- **Réalisation** : `publier-version.py` et `publier-appli.py --canal essai` depuis `essai` (`f8a0fa1`) de Ma-classe ; commit `66dc45a`.
- **Validation** : suite complète de Ma-classe : 106 scénarios sur 106. Action `44381803860` : installateurs fabriqués et signés, **échec à `configure-pages`** (GitHub Pages désactivé sur ce dépôt) : le site reste à l'essai 8.
- **État** : à la réactivation de Pages (Settings › Pages › Source : GitHub Actions), relancer l'action `44381803860`. Les mises à jour passeront ensuite par glacis-classe.fr (renommage à venir).

## 2026-11-18 — Essai 6.0.0-beta.10 sur le canal d'essai (pages et application) : outils vivants, site non mis à jour (GitHub Pages désactivé)

- **Autorisation :** Franck, 17 novembre, 22 h 40 (« Lance les lots 1 à 3 séparément mais en parallèle. On ne fera pas le lot 4. ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `f96e005` ; aucune pull request ; aucune action en cours ; dernière action (`44202387233`, essai 6.0.0-beta.9) en échec à `configure-pages` (« Not Found ») ; `has_pages` faux. Source : `Ma-classe` `essai` `3d046d3` (contient l'essai 6.0.0-beta.9) ; suite complète locale 105 sur 105.
- **Contenu :** Balance à plateaux et Monnaie (chute, échanger, casser), Tableau de numération en mode Matériel (réserve de blocs à glisser), Droite graduée (pion, bonds au doigt, étiquettes) et Tableau des nombres (puzzle, croix). Coquille inchangée.
- **Livraison :** avance rapide `f96e005..55b5c4f`, sans forçage ; action `44210254629` : `Ma-classe_6.0.0-beta.10_x64-setup-essai.exe` fabriqué (3 104 Ko) et signé, signatures vérifiées comme dans l'application, « versions.json signé : essai 6.0.0-beta.10, stable 5.2.0 » ; **échec de la publication du site** à `configure-pages` (« Get Pages site failed … Not Found »), comme pour l'essai 9 : le site reste à l'essai 8. **À faire par Franck :** réactiver GitHub Pages (Settings › Pages › Source : GitHub Actions), puis relancer l'action `44210254629` (« Re-run all jobs ») : elle publie l'essai 10, qui contient aussi l'essai 9.

## 2026-11-18 — Essai 6.0.0-beta.9 sur le canal d'essai : Ma classe devient un logiciel libre (publication du site bloquée)

- **Autorisation :** Franck, 18 novembre, 0 h (« Oui et complète les crédits », après le choix de la GPL) ; canal d'essai : autorisation permanente du 8 novembre 2026.
- **Contrôle préalable :** `main` à `2802c80` ; aucune action en cours. Source : `Ma-classe` `essai` `aee92a1`.
- **Contenu :** licence GNU GPL version 3 ou ultérieure (`LICENSE`), section Licence du `README.md` (applis du Store sous leur propre licence), pied de page de `index.html` et de `DOCUMENTATION.md` ; pages et coquille 6.0.0-beta.9.
- **Livraison :** avance rapide `2802c80..75c8115`, sans forçage. L'action « Publier les mises à jour » **échoue deux fois** à `configure-pages` (« Get Pages site failed … Not Found ») : GitHub Pages semble désactivé dans les réglages du dépôt ; site non mis à jour, stable inchangé (5.2.0). À réactiver par Franck (Settings › Pages › Source : GitHub Actions), puis relancer l'action (run `44202387233`).

## 2026-11-17 — Essai 6.0.0-beta.8 sur le canal d'essai (pages et application) : pièces et billets dessinés

- **Autorisation :** Franck, 17 novembre, 22 h 58 (« génère les pièces et billets pour qu'ils ressemblent à peu près ») ; canal d'essai : autorisation permanente du 8 novembre 2026.
- **Contrôle préalable :** `main` à `12ed48e` ; aucune action en cours. Source : `Ma-classe` `essai` `0f5a43c` ; suite complète locale 102 sur 102 (avant numérotation), scénarios de version repassés après.
- **Contenu :** pièces et billets de l'outil Monnaie redessinés pour le projet (SVG en aplats, monuments inventés), à la place des reproductions officielles.
- **Livraison :** avance rapide `12ed48e..44b3384`, sans forçage ; action « Publier les mises à jour » réussie ; canal stable inchangé (5.2.0).

## 2026-11-17 — Essai 6.0.0-beta.7 sur le canal d'essai (pages et application) : réglettes Cuisenaire

- **Autorisation :** Franck, 17 novembre, 19 h 36 (« Fais un outil drag and drop avec effets visuels pour avoir un rendu smooth et plus naturel (comme la balance des nombres), qui reprend les cuisenaires avec toutes les fonctions conseillées ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `c04a72d` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `79e7f4c` (réunit les essais 6.0.0-beta.5 et 6.0.0-beta.6) ; suite complète locale 102 sur 102. Coquille inchangée.
- **Contenu :** outil « Réglettes Cuisenaire » dans le menu Outils (glisser-déposer sur le module commun de physique, trains aimantés, Comparer et écarts, Escalier, règle graduée, calculs) ; fenêtre d'outil à manipuler rouverte aussitôt.
- **Livraison :** avance rapide `c04a72d..b5c0646`, sans forçage ; action `44179812414` réussie (« versions.json signé : essai 6.0.0-beta.7, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.7_x64-setup-essai.exe` signé, signature vérifiée comme dans l'application ; stable `Ma-classe_5.2.0_x64-setup.exe` inchangé).

## 2026-11-17 — Essai 6.0.0-beta.6 sur le canal d'essai (pages et application) : outils à manipuler, un même toucher, secousse de refus

- **Autorisation :** Franck, 17 novembre, 19 h 43 (« Fais le lot 0 ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `0c48067` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `7751457` (réunit l'essai 6.0.0-beta.5) ; suite complète locale 101 sur 101 sur la page numérotée.
- **Contenu :** module commun de physique (`coeur/physique.js`) pour les outils à manipuler ; Balance des nombres et Boîtes de 10 branchées dessus, boîte pleine et crochet plein secoués. Coquille inchangée.
- **Livraison :** avance rapide `0c48067..a9b9575`, sans forçage ; action `44170243838` réussie (« versions.json signé : essai 6.0.0-beta.6, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.6_x64-setup-essai.exe` fabriqué (3 234 Ko), signé, signature vérifiée comme dans l'application ; pages publiées).

## 2026-11-17 — Essai 6.0.0-beta.5 sur le canal d'essai (pages et application) : pastilles aux couleurs de Ma classe

- **Autorisation :** Franck, 17 novembre, 19 h 32 (« Oui », à la proposition de passer les pastilles dans une palette propre) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `774f316` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `ae069d7` ; suite complète locale 101 sur 101. Coquille inchangée.
- **Livraison :** avance rapide `774f316..99e4516`, sans forçage ; action `44157449102` réussie (« versions.json signé : essai 6.0.0-beta.5, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.5_x64-setup-essai.exe` fabriqué (3 233 Ko), signé, signature vérifiée comme dans l'application ; pages publiées).

## 2026-11-17 — Essai 6.0.0-beta.4 sur le canal d'essai (pages et application) : fenêtre de l'application aux couleurs de Ma classe

- **Autorisation :** Franck, 17 novembre, 17 h 16 (« Oui, je veux que tu intègres la barre du haut dans le design. J'ai envie que l'encadré dans lequel se trouve l'appli soit en accord avec tout le reste ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `1eb8eef` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `6ed75b7` ; suite complète locale 101 sur 101 (nouveau scénario `cadre_fenetre`).
- **Coquille modifiée :** `tauri.conf.json` (fenêtre principale sans barre de titre : `decorations: false`, `shadow: true`) et `capabilities/default.json` (permissions `minimize`, `toggle-maximize`, `close`, `start-dragging`).
- **Livraison :** avance rapide `1eb8eef..b304761`, sans forçage ; action `44134525761` réussie (« versions.json signé : essai 6.0.0-beta.4, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.4_x64-setup-essai.exe` fabriqué (3 233 Ko) avec la coquille modifiée, signé ; pages publiées).

## 2026-11-17 — Essai 6.0.0-beta.3 sur le canal d'essai (pages et application) : mode TBI/ENI, écrire au tableau et par-dessus l'écran

- **Autorisation :** demande de Franck du 17 novembre, 15 h 27 (« Fais ce mode pour les tableaux, avec mémorisation de l'écriture comme pour les éléments des tableaux. Puis ajoute un mode pour écriture par dessus les autres rituels ou application (comme une surcouche), activable rapidement. Ces modes ne viendraient que en mode tbi. ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `a547929` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `b4bf35c` ; suite complète locale 100 sur 100 (nouveau scénario `mode_tbi` ; `reprise_ecriture` relancé seul après un échec sous la charge).
- **Livraison :** avance rapide `a547929..213270a`, sans forçage ; action `44125041476` réussie (« versions.json signé : essai 6.0.0-beta.3, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.3_x64-setup-essai.exe` fabriqué (3 231 Ko), signé, signature vérifiée comme dans l'application ; pages publiées).

## 2026-11-17 — Essai 6.0.0-beta.2 sur le canal d'essai (pages et application) : outils à manipuler dans le menu Outils

- **Autorisation :** Franck, 17 novembre, 12 h 35 (« Ils doivent être dans Outils pas un tableau à part ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `d31a374` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `1afd051` ; suite complète locale 99 sur 99.
- **Livraison :** avance rapide `d31a374..2a0afdb`, sans forçage ; action `44090545283` réussie (« versions.json signé : essai 6.0.0-beta.2, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.2_x64-setup-essai.exe` signé, signature vérifiée comme dans l'application ; pages publiées).

## 2026-11-17 — Essai 6.0.0-beta.1 sur le canal d'essai (pages et application) : casse en forme de paquet, tableau « Manipuler »

- **Autorisation :** demande de Franck du 17 novembre, 10 h 32 (casse des barres de 10 : « la forme globale du paquet est conservée, mais seulement, les unités sont espacées » ; nouveaux outils à glisser-déposer : boîtes de 10 jetons, balance des nombres, triangle des opérations) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `c90cfa3` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `66e113f` ; suite complète locale 99 sur 99 (nouveau scénario `manipuler`).
- **Premier numéro en versionnage sémantique :** `6.0.0-beta.1` (« 6.0 · essai 1 »), lu par la coquille 5.2.51 publiée juste avant.
- **Livraison :** avance rapide `c90cfa3..0d5cedc`, sans forçage ; action `44069168136` réussie (« versions.json signé : essai 6.0.0-beta.1, stable 5.2.0 » ; `Ma-classe_6.0.0-beta.1_x64-setup-essai.exe` signé, signature vérifiée comme dans l'application ; pages publiées).

## 2026-11-17 — Essai 5.2.51 sur le canal d'essai (pages et application) : numéros de version vers la 6.0, outils prêts pour les pré-versions

- **Autorisation :** Franck, 17 novembre, 0 h 28 (« Go option b alors » : versionnage sémantique, essais `6.0.0-beta.N`) ; règle permanente du canal d'essai (8 novembre).
- **Contrôle préalable :** `main` à `5f36e3f` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `4da565f` ; suite complète locale 98 sur 98.
- **Outils :** `outils/signer-appli.py` lit un numéro avec suffixe dans le nom de l'installateur (`Ma-classe_6.0.0-beta.1_x64-setup-essai.exe`) ; `outils/fabriquer-appli.py` (`trois`) garde le suffixe ; `DOCUMENTATION.md` : numéros et ordre. Vérifié : expression du nom sur 5.2.51, 6.0.0-beta.1 et 6.0.0.
- **Essai de transition :** la coquille 5.2.51 apprend à l'application installée les numéros `6.0.0-beta.N` ; l'essai suivant portera ce numéro.
- **Livraison :** avance rapide `5f36e3f..79ef7ad`, sans forçage ; action `43989759974` réussie (« versions.json signé : essai 5.2.51, stable 5.2.0 », installateur d'essai 5.2.51 fabriqué avec la nouvelle coquille, signé et vérifié comme dans l'application ; stable inchangé).

## 2026-11-17 — Essai 5.2.50 sur le canal d'essai (pages et application) : couleurs et forme des unités (Tableaux › Numération), séries de calcul complètes

- **Autorisation :** demande de Franck du 16 novembre, 23 h 04 (couleurs des unités, forme des paquets défaits, option debout / couché, Calcul mental figé en CP, contrôle hors CP) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `b550dd2` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `336a0d5` ; suite complète locale 98 sur 98.
- **Livraison :** avance rapide `b550dd2..4d389cc`, sans forçage ; action `43976782590` réussie (« versions.json signé : essai 5.2.50, stable 5.2.0 », installateur d'essai 5.2.50 signé et vérifié, pages publiées).

## 2026-11-16 — Essai 5.2.49 sur le canal d'essai (pages et application) : outil Tableau de numération animé

- **Autorisation :** réponse de Franck du 16 novembre, 19 h 01 (« Ca me va. Applique ça dans l'application », sur la proposition d'animer l'outil Tableau de numération) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `6358e1e` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `6d00aa8` ; suite complète locale 98 sur 98.
- **Livraison :** avance rapide `6358e1e..52415aa`, sans forçage ; action `43933584643` réussie (« versions.json signé : essai 5.2.49, stable 5.2.0 », installateur d'essai 5.2.49 signé et vérifié, pages publiées).

## 2026-11-16 — Essai 5.2.48 sur le canal d'essai (pages et application) : paquet et casse animés (Tableaux › Numération)

- **Autorisation :** demandes de Franck du 16 novembre, 16 h 19 et 17 h 07 (« un effet visuel plus rapide et qui fonctionne avec les représentations déjà utilisées sur le tableau numération ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `0d079cc` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `27e1ecd` ; suite complète locale 98 sur 98.
- **Livraison :** avance rapide `0d079cc..d7cd1ea`, sans forçage ; action `43913914056` réussie (« versions.json signé : essai 5.2.48, stable 5.2.0 », installateur d'essai 5.2.48 signé et vérifié, pages publiées).

## 2026-11-15 — Essai 5.2.47 sur le canal d'essai (pages et application) : pauses déplaçables, À propos sans IA, lecteur audio retiré

- **Autorisation :** demandes de Franck du 15 novembre, 16 h 27 à 16 h 40 (mention de l'IA retirée de Réglages › À propos, présentation seulement ; lecteur audio retiré ; erreur « fichier illisible reglages/postes/._… » ; récréations et pause méridienne déplaçables) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `9298e6a` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `42eea93` ; suite complète locale 98 sur 98.
- **Documentation :** `DOCUMENTATION.md`, point 8 : l'application ne mentionne plus l'aide de l'IA ; la mention reste sur la page de présentation et dans le README (inchangés).
- **Livraison :** avance rapide `9298e6a..61ac3ab`, sans forçage ; action `43736332836` réussie (« versions.json signé : essai 5.2.47, stable 5.2.0 », installateur d'essai 5.2.47 signé et vérifié, pages publiées).

## 2026-11-15 — Essai 5.2.46 sur le canal d'essai (pages et application) : rituels en cartes, lots 2 et 3, corrigé du plan

- **Autorisation :** demande de Franck du 15 novembre, 10 h 37 (plan du Nombre du jour, corrigé du plan au tableau, « Puis fais les derniers lots ») ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `b9a8132` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `72a4f67` ; suite complète locale 97 sur 97.
- **Livraison :** avance rapide `b9a8132..42ec6e2`, sans forçage ; action `43704752920` réussie (« versions.json signé : essai 5.2.46, stable 5.2.0 », installateur d'essai 5.2.46 signé et vérifié, pages publiées).

## 2026-11-15 — Essai 5.2.45 sur le canal d'essai (pages et application) : rituels en cartes, lot 1

- **Autorisation :** demande de Franck du 15 novembre, 8 h 22 et 8 h 38 (enrichir les rituels comme le Calcul mental ; lot 1 : Fluence, Nombre du jour, Date du jour, plans sans prénom) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `1a7ea76` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `b2122a8` ; suite complète locale 96 sur 97 (`ergonomie`, fragile sous charge, vert seul et après numérotation).
- **Livraison :** avance rapide `1a7ea76..e442d70`, sans forçage ; action `43695559864` réussie (« versions.json signé : essai 5.2.45, stable 5.2.0 », installateur d'essai 5.2.45 signé et vérifié, pages publiées).

## 2026-11-15 — Essai 5.2.44 sur le canal d'essai (pages et application) : journée validée par l'enseignant, calcul mental

- **Autorisation :** demande de Franck du 14 novembre, 23 h 30 (le créneau de la journée ne change qu'à la validation de l'enseignant, l'assistant propose de valider ; démonstration de fin de journée sans ½ ni ✕ ; Calcul mental : 6 à 12 calculs, minuteur avec la nouvelle série, couleurs des lignes, plan à plastifier) ; règle permanente du canal d'essai. Stable inchangé.
- **Contrôle préalable :** `main` à `21a85f0` ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `a42611e` ; suite complète locale 96 sur 96.
- **Livraison :** avance rapide `21a85f0..05c8426`, sans forçage ; action `43656934139` réussie (« versions.json signé : essai 5.2.44, stable 5.2.0 », installateur d'essai 5.2.44 signé et vérifié, pages publiées).

## 2026-11-14 — Essai 5.2.43 (pages et application) ; actions de publication sur leurs dernières versions (Node 24)

- **Autorisation :** Franck, 21 h 48 : « Fais : Deux postes ouverts en même temps, Lecteur PDF, lot 4, Petite dette » (la petite dette comprend les actions encore en Node 20) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` à `b93740e` (historique réécrit) ; aucune pull request ; aucune action en cours. Source : `Ma-classe` `essai` `3cb08d2` ; suite complète locale 95 sur 95.
- **Actions :** checkout 7.0.1, setup-python 7.1.0, setup-node 7.1.0, cache 6.1.0, upload-artifact 7.0.2, download-artifact 8.0.2, configure-pages 6.0.0, upload-pages-artifact 5.0.0 (fichiers cachés exclus : le site n'en a pas), deploy-pages 5.0.1, rust-cache 2.9.3, toutes désignées par leur commit ; Node 24 pour les outils (`DOCUMENTATION.md`). Essai préalable sur la branche de fabrication seule `claude/fabrication-node24` (action `43640091211`, réussie : installateur recompilé, `npm ci`, `--locked`, chaîne de signature à blanc bonne).
- **Livraison :** avance rapide `b93740e..ee4da6f`, sans forçage ; action `43646060907` réussie avec les nouvelles actions (« versions.json signé : essai 5.2.43, stable 5.2.0 », installateur 5.2.43 signé et vérifié, pages déployées) ; plus d'avertissement Node 20.
- **Reste :** branche `claude/fabrication-node24` (fabrication seule) à supprimer avec les autres par l'action « Nettoyer les branches ». Avis de GitHub : `ubuntu-latest` passe à Ubuntu 26 progressivement ; rien à faire tant que la publication réussit.

## 2026-11-14 — Historique du dépôt public réécrit : adresse e-mail personnelle remplacée (S4 de l'audit)

- **Autorisation :** Franck, 14 novembre, 21 h 25 : « Ne réécris pas l'historique si c'est en privé, mais en public oui. »
- **Contrôle préalable :** `main` à `097a815` (journal de l'essai 5.2.42, publié par une autre conversation à 21 h 19) ; aucune action en cours sur `main` ; aucune pull request. Adresse personnelle trouvée dans **un seul commit** (`0accc7a`, 7 novembre 2026, « Ma classe 5.0.4 : assistant sans IA sur le canal d'essai », auteur et committer), contenu dans les 15 branches.
- **Réalisation :** copie miroir, `git filter-repo --mailmap` (adresse personnelle → `Harry-Safe@users.noreply.github.com`, nom « Franck VARAULT ») ; rien d'autre changé (les commits signés « Claude » et les anciennes lignes de co-écriture restent, comme le veut `AGENTS.md`). Contrôle : pour chacune des 15 branches, l'arbre de fichiers réécrit est **identique** à l'ancien ; plus aucune adresse personnelle dans l'historique. Envoi forcé de chaque branche avec `--force-with-lease` (ancien identifiant exigé) ; les 15 branches distantes vérifiées une à une. `main` : `097a815` → `11eb908`.
- **Publication :** l'envoi de `main` a relancé l'action `43637597753` : réussie (« versions.json signé : essai 5.2.42, stable 5.2.0 », installateurs stable et d'essai signés et vérifiés) ; aucun contenu changé.
- **Suites :** correspondance ancien → nouvel identifiant dans `historique/commits-reecrits-2026-11-14.txt` (les journaux gardent les anciens identifiants) ; exception notée dans `AGENTS.md` ; **toute copie de ce dépôt faite avant doit être re-clonée** (une conversation qui garderait l'ancienne copie verrait son envoi refusé, sans perte). Limite : GitHub peut encore montrer l'ancien commit à qui connaît son identifiant exact, jusqu'à son nettoyage ; seul le support de GitHub peut l'accélérer.

## 2026-11-14 — Essai 5.2.42 sur le canal d'essai (pages et application) : fichiers et sites dans le dock, nouveau site

- **Autorisation :** demande de Franck du 14 novembre, 20 h 12 (fichiers et sites gardés dans le dock, ampoule plus rentrée, « Nouveau site » ouvert dans le navigateur par défaut, tutoriels à jour) ; règle permanente du canal d'essai.
- **Contrôle préalable :** `main` à `cea3bbf` ; aucune pull request. Source : `Ma-classe` `essai` `e0ea4d1` ; suite complète locale 90 sur 94 avant numérotation, les 4 scénarios en échec corrigés (textes des tutoriels, tests mis à jour) puis verts relancés seuls ; scénarios sensibles à la version relancés après.
- **Livraison :** avance rapide `cea3bbf..4caedfc`, sans forçage ; action `43636536987` réussie (installateur d'essai 5.2.42 signé et vérifié, pages publiées).

## 2026-11-14 — Essai 5.2.41 sur le canal d'essai (pages et application) : séances rangées et notes sur l'Accueil

- **Autorisation :** demande de Franck du 14 novembre, 18 h 29 (séances des Tableaux et des Rituels rangées, assistant plus discret, widget Notes lié aux Rappels) ; règle permanente du canal d'essai.
- **Contrôle préalable :** `main` à `59fc44f` ; aucune pull request. Source : `Ma-classe` `essai` `2eab2fb` ; suite complète locale 92 sur 93 avant numérotation, le scénario en échec mis à jour pour le menu commun puis vert ; scénarios sensibles à la version relancés après.
- **Livraison :** avance rapide `59fc44f..cea3bbf`, sans forçage ; action `43627101673` réussie (installateur d'essai 5.2.41 signé et vérifié, pages publiées).

## 2026-11-14 — Essai 5.2.40 sur le canal d'essai (pages et application) : icônes, dock et problèmes à manipuler

- **Autorisation :** Franck, 14 novembre, 17 h 06 : correction illustrée, « Manipuler », cadran dans le sens des aiguilles, et « j'aimerais que tu mixtes avec la mise à jour de design (icone et barre qu'on a fait dans une autre conversation) » ; règle permanente du canal d'essai.
- **Contrôle préalable :** `main` à `1c9f747` ; aucune pull request. Source : `Ma-classe` `essai` `e57aba2` (réunit `claude/icones-dock` et `claude/illustrer-manipuler`) ; suite complète locale 92 sur 92 avant numérotation, scénarios sensibles à la version relancés après.
- **Livraison :** avance rapide `1c9f747..ed85f2b`, sans forçage ; action `43619347297` réussie (installateur d'essai 5.2.40 signé et vérifié, pages publiées).

## 2026-11-14 — Essai 5.2.39 sur le canal d'essai (pages et application) : balance, minuteur et schémas illustrés

- **Autorisation :** demande de Franck du 14 novembre (balance en glisser-déposer, minuteur affiné aux durées modulables, option « Illustrer » des schémas de problèmes) ; règle permanente du canal d'essai.
- **Contrôle préalable :** `main` à `0d6bf4a` ; aucune pull request. Source : `Ma-classe` `essai` `667f8ef` ; suite complète locale 90 sur 91 avant les derniers correctifs (ordre d'une étape du tutoriel du minuteur, sens du widget Minuteur), scénarios concernés relancés ensuite (voir le journal de `Ma-classe`).
- **Livraison :** avance rapide `0d6bf4a..d4e47f9`, sans forçage ; action `43607501146` réussie (installateur d'essai 5.2.39 signé et vérifié, pages publiées).

## 2026-11-13 — Essai 5.2.38 sur le canal d'essai (pages et application) : micro et caméra des anciens sites coupés

- **Autorisation :** Franck : « Oui, couper » (micro et caméra des sites enregistrés avant le 5 novembre) ; règle permanente du canal d'essai. Stable non concerné : Franck prévoit une **version 6.0** de référence (« on cumule les nouveaux en beta »), sans stable intermédiaire.
- **Contrôle préalable :** `main` à `dd4d923` ; aucune pull request. Source : `Ma-classe` `essai` `c1d658f` ; suite complète locale 90 sur 90 avant numérotation, scénarios sensibles à la version relancés après.
- **Livraison :** avance rapide `dd4d923..5309881`, sans forçage ; action `43514850423` réussie (« versions.json signé : essai 5.2.38, stable 5.2.0 », installateur 5.2.38 signé et vérifié).

## 2026-11-13 — Essai 5.2.37 (pages et application) : remise en ordre et fiabilité ; « Essai du pont » retiré du Store

- **Autorisation :** Franck : « Fais les trois derniers lots » (lots D, E, F de l'audit) ; règle permanente du canal d'essai. Stable non publié (lot E préparé, en attente de Franck).
- **Contrôle préalable :** `main` à `9625e72` (journal de l'essai 5.2.36) ; aucune pull request. Source : `Ma-classe` `essai` `91aaee7` (5.2.36 + `claude/lots-d-e-f`), numérotée par `build/numeroter-essai.py` ; suite complète locale 89 sur 90 (`reprise_ecriture`, course de minutage connue, verte seule et sous charge 8 fois sur 8), scénarios sensibles à la version relancés après numérotation.
- **Préparation :** `publier-version.py --canal essai`, `publier-appli.py --canal essai` ; `outils/publier.py --retirer essai-pont … --canal essai` d'`Applis-classe` (entrée et paquet retirés) ; nouvelle action `.github/workflows/nettoyer-branches.yml`, **à lancer à la main** (la suppression de branches est refusée aux assistants) ; `DOCUMENTATION.md`.
- **Livraison :** avance rapide `9625e72..38e3827`, sans forçage ; action `43504076972` réussie (« versions.json signé : essai 5.2.37, stable 5.2.0 », catalogue sans `essai-pont`, installateur 5.2.37 signé et vérifié).
- **À faire par Franck :** Actions › Nettoyer les branches › Run workflow : d'abord « non » (liste), puis « oui ».

## 2026-11-13 — Lot C de l'audit de sécurité : chaîne de signature fixée, puis essai 5.2.36 (pages et application)

- **Autorisation :** Franck : « Fais le lot C », en réponse au plan qui annonçait que ce lot modifie ce dépôt et qu'un envoi sur `main` republie le site ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` à `77a21a6` (journal de l'essai 5.2.35) ; aucune pull request. Source de l'essai : `Ma-classe` `essai` `cf0291a` (5.2.35 + `claude/lot-c-signature`), numérotée par `build/numeroter-essai.py` ; suite complète locale 90 verts sur 90.
- **Chaîne de signature (S6) :** actions désignées par leur commit ; `outils/exigences.txt` (`cryptography` 50.0.2, `cffi` 2.1.1, `pycparser` 3.12, empreintes exigées) ; outil de signature installé par `npm ci --ignore-scripts` depuis `outils/signature/package-lock.json` avant que la clé soit dans l'environnement ; `signer-appli.py` revérifie chaque signature avec la `CLE_MAJ` de la coquille (ancienne clé seulement par `outils/cle-precedente.txt`, pendant un changement de clé) et essaie toute la chaîne avec une clé jetable sur les branches de fabrication (`--a-blanc`) ; fabrication par `npm ci --ignore-scripts` et `cargo --locked` (numéro reporté dans `Cargo.lock`). Documentation : `DOCUMENTATION.md`.
- **Essais avant publication :** branche de fabrication seule `claude/fabrication-lot-c` (action `43487615070`, réussie) : installateur d'essai recompilé avec `npm ci` et `--locked`, chaîne à blanc bonne pour les deux canaux.
- **Livraison 1, chaîne seule :** avance rapide de `main` `77a21a6..6549802`, sans forçage ; action `43488323351` réussie : « signature vérifiée comme dans l'application » pour 5.2.0 et 5.2.35 avec la vraie clé.
- **Livraison 2, essai 5.2.36 :** `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (coquille avec `package-lock.json`, 18 fichiers) ; avance rapide `6549802..f8ce401` ; action `43494284901` réussie (installateur 5.2.36 fabriqué par `npm ci` et `cargo --locked`, « versions.json signé : essai 5.2.36, stable 5.2.0 », signature vérifiée avant publication).
- **Reste :** branches de fabrication `claude/fabrication-lot-b`, `-lot-b-2` et `-lot-c` non supprimées (accès en écriture refusé) ; sans effet sur les publications. Les actions annoncent la fin de Node 20 sur les runners (forcées en Node 24) : à suivre lors d'une prochaine mise à jour des actions.
- **À vérifier sur le PC :** la mise à jour vers 5.2.36 s'installe ; un site épinglé (Solaire) s'affiche et se connecte toujours dans Ma classe.

## 2026-11-13 — Essai 5.2.35 sur le canal d'essai (pages et application) : sécurité de l'application Windows

- **Autorisation :** Franck : « Corrigé ce qu'il faut et fait le lot b » (lot B de l'audit de sécurité) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `1800ffc` (journal de l'essai 5.2.34) ; aucune pull request. Source : `Ma-classe` `essai` `994ac0b` (5.2.34 + `claude/lot-b-application`, réunie avec la 5.2.34 publiée entre-temps), numérotée par `build/numeroter-essai.py` ; suite complète locale 90 verts sur 90 ; coquille compilée pour Windows au préalable par la branche de fabrication seule `claude/fabrication-lot-b-2` (action `43458300778`, rien de signé ni publié).
- **Préparation :** `publier-version.py --canal essai` puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`994ac0b`), `appli/essai/latest.json`, coquille d'essai (`lib.rs`, `tauri.conf.json`, `chemins.rs` nouveau).
- **Livraison :** avance rapide de `main` `1800ffc..b239835`, sans forçage. Action « Publier les mises à jour » `43464627231` réussie (« versions.json signé : essai 5.2.35, stable 5.2.0 », `Ma-classe_5.2.35_x64-setup-essai.exe` fabriqué et signé, pages déployées).
- **Reste :** branches `claude/fabrication-lot-b` et `claude/fabrication-lot-b-2` (fabrication seule) non supprimées, l'accès en écriture le refusant ; sans effet sur les publications.
- **À vérifier sur le PC :** après la mise à jour, l'application s'ouvre sur le dossier « Ma classe » sans le redemander ; PDF, Word, images, Accueil et applis du Store fonctionnent ; un site extérieur s'ouvre toujours dans sa fenêtre.

## 2026-11-13 — Essai 5.2.34 sur le canal d'essai (pages et application) : applis du Store, dossier retrouvé

- **Autorisation :** Franck, en classe, après « Dossier « Ma classe » introuvable » à l'ouverture d'une appli du Store : « Oui rapidement s'il te plait » (correctif en essai) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `017588b` (journal de l'essai 5.2.33) ; aucune pull request. Source : `Ma-classe` `essai` `d131409` (5.2.33 + `claude/dossier-retenu-applis`), numérotée par `build/numeroter-essai.py` ; suite complète locale 89 verts sur 89 sur la branche de travail.
- **Préparation :** `publier-version.py --canal essai` (garde passée, configuration d'exemple seule) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`d131409`), `appli/essai/latest.json`, `coquille/essai/…/lib.rs` (commande `reprendre_dossier`) ; stable et coquille stable inchangés.
- **Livraison :** avance rapide de `main` `017588b..9e6a2ed`, sans forçage. Action « Publier les mises à jour » `43453894238` réussie (installateur d'essai 5.2.34 fabriqué et signé, pages déployées) ; `appli/latest.json` et `entrees/stable.json` toujours en 5.2.0.
- **À vérifier sur le PC :** après la mise à jour de l'application d'essai, une appli du Store s'ouvre sans avoir à rechoisir le dossier.

## 2026-11-13 — Essai 5.2.33 sur le canal d'essai (pages et application) : sécurité, fichiers piégés

- **Autorisation :** Franck : « Fais le lot a » (lot A de l'audit de sécurité) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `e15bb15` (journal de l'essai 5.2.32) ; aucune pull request. Source : `Ma-classe` `essai` `d61f95e` (5.2.32 + `claude/fichiers-pieges` + `claude/donnees-personnelles`), numérotée par `build/numeroter-essai.py` ; suite complète locale 88 verts sur 89, l'échec (`accueil_widgets_culture`, fenêtre d'accueil du remplaçant ouverte en retard sur une machine chargée) sans fichier commun avec le lot, scénario rendu patient et vert seul deux fois.
- **Préparation :** `publier-version.py --canal essai` (garde passée, configuration d'exemple seule) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`d61f95e`), `appli/essai/latest.json` ; stable, coquille et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `e15bb15..280c44e`, sans forçage. Action « Publier les mises à jour » `43433790967` réussie (« versions.json signé : essai 5.2.33, stable 5.2.0 », `Ma-classe_5.2.33_x64-setup-essai.exe` signé).
- **À vérifier sur le PC :** ouvrir une séance de tableau enregistrée et un Word des Documents (rien ne doit être refusé à tort).

## 2026-11-13 — Essai 5.2.32 sur le canal d'essai (pages et application) : billets sans la mention SPECIMEN

- **Autorisation :** Franck : « Pas de mention spécimen, car c'est pour afficher au tableau seulement, pour des enfants. » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `2589475` (journal de l'essai 5.2.31). Source : `Ma-classe` `essai` `e833c82` (5.2.31 + `claude/billets-sans-specimen`), numérotée par `build/numeroter-essai.py` ; suite complète locale 88 verts sur 88.
- **Préparation :** `publier-version.py --canal essai` (garde passée, configuration d'exemple seule) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`e833c82`), `appli/essai/latest.json` ; stable, coquille stable et catalogue inchangés.
- **Livraison :** avance rapide de `main` `2589475..b9fad11`, sans forçage. Action « Publier les mises à jour » `43389457124` réussie (« versions.json signé : essai 5.2.32, stable 5.2.0 »).

## 2026-11-13 — Essai 5.2.31 sur le canal d'essai (pages et application) : Accueil, mot et phrase du jour, ce jour-là, carte et œuvre

- **Autorisation :** Franck : « Lance les deux lots en parallèle » (lots 3 et 4 des widgets de l'Accueil) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `96cd9df` (journal de l'essai 5.2.30). Source : `Ma-classe` `essai` `8e9cddc` (5.2.30 + `claude/accueil-widgets-lot3` + `claude/accueil-widgets-lot4`), numérotée par `build/numeroter-essai.py` ; suite complète locale 87 verts sur 88, le test en échec (attente trop courte sous charge) vert seul et rendu plus patient, voir le journal du dépôt source.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`8e9cddc`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `96cd9df..5d64b0a`, sans forçage. Action « Publier les mises à jour » `43385277864` réussie (« versions.json signé : essai 5.2.31, stable 5.2.0 », `Ma-classe_5.2.31_x64-setup-essai.exe`).
- **À vérifier sur le PC :** lisibilité au vidéoprojecteur de la phrase analysée et de la carte.

## 2026-11-13 — Essai 5.2.30 sur le canal d'essai (pages et application) : outils plus légers et plus justes

- **Autorisation :** Franck : « Fais ça, lance les en parallèle chacune sur sa branche. On garde le lot 5 pour la fin. » (lots 1 à 3 de l'audit des outils) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `01a5db6` (journal de l'essai 5.2.29). Source : `Ma-classe` `essai` `435eecb` (5.2.29 + audit des outils + `claude/outils-lot1-vieux-pc`, `claude/outils-lot2-exactitude`, `claude/outils-lot3-billets`), numérotée par `build/numeroter-essai.py` ; suite complète locale 86 verts sur 86.
- **Préparation :** `publier-version.py --canal essai` (garde passée, configuration d'exemple seule) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`435eecb`), `appli/essai/latest.json` ; stable, coquille stable et catalogue inchangés.
- **Livraison :** avance rapide de `main` `01a5db6..0f89144`, sans forçage. Action « Publier les mises à jour » `43378928960` : installateurs fabriqués, mais déploiement des pages refusé par GitHub (« Fetching artifact metadata failed », puis, à la relance du seul travail, « Multiple artifacts named github-pages ») ; nouveau lancement manuel `43379463463` : même refus ; troisième lancement `43379811497`, deux minutes plus tard : réussi (« versions.json signé : essai 5.2.30, stable 5.2.0 », `Ma-classe_5.2.30_x64-setup-essai.exe`). Aucun fichier retouché entre les lancements.
- **À vérifier sur le PC :** fluidité de l'Accueil et des fenêtres sur le PC de classe (gain mesuré seulement en simulation) ; billets marqués SPECIMEN dans la Monnaie et la numération des Tableaux.

## 2026-11-13 — Essai 5.2.29 sur le canal d'essai (pages et application) : Accueil, widgets de tous niveaux

- **Autorisation :** Franck : « Fais les lots 1 et 2 » (widgets de l'Accueil utiles jusqu'au CM2) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `3fd107c` (journal de l'essai 5.2.28). Source : `Ma-classe` `essai` `0e49999` (5.2.28 + `claude/accueil-widgets-niveaux`), numérotée par `build/numeroter-essai.py` ; suite complète locale sur l'essai réuni : 84 verts sur 84.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`0e49999`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `3fd107c..4726223`, sans forçage. Action « Publier les mises à jour » `43331081410` réussie (« versions.json signé : essai 5.2.29, stable 5.2.0 », `Ma-classe_5.2.29_x64-setup-essai.exe`).
- **À vérifier sur le PC :** les cinq nouveaux widgets au vidéoprojecteur (lisibilité du calcul mental en petite taille).

## 2026-11-12 — Essai 5.2.28 sur le canal d'essai (pages et application) : l'assistant s'occupe de la fin de semaine, de la fin de période et de l'entretien

- **Autorisation :** Franck : « Fais le lot 6 » (audit de l'assistant) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `eac37c2` (journal de l'essai 5.2.27, source `cf0fe1a`). Source : `Ma-classe` `essai` `85bf16c` (5.2.27 + `claude/assistant-lot-6`), numérotée par `build/numeroter-essai.py` ; suite complète locale 84 verts sur 84 sur la branche de travail (`436ce6c`), scénarios rapides relancés sur l'essai numéroté.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, identiques), `entrees/essai.json`, `entrees/essai.source` (`85bf16c`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `eac37c2..4d29bb4`, sans forçage. Action « Publier les mises à jour » `43320918571` réussie (« versions.json signé : essai 5.2.28, stable 5.2.0 », `Ma-classe_5.2.28_x64-setup-essai.exe` signé).
- **À vérifier sur le PC :** la carte « Applis à mettre à jour » (testée avec un catalogue simulé dans le navigateur).

## 2026-11-12 — Essai 5.2.27 sur le canal d'essai (pages et application) : classe de démonstration et tutoriels où l'on fait le geste

- **Autorisation :** Franck : « Fais le lot 5 » (audit de l'assistant) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `1f8418b` (journal de l'essai 5.2.26, source `b4b11c6`). Source : `Ma-classe` `essai` `cf0fe1a` (5.2.26 + `claude/assistant-lot-5`), numérotée par `build/numeroter-essai.py` ; suite complète locale 83 verts sur 83 sur la branche de travail (`8284288`), scénarios rapides relancés sur l'essai numéroté.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, identiques), `entrees/essai.json`, `entrees/essai.source` (`cf0fe1a`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `1f8418b..2626c79`, sans forçage. Action « Publier les mises à jour » `43310288322` réussie (« versions.json signé : essai 5.2.27, stable 5.2.0 », `Ma-classe_5.2.27_x64-setup-essai.exe` signé).
- **À vérifier sur le PC :** la classe de démonstration s'ouvre dans un cadre ; elle n'a été testée que dans le navigateur, pas dans l'application Windows.

## 2026-11-12 — Essai 5.2.26 sur le canal d'essai (pages et application) : recherche dans Ma classe (Ctrl K) et vingt nouveaux tutoriels

- **Autorisation :** Franck : « Fais les lots 3 et 4 » (audit de l'assistant) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `cbe4390` (journal de l'essai 5.2.25, source `870963c`). Source : `Ma-classe` `essai` `b4b11c6` (5.2.25 + `claude/assistant-lots-3-4`), numérotée par `build/numeroter-essai.py` ; suite complète locale 81 verts sur 82 sur la branche de travail, le 82e (`assistant_sonde`) adapté dans le scénario seul et vert sur la même page ; après numérotation, `mises_a_jour`, `chargement`, `assistant_recherche`, `assistant_sonde` et `applis` verts.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, identiques), `entrees/essai.json`, `entrees/essai.source` (`b4b11c6`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `cbe4390..36d1c8d`, sans forçage. Action « Publier les mises à jour » `43298839628` réussie (« versions.json signé : essai 5.2.26, stable 5.2.0 », `Ma-classe_5.2.26_x64-setup-essai.exe` signé).

## 2026-11-12 — Essai 5.2.25 sur le canal d'essai (pages et application) : l'assistant agit (bilan, reports, cantine, métiers, rapport)

- **Autorisation :** Franck : « Prends en compte les derniers changements opérés et fais le lot 2 » (audit de l'assistant) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `0317943` (journal de l'essai 5.2.24, source `f3de8d3`). Source : `Ma-classe` `essai` `870963c` (5.2.24 + `claude/assistant-lot-2`), numérotée par `build/numeroter-essai.py` ; suite complète locale 81 sur 81 sur la branche de travail, « Tout est bon. » ; après numérotation, `mises_a_jour`, `chargement`, `assistant_actions` et `assistant` verts.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, identiques), `entrees/essai.json`, `entrees/essai.source` (`870963c`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `0317943..e2bfac7`, sans forçage. Action « Publier les mises à jour » `43282328765` réussie (« versions.json signé : essai 5.2.25, stable 5.2.0 », `Ma-classe_5.2.25_x64-setup-essai.exe` signé).

## 2026-11-12 — Essai 5.2.24 sur le canal d'essai (pages et application) : fiches de préparation ; « En ce moment » et « Consignes » lisent la fiche

- **Autorisation :** Franck, 12 novembre, 16 h 58 : « Je veux que le widget En ce moment ainsi que Consigne change. Les deux doivent désormais partager la même chose : une fiche de préparation simplifiée. » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `a7cec66` (journal de l'essai 5.2.23, source `96e875a`). Source : `Ma-classe` `essai` `f3de8d3` (5.2.23 + `claude/fiches-preparation` + le commit de journal de l'essai 5.2.23), numérotée par `build/numeroter-essai.py` ; suite complète locale sur l'essai numéroté : 79 verts sur les 79 lancés, le 80e (`fiches_preparation`, coupé par la limite de temps de la suite) vert 2 fois sur 2 seul, sur la même page.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, identiques entre elles et à la page testée, même empreinte), `entrees/essai.json`, `entrees/essai.source` (`f3de8d3`), `appli/essai/latest.json` ; stable, coquille et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `a7cec66..e3d3761`, sans forçage. Action « Publier les mises à jour » `43268821796` réussie (« versions.json signé : essai 5.2.24, stable 5.2.0 », `Ma-classe_5.2.24_x64-setup-essai.exe` signé ; stable `Ma-classe_5.2.0_x64-setup.exe` inchangé).

## 2026-11-12 — Essai 5.2.23 sur le canal d'essai (pages et application) : assistant, point du jour, pastille du robot et sonde

- **Autorisation :** Franck : « Je te donne mon accord, effectue les lots 0 et 1 » (audit de l'assistant) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `10771ee` (journal de l'essai 5.2.22, source `85f99f1`). Source : `Ma-classe` `essai` `96e875a` (5.2.22 + `claude/assistant-lots-0-1`), numérotée par `build/numeroter-essai.py` ; suite complète locale 79 sur 79 sur la branche de travail, « Tout est bon. » ; après numérotation, `mises_a_jour`, `chargement` et `assistant_sonde` verts.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, identiques), `entrees/essai.json`, `entrees/essai.source` (`96e875a`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `10771ee..02f98e3`, sans forçage. L'action « Publier les mises à jour » `43259542845` a échoué sans rien publier : GitHub n'a pas attribué de machine Windows (« The job was not acquired by Runner of type hosted even after multiple attempts »). Nouvelle exécution lancée à la main (`gh workflow run publier.yml`), `43262378946` réussie : « versions.json signé : essai 5.2.23, stable 5.2.0 », `Ma-classe_5.2.23_x64-setup-essai.exe` signé, déploiement `github-pages` réussi.

## 2026-11-12 — Essai 5.2.22 sur le canal d'essai (pages et application) : lecteur PDF, séances liées, Explorer, une seule page pour le remplaçant, calendrier 2027-2028

- **Autorisation :** Franck : « Finis avec le dernier lot » (lot D de l'audit d'ergonomie) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `1c6ff42` (journal des essais 5.2.20 et 5.2.21). Source : `Ma-classe` `essai` `85f99f1` (5.2.21 + cadrage + `claude/lot-d`), numérotée par `build/numeroter-essai.py` ; suite complète locale 77 sur 78, le 78e (`tableaux_traces`) corrigé dans le scénario seul et vert 2 fois sur 2 (page inchangée).
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages, **identiques** : depuis cette version, la classe et le remplaçant utilisent la même page ; le nom « Ma classe - Remplaçant.html » est gardé pour les mises à jour des anciennes copies du remplaçant, que ce nom fait démarrer en édition remplaçant), `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json`.
- **Livraison :** avance rapide de `main` `1c6ff42..3174442`, sans forçage. Action « Publier les mises à jour » `43235550605` réussie (« versions.json signé : essai 5.2.22, stable 5.2.0 », `Ma-classe_5.2.22_x64-setup-essai.exe` signé).

## 2026-11-12 — Essais 5.2.20 et 5.2.21 sur le canal d'essai (pages et application) : boutons et champs harmonisés, onglets de Préparer et des Résultats dans la barre de menus ; pastilles sans objet estompées

- **Autorisation :** Franck : « Fait le lot c » (lot C de l'audit d'ergonomie) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `c248ded` (essai 5.2.19, source `2d5f282`). Sources : `Ma-classe` `essai` `77c0256` (5.2.19 + `claude/lot-c-composants`), puis `daf8a5a` (correctif de la même branche), numérotées par `build/numeroter-essai.py` ; suite complète locale 77 sur 77 pour chacun.
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule), deux fois ; diff : `essai/` (deux pages, identiques aux pages testées), `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json`.
- **Livraison :** avances rapides de `main` `c248ded..58817a9` puis `..9516adb`, sans forçage. Actions « Publier les mises à jour » `43215310646` et `43220490730` réussies (« versions.json signé : essai 5.2.20, stable 5.2.0 », puis « essai 5.2.21 » ; `Ma-classe_5.2.20_x64-setup-essai.exe` et `Ma-classe_5.2.21_x64-setup-essai.exe` signés). La 5.2.20 rendait une case désactivée mais cochée comme une pastille allumée (Préparer › Cartes) : la 5.2.21 la corrige une demi-heure plus tard.

## 2026-11-12 — Essai 5.2.19 sur le canal d'essai (pages et application) : fenêtres plus lisibles, barre de menus et navigation plus faciles à viser

- **Autorisation :** Franck : « Fais le lot b » (lot B de l'audit d'ergonomie) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `96bc6b0` (essai 5.2.18, source `4ce8f46`). Source : `Ma-classe` `essai` `a0ac92d` (5.2.18 + documentation harmonisée + `claude/lot-b-verre`), numérotée par `build/numeroter-essai.py`, suite complète locale 76/76, « Tout est bon. ».
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`a0ac92d`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `96bc6b0..db6c04c`, sans forçage. Action « Publier les mises à jour » `43175996612` réussie (« versions.json signé : essai 5.2.19, stable 5.2.0 », « Ma-classe_5.2.19_x64-setup-essai.exe signé »). Site servi non relu directement.

## 2026-11-11 — Essai 5.2.18 sur le canal d'essai (pages et application) : Échap, raccourcis, robot qui ne cache plus rien, Rétablir dans Préparer

- **Autorisation :** Franck : « fais le lot a » (lot A de l'audit d'ergonomie) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `ba204a9` (essai 5.2.17, source `ab916bf` ; Store : Dizaines et unités en essai). Source : `Ma-classe` `essai` `4ce8f46` (5.2.17 + `claude/audit-ergonomie` + `claude/lot-a-ergonomie`), numérotée par `build/numeroter-essai.py`, suite complète locale 75/75, « Tout est bon. ».
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` (configuration d'exemple seule) ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`4ce8f46`), `appli/essai/latest.json` ; stable, coquille stable et catalogue des applis inchangés.
- **Livraison :** avance rapide de `main` `ba204a9..22da284`, sans forçage. Action « Publier les mises à jour » `43102115039` réussie (« versions.json signé : essai 5.2.18, stable 5.2.0 », « Ma-classe_5.2.18_x64-setup-essai.exe signé »). Site servi non relu directement.

## 2026-11-11 — Store : Dizaines et unités 1.0.0 sur le canal d'essai

- **Autorisation :** Franck : « Transforme la diapo en application de store pour Ma Classe pour travailler sur dizaines et unités » ; règle permanente du canal d'essai (publication en essai sans redemander). Stable non concerné.
- **Contrôle préalable :** `main` public à `93eeb93` (essai 5.2.17 de Ma classe publié par une autre conversation ; catalogue : Échecs, Essai du pont, EVAR 1.0.0 en essai ; pas d'entrée `dizaines-unites`). Source : `Applis-classe` `main` à `eaefed3` (poussé ; branche `claude/dizaines-unites`), 254 contrôles Chromium sans erreur (voir `JOURNAL.md` d'Applis-classe).
- **Préparation :** `python outils/publier.py dizaines-unites ../ma-classe-versions` (canal essai) : 4 fichiers, paquet `applis/paquets/dizaines-unites-1.0.0.zip` de 62 Ko, SHA-256 `0c90ac84…`, `source` `applis-classe@eaefed3`. Diff limité à `applis/entrees/dizaines-unites.json` et au paquet.
- **Livraison :** avance rapide de `main` `93eeb93..96835ab`, sans forçage. Action « Publier les mises à jour » `43086398988` réussie : « versions.json signé : essai 5.2.17, stable 5.2.0 », « applis.json signé : dizaines-unites 1.0.0 (essai), echecs 1.0.0 (essai), essai-pont 1.0.0 (essai), evar 1.0.0 (essai) » ; déploiement `github-pages` `7719444144` : `success`. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Essai 5.2.17 sur le canal d'essai (pages et application) : style « verre »

- **Autorisation :** Franck, après la maquette : « Au top ! Plusieurs choses à ajouter […] » (enregistrement et écrou à côté de « Séances », dock des tableaux qui survole, assistant modernisé) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `a1e34b4` (essai 5.2.16, source `c1b0a42`). Source : `Ma-classe` `essai` `ab916bf` (essai 5.2.16 + `claude/verre-liquide-maquette`), numérotée par `build/numeroter-essai.py`, suite complète locale 74/74, « Tout est bon. ».
- **Préparation :** `publier-version.py --canal essai` (garde passée) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`ab916bf`), `appli/essai/latest.json` ; stable et coquille inchangés.
- **Livraison :** avance rapide de `main` `a1e34b4..93eeb93`, sans forçage. Action « Publier les mises à jour » `43085906861` réussie (« versions.json signé : essai 5.2.17, stable 5.2.0 », « Ma-classe_5.2.17_x64-setup-essai.exe signé »). Un envoi d'une autre intervention (`96835ab`, Store) a suivi : son déploiement, qui reprend ce contenu, était en cours à la rédaction. Site servi non relu directement (réseau de la session limité).

## 2026-11-11 — Essai 5.2.16 sur le canal d'essai (pages et application) : barre de menus en haut de l'écran ; les Échecs quittent les Tableaux

- **Autorisation :** Franck : « Je voudrais revoir l'ergonomie dans l'application Ma Classe, notamment en s'inspirant de la barre d'option de Mac […] », puis « Tu enlèveras les échecs des tableaux. La fonction a rejoint une appli dans le store. » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `b3a9537` (essai 5.2.15 de Ma classe, source `13db222`). Source : `Ma-classe` `essai` `c1b0a42` (essai 5.2.15 + `claude/barre-de-menus`), numérotée par `build/numeroter-essai.py`, suite complète locale 74/74, « Tout est bon. ».
- **Préparation :** `publier-version.py --canal essai` (garde passée : `essai` à jour et poussée, 5.2.15 publiée contenue) puis `publier-appli.py --canal essai` ; diff : `essai/` (deux pages), `entrees/essai.json`, `entrees/essai.source` (`c1b0a42`), `appli/essai/latest.json` ; stable et coquille inchangés.
- **Livraison :** avance rapide de `main` `b3a9537..7d0cc03`, sans forçage. Action « Publier les mises à jour » `43053235094` réussie (« essai · windows-x86_64 : Ma-classe_5.2.16_x64-setup-essai.exe signé » ; stable 5.2.0 inchangé) ; déploiement `github-pages` réussi (`7d0cc03`). Site servi non relu directement (réseau de la session limité).

## 2026-11-11 — Essai 5.2.15 sur le canal d'essai (pages et application) : Le jour et l'Accueil harmonisés avec la grille

- **Autorisation :** Franck : « Le jour n'a pas la même présentation/nomenclature que le reste. Idem pour le widget de l'accueil », puis, sur maquettes, « A · Liste harmonisée » et « Oui, comme la maquette » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `3b9ff19` (stable 5.2.0, essai 5.2.14 publié par la conversation de l'Accueil pendant notre suite de tests). Source : `Ma-classe` branche `essai` `13db222` (5.2.14 + harmonisation, réunion refaite sur la 5.2.14), suite complète locale 74/74, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.15` ; `publier-version.py --canal essai` (garde : `essai` poussée et à jour, numéro supérieur, commit de l'essai 5.2.14 `a0a2606` contenu) puis `publier-appli.py --canal essai` (configuration d'exemple seule ; aucun prénom de la classe). Diff : `essai/`, `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json` ; `stable/` inchangé ; coquille inchangée.
- **Livraison :** avance rapide de `main` `3b9ff19..c2bdb68`, sans forçage. Action « Publier les mises à jour » `43046123116` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.15_x64-setup-essai.exe`), « versions.json signé : essai 5.2.15, stable 5.2.0 ».

## 2026-11-11 — Essai 5.2.14 sur le canal d'essai (pages et application) : Accueil, les outils de la classe en widgets

- **Autorisation :** Franck : « Prends connaissance de la dernière version et ajoute le lot 2 » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `619e9f5` (essai 5.2.13 de Ma classe ; Échecs 1.0.0 publiée en essai dans le Store juste avant, par une autre conversation). Source : `Ma-classe` `essai` `a0a2606` (essai 5.2.13 + `claude/accueil-widgets-lot2`), numérotée par `build/numeroter-essai.py`, suite complète locale 73/73, « Tout est bon. ».
- **Préparation :** `publier-version.py --canal essai` (garde passée : `essai` à jour et poussée, 5.2.13 publiée contenue) puis `publier-appli.py --canal essai` ; diff : `essai/`, `entrees/essai.json`, `entrees/essai.source` (`a0a2606`), `appli/essai/latest.json` ; stable et coquille inchangés.
- **Livraison :** avance rapide de `main` `619e9f5..114b78e`, sans forçage. Action « Publier les mises à jour » `43040494823` réussie (installateur `Ma-classe_5.2.14_x64-setup-essai.exe`, 3 007 Ko ; « versions.json signé : essai 5.2.14, stable 5.2.0 ») ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session limité).

## 2026-11-11 — Store : Échecs 1.0.0 sur le canal d'essai

- **Autorisation :** Franck : « Prends le tableau "échecs" et mets en en appli pour le dépot » ; règle permanente du canal d'essai (publication en essai sans redemander). Stable non concerné.
- **Contrôle préalable :** `main` public à `54ade0e` (stable 5.2.0, essai 5.2.13 ; catalogue : « Essai du pont » et EVAR 1.0.0 en essai, pas d'entrée `echecs`). Source : `Applis-classe` `main` à `d048cb8` (poussé ; branche `claude/echecs`), contrôles Chromium sans erreur (voir `JOURNAL.md` d'Applis-classe).
- **Préparation :** `python outils/publier.py echecs ../ma-classe-versions` (canal essai) : 4 fichiers, paquet `applis/paquets/echecs-1.0.0.zip` de 64 Ko, SHA-256 `5a5caf4c…`, `source` `applis-classe@d048cb8`. Diff limité à `applis/entrees/echecs.json` et au paquet.
- **Livraison :** avance rapide de `main` `54ade0e..61eadfe`, sans forçage. Action « Publier les mises à jour » `43037303067` réussie : « versions.json signé : essai 5.2.13, stable 5.2.0 », « applis.json signé : echecs 1.0.0 (essai), essai-pont 1.0.0 (essai), evar 1.0.0 (essai) » ; déploiement `github-pages` `7712519135` : `success`. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Essai 5.2.13 sur le canal d'essai (pages et application) : emploi du temps, horaires officiels à la demande, impression, semaines A et B en option

- **Autorisation :** Franck : « Fais les vérifications horaires en fonction des niveaux, mais (D4) n'affiche l'écart horaire qu'à la demande. L'alternance semaines A/B doit être une option (désactivée par défaut). » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `3bc67e0` (stable 5.2.0, essai 5.2.12 ; EVAR 1.0.0 publiée en essai par une autre conversation, sans rapport). Source : `Ma-classe` branche `essai` `f3b88df` (5.2.12 + documentation du Store + lot 6 de l'emploi du temps), suite complète locale 73/73, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.13` ; `publier-version.py --canal essai` (garde : branche `essai` poussée et à jour, numéro supérieur, commit de l'essai 5.2.12 contenu) puis `publier-appli.py --canal essai` (configuration d'exemple seule ; aucun prénom de la classe dans les pages). Diff : `essai/`, `entrees/essai.json`, `entrees/essai.source`, `appli/essai/latest.json` ; `stable/` et `entrees/stable.json` inchangés ; coquille inchangée.
- **Livraison :** avance rapide de `main` `3bc67e0..6ae1c4e`, sans forçage. Action « Publier les mises à jour » `43031003028` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.13_x64-setup-essai.exe`, 3 003 Ko), « versions.json signé : essai 5.2.13, stable 5.2.0 ».

## 2026-11-11 — Store : EVAR 1.0.0 sur le canal d'essai

- **Autorisation :** Franck : « Publie dans le store » (appli EVAR, vie affective et relationnelle) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `e2bbbed` ; catalogue : « Essai du pont » 1.0.0 (essai) seule, pas d'entrée `evar`. Source : `Applis-classe` `main` à `becb103` (poussé ; branche `claude/evar`), contrôles Chromium sans erreur (voir `JOURNAL.md` d'Applis-classe).
- **Préparation :** branche `claude/store-evar` ; `python outils/publier.py evar ../ma-classe-versions` (canal essai) : 108 fichiers, paquet `applis/paquets/evar-1.0.0.zip` de 9 274 Ko, SHA-256 `da5fb7f2…`, `source` `applis-classe@becb103`. Diff limité à `applis/entrees/evar.json` et au paquet.
- **Livraison :** avance rapide de `main` `e2bbbed..5b34962`, sans forçage. Action « Publier les mises à jour » `43026110003` réussie : « versions.json signé : essai 5.2.12, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai), evar 1.0.0 (essai) » ; déploiement `github-pages` `7710879479` : `success`. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Sources des applis du Store : dépôt privé `Applis-classe` (documentation)

- **Demande :** Franck a créé le dépôt privé `Harry-Safe/Applis-classe` pour ses applis (« Paramètre-le ») ; ce dépôt-ci reste la vitrine publique du Store.
- **Réalisation :** `DOCUMENTATION.md` : `applis/entrees/<id>.json` est écrit par `outils/publier.py` d'`Applis-classe` (référence, avec garde ; les entrées notent désormais le commit source dans `source`, champ ignoré par Ma classe). Aucune publication : catalogue inchangé (« Essai du pont » 1.0.0, paquet identique à celui fabriqué depuis `Applis-classe`).
- **Livraison :** commit de documentation sur `main` (`[skip ci]`, rien à signer).

## 2026-11-11 — Essai 5.2.12 sur le canal d'essai (pages et application) : périodes terminées modifiables ; tout le travail réuni

- **Autorisation :** Franck : « tout ce qui a été fait ou enregistré dans l'appli doit pouvoir être modifié » et « Harmonise » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `da0731e` (stable 5.2.0, essai 5.2.11 publié par la conversation de l'Accueil). Source : `Ma-classe` `claude/essai-harmonise-5.2.11` (5.2.11 publiée + périodes terminées modifiables + entrées de journal d'autres branches), suite complète locale 72/72, « Tout est bon. ». La 5.2.11 publiée est contenue dans cette version : rien de publié n'est perdu.
- **Préparation :** branche `claude/essai-5.2.12` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule ; aucun prénom de la classe dans les pages). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/stable/` inchangés.
- **Livraison :** avance rapide de `main` `da0731e..b794090`, sans forçage. Action « Publier les mises à jour » `43015373582` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.12_x64-setup-essai.exe`, 2 994 Ko), « versions.json signé : essai 5.2.12, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Essai 5.2.11 sur le canal d'essai (pages et application) : l'Accueil à widgets, plus de barre du bas

- **Autorisation :** Franck : « Je partage ta vision des widgets, prépare un essai » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `b3a3df6` (stable 5.2.0, essai 5.2.10 publié à 12 h 04 par une autre session) ; aucune autre publication depuis. Source : `Ma-classe` `claude/appli-essai-accueil` `ad057d3` (essai 5.2.10 + Accueil à widgets `claude/accueil-widgets`), suite complète locale 72/72, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.11` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule, listes d'élèves vides). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/latest.json` inchangés ; coquille inchangée.
- **Livraison :** avance rapide de `main` `b3a3df6..fc76910`, sans forçage. Action « Publier les mises à jour » `43012500127` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.11_x64-setup-essai.exe`, 2 992 Ko), « versions.json signé : essai 5.2.11, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session limité).

## 2026-11-11 — Essai 5.2.10 sur le canal d'essai (pages et application) : emploi du temps, périodes particulières (lot 5)

- **Autorisation :** Franck : « Pour D3 : de base un emploi du temps pour l'année avec des périodes particulières. » ; travail en autonomie jusqu'au résultat final ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `689bb44` (stable 5.2.0, essai 5.2.9) ; aucune autre publication depuis. Source : `Ma-classe` `claude/appli-essai-edt6` `4105e09` (essai 5.2.9 + lot 5), suite complète locale 71/71, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.10` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule ; aucun prénom de la classe dans les pages). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/stable/` inchangés. Numéro 5.2.10 : comparaisons de versions numériques (gestionnaire de mises à jour, programme d'installation).
- **Livraison :** avance rapide de `main` `689bb44..47094f0`, sans forçage. Action « Publier les mises à jour » `43008900660` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.10_x64-setup-essai.exe`, 2 984 Ko), « versions.json signé : essai 5.2.10, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Essai 5.2.9 sur le canal d'essai (pages et application) : emploi du temps, la grille seule

- **Autorisation :** Franck, après l'essai 5.2.8 : « On ne garde que la vue grille qui est plus moderne. » ; travail en autonomie jusqu'au résultat final ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `3499d65` (stable 5.2.0, essai 5.2.8) ; aucune autre publication depuis. Source : `Ma-classe` `claude/appli-essai-edt5` `9256a01` (essai 5.2.8 + la grille seule), suite complète locale 70/70, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.9` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule ; aucun prénom de la classe dans les pages). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/stable/` inchangés.
- **Livraison :** avance rapide de `main` `3499d65..0003110`, sans forçage. Action « Publier les mises à jour » `43004662228` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.9_x64-setup-essai.exe`, 2 981 Ko), « versions.json signé : essai 5.2.9, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Essai 5.2.8 sur le canal d'essai (pages et application) : emploi du temps en grille horaire (lot 4)

- **Autorisation :** Franck : « Fais le lot 4 », puis maquette validée (« Oui, on code ») et décision D2 (bascule, grille par défaut) ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `c911a4d` (stable 5.2.0, essai 5.2.7) ; aucune autre publication depuis. Source : `Ma-classe` `claude/appli-essai-edt4` (essai 5.2.7 + lot 4), suite complète locale 70/70, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.8` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/stable/` inchangés.
- **Livraison :** avance rapide de `main` `c911a4d..89514e9`, sans forçage. Action « Publier les mises à jour » `42993828520` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.8_x64-setup-essai.exe`, 2 982 Ko), « versions.json signé : essai 5.2.8, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session).

## 2026-11-11 — Essai 5.2.7 sur le canal d'essai (pages et application) : emploi du temps, Excel à la demande (lot 3)

- **Autorisation :** règle permanente du canal d'essai ; Franck a laissé la session travailler seule (« Je vais devoir te laisser travailler seul et ne pourrais être là que pour le résultat final »). Stable non concerné.
- **Contrôle préalable :** `main` public à `cc652a1` (stable 5.2.0, essai 5.2.6) ; aucune autre publication depuis. Source : `Ma-classe` `claude/appli-essai-edt3` `8ffce05` (essai 5.2.6 + lot 3), suite complète locale 69/69, « Tout est bon. ».
- **Préparation :** branche `claude/essai-5.2.7` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/stable/` inchangés.
- **Livraison :** avance rapide de `main` `cc652a1..6c8ee95`, sans forçage. Action « Publier les mises à jour » `42923952712` réussie : installateur d'essai fabriqué ici (`Ma-classe_5.2.7_x64-setup-essai.exe`, 2 971 Ko), « versions.json signé : essai 5.2.7, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` réussi. Site servi non relu directement (réseau de la session).

## 2026-11-10 — Essai 5.2.6 sur le canal d'essai (pages et application) : emploi du temps réorganisé (lot 2)

- **Autorisation :** Franck : « Fais le lot 2 » ; règle permanente du canal d'essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `c2ca859` (stable 5.2.0, essai 5.2.5 du Store des applis, publié à 22 h 33 par une autre session : publication attendue jusqu'à son journal) ; la publication stable 5.2.4 annoncée par le `main` source `70fc2a8` n'y est toujours pas. Source : `Ma-classe` `claude/appli-essai-edt2` `0395776` (5.2.6 = essai 5.2.5 + lot 2 `claude/edt-lot2-structure`), suite complète locale 68/68.
- **Préparation :** branche `claude/essai-5.2.6` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule, listes d'élèves vides vérifiées). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; `stable/`, `entrees/stable.json`, `appli/latest.json` et `applis/` intacts (catalogue du Store inchangé).
- **Livraison :** avance rapide de `main` `c2ca859..e0505b3`, sans forçage. Action « Publier les mises à jour » `42909955594` réussie : installateur d'essai **fabriqué ici** (`Ma-classe_5.2.6_x64-setup-essai.exe`, 2 965 Ko), « versions.json signé : essai 5.2.6, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) » ; déploiement `github-pages` de `e0505b3`. Site servi non relu directement. **Publié sur le canal d'essai, pages et application Windows.**

## 2026-11-10 — Essai 5.2.5 sur le canal d'essai (pages et application) et Store des applis

- **Autorisation :** Franck : « Développe ce store » ; règle permanente du canal d'essai. Le Store est public pour commencer (question du chiffrement restée ouverte).
- **Contrôle préalable :** `main` public à `6d42db9` (stable 5.2.0, essai 5.2.4 ; la publication stable 5.2.4 annoncée par le `main` source `70fc2a8` n'y est pas encore) ; aucune PR ouverte. Source : `Ma-classe` `claude/store-applis` `22fc678` (5.2.5 = 5.2.4 + Store), suite complète locale 68/68.
- **Préparation :** branche `claude/store-applis` ; `outils/signer.py` assemble et signe aussi `applis.json` (catalogue du Store, même clé, `type:"applis"`) à partir de `applis/entrees/*.json` et ne met en ligne que les paquets annoncés ; essayé avec une clé jetable. `publier-version.py` et `publier-appli.py --canal essai` (configuration d'exemple seule), puis `publier-applis.py exemples/applis/essai-pont --canal essai` : `applis/entrees/essai-pont.json`, `applis/paquets/essai-pont-1.0.0.zip`. Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json`, `applis/`, `outils/signer.py`, `publier.yml` (commentaire et nom d'étape), `DOCUMENTATION.md` ; stable intact.
- **Premier envoi :** `main` `6d42db9..dc38bde` ; action `42906262601` en échec à « Signer versions.json et applis.json » : « fichier absent applis/paquets/essai-pont-1.0.0.zip » — le paquet n'avait pas été commité, la règle `paquets/` de `.gitignore` (dossier de fabrication) l'ignorait aussi dans `applis/`. Rien de déployé : le site est resté sur le déploiement précédent (stable 5.2.0, essai 5.2.4). Correction : règles de `.gitignore` limitées à la racine (`/construction/`, `/paquet/`, `/paquets/`), paquet ajouté.
- **Livraison :** avance rapide de `main` `dc38bde..8186d78`, sans forçage. Action « Publier les mises à jour » `42907049738` réussie : « versions.json signé : essai 5.2.5, stable 5.2.0 », « applis.json signé : essai-pont 1.0.0 (essai) », « Ma-classe_5.2.5_x64-setup-essai.exe signé » (installateur fabriqué ici à l'exécution précédente, repris du cache) ; déploiement `github-pages` de `8186d78` réussi. Site servi non relu directement (hors de portée de cet environnement). **Publié sur le canal d'essai (pages, application, Store)** ; stable intact.

## 2026-11-10 — Essai 5.2.4 sur le canal d'essai (pages et application) : ↶ ↷ et corbeille rouge sur tous les tableaux

- **Autorisation :** règle permanente de Franck pour le canal d'essai ; demande du jour : « je veux les boutons retour et l'autre sur tous les tableaux avec un icone corbeille rouge pour tout supprimer (sans message de confirmation). Enlève également les boutons "tout supprimer" de tous les tableaux ». Stable non concerné (reste en 5.2.0).
- **Contrôle préalable :** `main` public à `9c9b6f3` (stable 5.2.0, essai 5.2.3) ; aucune PR ouverte. Source : `Ma-classe` `claude/tableaux-selection-instruments` `62113c8` (5.2.4 = 5.2.3 + ↶ ↷ et corbeille), suite complète locale 67/67 ; `main` source inchangé à `163717e`.
- **Préparation :** branche `claude/essai-5.2.4` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; stable intact.
- **Livraison :** avance rapide de `main` `9c9b6f3..6783d2c`, sans forçage. Action « Publier les mises à jour » `42895071494` réussie : installateur d'essai **fabriqué ici** (`Ma-classe_5.2.4_x64-setup-essai.exe`, 2 959 Ko), « versions.json signé : essai 5.2.4, stable 5.2.0 » ; déploiement `github-pages` `7693417527` de `6783d2c` réussi. Site servi non relu directement. **Publié sur le canal d'essai, pages et application Windows.**

## 2026-11-10 — Essai 5.2.3 sur le canal d'essai (pages et application) : plus de messages en bandeau noir

- **Autorisation :** règle permanente de Franck pour le canal d'essai ; demande du jour : « Je ne veux plus de ces messages […] tous ces messages qui apparaissent dans des bandeaux noirs ». Stable non concerné (reste en 5.2.0).
- **Contrôle préalable :** `main` public à `9b763b4` (stable 5.2.0, essai 5.2.2) ; aucune PR. Source : `Ma-classe` `claude/tableaux-selection-instruments` `3befc6d` (5.2.3 = 5.2.2 + messages), suite complète locale 67/67 ; `main` source inchangé à `163717e`.
- **Préparation :** branche `claude/essai-5.2.3` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; stable intact.
- **Livraison :** avance rapide de `main` `9b763b4..25a1bfb`, sans forçage. Action « Publier les mises à jour » `42877496409` réussie : installateur d'essai **fabriqué ici** (`Ma-classe_5.2.3_x64-setup-essai.exe`, 2 957 Ko), « versions.json signé : essai 5.2.3, stable 5.2.0 » ; déploiement `github-pages` `7691034657` de `25a1bfb` réussi. Site servi non relu directement. **Publié sur le canal d'essai, pages et application Windows.**

## 2026-11-10 — Essai 5.2.2 sur le canal d'essai (pages et application) : tableaux, sélection sans outil, instruments, bulles et flèches

- **Autorisation :** règle permanente de Franck pour le canal d'essai ; demande du jour sur les tableaux (Géométrie : instruments toujours saisissables, palettes de longueur et d'écartement, Crayon unique, zoom ; Numération, Tableau blanc et Géométrie : sélection sans outil ; Tableau blanc : bulles lignées en fenêtres, flèches à la Word ; tutoriels). Stable non concerné (reste en 5.2.0).
- **Contrôle préalable :** `main` public à `2b49a1d` (stable 5.2.0, essai 5.2.1) ; aucune PR. Source : `Ma-classe` `claude/tableaux-selection-instruments` `90e8cb6` (5.2.2 = 5.2.1 + tableaux) ; `main` source inchangé à `163717e`.
- **Préparation :** branche `claude/essai-5.2.2` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule, aucun prénom dans `essai/`). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; coquille inchangée ; stable intact.
- **Livraison :** avance rapide de `main` `2b49a1d..5032c51`, sans forçage. Action « Publier les mises à jour » `42863390524` réussie : installateur d'essai **fabriqué ici** (`Ma-classe_5.2.2_x64-setup-essai.exe`, 2 956 Ko), « versions.json signé : essai 5.2.2, stable 5.2.0 » ; déploiement `github-pages` `7689077342` de `5032c51` réussi. Site servi non relu directement. **Publié sur le canal d'essai, pages et application Windows.**

## 2026-11-10 — Essai 5.2.1 sur le canal d'essai (pages et application) : Numération, formes du paquet et nouvelles représentations

- **Autorisation :** règle permanente de Franck pour le canal d'essai ; demande du jour sur la Numération (formes de « Faire un paquet », bouton « Formes et couleurs », nouvelles représentations). Stable non concerné (reste en 5.2.0).
- **Contrôle préalable :** `main` public à `02b0ca5` (stable et essai 5.2.0) ; aucune PR. Source : `Ma-classe` `claude/numeration-formes-representations` `cea7e83` (5.2.1 = 5.2.0 + Numération), suite complète locale 67/67 ; `main` source inchangé à `163717e`.
- **Préparation :** branche `claude/essai-5.2.1` ; `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (configuration d'exemple seule, aucun prénom dans `essai/`). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` ; stable intact.
- **Livraison :** avance rapide de `main` `02b0ca5..f10df8f`, sans forçage. Action « Publier les mises à jour » `42833187033` réussie : installateur d'essai **fabriqué ici** (`Ma-classe_5.2.1_x64-setup-essai.exe`, 2 947 Ko), « versions.json signé : essai 5.2.1, stable 5.2.0 », installateurs signés ; déploiement `github-pages` `7684681673` de `f10df8f` réussi. Site servi non relu directement. **Publié sur le canal d'essai, pages et application Windows.**

## 2026-11-10 — Publication stable 5.2.0 (et essai 5.2.0), application Windows fabriquée ici

- **Autorisation :** Franck : « Push sur main quand t'as fini (j'ai ajouter des crédits actions sur Github au besoin) », puis, à la question sur la publication stable : « Main et stable 5.2.0 ».
- **Contrôle préalable :** `main` public à `43e6740` (stable 5.1.0, essai 5.1.5) ; aucune PR. Source : `Ma-classe` `main` `87036b1` (5.2.0 = essais 5.1.1 à 5.1.6), « Validation de Ma classe » `42817799496` **réussie** sur ce commit (67 scénarios, « Tout est bon. »), « Documentation de Ma classe » `42817799570` réussie.
- **Préparation :** branche `claude/stable-5.2.0` ; `publier-version.py` puis `publier-appli.py` pour le canal stable, puis les deux avec `--canal essai` (pages construites avec la configuration d’exemple seule, aucun prénom dans `stable/` ni `essai/`). Diff : `stable/`, `essai/`, `entrees/stable.json`, `entrees/essai.json`, `appli/latest.json`, `appli/essai/latest.json`, nouvelle `coquille/stable/` ; ancien installateur stable 5.1.0 retiré par le script.
- **Livraison :** avance rapide de `main` `43e6740..ae847ff`, sans forçage. Action « Publier les mises à jour » `42821224978` réussie : installateurs **fabriqués ici** — essai `Ma-classe_5.2.0_x64-setup-essai.exe` (2 945 Ko) et stable `Ma-classe_5.2.0_x64-setup.exe` (2 945 Ko) ; « versions.json signé : essai 5.2.0, stable 5.2.0 » ; les deux installateurs signés ; déploiement `github-pages` `7682972868` de `ae847ff` à l’état `success`. Site servi non relu directement (adresse hors de portée de cet environnement). **Publié : stable et essai en 5.2.0, pages et application Windows.**

## 2026-11-10 — Fabrication par ce dépôt passée sur `main`, et essai 5.1.5 (pages et application Windows) : lot A, recherche et assistant

- **Autorisation :** Franck : « Oui, option 2 puis 5.1.4 en essai » (fabrication de l’application par ce dépôt sur `main`, puis publication de l’essai ; le numéro est devenu 5.1.5 car 5.1.4 venait d’être publié pour les pages). Règle permanente du canal d’essai. Stable non concerné.
- **Contrôle préalable :** `main` public à `b879ddb` (stable 5.1.0, essai 5.1.4 pages, application d’essai 5.1.3) ; branche `claude/fabrication-publique` `87ce819` partie de `35edc86`, donc plus en avance rapide : réunie à `main` sur `claude/essai-5.1.5` (conflit seulement dans ce journal, les deux entrées gardées). Aucune PR. Source : `Ma-classe` `claude/lot-a-recherche` `739d978` = essai 5.1.3 + fabrication publique + essai 5.1.4 (lot 1 de l’emploi du temps) + lot A, version 5.1.5 ; `main` source inchangé à `40148d4`.
- **Préparation :** `publier-version.py --canal essai` puis `publier-appli.py --canal essai` (nouveau script du 9 novembre), pages construites avec la configuration d’exemple seule (aucun prénom dans `essai/`). Diff : `essai/`, `entrees/essai.json`, `appli/essai/latest.json` (5.1.5) ; coquille `coquille/essai/` identique à celle de la fusion ; `stable/`, `entrees/stable.json`, `appli/latest.json` et l’installateur 5.1.0 intacts.
- **Livraison :** avance rapide de `main` `b879ddb..ed49822`, sans forçage. Action « Publier les mises à jour » `42809981245` réussie : « Application Windows (essai) » **fabriquée ici** (`ma-classe v5.1.5`, `Ma-classe_5.1.5_x64-setup-essai.exe`, 2 943 Ko, 6 min 13 s) ; stable « déjà dans le dépôt » (20 s) ; « versions.json signé : essai 5.1.5, stable 5.1.0 », installateurs signés (stable 5.1.0, essai 5.1.5) ; déploiement `github-pages` `7681288007` de `ed49822` à l’état `success`. Site servi non relu directement (adresse hors de portée de cet environnement). **Publié sur le canal d’essai, pages et application Windows.**
- **Suite :** les publications d’essai suivantes passent par ce chemin ; une publication stable fabriquera aussi son installateur ici. Syllamons et Vocabulaire ont encore l’ancien schéma.

## 2026-11-10 — Essai 5.1.4 sur le canal d'essai (pages) : emploi du temps plus sûr

- **Autorisation :** règle permanente de Franck pour le canal d'essai ; Franck : « Lance le premier lot » (lot 1 du plan de l'emploi du temps). Stable non concerné.
- **Contrôle préalable :** `main` public à `35edc86` (stable 5.1.0, essai 5.1.3) ; branches distantes relues, aucune PR. Source : `claude/appli-essai-edt` = essai 5.1.3 + lot 1 (`claude/edt-lot1-fiabilite`), version 5.1.4 ; `main` source inchangé à `40148d4`.
- **Préparation :** branche `claude/essai-5.1.4` ; `publier-version.py --canal essai` seulement (pages construites avec la configuration d'exemple, listes d'élèves vides vérifiées). Diff limité à `essai/` et `entrees/essai.json` ; `stable/`, `entrees/stable.json` et `appli/` intacts.
- **Validation source :** suite complète locale 66/67, `applis` (fermeture animée) réussi deux fois à la relance isolée ; documentation cohérente.
- **Livraison :** avance rapide de `main` `35edc86..fd99120`, sans forçage. Action « Publier les mises à jour » `42801886243` réussie : « versions.json signé : essai 5.1.4, stable 5.1.0 » ; installateurs inchangés re-signés (stable 5.1.0, essai 5.1.3) ; déploiement `github-pages` de `fd99120`. Site servi non relu directement. **Publié sur le canal d'essai pour les pages** ; l'application Windows d'essai reste en 5.1.3 (fabrication en attente de la décision de Franck sur `claude/fabrication-publique`).

## 2026-11-09 — Fabrication de l'application Windows par ce dépôt (branche `claude/fabrication-publique`)

- **Demande / Autorisation :** quota de minutes GitHub du dépôt privé épuisé ; Franck choisit de faire fabriquer l'installateur par ce dépôt public : « Mets l'option 2 en route » (mise en place sur des branches d'essai). **Rien n'est publié** : `main` attend sa phrase explicite.
- **Contrôle préalable :** `main` public à `35edc86` (stable 5.1.0, essai 5.1.3) ; branches distantes `claude/documentation`, `claude/essai-5.1.1` à `5.1.3`, `codex/publication-5.1`, `essai-presentation`, toutes antérieures ; aucune PR. Source : `main` privé `40148d4`, essai `claude/appli-essai-tutoriels` `bd2ede0` (coquille de l'essai).
- **Réalisation :** `outils/fabriquer-appli.py` (plan, préparation, compilation, rangement) ; action « Publier les mises à jour » : un travail Windows par canal qui fabrique l'installateur à partir de `coquille/<canal>/` et de la page publiée du canal (empreinte et version contrôlées), le garde en cache tant que rien ne change, puis le travail de publication le range dans `_site/appli/`, le signe et publie comme avant ; installateur encore présent dans le dépôt pris tel quel (ancien fonctionnement, ici le stable 5.1.0). Branches `claude/fabrication-*` : fabrication et contrôle du rangement, sans signature ni publication. `.gitattributes` (`* -text`) : sans lui, la machine Windows convertissait les fins de ligne de la page et son empreinte ne correspondait plus (premier essai refusé à juste titre). Essai 5.1.3 repassé par le nouveau chemin (`publier-appli.py` du 9 novembre lancé depuis la branche d'essai source) : `coquille/essai/` (16 fichiers, dont `src/applis/pont-applis.js` intégré par `lib.rs`), `appli/essai/latest.json`, installateur 5.1.3 retiré du dépôt. Documentation (`DOCUMENTATION.md` § 1, 3, 3 bis, 4), `README.md`, `.gitignore`.
- **Validation :** action `42697621362` sur `a9cd904` : stable « déjà dans le dépôt » (16 s) ; essai **fabriqué** (compilation 4 min 29 s, `Ma-classe_5.1.3_x64-setup-essai.exe`, 3 008 667 octets contre 3 007 266 pour celui du dépôt privé) ; rangement contrôlé (`_site/appli/essai : 5.1.3 -> …`). Actions précédentes `42696497778` (empreinte refusée, fins de ligne) et `42696858769` (fichier intégré absent de la coquille) en échec, corrigées. Signature non essayée sur branche (secrets et environnement Pages réservés à `main`).
- **Livraison / état :** poussé sur `claude/fabrication-publique` seulement. Au passage sur `main` (autorisation de Franck requise) : l'essai 5.1.3 sera reconstruit par l'action, signé et republié à l'identique (même version, aucun poste n'est relancé) ; stable inchangé jusqu'à la prochaine publication stable.

## 2026-11-09 — Essai 5.1.3 sur le canal d'essai : des tutoriels qui montrent ce qu'ils décrivent

- **Autorisation :** règle permanente de Franck pour le canal d'essai ; revue des tutoriels demandée par Franck (« vérifie les tutos pour que les pages mentionnées s'affichent et correspondent bien aux actions possibles »). Stable non concerné.
- **Contrôle préalable :** `main` public à `8fb1507` (stable 5.1.0, essai 5.1.2) ; aucune PR. Source : `claude/appli-essai-tutoriels` `9a32b69` = essai 5.1.2 + revue des tutoriels (`claude/tutoriels-fiables` `f30a6fe`), version 5.1.3 ; `main` source inchangé à `40148d4`.
- **Préparation :** branche `claude/essai-5.1.3` ; `publier-version.py --canal essai` (configuration d'exemple seule, listes d'élèves vides vérifiées) et `publier-appli.py --canal essai` (installateur 5.1.3 de `appli-paquets-essai`, action « Application Windows » `42634116629` réussie, blob `488256b9b536b77f7c5a07c2bc39a13250f771f7`). Diff limité à `essai/`, `entrees/essai.json`, `appli/essai/` ; installateur 5.1.2 retiré par le script ; stable intact.
- **Validation source :** suite complète locale 66/66 « Tout est bon. » ; « Documentation de Ma classe » `42634116686` réussie ; « Validation de Ma classe » `42634116490` : premier passage en échec sur `assistant_bulle` (« page redimensionnée », échec intermittent connu), **réussie à la relance**.
- **Livraison :** avance rapide de `main` `8fb1507..95eb48f`, sans forçage. Action « Publier les mises à jour » `42642374884` réussie : « versions.json signé : essai 5.1.3, stable 5.1.0 », « Ma-classe_5.1.3_x64-setup-essai.exe signé » ; déploiement `github-pages` de `95eb48f` à l'état `success`. Site servi non relu directement (hors de portée de cet environnement). **Publié sur le canal d'essai, pages et application Windows** ; stable inchangé.

## 2026-11-09 — Essai 5.1.2 sur le canal d'essai : tutoriels fiables (phase 0 de l'assistant)

- **Autorisation :** règle permanente de Franck pour le canal d'essai (« Fais le toujours à l'avenir », 8 novembre) ; Franck valide la phase 0 de l'assistant : « Oui faisons cela ». Stable non concerné.
- **Contrôle préalable :** `main` public à `0d2e354` (stable 5.1.0, essai 5.1.1) ; seule branche distante `main` ; aucune PR. Source : branche de réunion `claude/appli-essai-tutoriels` `ee1f036` = essai 5.1.1 (`claude/appli-applis`) + phase 0 (`claude/tutoriels-fiables` `df02932`), version 5.1.2 ; `main` source inchangé à `40148d4`.
- **Préparation :** branche `claude/essai-5.1.2` ; `publier-version.py --canal essai` (pages construites avec la seule configuration d'exemple, listes d'élèves vides vérifiées) et `publier-appli.py --canal essai` (installateur 5.1.2 de `appli-paquets-essai` `36270fe`, action « Application Windows » `42612118367` réussie, blob `f122553dc3cc2be6c549ca377be1480562c6a071`). Diff limité à `essai/`, `entrees/essai.json`, `appli/essai/` : canal stable intact ; installateur 5.1.1 retiré par le script.
- **Validation source :** suite complète 66/66 « Tout est bon. » en local ; « Validation de Ma classe » `42612118373` et « Documentation de Ma classe » `42612118297` réussies sur `ee1f036`.
- **Livraison :** avance rapide de `main` `0d2e354..17b7941`, sans forçage. Action « Publier les mises à jour » `42615187660` réussie : journal « versions.json signé : essai 5.1.2, stable 5.1.0 », « Ma-classe_5.1.2_x64-setup-essai.exe signé » ; déploiement `github-pages` de `17b7941` à l'état `success`. Fichiers en ligne non relus directement (site hors de portée de cet environnement). **Publié sur le canal d'essai, pages et application Windows** ; stable inchangé.

## 2026-11-08 — Formulation de l’aide de l’IA sur la page de présentation

- **Autorisation :** Franck : « Ne touche pas au A propos dans l'application. La nouvelle formulation devra être simplement présente sur la page de présentation de l'appli. Vérifie le dépot puis publie dessus ».
- **Contrôle préalable :** `main` public à `82c1d6c` (stable 5.1.0, essai 5.1.1) ; branches distantes relues (`claude/documentation`, `claude/essai-5.1.1`, `codex/publication-5.1`, toutes contenues dans main ou plus anciennes) ; aucune PR. Travaux locaux non partagés de l’autre intervenant (ancienne branche `codex/mentions-ia`) non observables, non touchés. Source `main` `f7840dc` inchangé.
- **Réalisation :** phrase de présentation remplacée dans `index.html` (page publique, rédigée à la main selon `DOCUMENTATION.md`) et `README.md` ; règle 8 de `DOCUMENTATION.md` précisée. Aucune page d’édition, fiche, ZIP ni installateur touché ; canaux stable et essai inchangés.
- **Validation :** diff limité à `index.html`, `README.md`, `DOCUMENTATION.md` et ce journal ; `git diff --check` propre ; page relue en HTML.
- **Livraison :** avance rapide de `main` `82c1d6c..519e8a3`, sans forçage. Action « Publier les mises à jour » `42511258825` réussie (déploiement GitHub Pages). Page en ligne non relue directement (site hors de portée de cet environnement). **Publié** ; canaux stable 5.1.0 et essai 5.1.1 inchangés.

## 2026-11-08 — Essai 5.1.1 sur le canal d'essai : panneau Applis

- **Autorisation :** Franck : « Mets le en essai pour le gestionnaire. C'est le principe même d'avoir une fonction d'essai. Fais le toujours à l'avenir » (règle permanente pour le seul canal d'essai, consignée dans `AGENTS.md` du dépôt source).
- **Contrôle préalable :** `main` public à `ed52b44` (stable 5.1.0, essai 5.0.4) ; source `claude/appli-applis` à `2314977` (version 5.1.1, suite 66/66), `main` source inchangé à `f7840dc`.
- **Préparation :** branche `claude/essai-5.1.1` ; `publier-version.py --canal essai` (pages construites avec la configuration d'exemple) et `publier-appli.py --canal essai` (installateur 5.1.1 de `appli-paquets-essai`, action « Application Windows » `42495332745`). Diff limité à `essai/`, `entrees/essai.json`, `appli/essai/` : canal stable intact ; ancien installateur 5.0.4 retiré par le script.
- **Livraison :** avance rapide de `main` `ed52b44..658975e`, sans forçage. Action « Publier les mises à jour » `42497035088` réussie : journal « versions.json signé : essai 5.1.1, stable 5.1.0 », « Ma-classe_5.1.1_x64-setup-essai.exe signé », déploiement GitHub Pages. Fichiers en ligne non relus directement (site hors de portée de cet environnement). **Publié sur le canal d'essai, pages et application Windows** ; stable inchangé.

## 2026-11-08 — Publication stable 5.1.0

- **Autorisation :** Franck demande le passage sur main puis confirme la fin du lot de l’autre conversation et donne la main pour la réunion et la publication proposées. Distribution stable des pages et de l’application Windows après validation des deux lots. Aucun changement prévu du canal d’essai.
- **Contrôle préalable :** main public GitHub et local `0accc7a`, stable 5.0.2, essai 5.0.4. Nouveau travail isolé sur `codex/publication-5.1` depuis main ; espace principal de distribution sur `codex/mentions-ia` à `92ed69d`, avec journal non enregistré, préservé. Documentation, consignes et présentation générale préparées dans ce lot repris ici, sans ses anciens paquets 5.0.5/5.0.6 ni modification des fichiers d’essai. Historique et crédits tiers conservés.
- **Source :** main source à `be2123a` depuis la branche `codex/integration-5.1`, réunion de la bulle et des derniers instruments, figures, rotations et retraits. Version 5.1.0, 51 parcours ; 65/65 scénarios locaux réussis et documentation cohérente. Documentation GitHub main `42488838703`, suite des **65 scénarios** `42488838647` et fabrication Windows `42488838661` toutes réussies.
- **Préparation :** `publier-version.py` et `publier-appli.py` officiels utilisés, construction avec listes d’élèves vides. Paquet Windows 5.1.0 de main fabriqué avec succès (`42488838661`), branche `appli-paquets` à `5faacd9`, métadonnée du commit compilé `be2123a` vérifiée sur GitHub puis dans les objets récupérés par GitHub Desktop. Le script officiel reçoit un transport Git local alimenté par cette récupération authentifiée ; aucun script modifié ni identifiant extrait. Installateur identique au blob Git `6e3fb3d90d600b32e240d335a273df59a64a4386`, SHA-256 `3fb20e273255d47836d2799abd9079e300186faebc66823b52f219c5641895db`, 2 984 496 octets. Pages et fiches contrôlées ; canal d’essai inchangé. Tests GitHub réussis avant l’envoi public. Clés de signature gardées dans GitHub, aucune clé privée locale.
- **Publication :** préparation `7d2d4fa`, arbre distant/local identique `de56430c98a17d9513d64166140bcfce76b2fbaa`, puis avance rapide sans forçage de main public depuis `0accc7a`. Action « Publier les mises à jour » `42490503684` réussie. Fiche Ed25519 réellement servie valide, stable 5.1.0, essai 5.0.4 inchangé ; tailles, SHA-256 et octets des deux pages conformes. Installateur servi identique au paquet de main, signature Minisign principale et commentaire de confiance vérifiés avec la clé publique Rust.
- **État final :** **publié sur le canal stable, pages et application Windows**. Cette confirmation ne change que le journal ; `[skip ci]` évite un déploiement supplémentaire, les fichiers servis restent identiques. Anciennes branches de préparation et journaux non enregistrés dans le dossier principal préservés.

## 2026-11-07 — Reconstruction des deux canaux sans mentions nominatives d’assistants

- **Autorisation / contrôle préalable :** Franck demande l’envoi GitHub après nettoyage et choisit de nettoyer aussi les versions distribuées. Dépôt local initialement propre à `f5ede3c` sur `codex/mentions-ia` ; `main` distant relu à `0accc7a`, main source à `c8c56e2`, aucune PR ouverte. Derniers travaux partagés : essai 5.0.4 et documentation ; travaux non partagés hors des dossiers accessibles non observables.
- **Sources / versions :** stable préparée en 5.0.5 depuis 5.0.2, source `b4b96fb`, branche `claude/appli-nettoyage-stable-5.0.5` ; essai préparé en 5.0.6 depuis 5.0.4, source `43c3c15`, branche `claude/appli-nettoyage-essai-5.0.6`. Seuls les textes de présentation, du rapport et le numéro changent dans l’application. Aucun ajout de l’essai à la stable ; crédits de Franck et licences tierces conservés.
- **Construction / validation :** workflows Windows `42363623155` (stable) et `42363647459` (essai) réussis ; suites complètes GitHub de 57 et 59 scénarios et documentation réussies pour les deux sources. ZIP des artefacts vérifiés par leur SHA-256, puis installateurs extraits ; correspondance versions/commits contrôlée. Les pages embarquées proviennent des sources nettoyées des workflows, aucun essai manuel sur un poste Windows dans cette session.
- **Fichiers / scripts :** quatre HTML et `entrees/{stable,essai}.json` préparés par `publier-version.py` ; EXE 5.0.5 et 5.0.6 et `appli/{,essai/}latest.json` préparés par `publier-appli.py`, alimenté par les artefacts vérifiés comme transport (script inchangé). Les deux anciens EXE sont retirés du nouvel arbre, conservés dans l’historique. Empreintes des nouveaux EXE : stable `6f7915d0e66c60399ab4bfd90ab658699757a7b5ff9171e8e7054566d1b36f68`, essai `aeda15f3f4d5ba90903249393765d80b765a3c258581c43a1ca38bd8a09166cb`. Signatures des fiches sources vides comme prévu : signature et déploiement par l’action publique après autorisation.
- **Contrôles / état :** recherche nominative complète des fichiers texte, pages et sources : aucun nom d’assistant hors références techniques ; versions, SHA-256, tailles et correspondance des EXE avec les artefacts validés contrôlés. Modifications sur la branche préparatoire uniquement ; ancien historique et noms techniques conservés.
- **Publication :** l’intégration sur `main` de la source stable a été refusée par le contrôle automatique, faute d’autorisation explicite de publication sur la branche par défaut. Aucun contournement ni déplacement de `main` des deux dépôts. Envoi de cette branche nettoyée autorisé ; publication du site en attente de confirmation explicite pour `main`. Les versions en ligne restent 5.0.2 stable et 5.0.4 essai jusqu’à cette confirmation.

## 2026-11-07 — Neutralisation des anciennes mentions nominatives (`codex/mentions-ia`)

- **Demande / intervenant :** Franck demande de supprimer aussi les anciennes mentions nominatives de l’autre assistant dans les fichiers. Intervention documentaire, sans signature de co-écriture.
- **Contrôle préalable :** dépôt propre sur `codex/mentions-ia` à `ebd2d42`, source propre à `92e62ad`. GitHub relu par le connecteur : distribution `main` à `0accc7a`, main source à `c8c56e2`, essai terminé à `9f4863c` ; branches et derniers commits consultés, aucune PR ouverte. Les travaux non partagés hors des dossiers accessibles restent non observables.
- **Réalisation / fichiers :** recherche dans tous les fichiers suivis : aucune attribution nominative de cet assistant dans le contenu du dépôt public ; seules des références techniques à des branches subsistent dans ce journal. `AGENTS.md` précise que les anciens journaux peuvent être neutralisés sur demande de Franck, en conservant leurs faits. Cette entrée assure la trace de l’intervention dans les deux dépôts.
- **Préservation :** aucun changement du code, de la présentation, des pages, fiches, installateurs, signatures de distribution ou licences ; aucun historique Git réécrit.
- **Validation / livraison :** relecture, `git diff --check` sans erreur et liens Markdown locaux valides ; recherche exhaustive des fichiers suivis : aucune mention nominative de cet assistant, seules les références techniques de branches restent dans le journal. Modifications exclusivement documentaires ; aucun test fonctionnel relancé. Changements enregistrés sur la branche locale existante, aucun envoi ni déploiement.

## 2026-11-07 — Intégration de la distribution d’essai 5.0.4 (`codex/mentions-ia`)

- **Demande / intervenant :** après « Le précédent travail est terminé », l’assistant de développement reprend l’intégration locale des changements d’attribution.
- **Contrôle préalable :** dépôt principal propre sur `main` à `0accc7a`, même référence que le dernier commit de distribution relu par le connecteur ; source sur l’essai terminé `9f4863c`, main source à `c8c56e2`. Branches et derniers commits consultés, aucune PR ouverte dans les deux dépôts. Les changements non partagés hors des dossiers accessibles restent non observables.
- **Réalisation :** fusion sans conflit de `main` dans la branche documentaire locale `codex/mentions-ia` (`020f139` avant intégration), afin de conserver les pages et l’application d’essai 5.0.4. Le dossier principal sera placé sur cette branche pour rendre les nouvelles consignes directement lisibles. Aucun déplacement de `main` et aucune modification des paquets, fiches ou signatures de distribution ; seuls la documentation et le texte de la page de présentation diffèrent de `0accc7a`.
- **Validation :** relecture, liens locaux Markdown et diff contrôlés ; comparaison à `0accc7a` sans différence dans `stable/`, `essai/`, `entrees/`, `appli/` ou `versions.json`. Aucun test fonctionnel relancé pour cette intégration documentaire ; les contrôles de présentation précédents restent applicables.
- **Livraison / état :** intégration sur la branche locale `codex/mentions-ia` et placement du dossier principal sur cette branche ; aucun déplacement de `main`, aucun envoi ni déploiement. L’échec d’authentification Git HTTPS déjà consigné n’a pas été retenté sans changement de configuration.

## 2026-11-07 — Présentation de l’aide de l’IA et fin des signatures de co-écriture (`codex/mentions-ia`)

- **Demande :** supprimer les signatures de co-écriture d’assistants pour les futurs commits et fichiers des deux dépôts ; réserver une mention générale de l’aide de l’IA à la présentation de l’application.
- **Intervenant :** assistant de développement ; trace de travail sans signature de co-écriture.
- **Contrôle préalable :** clone de distribution propre sur `main`, `2857fe9`, identique au dernier commit GitHub consulté. Branches et derniers commits des deux dépôts vérifiés par le connecteur le 7 novembre 2026 ; aucune PR ouverte. Source `main` à `c8c56e2` ; son dossier principal contient un autre travail et une fusion non terminée, laissés intacts. Les travaux des autres intervenants non partagés ne sont pas tous observables.
- **Base / branche :** dossier isolé depuis `origin/main` à `2857fe9`, branche `codex/mentions-ia` ; aucun fichier stable ou d’essai, fiche, ZIP, installateur ou signature de mise à jour modifié.
- **Réalisation / fichiers :** `README.md` et `index.html` : mention générale de l’aide de l’IA au développement et à la documentation sous la direction de Franck VARAULT ; `DOCUMENTATION.md` : nouvelle règle d’attribution et procédure de mise à jour des prochaines pages depuis le dépôt source ; nouveaux `AGENTS.md` et `CLAUDE.md` : consignes communes applicables aux prochains intervenants ; ce journal : traçabilité. Historique et crédits/licences tiers conservés. Aucun changement de licence.
- **Validation :** relecture et contrôle du diff, `git diff --check` sans erreur, liens Markdown valides ; page de présentation contrôlée dans Chromium avec une fiche Windows simulée : mention visible et lien de téléchargement conservé. Première tentative de ce contrôle avec une URL de fichier local non adaptée au chargement de la fiche ; contrôle repris avec une origine de test entièrement simulée. Aucun changement dans `stable/`, `essai/`, `entrees/`, `appli/` ou `versions.json`. Aucun test fonctionnel de distribution relancé pour ces changements de documentation et présentation.
- **Livraison / état :** commit local `44a1c5a`, identité « Franck VARAULT » et adresse publique du projet, sans signature de co-écriture ; branche isolée `codex/mentions-ia`, dossier `/private/tmp/ma-classe-versions-mentions-ia`. Envoi de la branche tenté : échec d’authentification HTTPS (`could not read Username`, invites désactivées) ; branche **non partagée**. Le connecteur reste disponible pour la lecture mais son outil de création de commit n’expose pas l’identité Git à spécifier ; les commits locaux n’ont pas été recréés par cet outil. Aucun envoi sur `main`, aucune validation GitHub déclenchée, aucun déploiement. Commit source associé : `20e1d7b`. La mention « À propos » et les textes du rapport des pages déjà distribuées seront mis à jour lors d’une prochaine publication autorisée depuis les sources corrigées.

# Audit de lisibilité du dépôt du site (`ma-classe-versions`)

Audit du 28 novembre 2026 sur `main` (commit `d8dd5de`, site gelé, bêta 6.0.0-beta.30 en ligne). Les décisions du § 7
ont été prises par Franck le 28 novembre 2026 à 19 h 01 ; les six lots sont faits, **le bilan est au § 9** (29 novembre
2026). Les § 1 à 8 restent tels qu'ils étaient à l'audit : ils décrivent l'état *avant*. Il suit la méthode de `docs/AUDIT_LISIBILITE.md` du dépôt source (24 novembre 2026), dont
le lot 14 (« hors de la page ») s'était arrêté aux tests, à `build/`, aux thèmes et à l'application : ce dépôt-ci
n'avait pas encore été regardé.

## En bref

- **Le dépôt est petit et bien gardé.** Sur 112 fichiers (20 Mo), **14 seulement sont du code écrit à la main** :
  la page de présentation, 9 scripts Python, 2 actions GitHub, `_headers` et `404.html`, soit environ 2 500 lignes.
  Tout le reste est déposé par des scripts (pages, coquille, fiches), ou ce sont des médias et de la documentation.
- **Ce qui le rend difficile à reprendre n'est pas le code, c'est l'orientation.** Rien ne dit, en ouvrant le dépôt,
  quels fichiers s'écrivent à la main, lesquels sont déposés par un autre dépôt et lesquels sont fabriqués par
  l'action. Et **la documentation décrit encore en partie l'ancien site** (« Ma classe », GitHub Pages).
- **La page de présentation tient en un seul fichier de 1 112 lignes**, style et script compris, écrits très serrés :
  98 lignes de plus de 160 caractères, dont 9 de plus de 1 000. Aucun outil de mise en forme ne peut la traiter tant
  que le style et le script sont dans la page.
- **Plan en 6 petits lots** (S0 à S5), tous courts : le dépôt entier se remet au niveau du dépôt source en quatre à
  cinq séances. Deux lots seulement touchent ce qui est en ligne, et ils attendent le dégel.
- **À décider en premier** (§ 7) : sortir le style et le script de la page **avant** d'ajouter la page « Dans les
  coulisses », sinon les 28 Ko de style seront copiés dans une deuxième page.

## 1. Comment c'est mesuré

Mesures prises ce soir sur une copie du dépôt, par de courts scripts jetables (aucun outil ajouté au dépôt) :

| Mesure | Outil |
|---|---|
| lignes, longueurs, styles et scripts de `index.html`, couleurs en dur, repères | comptage par motifs (ordres de grandeur) |
| fonctions, descriptions, code hors fonction des scripts Python | analyseur Python (`ast`), exact |
| mise en forme | `black --check -l 120` (la largeur du dépôt source) |
| chemins cités par la documentation | chaque nom entre accents graves comparé aux fichiers présents |
| copie de la coquille | `diff -r` avec `tauri/` du dépôt source (`essai`, `6489ccb`) |
| historique | 241 commits lus, du 9 au 27 novembre |

Non mesuré : la page en ligne elle-même (je n'ai lu que le dépôt), et le comportement de l'action (lue, pas lancée).

## 2. Ce qu'il y a dans le dépôt

| Origine | Fichiers | Exemples | Qui l'écrit |
|---|---|---|---|
| **Écrit à la main** | 14 | `index.html`, `404.html`, `_headers`, `outils/*.py` (4), `outils/vitrine/*.py` (5), `.github/workflows/*.yml` (2) | une personne, dans ce dépôt |
| **Déposé par un script d'un autre dépôt** | 28 | `essai/Glacis.html` (9,9 Mo), `entrees/`, `appli/`, `coquille/essai/` (22 fichiers), `applis/` | `build/publier-version.py`, `build/publier-appli.py` (dépôt source), `outils/publier.py` (dépôt des applis) |
| **Fabriqué par un outil de ce dépôt** | 48 | `vitrine/films/` (30), `vitrine/boucles/` (8), `vitrine/images/` (4), polices (6) | `outils/vitrine/` |
| **Fabriqué par l'action, jamais dans le dépôt** | — | `versions.json`, `applis.json`, l'installateur, `_site/` | `publier.yml` |
| Documentation, licence, réglages | 22 | `README.md`, `DOCUMENTATION.md`, `JOURNAL_INTERVENTIONS.md`, verrous `npm`… | — |

Ce tableau n'existe nulle part dans le dépôt : c'est la première chose qui manque à quelqu'un qui arrive.

## 3. Constat, critère par critère

Les douze critères de l'audit de Glacis, gardés quand ils s'appliquent, adaptés à un dépôt de site.

| # | Critère | Mesure du 28 novembre | Cible proposée | Cliquet |
|---|---|---|---|---|
| 1 | **On sait d'où vient chaque fichier** | aucun tableau des origines ; `coquille/essai/` est une copie exacte de `tauri/` du dépôt source, sans rien qui le dise dans le dossier | tableau du § 2 en tête du `README.md` ; une ligne « déposé par…, ne pas modifier ici » dans chaque dossier déposé | — |
| 2 | **La documentation décrit ce qui existe** | `DOCUMENTATION.md` (285 lignes, 3 510 mots) : l'en-tête présente encore « Ma classe » et GitHub Pages ; le § 5 fait vérifier `harry-safe.github.io`, **qui n'est plus mis à jour** ; le § 1 liste `stable/Ma classe.html` ; le § 0 est l'histoire du passage à Glacis, placée avant tout le reste ; 20 dates dans le texte. `README.md` annonce `stable/` et « Glacis - Remplaçant.html », absents | un document qui décrit le présent ; l'histoire (§ 0, dates) dans `historique/` | script : tout chemin cité existe ou est marqué « fabriqué » |
| 3 | **Les consignes ne se contredisent pas** | `AGENTS.md` dit que l'aide de l'IA est mentionnée aussi dans « Réglages › À propos » ; la décision du 15 novembre l'a retirée de l'application (ce que disent le § 4 de la documentation et le dépôt source) | une seule formulation, celle du 15 novembre | — |
| 4 | **Mise en forme, lignes courtes** | aucun outil. `index.html` : 235 lignes de plus de 120 caractères, 98 de plus de 160, 27 de plus de 300, 9 de plus de 1 000 (la plus longue : 1 885). Python : 118 lignes de plus de 120 ; `black` reformaterait **9 fichiers sur 9** | Prettier (largeur 120) sur le style et le script une fois sortis de la page ; `black` sur les scripts, comme dans le dépôt source | `prettier --check`, `black --check` |
| 5 | **Fonctions courtes, une instruction par ligne** | outils de publication : sains (plus longue fonction : 32 lignes). `filmer.py` : 368 lignes, **102 portent plusieurs instructions**, lignes jusqu'à 348 caractères, `s` à la place de `self`. `captures.py` et `ranger.py` n'ont **aucune fonction** : tout s'exécute dès la lecture du fichier | une instruction par ligne (`black` ne le fait pas : à la main) ; un `main()` dans chaque script | — |
| 6 | **En-tête de chaque fichier** | **9 scripts sur 9** ont un en-tête qui dit le rôle et le pourquoi ; l'action a 16 lignes d'en-tête. Fonctions des 4 outils de publication : 20 sur 38 sans description | les 38 décrites en une ligne | contrôle du modèle |
| 7 | **Une règle écrite une seule fois** | « l'essai suit la stable » écrit 2 fois (`signer.py`, `signer-appli.py`) ; l'ordre des versions recopié de `build/numeros.py` ; l'écriture courte d'un numéro (« 6.0 · essai 30 ») écrite 2 fois ici (`chiffres.py` et le script de la page) en plus de l'application ; la condition « faut-il fabriquer » répétée 6 fois dans l'action | un module `outils/commun.py` pour les règles partagées ; le reste documenté comme copie volontaire | — |
| 8 | **Style rangé** | 360 lignes de style dans la page (28,5 Ko) ; 26 variables définies, mais **270 couleurs écrites en dur (125 différentes)** ; 25 styles écrits dans les balises ; 1 `!important` ; 13 `@media` | feuille à part ; couleurs ramenées aux variables quand elles en reprennent une | compte à la baisse |
| 9 | **Tests rapides** | **aucun test dans le dépôt.** Les gardes sont bonnes (voir § 4), et la chaîne de signature s'essaie à blanc, mais rien ne vérifie l'ordre des versions ni la réécriture des chiffres de la page sans lancer l'action | un fichier de tests sans réseau pour les fonctions pures (ordre des versions, « l'essai suit la stable », numéro court, repères de la page) | lancé par l'action avant toute signature |
| 10 | **Prise en main** | non mesurée | essai : retrouver en 15 minutes « que se passe-t-il quand j'envoie sur `main` ? » | — |
| 11 | **Rien ne change** | références à prendre | dossier `_site` identique à l'octet près pour les lots sans effet visible ; captures de la page identiques pour le lot S4 | comparaison à chaque lot |
| 12 | **Journal lisible** | 116 entrées, 174 Ko, dans un seul fichier ; c'est le fichier le plus modifié (138 commits sur 241). Le dépôt source ne garde que les 15 dernières | même règle : 15 entrées, le reste dans `historique/journal-2026-11.md` | — |

## 4. Les bonnes nouvelles

1. **Les outils échouent bruyamment.** Un repère absent ou en double dans la page arrête l'action avec un message
   clair (`chiffres.py`), une empreinte qui ne correspond pas aussi (`signer.py`). C'est le défaut le plus grave trouvé
   dans Glacis le 24 novembre (des repères cassés en silence) : il n'existe pas ici.
2. **Chaque script dit pourquoi il existe**, avec les décisions datées qui l'expliquent. L'action aussi.
3. **La chaîne de signature est fixée** : actions désignées par leur commit, paquets à empreintes, outils installés
   avant que la clé soit présente.
4. **La page reste lisible sans script** et en mouvements réduits, et ses commentaires disent l'intention de chaque
   bloc (78 commentaires pour 1 112 lignes).
5. **La coquille est bien une copie exacte** : aucune différence avec `tauri/` du dépôt source, hormis les fichiers
   que le dépôt source garde pour lui.

## 5. Trouvailles

| | Constat | Suite |
|---|---|---|
| 🔴 | **Le § 5 de la documentation fait vérifier l'ancien site.** Les deux commandes interrogent `harry-safe.github.io/ma-classe-versions`, figé depuis le 18 novembre : quelqu'un qui suit la procédure contrôle une ancienne version et croit que tout va bien. | lot S1 |
| 🟠 | **Ajouter une page au site demande trois gestes que rien n'annonce** : l'inscrire dans la liste écrite en dur de `signer.py` (sinon elle n'est pas mise en ligne), lui écrire une ligne dans `_headers` (la politique de contenu n'existe que pour `/` et `/index.html`), et recopier le style. Cela concerne directement la page « Dans les coulisses ». | lots S1 (l'écrire) et S4 (le simplifier) |
| 🟠 | **`AGENTS.md` contredit la décision du 15 novembre** sur la mention de l'IA dans l'application (critère 3). | lot S1 |
| 🟠 | **`captures.py` et `ranger.py` agissent dès qu'on les lit** : pas de fonction, pas de garde. `ranger.py` réécrit les tuiles de `index.html` ; un outil qui l'importerait pour le contrôler lancerait la conversion. | lot S3 |
| 🟠 | **Le dépôt pèse 62 Mo d'historique pour 241 commits** : chaque essai y dépose une page de près de 10 Mo (93 essais), et les films ont été refaits plusieurs fois. Au même rythme, le clonage deviendra long. La règle 5 interdit de réécrire l'historique. | à traiter avec le futur dépôt « propre » de la 6.0, pas ici |
| 🟢 | L'action fabrique pour deux canaux alors que seul `essai` existe : le canal `stable` passe à vide, c'est voulu et sans coût. | rien |
| 🟢 | Trois chemins cités par la documentation n'existent dans aucun des deux dépôts tels qu'ils sont écrits (`outils/icones-illustrees.js`, `vendor/polices/`, `stable/Glacis.html`). Les deux premiers sont peut-être d'anciens noms du dépôt source : je ne l'ai pas vérifié. | lot S1 |

## 6. Plan en lots

Chaque lot : une branche depuis `origin/main`, une preuve, un journal. **Un envoi sur `main` déclenche l'action**, qui
échoue volontairement tant que le site est gelé : les lots S0 à S3 et S5 peuvent être réunis sans rien changer en
ligne ; **S4 change ce que le site sert et attend un dégel**.

| Lot | Contenu | Preuve | Cliquet posé | Modèle et intensité | Taille |
|---|---|---|---|---|---|
| **S0. Références** | script qui construit `_site` avec une clé jetable et en garde les empreintes ; captures de la page (largeurs ordinateur, tablette, téléphone) | deux constructions de suite identiques | — | Sonnet 5.5, moyenne | S |
| **S1. Documentation au présent** | `README.md` avec le tableau des origines ; `DOCUMENTATION.md` réécrite (présent seulement, « ajouter une page », vérification sur glacis-classe.fr) ; § 0 et dates vers `historique/` ; `AGENTS.md` corrigé ; le tableau des origines dans le `README.md` seulement (un fichier ajouté dans un dossier déposé serait copié dans `_site`) ; journal ramené à 15 entrées | `_site` identique à l'octet près | tout chemin cité existe (`outils/verifier-documentation.py`) | Sonnet 5.5, moyenne | S |
| **S2. Mise en forme des scripts** | `black` sur les 9 scripts, en un seul envoi noté dans `.git-blame-ignore-revs` ; `rustfmt` n'est pas concerné (la coquille est une copie) | `_site` identique ; `filmer.py BROUILLON=1` donne les mêmes images sur un film | `black --check` dans l'action | Haiku 5.5, moyenne | S |
| **S3. Scripts lisibles** | règles partagées dans `outils/commun.py` ; un `main()` partout ; `filmer.py` : une instruction par ligne, `self`, scénarios dans un fichier à part ; descriptions des 20 fonctions ; tests rapides sans réseau | `_site` identique ; tests verts ; un film refait à l'identique | tests lancés avant la signature | Sonnet 5.5, élevée | M |
| **S4. La page en trois fichiers** | style et script sortis dans `vitrine/page.css` et `vitrine/page.js` (la politique de contenu autorise déjà `'self'` : les empreintes de script ne servent plus que pour la ligne d'amorce) ; Prettier ; couleurs ramenées aux variables ; liste des pages lue dans un seul endroit par `signer.py` et `_headers` | captures identiques aux trois largeurs ; page sans script toujours lisible ; politique de contenu vérifiée dans le navigateur | `prettier --check` ; compte des couleurs en dur | Opus 5.5, moyenne | M |
| **S5. Bilan** | mesures finales contre ce tableau ; essai de prise en main (critère 10) | tableau avant/après | tous les cliquets actifs | Sonnet 5.5, moyenne | S |

**Ordre conseillé** : S0, S1, puis S4 **avant** l'intégration de « Dans les coulisses », puis S2, S3, S5.
S1 est le lot qui rapporte le plus pour le moins de crédits.

## 7. Décisions de Franck (28 novembre 2026, 19 h 01)

1. **Cet audit est déposé dans le dépôt**, sur une branche, sans publication. *Oui.*
2. **Le style et le script sortent de la page avant « Dans les coulisses »** (lot S4). *Oui.* Le lot demande un dégel
   ponctuel du site : il n'est lancé que sur sa phrase explicite.
3. **La documentation est réécrite maintenant** (lot S1), sans attendre le dépôt « propre » de la 6.0. *Maintenant.*
4. **`filmer.py`** : il refera les films à la sortie de la version stable ; la remise en forme est donc **complète**
   (lot S3 : une instruction par ligne, `self`, scénarios à part), pas seulement `black`.
5. **Journal** : règle des 15 entrées du dépôt source (dans le lot S1). Non discuté, repris du plan.
6. **Ordre** : S0 d'abord (« Pars pour S0 »), puis S1, S4, S2, S3, S5, chacun sur sa phrase.

**État des lots** : S0 et S1 faits (28 novembre 2026) ; S4 fait et publié (28 novembre 2026, dégel ponctuel) ; S2 fait et publié sans dégel (28 novembre 2026) ; S3 fait (28 novembre 2026, règles partagées dans `outils/regles.py` plutôt que `outils/commun.py`, pour ne pas les confondre avec `outils/vitrine/commun.py`), publié le 29 novembre 2026 (dégel ponctuel) avec la correction des chiffres de la page ; S5 fait le 29 novembre 2026 (§ 9), sur la branche seulement.

## 8. Ce que ce plan ne fait pas

- Aucun changement visible sur glacis-classe.fr : le lot S4 doit donner des captures identiques.
- Aucun changement des formats signés (`ma-classe-versions`, `ma-classe-applis`), des clés, ni du nom du dépôt.
- Aucune réécriture d'historique : le poids du dépôt se règle avec le futur dépôt « propre ».
- Pas de générateur de site ni de cadre d'interface : trois fichiers suffisent pour une ou deux pages.
- `coquille/`, `essai/`, `entrees/`, `appli/` et `applis/` ne sont pas touchés : ce sont des copies déposées par les
  scripts de publication, leur lisibilité se joue dans le dépôt source.

## 9. Bilan (29 novembre 2026, lot S5)

Mesuré le 29 novembre 2026 sur `claude/audit-lisibilite-site` (`9783a64`), **avec les mêmes scripts jetables que le
28 novembre, repassés sur `d8dd5de`** : les colonnes « avant » et « après » sont comparables ligne à ligne. Trois
chiffres de l'audit (§ 3) venaient d'un comptage plus large et sont remplacés ici (notés « recompté »). **Correction** :
la première version de ce bilan comptait par erreur les transparences `rgba(var(--…))` comme des couleurs en dur et
concluait « 100 → 100 » ; le recomptage du même jour, qui ne garde que les couleurs écrites avec des chiffres, donne
81 → 52.

### Résultat en bref

- **11 critères sur 12 atteints** (le 8, couleurs, l'est depuis le lot B du 29 novembre), 1 non chiffré par une personne extérieure
  (le 10). État au 29 novembre 2026 après la pose des deux cliquets manquants (§ 9.2).
- **Rien n'a changé pour les visiteurs**, sauf une correction : la section « les applis » de la page, cachée sans
  avertissement depuis la restructuration de Glacis (lot 13), est de nouveau visible (§ 9.3).
- **Les deux cliquets que le bilan avait trouvés absents sont posés** le jour même (« S5 bis », § 9.2) : `prettier --check`
  dans le travail `forme` de l'action, et un plafond des couleurs en dur dans les tests.

### 9.1 Avant / après, critère par critère

| # | Critère | Avant (28 nov.) | Après (29 nov.) | Verdict | Cliquet |
|---|---|---|---|---|---|
| 1 | Origine de chaque fichier | aucun tableau | tableau dans `README.md` et en tête de `DOCUMENTATION.md` | atteint, autrement : pas de « ligne déposée par » dans les dossiers déposés (un fichier ajouté serait copié dans `_site`) | — |
| 2 | Documentation au présent | ancien site, 20 dates, § 5 vers `harry-safe.github.io` | présent seulement, 10 dates « jour mois 2026 » contre 20 (histoire dans `historique/`), § 5 vers glacis-classe.fr ; l'ancienne adresse n'apparaît qu'une fois, pour dire qu'elle n'est plus à jour | atteint | `verifier-documentation.py` (157 chemins, 0 introuvable), lancé par les tests |
| 3 | Consignes sans contradiction | `AGENTS.md` mentionnait l'IA dans Réglages › À propos | une seule formulation (décision du 15 novembre) | atteint | — |
| 4 | Mise en forme | `black` : 9 fichiers sur 9 à refaire ; `index.html` : 235 lignes > 120, 9 > 1 000 | `black` : 23 fichiers conformes ; `page.css` et `page.js` conformes à Prettier ; `index.html` : 127 lignes > 120, dont 9 > 1 000 : les tuiles écrites par `ranger.py` (contenu fabriqué, § 9.2) | atteint | `black --check` et `prettier --check` dans le travail `forme` de l'action |
| 5 | Fonctions courtes, une instruction par ligne | `filmer.py` : 367 lignes, 93 lignes à plusieurs instructions ; 17 à 23 dans 5 autres scripts ; `captures.py` et `ranger.py` sans fonction | **0 ligne à plusieurs instructions** dans les 15 scripts ; un `main()` dans chacun des 11 scripts qui se lancent (les 4 autres sont des modules) ; `filmer.py` en trois fichiers (36 + 289 + 428 lignes) | atteint, sauf `chiffres.py` (voir ci-dessous) | — |
| 6 | Description de chaque fonction | 63 sur 100 sans description (20 sur 38 dans les 4 outils de publication) | 0 sur 164 hors tests ; 27 fonctions de test sans description (leurs noms se lisent comme des phrases) | atteint | — |
| 7 | Une règle écrite une fois | « l'essai suit la stable », ordre des versions, numéro court : écrits 2 à 3 fois | `outils/regles.py` | atteint pour les règles Python ; **la condition « faut-il fabriquer » reste écrite 8 fois dans l'action** | tests de `regles.py` |
| 8 | Style rangé | style dans la page (359 lignes, 28,5 Ko), 25 attributs `style=` | `vitrine/page.css` ; mêmes 25 attributs `style=` (des tuiles fabriquées) ; couleurs écrites en dur hors de `:root` (recomptées : hexadécimal et `rgb`/`hsl` à chiffres) **81 → 0** (lot B : 24 variables ajoutées à `:root`, qui en compte 47), différentes **58 → 0** ; transparences écrites `rgba(var(--…))` 28 → 56 (0 avant S5) ; `var(--…)` utilisés **105 → 186** | atteint | plafond dans `outils/tests/test_page.py` (0 couleur en dur, un `!important`, aucune couleur dans le script) |
| 9 | Tests rapides | aucun | 45 tests, sans réseau, 0,02 s | atteint | action : travail `forme` et avant la signature de `publier` (un échec arrête tout) |
| 10 | Prise en main | non mesurée | « que se passe-t-il quand j'envoie sur `main` ? » : `README.md` (« Qui écrit quoi ») puis `DOCUMENTATION.md` § 3 répondent en deux lectures | **non chronométré par une personne extérieure** | — |
| 11 | Rien ne change | références à prendre | `reference-site.py` : 64 fichiers identiques ; seuls changements voulus : `_headers` (S4) et le bloc des chiffres de la page (§ 9.3) ; captures identiques aux trois largeurs après S4 | atteint | `reference-site.py`, `captures-page.py --comparer` (à la main) |
| 12 | Journal | 116 entrées, 174 Ko | 15 entrées, 33 Ko ; le reste dans `historique/journal-2026-11.md` | atteint | règle des 15 entrées (à la main) |

Autres mesures : la page se lit en trois fichiers (`index.html` 100 → 54 Ko ; script en ligne 18 Ko → 44 octets, l'amorce) ;
elle passe de 1 112 à 2 599 lignes en tout, parce que Prettier met une instruction par ligne : **plus de lignes, mais
courtes** (aucune ligne > 160 dans `page.css`, 6 dans `page.js`). Scripts : 9 → 15 fichiers, 1 118 → 2 622 lignes, plus
435 lignes de tests.

### 9.2 Ce qui reste

| | Reste | Pourquoi | Suite proposée |
|---|---|---|---|
| ✅ | **Posé le 29 novembre (S5 bis) : `prettier --check` dans l'action.** Le bilan l'avait trouvé absent. `outils/prettier/` (version 3.10.1, `package-lock.json` à empreintes, `npm ci --ignore-scripts`) ; étape du travail `forme`. Ne change pas le site, pas de dégel. | — | contrôlé en local avec le même paquet ; `actionlint` sans remarque ; premier passage dans l'action au moment de la réunion dans `main` |
| ✅ | **Posé le 29 novembre (S5 bis) : plafond des couleurs.** `outils/tests/test_page.py` refuse une couleur écrite en dur de plus dans `page.css` (hors `:root` : 52, dont 38 différentes ; **0** depuis le lot B), un `!important` de plus, ou une couleur dans `page.js` ; il demande lui-même d'abaisser le plafond quand le compte baisse. Vérifié en le mettant en échec (couleur ajoutée, retirée, `!important` ajouté) : chaque cas échoue au bon endroit. | — | — |
| ✅ | **Fait le 29 novembre (lot B) : plus aucune couleur écrite en dur** dans la feuille hors `:root` (52 → 0, 38 différentes → 0) : blanc, noir, crème, givre, brume, gris et bleus d'appoint, et les huit gris du cadre d'écran (aluminium) sont des variables de `:root`. Preuve : 54 captures à trois largeurs identiques avant/après (`outils/captures-page.py`) ; plafonds du test abaissés à 0. | — | — |
| ✅ | **Fait le 29 novembre (lot A) : `chiffres.py` découpé.** `compter` (60 lignes) et `main` (65) sont remplacés par de petites fonctions (`trouver_chrome`, `page_avec_sonde`, `ouvrir_dans_chrome`, `lire_comptes`, `remplacer_comptes`, `ecrire_telechargement`, `ecrire_applis`) ; la plus longue fait 28 lignes. Page écrite identique à l'octet près avant et après (copie du site avec un faux installateur) ; 12 tests de plus, dont les avertissements et les arrêts. | — | — |
| 🟢 | 9 lignes de `index.html` dépassent 1 000 caractères (jusqu'à 1 885). | ce sont les tuiles des outils, **écrites par `ranger.py`** entre les repères : du contenu fabriqué, pas du code à la main | rien (ne pas les reformater à la main : `ranger.py` les réécrit) |
| 🟢 | La condition « faut-il fabriquer » est répétée 8 fois dans l'action. | gain faible, et l'action ne se teste pas sans la lancer | rien tant que l'action ne change pas pour une autre raison |
| 🟢 | Le travail `forme` ne bloque pas la publication. | choix du 28 novembre (le site ne doit pas dépendre d'un contrôle de forme) | décision de Franck : `needs: [forme]` si l'on veut qu'il bloque |
| 🟢 | `assistant` et `balancenb` : deux films ont des écarts d'au plus un quart de pixel d'un tournage à l'autre. | page filmée, non déterministe au pixel | films à refaire à la sortie de la version stable (décision du 28 novembre) |
| 🟢 | Poids de l'historique (62 Mo pour 241 commits). | règle 5 : pas de réécriture | futur dépôt « propre » de la 6.0, comme prévu |
| ⚪ | `signer-appli.py` n'a pas été exécuté avec l'outil Tauri réel hors de l'action ; seulement 8 tests avec des signatures fabriquées. L'action du 29 novembre l'a exécuté en vrai (« signature vérifiée comme dans l'application »). | — | rien |

### 9.3 Deux découvertes faites pendant les lots

1. **Les films étaient impossibles** depuis la restructuration de Glacis (lot 13) : les scénarios visaient des noms qui
   ne sont plus visibles que par `window.Glacis`. Corrigé par `outils/vitrine/vitrine.js` (lot S3).
2. **La page affichait des chiffres figés et cachait la section « les applis »** pour la même raison : `chiffres.py`
   ne retrouvait plus rien et ne le disait pas. Corrigé le 29 novembre (dégel ponctuel) ; il avertit maintenant quand
   un nom manque. Visible en ligne : Échecs et Labo des signes, 17 outils, 6 rituels.

Les deux venaient d'un changement du dépôt source que ce dépôt ne pouvait pas voir. **Garde à retenir** : un script ici
qui lit la page du dépôt source doit échouer ou avertir quand il ne trouve plus ce qu'il cherche, jamais se taire
(déjà vrai du contrôle des repères, désormais aussi de `chiffres.py`).

### 9.4 Déroulé réel des lots

| Lot | Fait le | Publié | Dégel |
|---|---|---|---|
| S0 références | 28 nov. | non (branche) | — |
| S1 documentation | 28 nov. | oui (sans effet sur le site) | non |
| S4 page en trois fichiers | 28 nov. | oui | ponctuel |
| S2 `black` et travail `forme` | 28 nov. | oui | non |
| S3 scripts lisibles, tests, films, chiffres | 28–29 nov. | oui | ponctuel |
| S5 bilan | 29 nov. | non (branche) | — |
| S5 bis : `prettier --check` et plafond des couleurs | 29 nov. | réuni dans `main` sans dégel (aucun fichier servi ne change) | non |
| Lot A : « bêta » au lieu d'« essai », `chiffres.py` découpé, restes de GitHub Pages retirés, palette de la 404 gardée | 29 nov. | réuni dans `main` sans dégel ; **visible en ligne au prochain dégel seulement** (le texte de la page et `.nojekyll`) | non |
| Lot B : toutes les couleurs de `page.css` ramenées aux variables, plafonds à 0 | 29 nov. | branche `claude/couleurs-page` ; **visible en ligne au prochain dégel seulement** (le rendu est identique : seule la feuille change) | non |

Deux envois intermédiaires du dégel du 29 novembre ont été arrêtés par les tests **avant toute signature** : rien de
faux n'a été mis en ligne (voir le journal).

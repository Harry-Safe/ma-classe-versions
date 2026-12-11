# Documentation du dépôt du site de Glacis

**En bref.** Ce dépôt **public** est la fabrique et la source du site **https://glacis-classe.fr** (Cloudflare Pages,
projet `glacis-classe`) : la page de présentation de **Glacis – Ma classe** (logiciel de classe de Franck VARAULT), les
pages construites du logiciel, la « coquille » de l'application Windows, les fiches signées que l'application lit pour se
mettre à jour. À chaque envoi sur `main`, une action fabrique l'installateur, vérifie, signe et met le site en ligne.
Il ne contient **aucune donnée d'élève**, aucun code source du logiciel hors cette coquille (§ 3 bis) et **aucune clé
privée** : les clés de signature vivent seulement dans les secrets GitHub du dépôt (§ 6). Seuls Franck (et les assistants
qui travaillent avec lui, sur son autorisation) le modifient.

> Le code source et la procédure complète (numéros de version, CHANGELOG, essais, publication pas à pas) sont dans le
> dépôt privé `Ma-classe` : `docs/VERSIONS_ET_PUBLICATION.md` et `docs/APPLICATION_WINDOWS.md`. L'histoire du passage de
> « Ma classe » à « Glacis » (18 novembre 2026) est archivée dans [`historique/PASSAGE_A_GLACIS.md`](historique/PASSAGE_A_GLACIS.md).
>
> **Numéros** (versionnage sémantique) : une version publiée s'écrit `6.0.0` ; les essais qui la préparent,
> `6.0.0-beta.1`, `6.0.0-beta.2`… (affichés « 6.0 · bêta 1, 2… », comme dans Glacis depuis le 28 novembre 2026), éventuellement `6.0.0-rc.1`. Ordre :
> `5.2.51 < 6.0.0-beta.2 < 6.0.0-beta.10 < 6.0.0-rc.1 < 6.0.0`. Les outils de ce dépôt acceptent ce suffixe dans les
> fiches et dans les noms d'installateurs (`Glacis_6.0.0-beta.30_x64-setup-essai.exe`).
>
> **État** : seul le canal `essai` existe ; il n'y a pas encore de version stable. Le gel du site est levé depuis le 9 décembre 2026 (§ 4, règle 0).
>
> **Un mot vous arrête ?** Le vocabulaire du site (action, déploiement, signature, dégel…) est au [§ 7](#7-vocabulaire).

---

## 1. Contenu

Chaque fichier a une origine, et c'est elle qui dit si l'on peut le modifier ici :

- **à la main** : écrit dans ce dépôt, par une personne ou un assistant ;
- **déposé** : écrit par un script d'un autre dépôt (publication d'un essai) ; **ne jamais le modifier ici**, la prochaine
  publication l'écraserait ;
- **fabriqué** : produit par un outil de ce dépôt ou par l'action.

| Chemin | Origine | Écrit par | Rôle |
|---|---|---|---|
| `index.html` | à la main | — | page de présentation de Glacis (§ 1 bis) : le texte et les dessins |
| `vitrine/page.css`, `vitrine/page.js` | à la main | — | style et script de la page de présentation (mis en forme par Prettier, `.prettierrc.json`) |
| `404.html`, `robots.txt`, `sitemap.xml`, `_headers` | à la main | — | page « introuvable » (l'application attend un vrai 404 quand une fiche n'existe pas), moteurs de recherche, en-têtes et politique de contenu du site |
| `icone.svg`, `icone-192.png`, `favicon.ico` | à la main | — | icône de Glacis (les deux autres sont tirées de l'SVG) |
| `vitrine/films/`, `vitrine/boucles/`, `vitrine/images/` | fabriqué | `outils/vitrine/` (§ 1 bis) | films MP4 et images WebP de la page, pris dans la **vraie application** (classe de démonstration, prénoms fictifs) |
| `vitrine/polices/` | déposé | copie de `vendor/polices/` du dépôt source | polices de la page (Glacis Lecture, Marelle) et leurs licences OFL |
| `entrees/<canal>.json`, `entrees/<canal>.source` | déposé | `build/publier-version.py` (dépôt source) | version, date, titre, nouveautés et fichiers (adresse, taille, SHA-256) d'un **canal** ; `.source` : commit source, version, date et canal (la garde de publication l'y relit) |
| `essai/Glacis.html` (et `stable/Glacis.html` dès qu'une version stable existe) | déposé | idem | la page du logiciel, construite sans aucune donnée de classe |
| `essayer/index.html`, `essayer/apercus/` | déposé | `build/publier-en-ligne.py` (dépôt source) | **version en ligne de démonstration**, servie à `/essayer/` (lien « Essayer en ligne » du bandeau de la page) : la classe de démonstration seule, sans fichier ni prénom de la classe, fonctions de la version installée grisées et montrées en captures (`apercus/*.jpg`) ; copiée telle quelle dans `_site/` par `outils/signer.py`, avec la politique de contenu des pages Glacis (bloc `__GLACIS__` de `_headers`) |
| `appli/essai/latest.json` (et `appli/latest.json`) | déposé | `build/publier-appli.py` (dépôt source) | fiche de l'application Windows lue par l'application ; sa signature y est **vide** (l'action la remplit dans la copie déployée) |
| `coquille/<canal>/` | déposé | idem | coquille Tauri du canal, avec les chemins du dépôt source : `tauri/package.json`, `tauri/src-tauri/` sans `target/`, et les fichiers de la page que le code Rust intègre (`src/applis/pont-applis.js`) ; l'action en fait l'installateur |
| `applis/entrees/<id>.json`, `applis/paquets/<id>-<version>.zip` | déposé | `outils/publier.py` du dépôt privé `Applis-classe` (ou `build/publier-applis.py` du dépôt source) | catalogue d'applis (aujourd'hui seulement Échecs) ; **plus de Store dans l'application depuis le 20 novembre 2026**, le catalogue reste servi pour les installations d'avant |
| `outils/regles.py` | à la main | — | règles partagées par les scripts : ordre des versions, écriture des numéros, dossiers de l'application par canal, liste `PAGES` des pages de présentation, lecture de `_headers` |
| `outils/ranger-journal.py` | à la main | — | garde les 15 dernières entrées de `JOURNAL_INTERVENTIONS.md` et range les autres dans `historique/` (`outils/tests/test_documentation.py` refuse au-delà) |
| `outils/tests/` | à la main | — | tests rapides des scripts, sans réseau ni navigateur (`python -m unittest discover -s outils/tests`) : lancés par l'action avant la signature |
| `outils/signer.py` | à la main | — | vérifie les fichiers annoncés, signe `versions.json` et `applis.json` (Ed25519, même clé), prépare `_site/` |
| `outils/fabriquer-appli.py` | à la main | — | fabrique l'installateur Windows, ou les paquets Linux `.deb` et AppImage (argument `linux`), d'un canal (coquille + page publiée) et les range dans `_site/appli/` |
| `outils/signer-appli.py` | à la main | — | signe chaque installateur (Minisign, `@tauri-apps/cli` installé depuis `outils/signature/`), **revérifie** chaque signature comme l'application (clé `CLE_MAJ` de la coquille du canal, nom et version du fichier signé) et l'écrit dans les `latest.json` de `_site/appli/` ; `--a-blanc` : toute la chaîne avec une clé jetable |
| `outils/chiffres.py` | à la main | — | réécrit les chiffres de la page dans `_site/index.html` à chaque publication (§ 1 bis) |
| `outils/vitrine/` | à la main | — | fabrique des films et des images de la page (§ 1 bis) |
| `outils/reference-site.py`, `outils/captures-page.py` | à la main | — | preuves qu'un nettoyage n'a rien changé (§ 5) |
| `outils/references/site.json` | fabriqué | `outils/reference-site.py --ecrire` | empreintes de référence du site construit |
| `pyproject.toml`, `.prettierrc.json`, `outils/exigences-forme.txt`, `.git-blame-ignore-revs` | à la main | — | mise en forme : black pour les scripts Python (120 colonnes, Python 3.12), Prettier pour la feuille et le script de la page ; paquets de black à versions et empreintes fixées ; commits de mise en forme seule ignorés par `git blame` |
| `outils/signature/`, `outils/deploiement/`, `outils/prettier/`, `outils/exigences.txt` | à la main | — | outils de la chaîne de signature, de mise en ligne et de contrôle de la page (Prettier), à versions et empreintes fixées (`npm ci --ignore-scripts`, `pip install --require-hashes`) |
| `.github/workflows/publier.yml` | à la main | — | action « Publier les mises à jour » (§ 3) |
| `.github/workflows/nettoyer-branches.yml` | à la main | — | action « Nettoyer les branches », **lancée à la main par Franck** (liste d'abord, « oui » pour supprimer) : les assistants n'ont pas le droit de supprimer une branche |
| `SITE-GELE.md` | à la main | — | absent depuis le 9 décembre 2026 ; s'il est remis, l'action échoue sur `main` (§ 4, règle 0) |
| `README.md`, `DOCUMENTATION.md`, `AGENTS.md`, `AUDIT_LISIBILITE.md`, `JOURNAL_INTERVENTIONS.md`, `historique/`, `LICENSE` | à la main | — | documentation, consignes, journal, archives, licence |
| `_site/`, `construction/`, `paquet/`, `paquets/` (ignorés) | fabriqué | l'action ou `outils/reference-site.py` | site déployé ; fabrication de l'installateur |
| `outils/vitrine/_travail/`, `outils/references/_travail/` (ignorés) | fabriqué | les outils de la vitrine, `captures-page.py` | images intermédiaires et captures de travail |

**Fabriqués par l'action seulement, jamais dans le dépôt** : `versions.json`, `applis.json`, les installateurs
`Glacis_<version>_x64-setup*.exe`, les signatures.

## 1 bis. La page de présentation et ses images

La page tient en trois fichiers : `index.html` (le texte, les dessins SVG, les repères des chiffres), `vitrine/page.css`
(le style) et `vitrine/page.js` (le script). Seule la ligne d'amorce, qui marque la page « avec script » avant
l'affichage, reste écrite dans `index.html`. Les chemins de `page.css` (`url(polices/…)`, `url(films/…)`) partent du
dossier `vitrine/` ; ceux du script, de la page. Couleurs : la palette est dans `:root` ; une couleur de la palette
utilisée en transparence s'écrit `rgba(var(--encre-rvb), 0.3)`, jamais avec ses chiffres. **Deux cliquets**, tous deux
dans le travail `forme` de l'action : `prettier --check vitrine/page.css vitrine/page.js` (réglages `.prettierrc.json`,
Prettier installé depuis `outils/prettier/`), et `outils/tests/test_page.py`, qui refuse une couleur écrite en dur de
plus dans `page.css` hors de `:root` (plafond : 0, toutes sont des variables de `:root`), un `!important` de plus, ou une couleur dans
`page.js`, et un nom d'une ou deux lettres de plus dans `page.js` (plafond `NOMS_COURTS_JS_MAX`, à zéro depuis la nouvelle ouverture du 10 décembre 2026). Une nouvelle couleur s'écrit donc d'abord dans `:root` (ou `rgba(var(--blanc-rvb), 0.5)` pour une transparence) ; ne
jamais relever les plafonds.

La page n'a aucune dépendance extérieure (aucun script, police ou image d'un autre site, aucun traceur, hors la mesure
d'audience de Cloudflare) : elle fonctionne aussi sans JavaScript (tout est alors visible et immobile) et respecte
« réduire les animations » (rien ne bouge, les films attendent un clic sur leur bouton lecture). En haut, deux barres
(demande de Franck du 11 décembre 2026, sur le modèle des pages de produits) : la barre du site (`.barreSite`, ses
grandes sections : « Glacis – Ma classe » aujourd'hui ; Ressources, Dans les coulisses et À propos de l'auteur, grisées et
sans lien (`.aVenir`) jusqu'à leur ouverture) part avec la page ; la barre de la présentation (`.barre`,
collée en haut) porte les sections de la page de part et d'autre du nom de Glacis. En descendant, le grand nom de la fin
de l'ouverture rapetisse et vient se loger au milieu de cette barre (`page.js`, « le nom qui se loge dans la barre » :
une copie `.logoVolant` déplacée et réduite selon le défilement, état dans `data-logo` de `<html>` : `page`, `vol`,
`barre`). La place du nom reste vide tant qu'il n'y est pas : avant la fin de l'ouverture, sur un téléphone (860 px et
moins) ou avec « réduire les animations », le nom ne vole pas et paraît dans la barre quand elle passe sur le film ;
sous 1240 px les liens se resserrent, sous 1080 px le troisième lien de chaque côté s'efface. `outils/signer.py` copie les pages de la liste `PAGES` (`outils/regles.py`),
`icone.svg`, `404.html` (qui garde son petit style à elle ; `outils/tests/test_page.py` vérifie que sa palette reste celle de
`page.css`), `robots.txt`, `sitemap.xml`, `favicon.ico`, `icone-192.png`,
`_headers` (réécrit, voir plus bas) et le dossier `vitrine/` dans `_site/`.

**L'ouverture** (choisie par Franck le 10 décembre 2026) : un tableau blanc de classe se lève et, en même temps, une
vitre (le glacis) descend du haut s'y poser ; Glacis y joue (le film « ouverture » : l'écran d'accueil, « Commencer »,
l'Accueil, où il s'arrête), puis le tableau s'efface et son icône et son nom restent seuls, en grand, en fondu (fin « nom seul », Franck, 11 décembre 2026). Dessous, le
slogan « Tout ce qu'il faut au tableau, en un Glacis. » (la seule fois où il figure sur le site), « Nouvelle version 6.0 »
et le lien de téléchargement. Le tableau et la vitre sont **dessinés dans la page** (CSS : règles `.ouv` de `page.css` ;
le script de `page.js` lance le geste et montre le nom à la fin du film) ; le film est pris dans la vraie application,
qui ouvre la classe de démonstration avec `&depart` (l'écran d'accueil attend « Commencer »). Sans script : tout est
posé, le film garde les commandes du navigateur ; mouvements réduits : rien ne bouge, le nom est affiché. Un ancien film
d'ouverture (`document` : une fiche PDF d'exemple jointe à une séance, `outils/vitrine/exemples/`) est gardé de côté, hors
de la page.

**Autres parties** : l'accroche « Tout ce qu'il faut au tableau, en un Glacis. » s'écrit au tableau en deux temps
(`data-accroche="deux"`) ; c'est le **seul endroit du site** où elle figure (décision de Franck du 10 décembre 2026 : le
slogan ne se répète pas, l'en-tête n'a plus de phrase d'accroche sous le titre) ; un bandeau **en chiffres** sous l'en-tête ; les outils en **boucles courtes**
(`outils/vitrine/boucles.py`, découpées dans les films, rangées dans `vitrine/boucles/`) ; une section **Explorer et les applis**
(le film `explorer` et les cartes des applis ; cachée tant qu'aucune appli n'est rangée dans la page) ; une section **questions** ; la configuration requise et
l'avertissement de Windows expliqué ; les mentions légales et la partie données.

**Ordre des fonctions montrées** (choix de Franck du 11 décembre 2026) : la journée (emploi du temps et cahier journal),
l'Accueil, les rituels, les tableaux (géométrie : l'équerre s'aimante contre la règle ; lignages : cahier A5, Seyès 3 mm,
la date sur la première ligne), les outils, les documents (réduire plusieurs fiches, les rouvrir sur un autre écran),
Explorer et les applis, préparer la classe (générateurs, Atelier, séances enregistrées, Résultats), l'assistant, puis
une invitation à **essayer Glacis en ligne** (`essayer/`). Les titres des sections disent ce que fait Glacis : **pas de
phrase d'accroche artificielle** (du genre « Elle avance avec vous, pas contre vous »).

**Les chiffres suivent chaque publication.** Quand la version stable sortira, la page ne parlera que d'elle et de son
poids. `outils/chiffres.py`, lancé par l'action après le rangement des installateurs, réécrit dans `_site/index.html` :

- les valeurs entre les repères `<!--C:version-->`, `C:poids`, `C:outils`, `C:rituels` ;
- les cartes entre les repères `APPLIS` ;
- le lien de téléchargement (repères `TELECHARGER` : visible même sans script, par les robots et les assistants qui lisent
  la page) et l'empreinte SHA-256 de l'installateur (repères `EMPREINTE`).

Le canal est la version stable dès que `entrees/stable.json` existe, sinon l'essai (affiché « bêta » : « 6.0 · bêta 30 »,
pastille « Version bêta »). Version, poids et lien viennent de
`entrees/<canal>.json` et de l'installateur rangé ; les applis sont lues dans la page publiée (`APPLIS_INTEGREES`, dans `window.Glacis`) ;
outils et rituels sont comptés en ouvrant une copie de la page publiée dans Chrome sans fenêtre (`google-chrome` des
machines de GitHub, ou `CHROME=…`). Une source illisible : la valeur écrite dans `index.html` reste, et l'action l'écrit
en avertissement (**à relire après chaque publication**). Les repères sont hors des scripts : les empreintes de la
politique de contenu ne changent pas (le script le vérifie). Essai à blanc :
`python outils/chiffres.py --site <copie du site> --montrer`. Les tuiles des outils (entre `<!--TUILES-->` et
`<!--/TUILES-->`) sont écrites, elles, par `outils/vitrine/ranger.py`, pas par l'action.

**Les films et les images** montrent la **vraie application**, ouverte dans sa classe de démonstration
(`Glacis.html?classe-demo` : prénoms fictifs, lundi 9 novembre 2026, rien d'enregistré). **Aucune image n'est retouchée
ni générée** ; seul un point bleu est ajouté pour montrer où l'on clique. Pour les refaire après une nouvelle version
(Chromium de Playwright, `ffmpeg` et Pillow nécessaires ; `CHROME=…` pour un Chromium particulier) :

```
python outils/vitrine/filmer.py            # les vingt et un films, image par image (environ 4 min chacun)
python outils/vitrine/captures.py          # les captures fixes et les dessins des tuiles des outils (icones.json)
python outils/vitrine/ranger.py            # conversion, rangement dans vitrine/films et vitrine/images, tuiles écrites dans index.html
```

`filmer.py` (moteur `film.py`, scénarios `scenarios.py`) pilote l'horloge de la page (30 images par seconde, minuteries, `requestAnimationFrame` et animations CSS
avancées pas à pas) : le film est fluide même sur une machine lente. Un scénario qui ne trouve plus son bouton après un
changement de l'application s'arrête avec une erreur : corriger le scénario (`outils/vitrine/scenarios.py`), pas l'image. Relire
chaque film avant de l'envoyer (une planche d'images suffit) : aucun prénom réel, aucun message d'erreur. Les films
de la page, les boucles des outils, les captures et les tuiles ont été refaits le 10 décembre 2026 avec la version
candidate de la 6.0 (branche `essai` de Glacis) ; `ouverture` a été refait pour la nouvelle ouverture (refonte du site, étape E) ;
`document` et `minuteur` ne sont plus montrés. Après un changement de mise en page d'un outil, revoir le cadrage des
boucles (`BOUCLES` de `outils/vitrine/boucles.py`, en pixels du film de 1600 × 900) sur leurs affiches.

### Ajouter une page au site

Une nouvelle page (par exemple « Dans les coulisses ») :

1. **L'écrire à la racine** (`coulisses.html`) avec `<link rel="stylesheet" href="vitrine/page.css">` pour le même
   style, ses propres règles et son script dans des fichiers de `vitrine/` ; ses images dans `vitrine/`. Pas de
   gestionnaire d'événement dans une balise (`onclick=…`) ni de script en ligne avec attributs : la politique de contenu
   les refuse et `outils/signer.py` s'arrête.
2. **L'ajouter à la liste `PAGES`** de `outils/regles.py`. C'est le seul endroit : la page est alors copiée dans `_site`,
   et `_headers` reçoit pour chacune de ses adresses (`/coulisses` et `/coulisses.html`) la politique de contenu écrite
   une fois sous `__PAGE__`, avec les empreintes de ses scripts en ligne s'il y en a. Le bloc `/*` (`nosniff`,
   `X-Frame-Options`…) vaut déjà pour toutes les adresses.

**Page Glacis en ligne** (lot G de l'audit de sécurité du 3 décembre 2026). Chaque page publiée par une fiche
`entrees/*.json` (`essai/Glacis.html`, puis la stable) reçoit la politique écrite sous `__GLACIS__` dans `_headers` :
la même que l'application Windows (`tauri.conf.json` du dépôt source), sans ce qui est propre à l'application. `signer.py`
(`scripts_de_glacis`) y met l'empreinte de chaque script écrit dans la page (pdf.js compris, que Glacis recrée en ligne)
et de chaque script des applis intégrées, composées comme le fait Glacis (le pont à la place de sa balise) : elles
s'ouvrent dans un cadre `blob:`, qui hérite de cette politique. `frame-ancestors 'self'` laisse la classe de démonstration
s'afficher dans son cadre (il prime sur `X-Frame-Options`). Essai fait le 3 décembre 2026 : le scénario `csp_application`
de Glacis, rejoué avec cette politique, passe (PDF, Word, impression, démonstration, injection bloquée), et les applis
s'ouvrent et tournent.
3. **Moteurs de recherche** : une ligne dans `sitemap.xml`, une adresse canonique dans la page.
4. **Vérifier** : `python outils/reference-site.py` (la liste des fichiers change : c'est attendu, réécrire la référence
   avec `--ecrire` après relecture), `python outils/captures-page.py` pour que `index.html` reste identique, et
   `python outils/captures-page.py --politique` (aucune violation de la politique de contenu, sur chaque page de `PAGES`).
5. Comme tout ce qui change la page ou le site, elle **ne se publie que sur une phrase de Franck** (règle 1). À vérifier au premier essai : comment Cloudflare Pages sert `coulisses.html` (avec ou sans
   l'extension), pour que l'adresse canonique et le plan du site soient justes.

## 2. Formats

### `entrees/<canal>.json`

```json
{
  "version": "6.0.0-beta.30",
  "date": "2026-11-27",
  "titre": "Bêta : Fenêtres harmonisées",
  "notes": ["Fenêtres plus lisibles : …", "…"],
  "fichiers": {
    "classe": {"url": "essai/Glacis.html", "taille": 9859141, "sha256": "…"}
  }
}
```

Une seule page est publiée (`classe`) : l'édition Remplaçant est hors de la 6.0 (décision du 22 novembre 2026). Les
nouveautés viennent de la section `## <version>` du CHANGELOG du dépôt source : elles sont affichées telles quelles dans
Réglages › Mises à jour, à écrire pour des enseignants.

### `versions.json` (seulement sur le site, produit par l'action)

```json
{"format": "ma-classe-versions", "contenu": "<texte JSON : {\"canaux\": {\"stable\": {…}, \"essai\": {…}}}>", "signature": "<Ed25519, base64>"}
```

La signature porte sur le **texte exact** de `contenu`. L'application refuse une fiche dont la signature ne correspond
pas à sa clé publique, puis refuse un fichier dont la taille ou le SHA-256 diffèrent de la fiche. Un canal `stable`
n'est pas obligatoire : tant qu'il n'existe pas, `versions.json` ne porte que le canal `essai` (avertissement dans le
journal de l'action). Le format garde le nom `ma-classe-versions`, comme `ma-classe-applis`.

### `applis.json` (catalogue d'applis)

```json
{"format": "ma-classe-applis", "contenu": "<texte JSON : {\"type\": \"applis\", \"applis\": [{\"id\", \"nom\", …, \"canaux\": {\"stable\": {…}, \"essai\": {…}}}]}>", "signature": "<Ed25519, base64>"}
```

Assemblé à partir de `applis/entrees/*.json`, signé avec la **même clé** que `versions.json` ; seuls les paquets annoncés
sont copiés dans `_site/applis/paquets/`. Les applis sont désormais intégrées à la page du logiciel : ce catalogue ne
sert plus qu'aux installations d'avant le 20 novembre 2026 (`docs/APPLIS.md` du dépôt source). Le journal de l'action
affiche « applis.json signé : … ».

### `appli/latest.json` et `appli/essai/latest.json`

```json
{"version": "6.0.0-beta.30", "notes": "ligne 1\nligne 2", "pub_date": "2026-11-27T17:09:30Z",
 "platforms": {"windows-x86_64": {"signature": "", "url": "https://glacis-classe.fr/appli/essai/Glacis_6.0.0-beta.30_x64-setup-essai.exe"}}}
```

Dans le dépôt, `signature` est **vide** : l'action la remplit dans la copie déployée (`_site/appli/…`). Les anciens
installateurs du même dossier sont retirés à chaque publication (ils restent dans l'historique Git).

## 3. L'action « Publier les mises à jour »

Déclenchée par **tout envoi sur `main`** (et à la main). Quatre travaux :

**`forme`** (Ubuntu, sans secret) : `black --check outils` avec les paquets de `outils/exigences-forme.txt`, `python outils/noms-python.py --verifier` (noms entiers, descriptions, commentaires au présent ; plafonds de `outils/noms-python-autorises.txt`, à zéro), `prettier --check`
sur la feuille et le script de la page (Prettier installé par `npm ci --ignore-scripts` depuis
`outils/prettier/package-lock.json`), puis les tests des scripts. Il est indépendant : s'il échoue, l'action est rouge mais la publication continue (pour la bloquer, ajouter `needs: [forme]` aux travaux `appli` et `publier`).

**`appli`** (un par canal et par système, `outils/fabriquer-appli.py`), sur `main` et sur `claude/fabrication-*` :
Windows sur `windows-latest` ; **Linux** (depuis le 29 novembre 2026) sur `ubuntu-22.04`, seulement si la fiche du canal
annonce des paquets Linux (`linux-x86_64-deb`, `linux-x86_64-appimage`, écrits par `build/publier-appli.py` du dépôt
source) : bibliothèques WebKitGTK et GTK installées par `apt-get`, puis `tauri build --bundles deb,appimage` ; paquets
utilisables sur Ubuntu 22.04 et suivants (Zorin OS 17 et 18, Mint 21 et 22, Debian 12). Artefacts `appli-<canal>`
(Windows, nom d'avant) et `appli-linux-<canal>`.

1. sur `main`, **« Site gelé ? »** : si `SITE-GELE.md` existe, l'action échoue ici, avant toute fabrication ;
2. si l'installateur annoncé par `appli/<…>/latest.json` n'est pas fabriqué pour cette coquille et cette page, il l'est à
   partir de `coquille/<canal>/` et de la page publiée sur le canal (après contrôle de son empreinte et de sa version) ;
   une fabrication est gardée en cache et réutilisée tant que la coquille, la page et la version ne changent pas.

**`verifier`** (branches `claude/fabrication-*` seulement) : range les installateurs comme la publication, puis essaie la
chaîne de signature avec une clé jetable (`signer-appli.py --a-blanc` : la signature jetable doit passer le contrôle, et
être refusée par la clé de l'application). C'est l'endroit pour préparer ou relire une nouvelle coquille sans rien
publier. Toute autre branche ne déclenche **rien**.

**`publier`** (sur `main` seulement) :

1. **« Site gelé ? »** de nouveau (même garde) ;
2. Python 3.12 + `cryptography` et ses dépendances, aux versions et empreintes de `outils/exigences.txt`, puis les tests
   des scripts (`outils/tests/`) : un échec arrête tout avant la signature ;
3. `outils/signer.py` : pour chaque `entrees/*.json`, vérifie que chaque fichier existe et a la taille et l'empreinte
   annoncées (sinon **échec, rien n'est publié**), assemble et signe `versions.json` avec le secret **`MAJ_CLE_PRIVEE`**
   (clé Ed25519 brute, 32 octets en base64), assemble et signe `applis.json`, copie les canaux, la page, `vitrine/` et
   `appli/` dans `_site/`, écrit `_headers` (le bloc `__PAGE__` pour chaque page de `PAGES`, avec les empreintes de ses scripts en ligne) ;
   **l'essai suit la stable** : quand la version stable est au moins aussi récente que la version d'essai, le canal
   `essai` de `versions.json` (et celui de chaque appli de `applis.json`) annonce la version stable, pour que les essais
   installés jusqu'à la 6.0.0-beta.13, qui ne lisent que le canal d'essai, reçoivent la stable dès sa sortie ;
4. `fabriquer-appli.py --placer` range les paquets fabriqués (installateur Windows, `.deb`, AppImage) à côté de leur
   `latest.json` ; dans le travail `verifier` des branches de fabrication, `--controler` vérifie que chaque fiche a
   tous ses paquets ;
5. `outils/chiffres.py` réécrit les chiffres de la page (§ 1 bis) ;
6. Node 24, `npm ci --ignore-scripts` dans `outils/signature/` (la clé n'est pas encore dans l'environnement), puis
   `outils/signer-appli.py` (si une fiche `latest.json` existe) : signe chaque installateur avec le secret
   **`TAURI_SIGNING_PRIVATE_KEY`** (sans mot de passe), revérifie la signature avec la clé publique de l'application ;
   échoue si le secret ou l'installateur manquent, ou si l'application refuserait la signature (**rien n'est publié**) ;
   `_site/appli/essai/latest.json` reprend la fiche signée de la version stable quand celle-ci est au moins aussi récente ;
7. `outils/deploiement/` (wrangler à version et empreintes fixées, `npm ci --ignore-scripts`), puis
   `wrangler pages deploy _site --project-name=glacis-classe --branch=main`, avec les secrets **`CLOUDFLARE_API_TOKEN`**
   (jeton « Cloudflare Pages : Edit ») et **`CLOUDFLARE_ACCOUNT_ID`** ; s'ils manquent, l'action échoue et rien n'est mis
   en ligne. Le journal de l'action affiche « versions.json signé : essai X ».

**Dépendances fixées** : chaque action GitHub est désignée par son commit (l'étiquette en commentaire ; nouveau commit :
`git ls-remote https://github.com/<action> refs/tags/<étiquette>`) ; paquets Python par `outils/exigences.txt` ; outil de
signature par `outils/signature/package-lock.json` ; fabrication par `npm ci --ignore-scripts` (le `package-lock.json`
de la coquille) et `cargo --locked` (son `Cargo.lock`, dont `fabriquer-appli.py` reporte le numéro de version).

**Changement de la clé des installateurs** (décision de Franck) : la version qui apporte la nouvelle `CLE_MAJ` est encore
signée avec l'ancienne clé, que vérifient les applications installées ; le contrôle de `signer-appli.py` la refuserait.
Pendant ce passage seulement, écrire l'**ancienne clé publique** (texte base64 de `CLE_MAJ`) dans
`outils/cle-precedente.txt` (fichier créé pour l'occasion), puis le retirer une fois le secret changé.

## 3 bis. Pourquoi l'installateur est fabriqué ici

Décision de Franck du **9 novembre 2026** : les minutes GitHub du dépôt privé `Ma-classe` sont limitées, celles d'un
dépôt public ne le sont pas. Le dépôt privé ne fabrique donc plus l'installateur à chaque envoi : à la publication,
`build/publier-appli.py` dépose ici la **coquille** (la petite application Tauri qui affiche la page : `lib.rs`, la
configuration, les icônes), et l'action l'assemble avec la page déjà publiée sur le canal. La page étant déjà publique,
seule la coquille s'ajoute au contenu public. Elle ne contient que la **clé publique** de vérification des mises à jour.

## 4. Règles

0. **Gel du site** : gelé le 21 novembre 2026, **levé le 9 décembre 2026** (Franck : « Plus la peine de geler le site » ;
   histoire dans `historique/site-gele-2026-11-21-au-2026-12-09.md`). La garde reste dans l'action : si `SITE-GELE.md`
   existe à la racine, l'action échoue sur `main` avant toute fabrication, signature ou mise en ligne. Ne le remettre
   (ou le retirer) que sur une phrase de Franck.
1. **Publier seulement avec l'accord explicite de Franck**, pour ce qu'il a demandé (« en essai » ≠ « publie »). Un envoi
   sur `main` **est** une publication. Un envoi sur une autre branche ne publie rien.
2. Un essai ne modifie **que** `essai/`, `entrees/essai.json`, `entrees/essai.source`, `appli/essai/`, `coquille/essai/`
   et, pour une appli, la partie `essai` de `applis/entrees/<id>.json` et ses paquets ; vérifier le diff avant l'envoi
   (`git diff --stat`) : le canal stable doit rester intact.
3. Les pages publiées sont construites **sans aucune donnée de classe** (configuration d'exemple vide).
4. Jamais de clé privée, de jeton, de prénom d'élève, de lien de conversation dans ce dépôt (il est public).
5. Jamais de réécriture d'historique ni d'envoi forcé sur `main` (une seule exception, décidée par Franck le
   14 novembre 2026 : voir `AGENTS.md`).
6. Les postes n'installent qu'une version **plus grande** : pour revenir en arrière, publier une version corrective de
   numéro supérieur.
7. Commits en français (« Glacis 6.0.0-beta.30 : … ») avec l'identité du projet (Franck VARAULT,
   `Harry-Safe@users.noreply.github.com`). **Aucune signature de co-écriture d'assistant**, notamment aucune ligne
   `Co-Authored-By`, dans les nouveaux commits ou fichiers ; aucun crédit nominatif d'assistant ni lien de conversation.
   Cette décision de Franck du **7 novembre 2026** vaut pour les deux dépôts et remplace toute ancienne consigne
   contraire. Voir [AGENTS.md](AGENTS.md).
8. L'aide de l'IA au développement est mentionnée de façon générale **sur la page de présentation et dans le `README.md`
   seulement** (la formulation de Franck : « Glacis – Ma classe » est conçu et développé par lui ; le code a été écrit
   avec l'aide d'assistants de programmation par IA, sous sa direction). Depuis le 15 novembre 2026 (décision de Franck),
   **l'application ne la mentionne plus** (Réglages › À propos). Les anciens commits et journaux, les références
   techniques et les crédits et licences tiers sont conservés.
9. Ne pas retoucher à la main les pages, ZIP, installateurs ou fiches signées : leur mise à jour passe par les scripts de
   publication du dépôt source et une autorisation de publication.
10. **Avant de réunir un nettoyage** (qui ne doit rien changer à ce que sert le site) : `python outils/reference-site.py`
    doit répondre « identiques », et `python outils/captures-page.py --comparer` ne montrer aucun écart (§ 5).

## 5. Vérifier

**Ce qui est en ligne** (le site est servi par Cloudflare ; l'ancienne adresse `harry-safe.github.io/ma-classe-versions`
n'est plus mise à jour : ne pas s'y fier) :

```bash
curl -s https://glacis-classe.fr/versions.json \
  | python3 -c "import json,sys; f=json.load(sys.stdin); c=json.loads(f['contenu']); print({k: v['version'] for k, v in c['canaux'].items()})"
curl -s https://glacis-classe.fr/appli/essai/latest.json \
  | python3 -c "import json,sys; f=json.load(sys.stdin); print(f['version'], 'signé' if f['platforms']['windows-x86_64']['signature'] else 'NON SIGNÉ')"
```

Contrôles complets : signature Ed25519 de `contenu` avec la clé publique de l'application ; taille et SHA-256 des pages
téléchargées ; installateur identique au paquet construit ; signature Minisign de l'installateur. Le déploiement lui-même
se lit dans Cloudflare (projet `glacis-classe`, déploiements de production : commit et état).

**Tests et mise en forme** : `python -m unittest discover -s outils/tests` (moins d'une seconde ; Python 3.12 et `cryptography`, comme l'action), `black --check outils` (réglages dans `pyproject.toml`), `python outils/noms-python.py --verifier` (les mêmes règles que le dépôt source : un nom d'une ou deux lettres, une fonction de 5 lignes ou plus sans description, un numéro de lot dans un commentaire sont refusés ; jamais relever un plafond) et `npx prettier@3.10.1 --check vitrine/page.css vitrine/page.js` (la version installée par l'action depuis `outils/prettier/`) ; le plafond des couleurs de la page est dans les tests (`outils/tests/test_page.py`). Après un changement de version de black, relancer `black outils` seul dans un commit et noter son commit dans `.git-blame-ignore-revs`.

**Ce que le dépôt construirait** (preuve qu'un nettoyage ne change rien) :

```bash
python outils/reference-site.py --ecrire      # note l'empreinte des fichiers du site construit (outils/references/site.json)
python outils/reference-site.py               # compare le dépôt à cette référence
python outils/reference-site.py --stabilite   # la mesure elle-même est-elle stable ? (deux constructions)
python outils/captures-page.py --prendre avant ; python outils/captures-page.py --prendre apres
python outils/captures-page.py --comparer avant apres
python outils/captures-page.py --politique     # politique de contenu appliquée comme sur Cloudflare : aucune violation
```

La construction utilise une clé de test et **ne couvre pas** l'installateur Windows, ses signatures ni `chiffres.py`.
Les captures ne sont pas livrées : prendre la série « avant » au début de chaque lot. Chaque série comprend, aux trois
largeurs, la page entière, une vue par section et la page sans script.

**Les chemins cités dans cette documentation** : `python outils/verifier-documentation.py` (échoue si un fichier cité
n'existe pas et n'est pas déclaré « fabriqué » ou « d'un autre dépôt »).

## 6. Clés

| Usage | Privée (secret GitHub) | Publique (dans l'application) |
|---|---|---|
| Fiche des pages | `MAJ_CLE_PRIVEE` (Ed25519) | liste `MiseAJour.CLES` de la page (plusieurs clés possibles) |
| Installateur Windows | `TAURI_SIGNING_PRIVATE_KEY` (Minisign) et son mot de passe `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` | `CLE_MAJ` de l'application (une seule) |

Changer une clé est une décision de Franck : publier d'abord une version de l'application qui accepte la nouvelle clé,
attendre qu'elle soit installée, puis seulement remplacer le secret (voir § 3, changement de la clé des installateurs).

**Où sont les secrets** (1er décembre 2026, audit de sécurité) : le travail « publier » s'exécute dans l'**environnement
protégé `publication`** (Settings › Environments) : branche `main` seule et validation de Franck (« Required reviewers »)
avant chaque exécution. Y vivent `TAURI_SIGNING_PRIVATE_KEY`, `CLOUDFLARE_API_TOKEN` et `CLOUDFLARE_ACCOUNT_ID`.
`MAJ_CLE_PRIVEE` reste **provisoirement parmi les secrets du dépôt** : sa valeur ne peut pas être relue dans GitHub et
n'a pas de sauvegarde. Elle ne doit être ni supprimée ni écrasée avant d'avoir été remplacée : le passage à une nouvelle
clé se fait en deux temps (publier d'abord une page qui accepte les deux clés publiques dans `MiseAJour.CLES`, encore
signée avec l'ancienne, puis signer avec la nouvelle) ; ce changement est le lot C de `docs/AUDIT_SECURITE.md` du dépôt
source. Un envoi sur `main` demande donc maintenant un clic « Approve » dans l'action avant de démarrer.

**Changer la clé des fiches** (`MAJ_CLE_PRIVEE`, lot C, 1er décembre 2026) :
1. Franck ouvre `outils/generer-cle.html` sur son ordinateur (sans réseau : la page ne peut rien envoyer), garde la
   clé privée dans son gestionnaire de mots de passe et sur une clé USB, et donne seulement la clé publique.
2. La clé publique s'ajoute à `MiseAJour.CLES` dans le dépôt source (l'ancienne reste) ; on publie un essai, encore
   signé avec l'ancienne clé. Les applications l'installent.
3. Franck écrit la nouvelle clé privée dans le secret `MAJ_CLE_PRIVEE` de l'**environnement** `publication` (il
   l'emporte sur le secret du dépôt du même nom), puis supprime le secret du dépôt.
4. Plus tard, l'ancienne clé publique est retirée de `MiseAJour.CLES`.

Garde : avant de signer, `outils/signer.py` exige que la clé publique de `MAJ_CLE_PRIVEE` figure dans `MiseAJour.CLES`
de chaque page publiée, celle du dépôt **et** celle qui est en ligne sur glacis-classe.fr. Faire l'étape 3 avant que
l'étape 2 soit en ligne arrête donc la publication au lieu de couper les mises à jour.

## 7. Vocabulaire

Les mots de ce dépôt, pour qui débute (29 novembre 2026). Ceux de Git et de la programmation en général (commit,
branche, fusion, module…) sont expliqués dans le glossaire du dépôt source, `docs/GLOSSAIRE.md`, § « Mots du métier ».

| Mot | Sens ici |
|---|---|
| **Action** (GitHub Actions), **job** | le programme que GitHub lance tout seul après un envoi sur `main` (`.github/workflows/publier.yml`) ; un job en est une partie (« forme », « Application Windows », « publier ») |
| **Déploiement** | la mise en ligne du site construit (`_site/`) sur Cloudflare Pages ; s'il échoue, le site garde le dernier réussi |
| **Cloudflare Pages**, **wrangler** | le service qui sert `glacis-classe.fr` ; l'outil par lequel l'action y dépose le site (jamais à la main) |
| **Secret** | une valeur gardée par GitHub et donnée à l'action seulement (clés privées, accès à Cloudflare) ; jamais écrite dans un fichier du dépôt |
| **Signature**, **Ed25519**, **Minisign** | une marque calculée avec une clé privée, que l'application vérifie avec la clé publique : elle prouve qu'une mise à jour vient de l'auteur. Ed25519 signe les fiches (`versions.json`, `applis.json`), Minisign l'installateur |
| **Fiche** | un petit fichier qui décrit ce qui est publié (version, adresse, taille, empreinte) : `entrees/essai.json`, `appli/essai/latest.json` |
| **Empreinte** (SHA-256) | un code calculé à partir d'un fichier : il change dès qu'un seul octet change ; sert à vérifier qu'un fichier téléchargé est le bon |
| **Canal** | une ligne de versions : `essai` (les bêtas) et, à partir de la 6.0, `stable` |
| **Coquille** | le code de l'application Windows (Tauri), déposé ici pour que l'action fabrique l'installateur (§ 3 bis) |
| **Gel**, **dégel** | `SITE-GELE.md` présent : l'action s'arrête à « Site gelé ? » et rien n'est mis en ligne ; gel levé le 9 décembre 2026 ; le fichier ne se remet que sur une phrase de Franck (§ 4, règle 0) |
| **Référence du site** | l'empreinte de chaque fichier du site construit (`outils/references/site.json`) : un nettoyage qui ne doit rien changer se prouve en la comparant (`outils/reference-site.py`) |
| **Captures** | des images de la page à trois largeurs, prises avant et après un changement de style, comparées par `outils/captures-page.py` |
| **Cliquet** | un plafond qui ne peut que baisser : nombre de couleurs écrites en dur (0), de `!important` (1), contrôlés par `outils/tests/test_page.py` |
| **Avance rapide** | réunir une branche dans `main` sans rien mélanger : `main` avance jusqu'au dernier commit de la branche |

© 2026 Franck VARAULT. Glacis – Ma classe : licence GNU GPL version 3 ou ultérieure (`LICENSE`) ; documentation :
CC BY-SA 4.0 ; applis intégrées : licence propre à chacune.

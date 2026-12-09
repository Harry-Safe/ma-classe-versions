# ma-classe-versions — site de Glacis – Ma classe

Fabrique et source du site public **https://glacis-classe.fr** (Cloudflare Pages) de **Glacis – Ma classe**, logiciel de
classe conçu par Franck VARAULT (appelé « Ma classe » jusqu'au 18 novembre 2026). Aucune donnée d'élève : seulement les
éditions construites, leurs empreintes, l'application Windows et des fiches signées.

« Glacis – Ma classe » est conçu et développé par Franck VARAULT, enseignant de CP : conception pédagogique, choix des fonctionnalités, architecture, tests en classe et validation de chaque version. Le code a été écrit avec l’aide d’assistants de programmation par IA, sous sa direction.

Consignes de contribution : [AGENTS.md](AGENTS.md). Fonctionnement détaillé (formats, action de publication, règles,
vérifications, clés) : **[DOCUMENTATION.md](DOCUMENTATION.md)**. Audit de lisibilité du dépôt et plan de nettoyage :
[AUDIT_LISIBILITE.md](AUDIT_LISIBILITE.md).

## Qui écrit quoi

Le site est servi par Cloudflare Pages ; l'action `.github/workflows/publier.yml` le fabrique à chaque envoi sur `main`.
Gel du site **levé le 9 décembre 2026** (Franck : « Plus la peine de geler le site ») : un envoi sur `main` publie de nouveau, toujours sur l'accord explicite de Franck. La garde reste en place : un fichier `SITE-GELE.md` remis à la racine arrête l'action (histoire du gel : `historique/site-gele-2026-11-21-au-2026-12-09.md`).

| Origine | Fichiers | Qui l'écrit |
|---|---|---|
| **À la main**, dans ce dépôt | `index.html`, `vitrine/page.css`, `vitrine/page.js` (page de présentation), `404.html`, `_headers`, `robots.txt`, `sitemap.xml`, icônes, `outils/` (scripts), `.github/workflows/`, documentation | une personne ou un assistant, avec l'accord de Franck |
| **Déposé** par un script d'un autre dépôt, **à ne pas modifier ici** | `entrees/` (fiche de chaque canal), `essai/` (la page du logiciel), `essayer/` (la version en ligne de démonstration et ses aperçus), `appli/` (fiche de l'application Windows), `coquille/` (la coquille Tauri), `applis/` (catalogue d'applis), `vitrine/polices/` | `build/publier-version.py`, `build/publier-appli.py` et `build/publier-en-ligne.py` du dépôt source `Ma-classe`, `outils/publier.py` du dépôt `Applis-classe` |
| **Fabriqué** par un outil de ce dépôt | `vitrine/films/`, `vitrine/boucles/`, `vitrine/images/`, `outils/references/site.json` | `outils/vitrine/`, `outils/reference-site.py` |
| **Fabriqué par l'action seulement**, jamais dans le dépôt | `versions.json`, `applis.json`, l'installateur Windows, les signatures, `_site/` | `outils/signer.py`, `outils/fabriquer-appli.py`, `outils/signer-appli.py`, `outils/chiffres.py` |

Aucune version stable n'existe encore : seul le canal `essai` est publié (`stable/` apparaîtra avec elle).

## Licence

© 2026 Franck VARAULT.

- **Glacis – Ma classe** (pages `essai/` — et `stable/` dès qu'une version stable existe —, application Windows, coquille, scripts de ce dépôt) : logiciel libre
  sous licence **GNU GPL version 3 ou ultérieure** (`GPL-3.0-or-later`, texte complet dans `LICENSE`). Chacun peut
  l'utiliser, l'étudier, le modifier et le redistribuer, en gardant le nom de l'auteur et en partageant ses
  modifications sous la même licence. Aucune garantie. Composants tiers intégrés aux pages (pdf.js, polices Glacis
  Lecture — d'après Andika — et Marelle, OpenMoji, données des cartes, Tauri) : chacun sous sa propre licence, citée
  dans Réglages › À propos.
- **Marque** : **Glacis™** est une marque déposée de Franck VARAULT (INPI, 22 novembre 2026, n° 5323435). La licence
  ne donne aucun droit sur ce nom ni sur l'icône de Glacis : une version modifiée porte un autre nom et une autre
  icône, et garde la mention de l'auteur (termes additionnels de l'article 7 de la licence, `MARQUE.md` du code source).
- **Documentation** : licence CC BY-SA 4.0.
- **Applis** (`applis/`) : chacune sous sa propre licence, indiquée dans son paquet (Échecs : GPL-3.0-or-later).

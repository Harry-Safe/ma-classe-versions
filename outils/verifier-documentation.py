"""Vérifie que les fichiers cités par la documentation existent (ou sont déclarés fabriqués ou d'un autre dépôt).

Lit `README.md`, `DOCUMENTATION.md`, `AGENTS.md`, `SITE-GELE.md` et `outils/vitrine/LISEZ-MOI.md`, relève tout ce qui est
écrit entre accents graves et qui ressemble à un chemin de fichier, et s'assure qu'il existe dans le dépôt. Les chemins
qu'on ne peut pas trouver ici sont de trois sortes, déclarés plus bas :

- **fabriqués** : produits par l'action ou par un outil, jamais dans le dépôt (`_site/`, `versions.json`, l'installateur) ;
- **d'un autre dépôt** : le dépôt source `Ma-classe` (`build/`, `docs/`, `src/`…) et le dépôt `Applis-classe` ;
- **à créer** : absents pendant un dégel du site (`SITE-GELE.md`), cités comme une procédure (`outils/cle-precedente.txt`, créé le temps d'un changement de clé) ou qui
  n'apparaîtront qu'avec la première version stable (`entrees/stable.json`, `appli/latest.json`).

Ne sont pas des fichiers et sont écartés : les adresses web et les chemins d'URL (`/index.html`), les paquets `npm`
(`@tauri-apps/cli`). Un nom sans dossier (`lib.rs`) est accepté s'il existe quelque part dans le dépôt.

Un chemin absent qui n'est dans aucune de ces listes fait échouer le contrôle : la documentation décrit alors quelque
chose qui n'existe pas (ou plus).

Usage (depuis la racine du dépôt) : python outils/verifier-documentation.py
"""

import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
DOCUMENTS = ["README.md", "DOCUMENTATION.md", "AGENTS.md", "SITE-GELE.md", "outils/vitrine/LISEZ-MOI.md"]

FABRIQUES = (
    "_site",
    "_travail",
    "construction",
    "paquet",
    "paquets",
    "target",
    "node_modules",
    "versions.json",
    "applis.json",
    "latest.json",
    "stable/",
    "Glacis_",
    "outils/vitrine/_travail",
    "outils/references/_travail",
)
AUTRE_DEPOT = (
    "build/",
    "docs/",
    "src/",
    "tests/",
    "tauri/",
    "vendor/",
    "outils/publier.py",
    "Harry-Safe/",
    "origin/",
    "claude/",
    "MARQUE.md",
)
# SITE-GELE.md : absent le temps d'un dégel ponctuel (DOCUMENTATION.md, § 4, règle 0).
A_CREER = ("SITE-GELE.md", "outils/cle-precedente.txt", "coulisses.html", "entrees/stable.json", "appli/latest.json")
ADRESSES = ("harry-safe.github.io", "glacis-classe.fr")
EXTENSIONS = r"\.(py|md|json|yml|html|txt|svg|ico|png|js|rs|xlsx|pdf|mp4|webp|zip|exe|woff2?)$"
OUTILS_VITRINE = ("boucles.py", "captures.py", "commun.py", "filmer.py", "ranger.py", "fiche.html", "exemples/")


def candidats(texte):
    """Ce qui, entre accents graves, ressemble à un chemin de fichier ou de dossier du dépôt."""
    for brut in re.findall(r"`([^`\n]+)`", texte):
        if re.search(r"[<>*{}$|=:;(),\s]|^https?:|^--|…|^/|^@", brut) or brut.startswith(ADRESSES):
            continue
        if "/" in brut or re.search(EXTENSIONS, brut):
            yield brut


def declare(chemin):
    """Vrai si le chemin est déclaré fabriqué, d'un autre dépôt ou à créer."""
    return chemin.startswith(FABRIQUES + AUTRE_DEPOT) or chemin in A_CREER or "/" + chemin.split("/")[-1] in FABRIQUES


def existe(chemin, dossier_du_document):
    """Vrai si le chemin existe depuis la racine, depuis le dossier du document, ou sous `outils/vitrine/`."""
    nettoye = chemin.rstrip("/")
    if "/" not in nettoye and any(ICI.rglob(nettoye)):
        return True
    return (
        (ICI / nettoye).exists()
        or (dossier_du_document / nettoye).exists()
        or (ICI / "outils" / "vitrine" / nettoye).exists()
        or (ICI / "outils" / nettoye).exists()
    )


def main():
    """Relève les chemins cités par chaque document et signale ceux qui sont introuvables."""
    absents = []
    total = 0
    for nom in DOCUMENTS:
        chemin = ICI / nom
        if not chemin.is_file() and nom in A_CREER:
            continue  # SITE-GELE.md pendant un dégel
        if not chemin.is_file():
            absents.append((nom, "(le document lui-même est absent)"))
            continue
        for cite in sorted(set(candidats(chemin.read_text(encoding="utf-8")))):
            total += 1
            if declare(cite) or existe(cite, chemin.parent):
                continue
            absents.append((nom, cite))
    for nom, cite in absents:
        print(f"{nom} : « {cite} » n'existe pas dans le dépôt et n'est déclaré ni fabriqué ni d'un autre dépôt")
    print(f"{total} chemins cités, {len(absents)} introuvables")
    sys.exit(1 if absents else 0)


if __name__ == "__main__":
    main()

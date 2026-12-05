"""Référence du site construit : prouve qu'un lot de nettoyage n'a rien changé à ce que glacis-classe.fr servirait.

Construit le dossier `_site` comme le fait l'action « Publier les mises à jour » (étape `outils/signer.py`), avec une clé
de test à la place du secret `MAJ_CLE_PRIVEE`, puis note l'empreinte SHA-256 de chaque fichier obtenu. Une signature
Ed25519 est identique d'une fois à l'autre : deux constructions du même dépôt donnent exactement les mêmes empreintes.

Ce que cette mesure couvre : les fiches `versions.json` et `applis.json`, les en-têtes `_headers` (avec les empreintes de
scripts de la page), la page, ses médias, les pages et paquets déposés. Elle ne couvre pas la fabrication de
l'installateur Windows ni ses signatures (étapes `outils/fabriquer-appli.py` et `outils/signer-appli.py`, qui demandent
Rust, Node et la clé de l'application), ni `outils/chiffres.py` (qui demande Chrome et l'installateur).

La clé de test n'est pas un secret : elle ne signe rien de réel et ne sert qu'à cette mesure.

Usage (depuis la racine du dépôt) :
    python outils/reference-site.py --ecrire      note la référence dans outils/references/site.json
    python outils/reference-site.py               compare le dépôt à la référence (code de sortie 1 s'il y a un écart)
    python outils/reference-site.py --stabilite   construit deux fois et compare (la mesure elle-même est-elle stable ?)
"""

import argparse
import base64
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
SITE = ICI / "_site"
REFERENCE = ICI / "outils" / "references" / "site.json"
CLE_DE_TEST = base64.b64encode(bytes(range(32))).decode()


def construire():
    """Lance `outils/signer.py` avec la clé de test ; arrête tout si la construction échoue."""
    environnement = dict(os.environ, MAJ_CLE_PRIVEE=CLE_DE_TEST)
    resultat = subprocess.run(
        [sys.executable, str(ICI / "outils" / "signer.py"), "--cle-de-test"],
        cwd=ICI,
        env=environnement,
        capture_output=True,
        text=True,
    )
    if resultat.returncode != 0:
        sys.exit(f"outils/signer.py a échoué :\n{resultat.stdout}\n{resultat.stderr}")


def empreintes():
    """Taille et SHA-256 de chaque fichier de `_site`, classés par chemin."""
    fichiers = {}
    for chemin in sorted(SITE.rglob("*")):
        if not chemin.is_file():
            continue
        contenu = chemin.read_bytes()
        fichiers[chemin.relative_to(SITE).as_posix()] = {
            "taille": len(contenu),
            "sha256": hashlib.sha256(contenu).hexdigest(),
        }
    return fichiers


def commit_courant():
    """Le commit du dépôt au moment de la mesure (pour savoir d'où vient la référence)."""
    resultat = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ICI, capture_output=True, text=True)
    return resultat.stdout.strip() or "inconnu"


def ecarts(avant, apres):
    """Fichiers ajoutés, retirés et modifiés entre deux séries d'empreintes."""
    ajoutes = sorted(set(apres) - set(avant))
    retires = sorted(set(avant) - set(apres))
    modifies = sorted(fichier for fichier in set(avant) & set(apres) if avant[fichier] != apres[fichier])
    return ajoutes, retires, modifies


def afficher(ajoutes, retires, modifies):
    """Écrit les écarts en clair ; renvoie vrai s'il n'y en a aucun."""
    for etiquette, liste in (("ajouté", ajoutes), ("retiré", retires), ("modifié", modifies)):
        for nom in liste:
            print(f"  {etiquette} : {nom}")
    return not (ajoutes or retires or modifies)


def main():
    """Lit la commande : --ecrire, --stabilite, ou la comparaison à la référence."""
    analyse = argparse.ArgumentParser(description="Référence du site construit (voir l'en-tête du fichier).")
    analyse.add_argument("--ecrire", action="store_true", help="note la référence au lieu de comparer")
    analyse.add_argument("--stabilite", action="store_true", help="construit deux fois et compare les deux séries")
    options = analyse.parse_args()

    construire()
    serie = empreintes()

    if options.stabilite:
        construire()
        identique = afficher(*ecarts(serie, empreintes()))
        print(f"{len(serie)} fichiers ; deux constructions {'identiques' if identique else 'DIFFÉRENTES'}")
        sys.exit(0 if identique else 1)

    if options.ecrire:
        REFERENCE.parent.mkdir(parents=True, exist_ok=True)
        contenu = {"commit": commit_courant(), "fichiers": serie}
        REFERENCE.write_text(json.dumps(contenu, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"référence écrite : {len(serie)} fichiers, commit {contenu['commit']}")
        return

    if not REFERENCE.is_file():
        sys.exit("aucune référence : lancer d'abord « python outils/reference-site.py --ecrire »")
    reference = json.loads(REFERENCE.read_text(encoding="utf-8"))
    identique = afficher(*ecarts(reference["fichiers"], serie))
    print(
        f"{len(serie)} fichiers comparés à la référence du commit {reference['commit']} : {'identiques' if identique else 'ÉCART'}"
    )
    sys.exit(0 if identique else 1)


if __name__ == "__main__":
    main()

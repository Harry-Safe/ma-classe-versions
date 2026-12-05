#!/usr/bin/env python3
"""Range le journal des interventions du site : seules les 15 entrées les plus récentes restent dans
JOURNAL_INTERVENTIONS.md ; les autres partent, sans être modifiées, dans historique/journal-AAAA-MM.md
(le mois de leur date), en tête de l'archive (les plus récentes d'abord), avec leurs liens relatifs corrigés pour ce
dossier. Même outil que build/ranger-journal.py du dépôt Ma-classe (29 novembre 2026) ; outils/tests/test_documentation.py
refuse un journal de plus de 15 entrées et renvoie ici.

    python3 outils/ranger-journal.py              range
    python3 outils/ranger-journal.py --voir       dit seulement ce qui serait rangé

Une entrée commence par une ligne « ## AAAA-MM-JJ — … ». Bibliothèque standard seulement.
"""

import os, re, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOCS = RACINE  # le journal est à la racine de ce dépôt
JOURNAL = DOCS / "JOURNAL_INTERVENTIONS.md"
ARCHIVES = RACINE / "historique"
GARDEES = 15
ENTREE = re.compile(r"^## (\d{4})-(\d{2})-\d{2} ", re.M)
LIEN = re.compile(r"\]\(([^)\s]+)\)")


def decouper(texte):
    """(début du fichier avant la première entrée, [entrées dans l'ordre du fichier])."""
    debuts = [correspondance.start() for correspondance in ENTREE.finditer(texte)]
    if not debuts:
        return texte, []
    entrees = [
        texte[debut_de_entree:fin_de_entree].rstrip("\n") + "\n"
        for debut_de_entree, fin_de_entree in zip(debuts, debuts[1:] + [len(texte)])
    ]
    return texte[: debuts[0]], entrees


def corriger_liens(entree):
    """Les liens relatifs écrits depuis la racine réécrits depuis historique/ (adresses et ancres inchangées)."""

    def remplacer_un_lien(correspondance):
        """Réécrit un lien relatif depuis historique/ ; les adresses complètes et les ancres seules ne changent pas."""
        cible = correspondance.group(1)
        if re.match(r"[a-z]+:|#", cible):
            return correspondance.group(0)
        chemin, _, ancre = cible.partition("#")
        nouveau = os.path.relpath(os.path.normpath(DOCS / chemin), ARCHIVES).replace(os.sep, "/")
        return "](" + nouveau + ("#" + ancre if ancre else "") + ")"

    return LIEN.sub(remplacer_un_lien, entree)


def entete_archive(mois):
    """Le titre et l'explication en tête d'un fichier d'archives du journal pour ce mois."""
    return (
        f"# Journal des interventions — archives de {mois}\n\n"
        "Entrées rangées par `outils/ranger-journal.py` : le journal ne garde que les 15 plus récentes. "
        "Les plus récentes sont en tête ; liens relatifs corrigés pour ce dossier. Rien n'a été réécrit.\n\n"
    )


def ranger(voir=False):
    """Garde les 15 entrées les plus récentes dans le journal et range les autres dans historique/journal-AAAA-MM.md ; avec `voir`, n'écrit rien."""
    debut, entrees = decouper(JOURNAL.read_text(encoding="utf-8"))
    a_ranger = entrees[GARDEES:]
    if not a_ranger:
        print(f"Journal : {len(entrees)} entrées, rien à ranger (15 au plus).")
        return 0
    par_mois = {}
    for e in a_ranger:
        annee, mois = ENTREE.match(e).groups()
        par_mois.setdefault(f"{annee}-{mois}", []).append(corriger_liens(e))
    for mois, liste in sorted(par_mois.items()):
        print(f"  {len(liste)} entrée(s) vers historique/journal-{mois}.md")
    if voir:
        return 0
    for mois, liste in par_mois.items():
        archive = ARCHIVES / f"journal-{mois}.md"
        tete, anciennes = (
            decouper(archive.read_text(encoding="utf-8")) if archive.exists() else (entete_archive(mois), [])
        )
        archive.write_text(tete + "\n".join(liste + anciennes), encoding="utf-8")
    JOURNAL.write_text(debut + "\n".join(entrees[:GARDEES]), encoding="utf-8")
    print(f"Journal rangé : {GARDEES} entrées gardées, {len(a_ranger)} archivées.")
    return 0


if __name__ == "__main__":
    sys.exit(ranger(voir="--voir" in sys.argv))

"""Chiffres de la page (outils/chiffres.py) : lecture des applis, écriture des nombres. Sans Chrome."""

import json
import tempfile
import unittest
from pathlib import Path

import aide

chiffres = aide.charger("chiffres.py")
ECHECS = {
    "id": "echecs",
    "nom": "Échecs",
    "version": "1.2.0",
    "description": "Apprendre les échecs",
    "couleur": "#2f4fa8",
    "icone": "data:image/svg+xml;base64,AAAA",
    "fiche": json.dumps({"categorie": "Jeux · Échecs"}),
    "entree": "index.html",
}


class Applis(unittest.TestCase):
    def test_appli_lue(self):
        """La carte reprend le nom, la description, la couleur, l'icône et la catégorie de la fiche."""
        lue = chiffres.appli_lue(ECHECS)
        self.assertEqual(lue["categorie"], "Jeux · Échecs")
        self.assertEqual((lue["nom"], lue["couleur"]), ("Échecs", "#2f4fa8"))
        self.assertNotIn("entree", lue)
        self.assertEqual(chiffres.appli_lue({**ECHECS, "fiche": "pas du JSON"})["categorie"], "")

    def test_secours_page_ancienne(self):
        """Sans Chrome, les pages d'avant le lot 13 se lisent encore dans leur texte."""
        dossier = Path(tempfile.mkdtemp())
        page = dossier / "Glacis.html"
        page.write_text("<script>const APPLIS_INTEGREES = " + json.dumps([ECHECS]) + ";</script>", encoding="utf-8")
        self.assertEqual([a["id"] for a in chiffres.applis(page)], ["echecs"])
        page.write_text("<script>Glacis = {applisIntegrees: CONSTRUCTION.applisIntegrees}</script>", encoding="utf-8")
        self.assertEqual(chiffres.applis(page), [])

    def test_carte_echappe(self):
        carte = chiffres.carte_appli({**chiffres.appli_lue(ECHECS), "nom": "<b>Échecs</b>"})
        self.assertIn("&lt;b&gt;Échecs&lt;/b&gt;", carte)


class Nombres(unittest.TestCase):
    def test_nombre_a_la_francaise(self):
        self.assertEqual(chiffres.nombre(3.84, 1), "3,8")
        self.assertEqual(chiffres.nombre(17), "17")


if __name__ == "__main__":
    unittest.main()

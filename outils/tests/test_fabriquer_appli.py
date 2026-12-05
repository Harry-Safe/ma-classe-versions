"""Contrôle des installateurs rangés dans _site/appli/ (outils/fabriquer-appli.py --controler)."""

import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import aide

fabriquer = aide.charger("fabriquer-appli.py")
NOM = "Glacis_6.0.0-beta.30_x64-setup-essai.exe"


def site_avec_fiche(installateur):
    """Un _site/appli/essai/ avec sa fiche latest.json et, si demandé, l'installateur qu'elle annonce."""
    site = Path(tempfile.mkdtemp())
    dossier = site / "appli" / "essai"
    dossier.mkdir(parents=True)
    fiche = {
        "version": "6.0.0-beta.30",
        "platforms": {"windows-x86_64": {"url": f"https://glacis-classe.fr/appli/essai/{NOM}"}},
    }
    (dossier / "latest.json").write_text(json.dumps(fiche), encoding="utf-8")
    if installateur:
        (dossier / NOM).write_bytes(b"x" * 10)
    return site


class ControleDesInstallateurs(unittest.TestCase):
    def test_installateur_present(self):
        """Avec l'installateur rangé, le contrôle affiche la version et la taille du fichier."""
        sortie = StringIO()
        with redirect_stdout(sortie):
            fabriquer.controler_installateurs(site_avec_fiche(True))
        self.assertIn(f"6.0.0-beta.30 -> {NOM} (10 octets)", sortie.getvalue())

    def test_installateur_manquant_arrete(self):
        with self.assertRaises(SystemExit) as arret:
            fabriquer.controler_installateurs(site_avec_fiche(False))
        self.assertIn("manquant", str(arret.exception))

    def test_aucune_fiche_rien_a_controler(self):
        fabriquer.controler_installateurs(Path(tempfile.mkdtemp()))


if __name__ == "__main__":
    unittest.main()

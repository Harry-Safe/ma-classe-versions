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


LINUX = {
    "linux-x86_64-deb": "Glacis_6.0.0-beta.30_amd64-essai.deb",
    "linux-x86_64-appimage": "Glacis_6.0.0-beta.30_amd64-essai.AppImage",
}


def site_avec_fiche(installateur, linux=None):
    """Un _site/appli/essai/ avec sa fiche latest.json et, si demandé, l'installateur qu'elle annonce ; `linux` : les
    paquets Linux annoncés en plus, et ceux de ces paquets qui sont posés à côté."""
    site = Path(tempfile.mkdtemp())
    dossier = site / "appli" / "essai"
    dossier.mkdir(parents=True)
    plateformes = {"windows-x86_64": NOM, **(LINUX if linux is not None else {})}
    fiche = {
        "version": "6.0.0-beta.30",
        "platforms": {
            plateforme: {"url": f"https://glacis-classe.fr/appli/essai/{nom}"}
            for plateforme, nom in plateformes.items()
        },
    }
    (dossier / "latest.json").write_text(json.dumps(fiche), encoding="utf-8")
    for nom in ([NOM] if installateur else []) + list(linux or []):
        (dossier / nom).write_bytes(b"x" * 10)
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

    def test_paquets_linux_presents(self):
        """Avec le .deb et l'AppImage rangés à côté de la fiche, le contrôle les affiche tous les deux."""
        sortie = StringIO()
        with redirect_stdout(sortie):
            fabriquer.controler_installateurs(site_avec_fiche(True, linux=LINUX.values()))
        for nom in LINUX.values():
            self.assertIn(f"-> {nom} (10 octets)", sortie.getvalue())

    def test_paquet_linux_manquant_arrete(self):
        """Une AppImage annoncée mais absente arrête le contrôle avec son nom."""
        with self.assertRaises(SystemExit) as arret:
            with redirect_stdout(StringIO()):
                fabriquer.controler_installateurs(site_avec_fiche(True, linux=[LINUX["linux-x86_64-deb"]]))
        self.assertIn("AppImage manquant", str(arret.exception))

    def test_formats_de_chaque_systeme(self):
        self.assertEqual(list(fabriquer.SYSTEMES["windows"]), ["windows-x86_64"])
        self.assertEqual(fabriquer.SYSTEMES["linux"]["linux-x86_64-deb"][0], "deb")
        self.assertEqual(fabriquer.SYSTEMES["linux"]["linux-x86_64-appimage"][0], "appimage")

    def test_aucune_fiche_rien_a_controler(self):
        fabriquer.controler_installateurs(Path(tempfile.mkdtemp()))


if __name__ == "__main__":
    unittest.main()

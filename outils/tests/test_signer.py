"""Signature des fiches et préparation du site (outils/signer.py) : en-têtes, refus de la politique de contenu."""

import base64
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import aide
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

signer = aide.charger("signer.py")


class EnTetes(unittest.TestCase):
    def test_politique_pour_chaque_adresse(self):
        """Le _headers du dépôt donne une politique de contenu complète à chaque adresse de chaque page."""
        with redirect_stdout(StringIO()):
            texte = signer.entetes()
        utiles = "\n".join(ligne for ligne in texte.splitlines() if not ligne.startswith("#"))
        self.assertNotIn("__PAGE__", utiles)
        self.assertNotIn("__SCRIPTS_EN_LIGNE__", utiles)
        from regles import PAGES, adresses, entetes_pour, lire_entetes

        regles_lues = lire_entetes(texte)
        for nom in PAGES:
            for adresse in adresses(nom):
                csp = [v for n, v in entetes_pour(regles_lues, adresse) if n == "Content-Security-Policy"]
                self.assertEqual(len(csp), 1, adresse)
                self.assertIn("'sha256-", csp[0])


class PolitiqueDeContenu(unittest.TestCase):
    def page(self, contenu):
        """Une page factice dans un dossier temporaire, lue par scripts_en_ligne à la place du dépôt."""
        dossier = Path(tempfile.mkdtemp())
        (dossier / "essai.html").write_text(contenu, encoding="utf-8")
        ancien = signer.ICI
        signer.ICI = dossier
        self.addCleanup(setattr, signer, "ICI", ancien)

    def test_empreinte(self):
        self.page("<p>x</p><script>a()</script>")
        with redirect_stdout(StringIO()):
            empreintes = signer.scripts_en_ligne("essai.html")
        import hashlib

        attendu = base64.b64encode(hashlib.sha256(b"a()").digest()).decode()
        self.assertEqual(empreintes, f"'sha256-{attendu}'")

    def test_gestionnaire_refuse(self):
        """Un onclick dans une balise est refusé : la politique de contenu le bloquerait en ligne."""
        self.page('<button onclick="x()">x</button>')
        with self.assertRaises(SystemExit):
            signer.scripts_en_ligne("essai.html")

    def test_script_avec_attributs_refuse(self):
        self.page('<script type="module">x()</script>')
        with self.assertRaises(SystemExit):
            signer.scripts_en_ligne("essai.html")


class Fiches(unittest.TestCase):
    def test_fiche_signee_verifiable(self):
        """La signature porte sur le texte exact de « contenu », comme l'application la vérifie."""
        cle = Ed25519PrivateKey.from_private_bytes(bytes(range(32)))
        fiche = signer.fiche_signee("ma-classe-versions", '{"canaux":{}}', cle)
        cle.public_key().verify(base64.b64decode(fiche["signature"]), fiche["contenu"].encode("utf-8"))
        self.assertEqual(json.loads(fiche["contenu"]), {"canaux": {}})

    def test_essai_suit_stable(self):
        """Le canal d'essai annonce la stable quand elle est au moins aussi récente, pas avant."""
        stable, essai = {"version": "6.0.0"}, {"version": "6.0.0-beta.30"}
        with redirect_stdout(StringIO()):
            self.assertEqual(signer.essai_suit_stable({"stable": stable, "essai": essai}, "t")["essai"], stable)
        plus_recent = {"version": "6.1.0-beta.1"}
        self.assertEqual(signer.essai_suit_stable({"stable": stable, "essai": plus_recent}, "t")["essai"], plus_recent)
        self.assertEqual(signer.essai_suit_stable({"essai": essai}, "t"), {"essai": essai})


if __name__ == "__main__":
    unittest.main()

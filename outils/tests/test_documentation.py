"""La documentation ne cite que des fichiers qui existent (outils/verifier-documentation.py)."""

import unittest
from contextlib import redirect_stdout
from io import StringIO

import aide

verifier = aide.charger("verifier-documentation.py")


class Documentation(unittest.TestCase):
    def test_candidats(self):
        texte = "`outils/signer.py`, `index.html`, `--ecrire`, `https://x.fr/a.json`, `a b.py`, `/index.html`"
        self.assertEqual(sorted(verifier.candidats(texte)), ["index.html", "outils/signer.py"])

    def test_declares(self):
        self.assertTrue(verifier.declare("_site/index.html"))
        self.assertTrue(verifier.declare("build/publier-version.py"))
        self.assertFalse(verifier.declare("outils/inexistant.py"))

    def test_chemins_cites(self):
        """Le contrôle complet : aucun chemin cité introuvable."""
        sortie = StringIO()
        with redirect_stdout(sortie), self.assertRaises(SystemExit) as fin:
            verifier.main()
        self.assertEqual(fin.exception.code, 0, sortie.getvalue())

    def test_journal_court(self):
        """Le journal garde 15 entrées au plus ; au-delà : python3 outils/ranger-journal.py."""
        import re

        n = len(
            re.findall(
                r"^## \d{4}-\d{2}-\d{2} ", (verifier.ICI / "JOURNAL_INTERVENTIONS.md").read_text(encoding="utf-8"), re.M
            )
        )
        self.assertLessEqual(n, 15, f"{n} entrées : lancer « python3 outils/ranger-journal.py »")


if __name__ == "__main__":
    unittest.main()

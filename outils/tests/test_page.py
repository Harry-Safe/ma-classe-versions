"""Cliquets de la page de présentation : le style ne reçoit pas de nouvelle couleur écrite en dur (vitrine/page.css)."""

import re
import unittest

import aide

PAGE_CSS = aide.RACINE / "vitrine" / "page.css"
PAGE_JS = aide.RACINE / "vitrine" / "page.js"

# Plafonds du 29 novembre 2026 (lot S5 de l'audit de lisibilité). Ils ne font que baisser : après avoir ramené des
# couleurs aux variables de `:root`, abaisser ces nombres au compte réel ; jamais les relever, ajouter plutôt une
# variable à `:root` (ou écrire `rgba(var(--encre-rvb), 0.3)` pour une transparence).
COULEURS_EN_DUR_MAX = 52
COULEURS_DIFFERENTES_MAX = 38
IMPORTANT_MAX = 1

# Une couleur « en dur » : un code hexadécimal ou rgb/rgba/hsl/hsla écrit avec des chiffres.
# `rgba(var(--…), 0.3)` n'en est pas une : elle reprend une variable.
COULEUR = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b|(?:rgba?|hsla?)\(\s*\d[^)]*\)")


def style_hors_palette():
    """Le texte de page.css sans commentaires et sans le ou les blocs `:root` (la palette, où les couleurs sont permises)."""
    texte = re.sub(r"/\*.*?\*/", "", PAGE_CSS.read_text(encoding="utf-8"), flags=re.S)
    for bloc in re.findall(r":root\s*{.*?}", texte, re.S):
        texte = texte.replace(bloc, "")
    return texte


class CouleursDeLaPage(unittest.TestCase):
    def test_le_compte_ne_monte_pas(self):
        couleurs = COULEUR.findall(style_hors_palette())
        self.assertLessEqual(
            len(couleurs),
            COULEURS_EN_DUR_MAX,
            "page.css : une couleur écrite en dur de plus que le plafond ; la mettre dans :root ou reprendre une variable",
        )
        self.assertLessEqual(len({c.lower() for c in couleurs}), COULEURS_DIFFERENTES_MAX)

    def test_le_plafond_suit_les_baisses(self):
        """Si des couleurs ont été ramenées aux variables, le plafond doit descendre avec elles (le cliquet se resserre)."""
        couleurs = COULEUR.findall(style_hors_palette())
        self.assertGreaterEqual(
            len(couleurs),
            COULEURS_EN_DUR_MAX,
            "abaisser COULEURS_EN_DUR_MAX au compte réel dans outils/tests/test_page.py",
        )
        self.assertGreaterEqual(
            len({c.lower() for c in couleurs}), COULEURS_DIFFERENTES_MAX, "abaisser COULEURS_DIFFERENTES_MAX"
        )

    def test_pas_de_important_en_plus(self):
        texte = re.sub(r"/\*.*?\*/", "", PAGE_CSS.read_text(encoding="utf-8"), flags=re.S)
        self.assertLessEqual(texte.count("!important"), IMPORTANT_MAX)

    def test_le_script_n_ecrit_pas_de_couleur(self):
        """Les couleurs vivent dans la feuille de style : le script lit des variables ou ajoute des classes."""
        self.assertEqual(COULEUR.findall(PAGE_JS.read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()

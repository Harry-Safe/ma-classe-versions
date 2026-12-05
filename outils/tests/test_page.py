"""Cliquets de la page de présentation : le style ne reçoit pas de nouvelle couleur écrite en dur (vitrine/page.css)."""

import re
import unittest

import aide

PAGE_CSS = aide.RACINE / "vitrine" / "page.css"
PAGE_JS = aide.RACINE / "vitrine" / "page.js"
PAGE_404 = aide.RACINE / "404.html"

# Plafonds du 29 novembre 2026 (bilan de l'audit de lisibilité). Ils ne font que baisser : après avoir ramené des
# couleurs aux variables de `:root`, abaisser ces nombres au compte réel ; jamais les relever, ajouter plutôt une
# variable à `:root` (ou écrire `rgba(var(--encre-rvb), 0.3)` pour une transparence).
COULEURS_EN_DUR_MAX = 0
COULEURS_DIFFERENTES_MAX = 0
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
        """page.css ne contient pas plus de couleurs écrites en dur que le plafond, ni plus de teintes différentes."""
        couleurs = COULEUR.findall(style_hors_palette())
        self.assertLessEqual(
            len(couleurs),
            COULEURS_EN_DUR_MAX,
            "page.css : une couleur écrite en dur de plus que le plafond ; la mettre dans :root ou reprendre une variable",
        )
        self.assertLessEqual(len({couleur.lower() for couleur in couleurs}), COULEURS_DIFFERENTES_MAX)

    def test_le_plafond_suit_les_baisses(self):
        """Si des couleurs ont été ramenées aux variables, le plafond doit descendre avec elles (le cliquet se resserre)."""
        couleurs = COULEUR.findall(style_hors_palette())
        self.assertGreaterEqual(
            len(couleurs),
            COULEURS_EN_DUR_MAX,
            "abaisser COULEURS_EN_DUR_MAX au compte réel dans outils/tests/test_page.py",
        )
        self.assertGreaterEqual(
            len({couleur.lower() for couleur in couleurs}),
            COULEURS_DIFFERENTES_MAX,
            "abaisser COULEURS_DIFFERENTES_MAX",
        )

    def test_pas_de_important_en_plus(self):
        texte = re.sub(r"/\*.*?\*/", "", PAGE_CSS.read_text(encoding="utf-8"), flags=re.S)
        self.assertLessEqual(texte.count("!important"), IMPORTANT_MAX)

    def test_le_script_n_ecrit_pas_de_couleur(self):
        """Les couleurs vivent dans la feuille de style : le script lit des variables ou ajoute des classes."""
        self.assertEqual(COULEUR.findall(PAGE_JS.read_text(encoding="utf-8")), [])


class PageIntrouvable(unittest.TestCase):
    """404.html garde son petit style à elle (sans dépendre de page.css) : sa palette ne doit pas s'éloigner de celle de la page."""

    def test_palette_identique(self):
        """Chaque couleur de la palette de la 404 (écrite en hexadécimal) est, dans page.css, la même couleur : écrite en
        hexadécimal, ou en composantes (--encre-rvb: 31, 45, 85)."""
        feuille = PAGE_CSS.read_text(encoding="utf-8")
        racine = re.search(r":root\s*{([^}]*)}", PAGE_404.read_text(encoding="utf-8")).group(1)
        variables = re.findall(r"--([\w-]+):\s*#([0-9a-fA-F]{6})", racine)
        self.assertGreaterEqual(len(variables), 5)
        for nom, hexa in variables:
            rvb = ", ".join(str(int(hexa[i : i + 2], 16)) for i in (0, 2, 4))
            ecrite = re.search(rf"--{nom}:\s*#{hexa}\b", feuille, re.I) or re.search(
                rf"--{nom}-rvb:\s*{rvb}\s*;", feuille
            )
            self.assertTrue(ecrite, f"404.html : --{nom} (#{hexa}) n'est plus la couleur de page.css")

    def test_pas_de_nouvelle_couleur_dans_404(self):
        """Une couleur de plus dans la 404 : la mettre dans sa palette. Plafond au 29 novembre 2026 : les 5 de :root, le blanc du bouton et le bleu du focus."""
        style = re.search(r"<style>(.*?)</style>", PAGE_404.read_text(encoding="utf-8"), re.S).group(1)
        self.assertLessEqual(len(COULEUR.findall(style)), 7)


if __name__ == "__main__":
    unittest.main()

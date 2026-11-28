"""Captures fixes de l'application (classe de démonstration) et tuiles des outils, dans _travail/captures/.

Usage : python outils/vitrine/captures.py [noms]
    sans nom : accueil, soir, semaine et icones (ce que la page montre) ; les autres (appel, ops, geo, ecriture,
    outils, lignes, minuteur) restent disponibles à la demande.
"""

import asyncio
import json
import re
import sys

from commun import DEMO, TRAVAIL, ouvrir

W, H, D = 1440, 810, 2  # taille de la fenêtre, échelle des images
SOIR = "=1&t=2026-11-09T16:45"  # la classe de démonstration un lundi à 16 h 45 (le bilan du soir)
PAR_DEFAUT = ["accueil", "soir", "semaine", "icones"]


async def prise(p, nom, fn, url=None):
    """Ouvre la classe de démonstration, joue `fn`, écrit _travail/captures/<nom>.png ; une erreur est dite, pas levée."""
    b, c, pg = await ouvrir(p, W, H, D, url=url)
    try:
        await fn(pg)
        await pg.wait_for_timeout(900)
        await pg.screenshot(path=str(TRAVAIL / "captures" / f"{nom}.png"))
        print(nom, "ok", pg.errs[:2])
    except Exception as e:
        print(nom, "ERR", str(e)[:300])
    await b.close()


async def semaine(pg):
    """La semaine dans Préparer."""
    await pg.evaluate("Preparer.ouvrir('semaine'),0")
    await pg.wait_for_timeout(1500)


async def appel(pg):
    """Le panneau de l'appel."""
    await pg.evaluate("PanneauAppel.ouvrir(),0")
    await pg.wait_for_timeout(1200)


async def rien(pg):
    """L'écran tel qu'il s'ouvre (l'Accueil)."""
    await pg.wait_for_timeout(500)


async def ops(pg):
    """Une opération posée, trois étapes avancées."""
    await pg.evaluate("Tableau.ouvrir('ops'),0")
    await pg.wait_for_timeout(1200)
    for _ in range(3):
        await pg.click("button:has-text('Étape suivante')")
        await pg.wait_for_timeout(500)


async def geo(pg):
    """Le tableau de géométrie : une règle déplacée, une équerre."""
    await pg.evaluate("Store.get('prefs').dockEpingle=true;Tableau.ouvrir('geometrie'),0")
    await pg.wait_for_timeout(1200)
    await pg.evaluate("document.querySelector('#geo-regle').click()")
    await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('.geoPalette [data-taille=\"15\"]').click()")
    await pg.wait_for_timeout(500)
    await pg.mouse.move(720, 440)
    await pg.mouse.down()
    await pg.mouse.move(800, 600, steps=12)
    await pg.mouse.up()
    await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('#geo-equerre').click()")
    await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('.geoPalette [data-taille=\"10\"]').click()")
    await pg.wait_for_timeout(500)
    await pg.mouse.move(40, 300)
    await pg.wait_for_timeout(300)


async def ecriture(pg):
    """Préparer, l'écriture : une phrase saisie."""
    await pg.click('.sbtn:has-text("Préparer")')
    await pg.wait_for_timeout(700)
    await pg.click('[data-pt="ecriture"]')
    await pg.wait_for_timeout(1200)
    await pg.locator(".meLi input").nth(0).fill("Le chat dort sur le tapis.")
    await pg.wait_for_timeout(600)


async def outils(pg):
    """Le menu Outils."""
    await pg.evaluate("Outils.ouvrir(),0")
    await pg.wait_for_timeout(1500)


async def lignes(pg):
    """Le tableau des lignages."""
    await pg.evaluate("Tableau.ouvrir('lignes'),0")
    await pg.wait_for_timeout(1200)


async def minuteur(pg):
    """Le minuteur."""
    await pg.evaluate("Minuteur.ouvrir(),0")
    await pg.wait_for_timeout(1000)


async def icones(pg):
    """Tuiles des outils : relevées dans le menu Outils (nom, couleurs du fond, dessin SVG de outils/icones-illustrees.js),
    pas photographiées ; la page les redessine avec les mêmes règles que Glacis (voir ranger.py)."""
    await pg.evaluate("Outils.ouvrir(),0")
    await pg.wait_for_timeout(1500)
    r = await pg.evaluate(
        """[...document.querySelectorAll('#p-outils [data-o]')].map(b=>{const t=b.querySelector('.outIllu');if(!t)return null;
      return {o:b.dataset.o,nom:b.querySelector('b').textContent.trim(),g1:t.style.getPropertyValue('--g1').trim(),g2:t.style.getPropertyValue('--g2').trim(),
      dessin:t.querySelector('svg').innerHTML}}).filter(Boolean)"""
    )
    assert r and all(
        x["g1"] and x["g2"] and x["dessin"] for x in r
    ), "tuiles des outils introuvables dans le menu Outils"
    assert not any(
        re.search(r"\bid=|url\(#", x["dessin"]) for x in r
    ), "un dessin porte un identifiant : il ne peut pas être inséré tel quel"
    (TRAVAIL / "captures" / "icones.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ICONES", len(r), [x["o"] for x in r])


CAPTURES = {
    "accueil": rien,
    "semaine": semaine,
    "appel": appel,
    "ops": ops,
    "geo": geo,
    "ecriture": ecriture,
    "outils": outils,
    "lignes": lignes,
    "minuteur": minuteur,
    "icones": icones,
}


async def capturer(noms):
    """Prend les captures nommées, l'une après l'autre (« soir » : l'Accueil à 16 h 45)."""
    from playwright.async_api import async_playwright

    (TRAVAIL / "captures").mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        for nom in noms:
            if nom == "soir":
                await prise(p, "soir", rien, url=DEMO + SOIR)
            else:
                await prise(p, nom, CAPTURES[nom])


def main():
    """Les captures nommées, ou celles que la page montre."""
    asyncio.run(capturer(sys.argv[1:] or PAR_DEFAUT))


if __name__ == "__main__":
    main()

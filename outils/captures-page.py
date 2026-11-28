"""Captures de la page de présentation (index.html) à trois largeurs, et comparaison de deux séries.

Sert de preuve qu'un lot de nettoyage n'a rien changé à ce que voit un visiteur : on prend une série avant, une série
après, et on les compare pixel par pixel (au bruit de décodage près : voir SEUIL_DE_BRUIT). La page est ouverte en « mouvements réduits » (elle reste alors immobile et
lisible, voir son script) et chaque capture parcourt d'abord toute la page, pour que les apparitions soient faites.

Pour chaque largeur : la page entière, puis une vue d'écran par section et par étape de « la journée » (l'image y suit le
paragraphe qu'on lit : une capture de page entière n'en montre qu'un état). Les images différées sont chargées d'abord.

Les images vont dans `outils/references/_travail/<nom de la série>/` (ignoré par Git : elles ne sont pas livrées).
Il faut Playwright et son Chromium (`CHROME=…` pour en désigner un autre) et Pillow.

Usage (depuis la racine du dépôt) :
    python outils/captures-page.py --prendre avant       prend la série « avant »
    python outils/captures-page.py --prendre apres       prend la série « apres »
    python outils/captures-page.py --comparer avant apres   écart par largeur (code de sortie 1 s'il y en a un)
"""

import argparse
import functools
import http.server
import os
import sys
import threading
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent.parent
TRAVAIL = ICI / "outils" / "references" / "_travail"
LARGEURS = {"ordinateur": 1440, "tablette": 820, "telephone": 390}
HAUTEUR_ECRAN = 900
# Deux prises du même dépôt ne diffèrent que de quelques pixels, d'au plus 8 sur 255 (décodage des images) : en dessous
# de ce seuil c'est du bruit, au-dessus c'est un vrai changement (un texte déplacé ou une couleur changée le dépasse).
SEUIL_DE_BRUIT = 24


def servir():
    """Sert le dépôt sur un port libre, en silence ; renvoie le serveur et son adresse."""

    class Silencieux(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *arguments):
            pass

    gestionnaire = functools.partial(Silencieux, directory=str(ICI))
    serveur = http.server.ThreadingHTTPServer(("127.0.0.1", 0), gestionnaire)
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    return serveur, f"http://127.0.0.1:{serveur.server_address[1]}/index.html"


def parcourir(page):
    """Descend toute la page par pas d'un écran, pour déclencher les apparitions, puis remonte en haut."""
    hauteur = page.evaluate("document.documentElement.scrollHeight")
    position = 0
    while position < hauteur:
        page.evaluate(f"window.scrollTo(0, {position})")
        page.wait_for_timeout(120)
        position += HAUTEUR_ECRAN // 2
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(400)


def charger_images(page):
    """Charge les images différées et attend qu'elles soient toutes arrivées."""
    page.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; })")
    page.wait_for_function("[...document.images].every(i => i.complete)", timeout=20000)


def vues(page, dossier, largeur_nom):
    """Une capture d'écran par section et par étape de la journée, dans l'ordre de la page, en descendant."""
    cibles = page.evaluate("""() => [...document.querySelectorAll('main > section[id], [data-defile] .pas')]
            .map((e, i) => { e.dataset.capture = i; return [i, e.id || ('pas-' + i)]; })""")
    for index, nom in cibles:
        page.evaluate(f"""() => {{ const e = document.querySelector('[data-capture="{index}"]');
                const haut = e.matches('.pas') ? e.getBoundingClientRect().top + scrollY - innerHeight / 2 + e.offsetHeight / 2
                                               : e.getBoundingClientRect().top + scrollY;
                scrollTo(0, Math.max(0, haut)); }}""")
        page.wait_for_timeout(900)
        page.screenshot(path=str(dossier / f"{largeur_nom}_vue-{index:02d}-{nom}.png"), animations="disabled")


def prendre(nom):
    """Les captures de chaque largeur (page entière et vues d'écran), rangées dans `_travail/<nom>/`."""
    dossier = TRAVAIL / nom
    dossier.mkdir(parents=True, exist_ok=True)
    serveur, adresse = servir()
    options = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    with sync_playwright() as p:
        navigateur = p.chromium.launch(**options)
        for largeur_nom, largeur in LARGEURS.items():
            contexte = navigateur.new_context(
                viewport={"width": largeur, "height": HAUTEUR_ECRAN},
                device_scale_factor=1,
                reduced_motion="reduce",
            )
            page = contexte.new_page()
            erreurs = []
            page.on("pageerror", lambda e: erreurs.append(str(e)))
            page.goto(adresse)
            page.wait_for_timeout(1500)
            charger_images(page)
            parcourir(page)
            chemin = dossier / f"{largeur_nom}.png"
            page.screenshot(path=str(chemin), full_page=True, animations="disabled")
            taille = Image.open(chemin).size
            vues(page, dossier, largeur_nom)
            nombre = len(list(dossier.glob(f"{largeur_nom}_vue-*.png")))
            print(
                f"{nom}/{largeur_nom} : {taille[0]} × {taille[1]}, {nombre} vues"
                + (f", erreurs de page : {erreurs}" if erreurs else "")
            )
            contexte.close()
        navigateur.close()
    serveur.shutdown()


def comparer(avant, apres):
    """Écart, image par image, entre deux séries ; renvoie vrai si tout est identique."""
    noms_avant = sorted(p.name for p in (TRAVAIL / avant).glob("*.png"))
    noms_apres = sorted(p.name for p in (TRAVAIL / apres).glob("*.png"))
    identiques = noms_avant == noms_apres
    if not identiques:
        print(f"séries différentes : {sorted(set(noms_avant) ^ set(noms_apres))}")
    for nom in sorted(set(noms_avant) & set(noms_apres)):
        a = Image.open(TRAVAIL / avant / nom).convert("RGB")
        b = Image.open(TRAVAIL / apres / nom).convert("RGB")
        if a.size != b.size:
            print(f"{nom} : tailles différentes ({a.size[0]} × {a.size[1]} contre {b.size[0]} × {b.size[1]})")
            identiques = False
            continue
        difference = ImageChops.difference(a, b).convert("L")
        histogramme = difference.histogram()
        pixels = sum(histogramme[SEUIL_DE_BRUIT + 1 :])
        if pixels == 0:
            continue
        identiques = False
        boite = difference.point(lambda v: 255 if v > SEUIL_DE_BRUIT else 0).getbbox()
        print(f"{nom} : {pixels} pixels changés ({100 * pixels / (a.size[0] * a.size[1]):.3f} %), zone {boite}")
    print(f"{len(noms_avant)} images comparées : {'toutes identiques (au bruit près)' if identiques else 'ÉCARTS'}")
    return identiques


def main():
    analyse = argparse.ArgumentParser(description="Captures de la page de présentation (voir l'en-tête du fichier).")
    analyse.add_argument("--prendre", metavar="NOM", help="prend une série de captures sous ce nom")
    analyse.add_argument("--comparer", nargs=2, metavar=("AVANT", "APRES"), help="compare deux séries")
    options = analyse.parse_args()
    if options.prendre:
        prendre(options.prendre)
    elif options.comparer:
        sys.exit(0 if comparer(*options.comparer) else 1)
    else:
        analyse.print_help()


if __name__ == "__main__":
    main()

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
    python outils/captures-page.py --politique       politique de contenu appliquée comme en ligne (code 1 si violation)
"""

import argparse
import functools
import http.server
import importlib.util
import os
import re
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
# Adresses que la page demande et qui peuvent manquer : la fiche de la version stable (le script prend alors l'essai).
ATTENDUES_ABSENTES = ("/appli/latest.json",)


def lire_entetes(fichier):
    """Règles d'un fichier `_headers` de Cloudflare Pages : liste de (motif d'adresse, [(nom, valeur)])."""
    regles = []
    for ligne in fichier.read_text(encoding="utf-8").splitlines():
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        if not ligne[0].isspace():
            regles.append((ligne.strip(), []))
        elif regles:
            nom, _, valeur = ligne.strip().partition(":")
            regles[-1][1].append((nom.strip(), valeur.strip()))
    return regles


def entetes_pour(regles, adresse):
    """En-têtes que Cloudflare Pages joint à une adresse : `/*` vaut pour toutes, les autres motifs pour la leur."""
    trouves = []
    for motif, liste in regles:
        expression = "^" + re.escape(motif).replace(r"\*", ".*") + "$"
        if re.match(expression, adresse):
            trouves += liste
    return trouves


def servir(dossier=ICI, regles=None):
    """Sert un dossier sur un port libre, en silence, avec les en-têtes de `regles` s'il y en a ; renvoie le serveur et
    l'adresse de la page d'accueil."""

    class Silencieux(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *arguments):
            pass

        def end_headers(self):
            for nom, valeur in entetes_pour(regles or [], self.path.split("?")[0]):
                self.send_header(nom, valeur)
            super().end_headers()

    gestionnaire = functools.partial(Silencieux, directory=str(dossier))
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
    """Charge les images différées et attend qu'elles soient toutes arrivées ; puis montre la première image des films
    déjà chargés. En mouvements réduits, le film d'ouverture montre, selon le moment où son image arrive, son image
    d'attente ou sa première image décodée (la page fait de même depuis toujours) : sans ce geste, deux prises de la
    même page peuvent différer."""
    page.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; })")
    page.wait_for_function("[...document.images].every(i => i.complete)", timeout=20000)
    page.evaluate("""() => Promise.all([...document.querySelectorAll('video')]
            .filter(v => v.preload !== 'none')
            .map(v => new Promise(fini => {
                const montrer = () => { v.addEventListener('seeked', () => requestAnimationFrame(() =>
                        requestAnimationFrame(fini)), { once: true }); v.pause(); v.currentTime = 0; };
                v.readyState >= 2 ? montrer() : v.addEventListener('loadeddata', montrer, { once: true });
                setTimeout(fini, 5000);
            })))""")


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
            sans_script(navigateur, adresse, dossier, largeur_nom, largeur)
        navigateur.close()
    serveur.shutdown()


def sans_script(navigateur, adresse, dossier, largeur_nom, largeur):
    """La page entière telle qu'un navigateur sans JavaScript la montre (robots, lecteurs qui coupent les scripts)."""
    contexte = navigateur.new_context(
        viewport={"width": largeur, "height": HAUTEUR_ECRAN}, device_scale_factor=1, java_script_enabled=False
    )
    page = contexte.new_page()
    page.goto(adresse, wait_until="networkidle")  # sinon l’image d’un film peut arriver plus ou moins tôt
    page.wait_for_timeout(800)
    chemin = dossier / f"{largeur_nom}_sans-script.png"
    page.screenshot(path=str(chemin), full_page=True, animations="disabled")
    taille = Image.open(chemin).size
    print(f"{dossier.name}/{largeur_nom} sans script : {taille[0]} × {taille[1]}")
    contexte.close()


def politique():
    """Politique de contenu appliquée comme en ligne ; renvoie vrai si aucune violation ni erreur de script."""
    spec = importlib.util.spec_from_file_location("reference_site", ICI / "outils" / "reference-site.py")
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    reference.construire()
    site = ICI / "_site"
    regles = lire_entetes(site / "_headers")
    signer = (ICI / "outils" / "signer.py").read_text(encoding="utf-8")
    pages = re.search(r"^PAGES = \(([^)]*)\)", signer, re.M).group(1)
    pages = re.findall(r'"([^"]+)"', pages)
    serveur, adresse = servir(site, regles)
    racine = adresse.rsplit("/", 1)[0]
    options = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    propre = True
    with sync_playwright() as p:
        navigateur = p.chromium.launch(**options)
        for nom in pages:
            for mouvement in ("no-preference", "reduce"):
                contexte = navigateur.new_context(
                    viewport={"width": 1440, "height": HAUTEUR_ECRAN}, reduced_motion=mouvement
                )
                contexte.add_init_script(
                    "addEventListener('securitypolicyviolation', e => (window.__csp = window.__csp || [])"
                    ".push(e.violatedDirective + ' ' + e.blockedURI))"
                )
                page = contexte.new_page()
                erreurs = []
                page.on("pageerror", lambda e: erreurs.append(str(e)))
                page.on(
                    "console",
                    lambda m: m.type == "error"
                    and not m.text.startswith("Failed to load resource")
                    and erreurs.append(m.text),
                )
                page.on(
                    "response",
                    lambda r: r.status >= 400
                    and not r.url.endswith(ATTENDUES_ABSENTES)
                    and erreurs.append(f"{r.status} {r.url.replace(racine, '')}"),
                )
                reponse = page.goto(f"{racine}/{nom}")
                csp = (reponse.headers.get("content-security-policy") or "") if reponse else ""
                page.wait_for_timeout(6000)
                parcourir(page)
                violations = page.evaluate("window.__csp || []")
                if not csp:
                    erreurs.append("aucune politique de contenu servie")
                etat = (
                    "rien à signaler" if not (violations or erreurs) else f"violations {violations}, erreurs {erreurs}"
                )
                print(f"{nom} ({'mouvements réduits' if mouvement == 'reduce' else 'animations'}) : {etat}")
                propre = propre and not (violations or erreurs)
                contexte.close()
        navigateur.close()
    serveur.shutdown()
    return propre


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
    analyse.add_argument("--politique", action="store_true", help="vérifie la politique de contenu comme en ligne")
    options = analyse.parse_args()
    if options.prendre:
        prendre(options.prendre)
    elif options.politique:
        sys.exit(0 if politique() else 1)
    elif options.comparer:
        sys.exit(0 if comparer(*options.comparer) else 1)
    else:
        analyse.print_help()


if __name__ == "__main__":
    main()

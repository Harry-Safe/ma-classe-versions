"""Les quinze scénarios des films de la page de présentation (voir LISEZ-MOI.md) : un par fonction, rangés dans FILMS.

Chaque scénario ouvre un `Film` (film.py), joue ses gestes dans la classe de démonstration de Glacis, puis encode le
film. Un scénario qui ne trouve plus son bouton après un changement de l'application s'arrête avec une erreur : corriger
le scénario, jamais l'image. Les noms de Glacis employés ici (Store, Tableau, Outils…) viennent de la vitrine
window.Glacis de la page (vitrine.js) ; un nom absent s'ajoute dans le dépôt source.
"""

import os
import pathlib

from commun import DEMO
from film import Film, encoder

ICI = pathlib.Path(__file__).resolve().parent
FICHE = ICI / "exemples" / "Compléments à 10.pdf"  # fiche d'exemple faite pour la démonstration (exemples/fiche.html)


def hasard_fixe(graine):
    """Code JavaScript qui remplace Math.random par une suite fixée par `graine` : le même film à chaque tournage."""
    return "(g=>{let x=g;Math.random=()=>(x=(x*1664525+1013904223)%4294967296)/4294967296})(" + str(graine) + ")"


async def ouverture():
    """Le film d'ouverture : l'écran d'accueil (la classe de démonstration l'attend avec « &depart », les versions de Glacis
    qui la connaissent), « Commencer », puis tout au même endroit, dans l'ordre d'une matinée : l'appel, un problème des rituels,
    le tableau de numération, le minuteur de la boîte à outils lancé puis réduit (il continue de tourner), l'Atelier,
    Préparer, et retour à l'Accueil. La navigation est épinglée (réglage du poste) : le nom de chaque fonction est écrit
    sous sa tuile. Sur la page, ce film se dépose sur le voile qui recouvre le tableau blanc (index.html et vitrine/page.css, .ouv).
    """
    async with Film("ouverture", url=DEMO + "&depart") as film:
        await film.evaluer_js(
            hasard_fixe(7)
            + ",(Navigation.epinglee()||Navigation.basculerEpingle()),Tableau.regler(t=>t.type='maths'),0"
        )
        if await film.evaluer_js("demarre"):
            raise SystemExit("ouverture : la page démarre seule (Glacis 6.0.0-beta.23 ou plus récent nécessaire)")
        film.x, film.y = 880, 640
        await film.attendre(800)  # l'écran d'accueil, immobile : raccord avec le voile
        await film.clic("#btnStart", duree_ms=800, apres=1000)  # « Commencer » : l'Accueil
        await film.clic("#chipPresents", duree_ms=600, apres=800)  # l'appel, depuis la barre du haut
        await film.clic("#p-appel .tag:has-text('Chloé')", duree_ms=450, apres=350)
        await film.clic("#appelValider", duree_ms=450, apres=300)
        await film.clic('#p-appel button[title="Fermer"]', duree_ms=450, apres=250)
        await film.clic('#side [data-act="rituels"]', duree_ms=550, apres=350)  # les rituels : un problème du jour
        await film.clic('[data-o="pb"]', duree_ms=450, apres=1100)
        await film.clic('#side [data-act="tableau"]', duree_ms=550, apres=1000)  # les tableaux : la numération
        await film.clic("#boPoignee", duree_ms=550, apres=450)  # la boîte à outils : le minuteur
        await film.clic('#p-outils [data-o="minuteur"]', duree_ms=450, apres=450)
        await film.clic("#minuteurDepart", duree_ms=400, apres=600)
        await film.clic("#p-minuteur .pRed", duree_ms=400, apres=400)  # réduit, il continue de tourner
        await film.clic('#side [data-act="atelier"]', duree_ms=550, apres=1000)  # l'Atelier
        await film.clic('#side [data-act="preparer"]', duree_ms=500, apres=900)  # Préparer
        await film.clic('#side [data-act="journee"]', duree_ms=550, apres=1500)  # retour à l'Accueil
    encoder("ouverture")


async def document():
    """Un document joint à une activité dans Préparer : il s'ouvre d'un clic, au bon moment, sur l'Accueil."""
    async with Film("document") as film:
        await film.evaluer_js("Preparer.ouvrir('jour', new Date(2026,10,9)),0")
        await film.avancer(1500)
        i = await film.evaluer_js(
            "[...document.querySelectorAll('#apPrep .jxR')].find(r=>r.textContent.replace(/\\s+/g,' ').trim().startsWith('10 h 30 Maths')).dataset.i"
        )
        selecteur_de_ligne = f'#apPrep .jxR[data-i="{i}"]'
        await film.evaluer_js(f"document.querySelector('{selecteur_de_ligne}').scrollIntoView({{block:'center'}}),0")
        await film.avancer(400)
        film.x, film.y = 640, 560
        await film.attendre(600)
        await film.fichier(selecteur_de_ligne + ' [data-ra="doc"]', FICHE, 900)
        await film.evaluer_js(f"document.querySelector('{selecteur_de_ligne}').scrollIntoView({{block:'center'}}),0")
        await film.attendre(1500)
        await film.clic('#side [data-act="journee"]', duree_ms=900, apres=1300)
        await film.clic("#nowMat .nowRess .rsN", duree_ms=900, apres=2600)
        await film.clic(".panel[id^=p-doc-] button[title^='Plein cadre']", duree_ms=900, apres=2600)
    encoder("document")


async def accueil():
    """L'Accueil se compose : changer une taille, ajouter des widgets."""
    async with Film("accueil") as film:
        await film.attendre(500)
        await film.clic("#wgModifier", duree_ms=900, apres=700)
        await film.clic('.wg-maintenant .wgTailles [data-taille="moyen"]', duree_ms=800, apres=800)
        await film.clic("#wgAjouter", duree_ms=800, apres=900)
        for w in ("horloge", "date"):
            await film.evaluer_js(
                f"document.querySelector('#p-widgets [data-ajout=\"{w}\"]').scrollIntoView({{block:'center'}}),0"
            )
            await film.pas(4)
            await film.clic(f'#p-widgets [data-ajout="{w}"]', duree_ms=600, apres=700)
        await film.clic("#p-widgets .pClose, #p-widgets button[title^=Fermer]", duree_ms=600, apres=600)
        h = await film.centre(".wg-horloge")
        centre_de_la_date = await film.centre(".wg-date")
        await film.glisser(h, centre_de_la_date, 900)
        await film.attendre(700)
        await film.clic("button:has-text('Terminé')", duree_ms=700, apres=2200)
    encoder("accueil")


async def appel():
    """L'activité validée, puis l'appel et la cantine depuis la barre du haut."""
    async with Film("appel") as film:
        await film.attendre(500)
        await film.clic("#chipPresents", duree_ms=1000, apres=1100)
        await film.clic("#p-appel .tag:has-text('Chloé')", duree_ms=800, apres=600)
        await film.clic("#appelValider", duree_ms=800, apres=1200)
        await film.clic("#chipCantine", duree_ms=900, apres=1200)
        await film.clic(
            "#p-cantine .tag:has-text('David'), #p-cantine button:has-text('David'), #p-cantine :text-is('David')",
            duree_ms=800,
            apres=600,
        )
        await film.clic("#cantineValider", duree_ms=800, apres=1800)
    encoder("appel")


async def assistant():
    """L'assistant : il s'ouvre au survol et propose les tutoriels de l'écran affiché."""
    async with Film("assistant") as film:
        await film.evaluer_js("Tableau.ouvrir('maths'),0")
        await film.avancer(1400)
        film.x, film.y = 500, 420
        await film.attendre(500)
        await film.vers(*(await film.centre("#asPoignee")), 900)
        await film.attendre(1500)
        await film.bas()
        await film.haut()
        await film.attendre(1200)
        await film.clic("#asGuides :text('Manipuler unités et dizaines')", duree_ms=800, apres=2200)
        print(
            "tutoriel :",
            await film.evaluer_js(
                "[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&/Suivant|Terminer|Précédent|Quitter/.test(b.textContent)).map(b=>(b.id||b.className)+'/'+b.textContent.trim()).join(' ; ')"
            ),
        )
        for _ in range(2):
            try:
                await film.clic("button:has-text('Suivant'):visible", duree_ms=700, apres=2000)
            except Exception as e:
                print("suivant", str(e)[:80])
                break
    encoder("assistant")


async def problemes():
    """Un problème : manipuler, se le représenter, puis corriger."""
    async with Film("problemes") as film:
        graine = int(os.environ.get("GRAINE", "7"))
        await film.evaluer_js(hasard_fixe(graine) + ",Rituels.ouvrir(),0")
        await film.avancer(1000)
        await film.page.locator("button:has-text('Problèmes')").first.click()
        await film.avancer(1200)
        print(
            "énoncé :",
            await film.evaluer_js(
                "document.querySelector('.pbEnonce, .pbTexte, #ritZone')?.textContent.trim().replace(/\\s+/g,' ').slice(0,160)"
            ),
        )
        film.x, film.y = 640, 560
        await film.attendre(700)
        await film.clic("#pbManip", duree_ms=900, apres=1100)
        zone = await film.evaluer_js(
            "(()=>{const r=document.querySelector('#pbMpZone').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"
        )
        j = await film.evaluer_js(
            "[...document.querySelectorAll('#pbMpZone .pieceManipulable')].map(e=>{const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})"
        )
        print("zone", zone, "jetons", len(j), j[:4])
        n = min(3, max(1, len(j) - 2))
        for k in range(n):
            cible = (zone[0] + 70 + k * 52, zone[1] + zone[3] - 48) if zone else (j[k][0] - 150 + k * 48, j[k][1] + 80)
            await film.glisser(tuple(j[k]), cible, 650)
            await film.attendre(250)
        await film.attendre(500)
        await film.clic("button:has-text('Représentation')", duree_ms=900, apres=1400)
        await film.clic("#pbIllu", duree_ms=700, apres=1500)
        await film.clic("button:has-text('Correction')", duree_ms=800, apres=2600)
    encoder("problemes")


async def numeration():
    """Casser une dizaine en dix unités, puis refaire un paquet de dix en l'entourant."""
    async with Film("numeration") as film:
        await film.evaluer_js("Store.get('prefs').dockEpingle=true;Tableau.ouvrir('maths'),0")
        await film.avancer(1500)
        await film.attendre(500)
        boite = await film.evaluer_js(
            "(()=>{const e=document.querySelector('.manipulationTapis').children[1].getBoundingClientRect();return [e.x,e.y,e.width,e.height]})()"
        )  # la dizaine de droite : de la place autour pour l'entourer
        centre = (boite[0] + boite[2] / 2, boite[1] + boite[3] / 2)
        await film.vers(*centre, 800)
        await film.attendre(150)
        await film.bas()
        await film.haut()
        await film.attendre(400)
        await film.clic("#acCasser", duree_ms=900, apres=2300)
        await film.clic("#acPaquet", duree_ms=700, apres=500)
        boite = await film.evaluer_js(
            "(()=>{const r=[...document.querySelector('.manipulationTapis').children].map(e=>e.getBoundingClientRect()).filter(r=>r.width<40&&r.width>4);const x0=Math.min(...r.map(a=>a.left)),y0=Math.min(...r.map(a=>a.top)),x1=Math.max(...r.map(a=>a.right)),y1=Math.max(...r.map(a=>a.bottom));return [x0,y0,x1-x0,y1-y0,r.length]})()"
        )
        print("unités à entourer", boite)
        zone_du_materiel = await film.page.locator(
            "#tbFond .manipulationTapis"
        ).bounding_box()  # le tracé doit commencer et rester dans la zone du matériel
        marge = 18
        gauche, haut, x1, y1 = (
            max(boite[0] - marge, zone_du_materiel["x"] + 4),
            max(boite[1] - marge, zone_du_materiel["y"] + 4),
            boite[0] + boite[2] + marge,
            boite[1] + boite[3] + marge,
        )
        tour = [(gauche, haut), (x1, haut), (x1, y1), (gauche, y1), (gauche, haut + 4)]
        await film.vers(*tour[0], 700)
        await film.attendre(100)
        await film.bas()
        for coin in tour[1:]:
            await film.vers(*coin, 420)
        await film.haut()
        await film.attendre(2600)
    encoder("numeration")


async def geometrie():
    """On sort une règle, on la déplace, on trace un trait le long de son bord."""
    async with Film("geometrie") as film:
        await film.evaluer_js("Store.get('prefs').dockEpingle=true;Tableau.ouvrir('geometrie'),0")
        await film.avancer(1500)
        film.x, film.y = 640, 380
        await film.attendre(500)
        await film.clic("#geo-regle", duree_ms=900, apres=500)
        await film.clic('.geoPalette [data-taille="15"]', duree_ms=500, apres=900)
        fig = await film.evaluer_js("Geometrie.p().figures.at(-1)")
        print("regle", fig)
        figure_svg = "Geometrie.svg"
        regle_depart = await film.svgpt(figure_svg, fig["x"] + 380, fig["y"] + 35)
        regle_arrivee = await film.svgpt(figure_svg, fig["x"] + 520, fig["y"] - 150)
        await film.glisser(regle_depart, regle_arrivee, 900)
        await film.attendre(600)
        fig = await film.evaluer_js("Geometrie.p().figures.at(-1)")
        print("regle déplacée", fig)
        await film.clic("#geoCrayon", duree_ms=900, apres=500)
        await film.clic('.geoPalette [data-geo-c="#2f6fd6"]', duree_ms=500, apres=500)
        trait_depart = await film.svgpt(figure_svg, fig["x"] + 75, fig["y"] - 3)
        trait_arrivee = await film.svgpt(figure_svg, fig["x"] + 650, fig["y"] - 3)
        await film.tracer([trait_depart, trait_arrivee], 1300)
        await film.attendre(400)
        print(
            "figures",
            await film.evaluer_js(
                "Geometrie.p().figures.map(x=>x.type).join()+' | '+Object.keys(Geometrie.p()).join()"
            ),
        )
        ecart_depart = await film.svgpt(figure_svg, fig["x"] + 380, fig["y"] + 35)
        ecart_arrivee = await film.svgpt(figure_svg, fig["x"] + 330, fig["y"] + 250)
        await film.glisser(ecart_depart, ecart_arrivee, 1000)
        await film.attendre(1800)  # la règle s'écarte : le trait reste
    encoder("geometrie")


async def lignages():
    """Les lignages : la réglure grandit, le support change (tableau, cahier, feuille)."""
    async with Film("lignages") as film:
        await film.evaluer_js("Store.get('prefs').dockEpingle=true;Tableau.ouvrir('lignes'),0")
        await film.avancer(1500)
        film.x, film.y = 640, 420
        await film.attendre(600)
        cur = await film.page.locator("#tbOpts input[type=range]").first.bounding_box()
        y = cur["y"] + cur["height"] / 2
        await film.glisser((cur["x"] + cur["width"] * 0.42, y), (cur["x"] + cur["width"] * 0.92, y), 1200)
        await film.attendre(900)
        await film.clic("#tbOpts button:has-text('Cahier A5')", duree_ms=800, apres=1500)
        await film.clic("#tbOpts button:has-text('Feuille A4')", duree_ms=600, apres=1500)
        await film.clic("#tbOpts button:has-text('Tableau')", duree_ms=600, apres=1200)
    encoder("lignages")


async def operations():
    """Une soustraction par dégroupement, avec le matériel de numération qui suit chaque étape."""
    async with Film("operations") as film:
        await film.evaluer_js("Store.get('prefs').dockEpingle=true;Tableau.ouvrir('ops'),0")
        await film.avancer(1200)
        await film.evaluer_js(
            "OpsTab.regler(x=>{x.operation='cas';x.premier='342';x.second='165';x.illus=true;x.explic=false;x.taille=7}),OpsTab.options(document.querySelector('#tbOpts')),OpsTab.rendre(),0"
        )
        await film.avancer(800)
        n = await film.evaluer_js("OpsTab.plan.etapes.length")
        print("étapes", n)
        film.x, film.y = 640, 600
        await film.attendre(900)
        for k in range(n):
            await film.page.keyboard.press("Space")
            await film.attendre(1150)
        await film.attendre(1500)
    encoder("operations")


async def ouvrir_outil(film, outil, panneau):
    """Ouvre le menu Outils, clique la tuile de l'outil `o` ; renvoie la boîte de son panneau."""
    await film.evaluer_js("Outils.ouvrir(),0")
    await film.avancer(900)
    await film.attendre(400)
    await film.clic(f'#p-outils [data-o="{outil}"]', duree_ms=800, apres=1200)
    return await film.page.locator(panneau).bounding_box()


async def reduire(film, panneau):
    """Réduit le panneau en bas de l'écran (il reste ouvert)."""
    await film.clic(panneau + " .boutonReduirePanneau", duree_ms=800, apres=1500)


async def minuteur():
    """Le minuteur : une durée, on démarre, on le réduit en bas de l'écran, on le rouvre."""
    async with Film("minuteur") as film:
        film.x, film.y = 640, 520
        await ouvrir_outil(film, "minuteur", "#p-minuteur")
        await film.clic("#p-minuteur button:text-is('5 min')", duree_ms=800, apres=700)
        await film.clic("#minuteurDepart", duree_ms=700, apres=3400)
        await reduire(film, "#p-minuteur")
        await film.attendre(1800)
        await film.clic("#fenRed .fenP", duree_ms=800, apres=2000)
    encoder("minuteur")


async def balancenb():
    """La balance des nombres : 6 d'un côté, 2 et 4 de l'autre, le fléau revient à l'équilibre."""
    async with Film("balancenb") as film:
        film.x, film.y = 640, 560
        await ouvrir_outil(film, "balanceNb", "#p-balanceNb")

        async def reserve():
            """Point de la réserve de poids de la balance."""
            boite_de_la_reserve = await film.page.locator("#p-balanceNb .blRes").bounding_box()
            return (
                boite_de_la_reserve["x"] + boite_de_la_reserve["width"] / 2,
                boite_de_la_reserve["y"] + boite_de_la_reserve["height"] * 0.4,
            )

        async def crochet(k):
            """Point du crochet `k` de la balance, comptés de gauche à droite."""
            points_des_crochets = await film.evaluer_js(
                "[...document.querySelectorAll('#p-balanceNb .balanceCrochet')].map(e=>{const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height*.7]}).sort((a,b)=>a[0]-b[0])"
            )
            return tuple(points_des_crochets[k])

        for k, pause in ((4, 1700), (11, 1500), (13, 2600)):  # 6 à gauche ; 2 puis 4 à droite
            await film.glisser(await reserve(), await crochet(k), 850)
            await film.attendre(pause)
        await reduire(film, "#p-balanceNb")
        await film.attendre(1200)
    encoder("balancenb")


async def droite():
    """La droite graduée : des bonds tracés d'une graduation à l'autre."""
    async with Film("droite") as film:
        film.x, film.y = 640, 560
        await ouvrir_outil(film, "droite", "#p-droite")
        await film.clic('#p-droite [data-mode="bonds"]', duree_ms=800, apres=600)

        async def grad(n):
            """Point de la graduation `n` de la droite."""
            boite_du_repere = await film.page.locator("#p-droite .drHit").nth(n).bounding_box()
            return (
                boite_du_repere["x"] + boite_du_repere["width"] / 2,
                boite_du_repere["y"] + boite_du_repere["height"] / 2,
            )

        await film.glisser(await grad(4), await grad(10), 1000)
        await film.attendre(900)
        await film.glisser(await grad(10), await grad(13), 800)
        await film.attendre(1600)
        await reduire(film, "#p-droite")
        await film.attendre(1200)
    encoder("droite")


async def fractions():
    """Les fractions : la bande, le disque, puis deux fractions à comparer."""
    async with Film("fractions") as film:
        film.x, film.y = 640, 560
        await ouvrir_outil(film, "fractions", "#p-fractions")
        await film.attendre(600)
        await film.clic('#p-fractions [data-mode="disque"]', duree_ms=800, apres=1300)
        await film.clic('#p-fractions [data-s="-1"]', duree_ms=700, apres=900)
        await film.clic('#p-fractions [data-mode="bande"]', duree_ms=700, apres=900)
        await film.clic("#fractionComparer", duree_ms=700, apres=2400)
        await reduire(film, "#p-fractions")
        await film.attendre(1200)
    encoder("fractions")


async def reglettes():
    """Les réglettes : 10, puis 6 et 4 aimantées dessous ; le calcul s'affiche, puis l'escalier."""
    async with Film("reglettes") as film:
        film.x, film.y = 640, 520
        await ouvrir_outil(film, "reglettes", "#p-reglettes")

        async def prendre(valeur):
            """Point de la réglette `v` dans la pioche."""
            boite = await film.page.locator(f".rgPioche[data-v='{valeur}'] .rgR").bounding_box()
            return (boite["x"] + boite["height"] / 2, boite["y"] + boite["height"] / 2)

        async def case(x, y, dx=0.5):
            """Point de la case (x, y) du plan des réglettes."""
            return tuple(
                await film.page.evaluate(
                    f"(()=>{{const r=Reglettes.plan().getBoundingClientRect(),G=Reglettes.geo;return [r.left+G.origineX+({x}+{dx})*G.unite,r.top+G.origineY+({y}+.5)*G.unite]}})()"
                )
            )

        await film.glisser(await prendre(10), await case(1, 1), 900)
        await film.attendre(500)
        await film.glisser(await prendre(6), await case(1, 3), 900)
        await film.attendre(400)
        await film.glisser(await prendre(4), await case(7, 3), 900)
        await film.attendre(800)
        await film.clic("#rgCalc", duree_ms=700, apres=1300)
        await film.clic("#rgEsc", duree_ms=600, apres=2600)
        await reduire(film, "#p-reglettes")
        await film.attendre(1200)
    encoder("reglettes")


FILMS = {
    "ouverture": ouverture,
    "document": document,
    "accueil": accueil,
    "appel": appel,
    "assistant": assistant,
    "problemes": problemes,
    "numeration": numeration,
    "geometrie": geometrie,
    "lignages": lignages,
    "operations": operations,
    "minuteur": minuteur,
    "balancenb": balancenb,
    "droite": droite,
    "fractions": fractions,
    "reglettes": reglettes,
}

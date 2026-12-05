"""Fabrique l'installateur Windows d'un canal à partir de ce que ce dépôt publie déjà (action « Publier les mises à jour »).

L'installateur contient exactement la page publiée sur le canal (<canal>/Glacis.html, fiche entrees/<canal>.json)
dans la coquille Tauri copiée du dépôt source (coquille/<canal>/, écrite par build/publier-appli.py de Glacis, avec
les chemins de ce dépôt-là : tauri/… et les quelques fichiers de la page que le code Rust intègre, comme src/applis/…).
La fabrication se fait ici, sur un dépôt public, pour ne pas consommer les minutes GitHub du dépôt privé.

    python outils/fabriquer-appli.py <stable|essai> --plan       # faut-il fabriquer ? (sorties GitHub : fabriquer, cle, nom)
    python outils/fabriquer-appli.py <stable|essai> --preparer   # construction/ : coquille, page, numéro de version
    python outils/fabriquer-appli.py <stable|essai> --compiler   # Tauri : paquet/<nom de l'installateur annoncé>
    python outils/fabriquer-appli.py --placer <dossier>          # range les installateurs fabriqués dans _site/appli/
    python outils/fabriquer-appli.py --controler                 # chaque fiche de _site/appli/ a son installateur

Ancien fonctionnement conservé : si l'installateur annoncé par appli/<…>/latest.json est déjà dans le dépôt, rien n'est
fabriqué (outils/signer.py le copie avec appli/). La signature reste faite par outils/signer-appli.py, sur _site/.
"""

import hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
from regles import DOSSIER_APPLI as SOUS
from regles import trois_nombres

ICI = Path(__file__).resolve().parent.parent
CONSTRUCTION = ICI / "construction"  # copie de travail de la coquille (ignorée par Git)
TAURI = CONSTRUCTION / "tauri"
PAQUET = ICI / "paquet"


def sortie(**valeurs):
    """Sorties d'étape GitHub (et affichage pour le journal de l'action)."""
    for k, valeur in valeurs.items():
        print(f"{k} = {valeur}")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fichier_de_sortie:
            for k, valeur in valeurs.items():
                fichier_de_sortie.write(f"{k}={valeur}\n")


def fiche(canal):
    """La fiche appli/<…>/latest.json du canal et le nom de l'installateur qu'elle annonce (None, None sans fiche)."""
    chemin = ICI / "appli" / SOUS[canal] / "latest.json"
    if not chemin.exists():
        return None, None
    contenu = json.loads(chemin.read_text(encoding="utf-8"))
    return contenu, contenu["platforms"]["windows-x86_64"]["url"].rsplit("/", 1)[-1]


def controler(canal, fiche_appli):
    """La coquille existe ; la page publiée sur le canal est bien la version annoncée pour l'application."""
    coquille = ICI / "coquille" / canal
    if not (coquille / "tauri" / "src-tauri" / "tauri.conf.json").exists():
        sys.exit(
            f"{canal} : ni installateur dans appli/{SOUS[canal]} ni coquille dans coquille/{canal}/ (build/publier-appli.py)"
        )
    entree = json.loads((ICI / "entrees" / f"{canal}.json").read_text(encoding="utf-8"))
    if trois_nombres(entree["version"]) != fiche_appli["version"]:
        sys.exit(
            f"{canal} : pages en {entree['version']}, application annoncée en {fiche_appli['version']} : publier les deux ensemble"
        )
    page = ICI / entree["fichiers"]["classe"]["url"]
    contenu_de_la_page = page.read_bytes()
    if hashlib.sha256(contenu_de_la_page).hexdigest() != entree["fichiers"]["classe"]["sha256"]:
        sys.exit(f"{canal} : {page.name} ne correspond pas à son empreinte")
    # balise de version : « glacis-version » (Glacis) ou « ma-classe-version » (pages publiées avant le renommage)
    if not any(
        f'<meta name="{nom}" content="{entree["version"]}">'.encode() in contenu_de_la_page[:4000]
        for nom in ("glacis-version", "ma-classe-version")
    ):
        sys.exit(f"{canal} : {page.name} n'est pas en version {entree['version']}")
    return coquille, contenu_de_la_page


def cle_de_cache(canal, fiche_appli, coquille, page):
    """Clé du cache de fabrication : version annoncée, fichiers de la coquille et page. Tant qu'elle ne change pas,
    l'installateur déjà fabriqué est réutilisé (actions/cache)."""
    h = hashlib.sha256(fiche_appli["version"].encode())
    for fichier in sorted(x for x in coquille.rglob("*") if x.is_file()):
        h.update(fichier.relative_to(coquille).as_posix().encode())
        h.update(fichier.read_bytes())
    h.update(page)
    return h.hexdigest()[:32]


def plan(canal):
    """Faut-il fabriquer l'installateur du canal ? Écrit les sorties fabriquer, cle et nom (ou raison) de l'étape."""
    fiche_appli, nom = fiche(canal)
    if fiche_appli is None:
        return sortie(fabriquer="non", raison=f"pas d'application sur le canal {canal}")
    if (ICI / "appli" / SOUS[canal] / nom).exists():
        return sortie(fabriquer="non", raison=f"{nom} déjà dans le dépôt (ancien fonctionnement)")
    coquille, page = controler(canal, fiche_appli)
    sortie(fabriquer="oui", cle=cle_de_cache(canal, fiche_appli, coquille, page), nom=nom)


def lancer(commande, dossier):
    """Lance une commande dans un dossier en l'affichant ; arrête tout si elle échoue."""
    print(f"> {commande}", flush=True)
    subprocess.run(commande, cwd=dossier, shell=True, check=True)  # npm et npx sont des .cmd sous Windows


def preparer(canal):
    """construction/ = la coquille du canal, sa page en tauri/www/index.html, la version annoncée dans Tauri et Cargo."""
    fiche_appli, nom = fiche(canal)
    if fiche_appli is None:
        sys.exit(f"pas d'application sur le canal {canal}")
    coquille, page = controler(canal, fiche_appli)
    version = fiche_appli["version"]
    shutil.rmtree(CONSTRUCTION, ignore_errors=True)
    shutil.copytree(coquille, CONSTRUCTION)
    (TAURI / "www").mkdir(exist_ok=True)
    (TAURI / "www" / "index.html").write_bytes(page)
    conf = TAURI / "src-tauri" / "tauri.conf.json"
    configuration = json.loads(conf.read_text(encoding="utf-8"))
    configuration["version"] = version
    conf.write_text(json.dumps(configuration, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    cargo = TAURI / "src-tauri" / "Cargo.toml"
    cargo.write_text(
        re.sub(r'(?m)^version = "[^"]*"', f'version = "{version}"', cargo.read_text(encoding="utf-8"), count=1),
        encoding="utf-8",
    )
    verrou = TAURI / "src-tauri" / "Cargo.lock"  # même numéro dans Cargo.lock : la compilation se fait avec --locked
    nom = re.search(r'(?m)^name = "([^"]+)"', cargo.read_text(encoding="utf-8")).group(1)
    texte_modifie, n = re.subn(
        rf'(\[\[package\]\]\nname = "{re.escape(nom)}"\nversion = )"[^"]*"',
        rf'\g<1>"{version}"',
        verrou.read_text(encoding="utf-8"),
        count=1,
    )
    if n != 1:
        sys.exit(f"{canal} : paquet {nom} introuvable dans Cargo.lock")
    verrou.write_text(texte_modifie, encoding="utf-8")
    print(f"{canal} : construction/ prête pour {nom} (page {len(page) // 1024} Ko)")


def compiler(canal):
    """Fabrique l'installateur avec Tauri dans construction/ (dépendances fixées) et le range dans paquet/<nom>."""
    fiche_appli, nom = fiche(canal)
    version = fiche_appli["version"]
    # dépendances fixées (lot C de l'audit de sécurité) : npm ci depuis package-lock.json (versions et empreintes), sans
    # scripts d'installation ; cargo --locked : rien d'autre que Cargo.lock. Une coquille publiée avant le lot C n'a pas
    # de package-lock.json : npm install, comme avant (stable 5.2.0, déjà fabriquée et gardée en cache).
    if (TAURI / "package-lock.json").exists():
        lancer("npm ci --ignore-scripts --no-audit --no-fund", TAURI)
    else:
        print("::warning::coquille sans package-lock.json : npm install sans empreintes")
        lancer("npm install --no-audit --no-fund", TAURI)
    lancer("npx tauri build --bundles nsis -- --locked", TAURI)
    faits = list((TAURI / "src-tauri" / "target" / "release" / "bundle" / "nsis").glob(f"*_{version}_x64-setup.exe"))
    if len(faits) != 1:
        sys.exit(f"installateur {version} introuvable après la fabrication : {faits}")
    shutil.rmtree(PAQUET, ignore_errors=True)
    PAQUET.mkdir()
    shutil.copyfile(faits[0], PAQUET / nom)
    print(f"{canal} : {nom} fabriqué ({(PAQUET / nom).stat().st_size // 1024} Ko)")


def placer(dossier):
    """Après outils/signer.py (qui a préparé _site/) : chaque installateur fabriqué rejoint sa fiche."""
    for canal in SOUS:
        fiche_appli, nom = fiche(canal)
        if fiche_appli is None:
            continue
        # un seul installateur téléchargé (un seul canal fabriqué) : actions/download-artifact le pose directement dans
        # <dossier>, sans le sous-dossier appli-<canal> qu'il crée quand il y en a plusieurs
        source = next(
            (
                candidat
                for candidat in (Path(dossier) / f"appli-{canal}" / nom, Path(dossier) / nom)
                if candidat.is_file()
            ),
            None,
        )
        if source is None:
            continue
        dest = ICI / "_site" / "appli" / SOUS[canal] / nom
        if dest.exists():
            sys.exit(f"{dest} existe déjà : installateur à la fois dans le dépôt et fabriqué")
        shutil.copyfile(source, dest)
        print(f"{canal} : {nom} placé dans _site/appli/{SOUS[canal]}")


def controler_installateurs(site=None):
    """Chaque fiche latest.json de _site/appli/ a son installateur à côté d'elle ; sinon arrêt avec le fichier manquant."""
    for fichier_latest in sorted(((site or ICI / "_site") / "appli").rglob("latest.json")):
        contenu = json.loads(fichier_latest.read_text(encoding="utf-8"))
        exe = fichier_latest.parent / contenu["platforms"]["windows-x86_64"]["url"].rsplit("/", 1)[-1]
        if not exe.is_file():
            sys.exit(f"{exe} manquant")
        print(f"{fichier_latest.parent} : {contenu['version']} -> {exe.name} ({exe.stat().st_size} octets)")


def main():
    """Lit la commande (voir l'en-tête) et lance l'étape demandée."""
    arguments = sys.argv[1:]
    if arguments[:1] == ["--placer"] and len(arguments) == 2:
        return placer(arguments[1])
    if arguments == ["--controler"]:
        return controler_installateurs()
    if len(arguments) != 2 or arguments[0] not in SOUS or arguments[1] not in ("--plan", "--preparer", "--compiler"):
        sys.exit(__doc__)
    {"--plan": plan, "--preparer": preparer, "--compiler": compiler}[arguments[1]](arguments[0])


if __name__ == "__main__":
    main()

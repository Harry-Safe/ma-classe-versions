# Journal des interventions — distribution de Ma classe

Les entrées récentes sont en tête ; seules les 15 dernières restent ici, les plus anciennes sont dans `historique/journal-AAAA-MM.md`. Une entrée sur une branche d’essai ne signifie pas que le site a été publié.

## 2026-11-28 — Claude — Lot S4 publié (dégel ponctuel)

- **Demande / Autorisation** : Franck, 22 h 38 : « Publie » (réponse à la proposition de dégel ponctuel pour le lot S4).
- **Contrôle préalable** : `main` à d8dd5de, ancêtre de la branche `claude/audit-lisibilite-site` (avance rapide) ; branche à a849554 (lots S0, S1 et S4, journal compris).
- **Réalisation** : `SITE-GELE.md` retiré dans l'envoi e15194b sur `main` (avance rapide, sans forçage) ; action 46192656538 réussie (applications Windows essai et stable, publier ; `_headers` : 1 script en ligne autorisé ; `versions.json` signé : essai 6.0.0-beta.30 ; installateur d'essai signé et vérifié ; « Deployment complete ») ; site regelé aussitôt (596e410, ligne ajoutée dans `SITE-GELE.md`). Aucun nouvel essai.
- **Validation** : Cloudflare (connecteur) : déploiement de production 01dfd52b, commit e15194b, réussi. Page en ligne ouverte dans le navigateur : en-tête CSP de `/` avec la seule empreinte de la ligne d'amorce ; `vitrine/page.css` (218 règles) et `vitrine/page.js` chargés ; police, couleurs, lien « Télécharger Glacis 6.0 · essai 30 pour Windows » et ouverture jouée ; console : aucune violation, seule erreur le 404 attendu de `appli/latest.json` (pas de version stable). Cloudflare ajoute de lui-même `cdn-cgi/…/email-decode.min.js`, autorisé par `'self'`.
- **Livraison / état** : publié sur glacis-classe.fr ; `main` = `claude/audit-lisibilite-site` ; site gelé.

## 2026-11-28 — Claude — Lot S4 : la page de présentation en trois fichiers (prêt, non publié) — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck (28 novembre 2026, 21 h 50) : « Fais S4 ». La mise en ligne demande un dégel ponctuel du site : **pas demandé**, donc rien n'est publié ; `SITE-GELE.md` est intact.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` à 7bcb3da (lot S1) ; `main` à d8dd5de, inchangé ; série de captures « avant » prise avant toute modification.
- **Périmètre / chevauchements** : page de présentation (`index.html`, nouveaux `vitrine/page.css` et `vitrine/page.js`), `_headers`, `outils/signer.py`, outils de contrôle et documentation ; aucun fichier déposé par un autre dépôt.
- **Réalisation** : style et script sortis de `index.html` (seule la ligne d'amorce y reste) ; chemins de la feuille ramenés au dossier `vitrine/` ; Prettier 3.10.1 avec les réglages du dépôt source (`.prettierrc.json`) ; couleurs de la palette utilisées en transparence écrites par variables en composantes (`rgba(var(--encre-rvb), 0.3)`) : 81 couleurs écrites en dur hors `:root` → 52 (blancs, noirs et couleurs uniques gardés) ; `signer.py` : une seule liste `PAGES` (copie dans `_site` et politique de contenu de chaque adresse, écrite une fois sous `__PAGE__` dans `_headers`) ; `captures-page.py` : page sans script dans chaque série, `--politique` (sert `_site` avec ses en-têtes comme Cloudflare et relève violations et erreurs), image du film d'ouverture fixée avant les captures (la page affiche, selon le moment, son image d'attente ou sa première image : écart déjà présent entre deux prises de l'ancienne page, la page n'est pas modifiée sur ce point) ; documentation (« Ajouter une page » réduite à `PAGES` et au plan du site).
- **Validation** : captures de l'ancienne page (copie du dépôt à 7bcb3da, même outil) et de la nouvelle : 54 images identiques au bruit près (3 largeurs : page entière, 16 vues, sans script) ; deux prises de la nouvelle page identiques entre elles ; `--politique` : aucune violation ni erreur, animations et mouvements réduits, et une vraie violation est bien relevée (essai sans `'self'`) ; essai d'une seconde page dans `PAGES` sur une copie : adresses `/coulisses` et `/coulisses.html` écrites, script en ligne autorisé par empreinte ; `_site` : seuls `index.html`, `_headers`, `vitrine/page.css`, `vitrine/page.js` changent, deux constructions identiques, nouvelle référence écrite ; `chiffres.py --montrer` : mêmes réécritures sur l'ancien et le nouveau site ; `prettier --check`, `black --check`, `outils/verifier-documentation.py` (145 chemins, 0 introuvable). Non couvert : l'installateur et ses signatures (inchangés par ce lot), le comportement réel de Cloudflare (à relire après la mise en ligne : en-tête CSP de `/` et absence d'erreur dans la console).
- **Livraison / état** : poussé sur `claude/audit-lisibilite-site` seulement ; rien sur `main`, rien publié. Mise en ligne : sur une phrase de Franck demandant le dégel (réunir la branche dans `main` en retirant `SITE-GELE.md`, attendre l'action, remettre le fichier aussitôt).

## 2026-11-28 — Claude — Lot S1 : documentation au présent — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck (28 novembre 2026, 19 h 01 puis « Continue ») : documentation réécrite maintenant ; lots un par un, sans publication.
- **Contrôle préalable** : branche `claude/audit-lisibilite-site` à partir de `main` (d8dd5de) ; `main` inchangé ; site toujours gelé (`SITE-GELE.md` présent).
- **Périmètre / chevauchements** : seulement documentation, archives et un script de contrôle ; aucun fichier servi par le site, aucun fichier déposé par un autre dépôt.
- **Réalisation** : `DOCUMENTATION.md` réécrite au présent (Cloudflare Pages, Node 24, canal stable non obligatoire, Store retiré mais `applis.json` encore servi, Remplaçant hors 6.0, adresses de l'installateur d'essai, section « Ajouter une page au site », vérification sur glacis-classe.fr, règle 10) ; son § 0 déplacé dans `historique/PASSAGE_A_GLACIS.md` ; `README.md` : tableau « Qui écrit quoi » ; `AGENTS.md` : mention de l'IA corrigée (décision du 15 novembre 2026), consigne sur les fichiers déposés ; journal ramené à 15 entrées (102 anciennes dans `historique/journal-2026-11.md`, texte inchangé) ; nouveau `outils/verifier-documentation.py` (chemins cités = chemins existants, ou déclarés fabriqués, d'un autre dépôt ou à créer) ; `AUDIT_LISIBILITE.md` : lot S1 marqué fait.
- **Fichiers** : `DOCUMENTATION.md`, `README.md`, `AGENTS.md`, `AUDIT_LISIBILITE.md`, `JOURNAL_INTERVENTIONS.md`, `historique/PASSAGE_A_GLACIS.md`, `historique/journal-2026-11.md`, `outils/verifier-documentation.py`.
- **Validation** : `python outils/reference-site.py` : 62 fichiers identiques à la référence (d8dd5de) ; `python outils/verifier-documentation.py` : 140 chemins cités, 0 introuvable, et un chemin faux ajouté à titre d'essai est bien refusé ; `black -l 120` sur le nouveau script. Faits relus dans le dépôt source (retrait du Store, Remplaçant, écriture des `entrees/`) ; les mentions `outils/icones-illustrees.js` et `vendor/polices/` des anciennes versions ne sont pas vérifiées ici (dépôt source) : `vendor/polices/` est conservée comme origine des polices.
- **Livraison / état** : poussé sur `claude/audit-lisibilite-site` seulement ; rien publié, rien sur `main`.

## 2026-11-28 — Claude — Audit de lisibilité du dépôt et lot S0 (références) — branche `claude/audit-lisibilite-site`

- **Demande / Autorisation** : Franck, 19 h 01 : « 1. Oui 2. Oui 3. Maintenant 4. Je vais refaire les films au moment de la sortie de la version stable. Donc choisis en conséquence. Pars pour S0 » (déposer l'audit sur une branche, sortir le style et le script de la page avant « Dans les coulisses », réécrire la documentation maintenant, remise en forme complète de `filmer.py`). **Aucune publication demandée** ; le site reste gelé.
- **Contrôle préalable** : `main` public à `d8dd5de` (site regelé après la bêta 6.0.0-beta.30), aucune autre branche ni demande de fusion ; `SITE-GELE.md` présent. L'action ne se lance que sur `main` et `claude/fabrication-*` : cette branche ne déclenche rien. Ce qui n'est pas observable : l'état de glacis-classe.fr en ligne (non consulté).
- **Périmètre / chevauchements** : fichiers ajoutés seulement, aucun fichier existant modifié hormis `.gitignore` (une ligne) et ce journal ; pages, fiches, coquille, `_headers` et scripts de publication intacts.
- **Réalisation** : `AUDIT_LISIBILITE.md` (audit du dépôt, avec les décisions de Franck) ; `outils/reference-site.py` (construit `_site` comme l'action avec une clé de test, note l'empreinte de chacun des 62 fichiers dans `outils/references/site.json`, compare, vérifie la stabilité) ; `outils/captures-page.py` (page entière et vues d'écran par section et par étape de la journée, à 1 440, 820 et 390 px, en mouvements réduits, comparaison au bruit de décodage près) ; `.gitignore` : `outils/references/_travail/`. Les deux scripts suivent les règles visées par l'audit (un `main()`, une instruction par ligne, en-tête, `black -l 120`).
- **Validation** : `reference-site.py --stabilite` : 62 fichiers, deux constructions identiques ; un changement de titre de `index.html` est bien signalé (code 1), puis page restaurée. `captures-page.py` : deux séries de 51 images identiques au bruit près (écart maximal de 8 sur 255) ; un rectangle de 60 × 30 pixels ajouté à une copie est détecté (code 1). Vue d'une étape de la journée relue à l'œil. Non couvert : fabrication et signature de l'installateur Windows, `outils/chiffres.py`.
- **Livraison / état** : local, puis poussé sur `claude/audit-lisibilite-site` ; non réuni dans `main`. Les images de captures ne sont pas livrées (`_travail/` ignoré) : reprendre une série « avant » au début de chaque lot. Lots suivants (S1, S4, S2, S3, S5) : chacun sur une phrase de Franck ; S4 demande un dégel ponctuel du site.

## 2026-11-27 — Claude — Bêta 6.0.0-beta.30 sur le canal d'essai de l'application (dégel ponctuel)

- **Demande / Autorisation** : Franck, 17 h 25 : « Je veux avoir la maj sur le canal d'essai de l'application (je n'y ai actuellement pas accès depuis mon appli). Laisse le site gelé tel qu'il est. » ; choix confirmé : dégel ponctuel, page de présentation inchangée, regel aussitôt.
- **Réalisation** : pages d'essai, `versions.json`, `latest.json` et installateur d'essai de la bêta 6.0.0-beta.30 (fenêtres harmonisées) ; `index.html` et tout ce qui sert à la présentation du site : inchangés. Source : dépôt privé, `essai` au commit `53ae9ac`.
- **Validation** : suite complète du dépôt source (127 scénarios, « Tout est bon. », un scénario réussi à la relance).
- **Livraison / état** : `SITE-GELE.md` retiré dans l'envoi `d524d00` ; action 46039609143 réussie (installateur `Glacis_6.0.0-beta.30_x64-setup-essai.exe` fabriqué, `versions.json` signé : essai 6.0.0-beta.30) ; site regelé aussitôt.

## 2026-11-22 — Claude — Icônes PNG et ICO pour les moteurs de recherche (dégel ponctuel)

- **Demande / Autorisation** : Franck, 22 h 23 : « Publie l'icone » (icône absente du résultat Google).
- **Réalisation** : `icone-192.png` et `favicon.ico` (16, 32, 48 px) tirés de `icone.svg` (rsvg-convert) ; déclarés dans `index.html` (l'icône Apple pointe sur le PNG) ; ajoutés à la liste des fichiers copiés par `outils/signer.py`.
- **Validation** : relecture du diff ; aucun test fonctionnel.
- **Livraison / état** : dégel ponctuel (`SITE-GELE.md` retiré dans cet envoi, remis après la mise en ligne).

## 2026-11-22 — Claude — Mentions légales, données et gratuité sur la page de présentation (dégel ponctuel)

- **Demande / Autorisation** : Franck, 17 h 43 : « Publie et change le "combien ça coute ?" qui peut porter à confuson. Trouves une formulation plus appropriée et directe » (après la relecture du site par un autre assistant).
- **Contrôle préalable** : `main` à `9b75f13` (site regelé) ; aucune autre branche active observée. Coordonnées de l'hébergeur vérifiées sur le site de Cloudflare (101 Townsend St, San Francisco, +1 (650) 319-8930) ; formats du dossier vérifiés dans `docs/reference/DONNEES.md` du dépôt source (JSON, export Excel).
- **Réalisation** : questions : « Combien ça coûte ? » devient « Glacis est-il gratuit ? » (oui, sans achat, abonnement, publicité ni version payante) ; nouvelle question « Et si Glacis s'arrêtait un jour ? » ; réponse sur les données complétée (fichiers ouverts lisibles sans Glacis, sauvegarde par copie du dossier) ; « Le code source sera publié avec la version 6.0 » ; section « Mentions légales et données personnelles » (éditeur, hébergeur, propriété intellectuelle, mesure d'audience sans cookie de suivi, contact) et lien dans le pied de page. Aucun script touché.
- **Validation** : relecture du diff ; page relue par un analyseur HTML ; aucun test fonctionnel.
- **Livraison / état** : dégel ponctuel (`SITE-GELE.md` retiré dans cet envoi sur `main`, remis aussitôt après la mise en ligne) ; aucun nouvel essai.

## 2026-11-22 — Claude — Fichiers pour les moteurs de recherche (dégel ponctuel)

- **Demande / Autorisation** : Franck, 16 h 41 : « Publie les fichiers pour les moteurs de recherche ».
- **Contrôle préalable** : `main` à `8eb45a5` (site regelé après la mention de marque) ; aucune autre branche active observée.
- **Réalisation** : `robots.txt` (tout autorisé sauf `/appli/`, adresse du plan du site) ; `sitemap.xml` (page d'accueil) ; balise `canonical` dans `index.html` (adresse officielle, contre les doublons des prévisualisations `pages.dev`) ; `outils/signer.py` copie ces deux fichiers dans le site. Les aperçus de partage (Open Graph) existaient déjà.
- **Validation** : relecture du diff ; `sitemap.xml` relu par un analyseur XML ; aucun script de la page touché.
- **Livraison / état** : dégel ponctuel (`SITE-GELE.md` retiré dans cet envoi sur `main`, remis aussitôt après la mise en ligne) ; aucun nouvel essai.
- **Résultat** : action 45039713776 réussie sur `a341866` (« versions.json signé », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete ») ; `SITE-GELE.md` remis (`[skip ci]`). Fichiers en ligne non relus depuis cet environnement.

## 2026-11-22 — Claude — Marque Glacis : mention sur la page de présentation et dans le README (non publiée)

- **Demande / Autorisation** : Franck a déposé la marque GLACIS à l'INPI (22 novembre 2026, n° 5323435), puis, 10 h 55 : « procède aux changements utiles sur mon site, à ma licence GPL et au depot ». Pas de phrase de dégel : le site reste gelé.
- **Contrôle préalable** : `main` à `2f53589` (garde du site gelé) ; aucune autre branche active observée.
- **Réalisation** : `index.html`, section « Un logiciel libre » : paragraphe sur la marque ; pied de page : « Glacis™ – Ma classe, marque déposée » ; `README.md` : ligne « Marque ». Aucun script de la page touché (empreintes de la politique de contenu inchangées).
- **Validation** : relecture et contrôle du diff ; aucun test fonctionnel.
- **Livraison / état** : branche `claude/marque-glacis` poussée, **non envoyée sur `main`** : la mise en ligne attend le dégel ou une phrase de Franck ; glacis-classe.fr inchangé.
- **Publication** : Franck, 11 h 10 : « Publie la mention de marque ». Dégel ponctuel : `SITE-GELE.md` retiré dans l'envoi sur `main`, puis remis aussitôt après la mise en ligne (aucun nouvel essai : le canal d'essai reste 6.0.0-beta.28).
- **Résultat** : action 45011178325 réussie sur `9cdf17f` (applications : fabrication réutilisée ; « versions.json signé », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete ») ; `SITE-GELE.md` remis dans l'envoi suivant (`[skip ci]`). La page en ligne n'a pas pu être relue depuis cet environnement.

## 2026-11-21 — Claude — Site gelé : plus aucun essai publié sur glacis-classe.fr

- **Demande / Autorisation** : Franck, 21 novembre, 13 h 43 : « je ne veux plus que les prochains essais apparaissent sur le site internet : on le gèle tel quel. »
- **Contrôle préalable** : `main` à `c2909dd` (journal de la page publiée `77600f3`) ; dernière action 44902155795 réussie (`77600f3`), aucune action en cours ; aucune pull request ouverte. Dépôt source : essai 6.0.0-beta.29 réuni dans `essai`, pas publié ; il ne le sera pas.
- **Réalisation** : `SITE-GELE.md` (décision, état figé, règle de dégel) ; `.github/workflows/publier.yml` : étape « Site gelé ? » en tête du travail Windows (sur `main`) et du travail de publication : si `SITE-GELE.md` existe, échec avant toute fabrication, signature ou mise en ligne ; `AGENTS.md` et `DOCUMENTATION.md` § 4 (règle 0).
- **Validation** : relecture et contrôle du diff ; `publier.yml` relu par un analyseur YAML ; aucun test fonctionnel. Envoi marqué `[skip ci]` : aucune action lancée, le site n'est pas redéployé.
- **Livraison / état** : envoyé sur `main` par avance rapide ; glacis-classe.fr inchangé (production `77600f3`).

## 2026-11-21 — Claude — Page de présentation publiée : accroche en deux temps, chiffres vérifiés, boucles, applis, questions

- **Demande / Autorisation** : Franck, 21 novembre, 13 h 01 : « on choisit l'accroche en deux temps. Vérifie les chiffres, et mets en ligne ».
- **Contrôle préalable** : `main` à `91d2fce` (inchangé depuis la maquette) ; branche `claude/vitrine-maquette` (`1ba490c`) partie de `main`, envoi en avance rapide.
- **Chiffres vérifiés** sur la page publiée (essai 6.0.0-beta.28, `essai/Glacis.html`) : 17 outils (`OUTILS`), 6 rituels (`RITUELS` et liste de l'écran Rituels : calcul mental, Flash Maths, explorer un nombre, lecture flash, mot et phrase du jour, problèmes), 2 applis rangées dans la page (`APPLIS_INTEGREES` : Échecs 1.2.0, Labo des signes 1.0.0) ; installateur de l'essai 28 : 3 837 Kio d'après le journal de fabrication, soit 3,7 Mo comme Windows l'affiche ; aucune donnée d'élève envoyée en ligne. Libellé corrigé : « outils à sortir au tableau » (minuteur, chronomètre et calendrier ne se manipulent pas) ; réponse « Pour quels niveaux ? » ramenée à ce qui est sûr (rituels et tableau de numération). Les chiffres ne viennent plus d'un fichier à écrire par le dépôt source : `outils/chiffres.py` compte outils et rituels en ouvrant la page publiée dans Chrome sans fenêtre et lit les applis dans la page (`vitrine/donnees/` retiré) ; section « les applis » cachée tant qu'aucune appli.
- **Réalisation** : `data-accroche="deux"` par défaut ; `DOCUMENTATION.md` § 1 bis et `outils/vitrine/LISEZ-MOI.md` (boucles.py) à jour.
- **Validation** : `outils/chiffres.py` sur une copie du site avec le Chromium de Playwright (17 et 6 comptés dans la page, 2 applis, lien et empreinte écrits ; Chrome absent ou en échec : avertissement, valeurs gardées) ; page servie avec la politique de contenu de `_headers` : 1440 × 900 et 1366 × 768 (accroche en deux temps, voile, film), mouvements réduits, sans script (vrai lien de téléchargement) ; aucune erreur hors le 404 attendu de `appli/latest.json`.
- **Livraison / état** : publiée sur `main` (`77600f3`) ; action 44902155795 réussie ; étape des chiffres sans avertissement (« canal = essai, version = 6.0 · essai 28, poids = 3,7, applis = 2, outils = 17, rituels = 6 », comptés dans la page par le Chrome de la machine de GitHub) ; « _headers : 2 script(s) en ligne autorisé(s) », « Deployment complete » ; Cloudflare Pages : déploiement de production `77600f3`, succès. La page en ligne n'a pas pu être relue d'ici (adresse hors d'atteinte des outils de lecture).

## 2026-11-21 — Claude — Maquette du site : accroche au tableau, chiffres, boucles des outils, applis (non publiée)

- **Demande / Autorisation** : Franck, 21 novembre, 12 h 33 : maquette inspirée de la page de l'iPad Air, sans comparaison des éditions ; « lors de la sortie de la version stable on ne parle que d'elle et de son poids et […] toutes les données soient mises à jour avec la publication » ; « le voile recouvre le dessus de la brosse » ; 12 h 35 : voir l'accroche « juste avant l'animation du voile qui tombe ». Aucune publication demandée.
- **Contrôle préalable** : `main` à `91d2fce` (essai 6.0.0-beta.28 publié) ; branche `claude/vitrine-maquette` depuis `main`. Dépôt source : `essai` à `042b15c` (6.0.0-beta.29 réuni, publication en attente ; le Store disparaît, applis intégrées : Échecs 1.2.0, Labo des signes 1.0.0).
- **Réalisation** : `index.html` : l'auget (brosse, feutres) passe devant le voile et l'écran ; l'accroche s'écrit au tableau en deux lignes puis le voile tombe dessus et elle s'efface avant que Glacis s'imprime (variante `data-accroche="deux"` : « en un Glacis. » arrive quand le voile se pose) ; bandeau « en chiffres » (17 outils, 6 rituels, poids de l'installateur, 0 donnée d'élève en ligne ; les nombres comptent jusqu'à leur valeur, sauf mouvements réduits) ; section « les outils » : quatre boucles courtes à la place des onglets ; section « les applis » ; carte « Léger » : poids repéré. `outils/chiffres.py` et son étape dans `publier.yml` ; `outils/vitrine/boucles.py` et `vitrine/boucles/` ; `vitrine/donnees/essai.json` (exemple : comptes de la page 6.0.0-beta.28 dans la classe de démonstration, applis de `essai`) ; `DOCUMENTATION.md` § 1 bis.
- **Validation** : `outils/chiffres.py` sur une copie du site (installateur factice de 3 929 500 octets : « 3,7 Mo ») et sur une simulation de version stable (canal stable retenu, poids de son installateur, avertissement pour `vitrine/donnees/stable.json` absent) ; page servie en local avec la politique de contenu de `_headers` (empreintes calculées comme `outils/signer.py`) : aucune erreur ni refus (seul le 404 attendu de `appli/latest.json`) ; Chromium (WebGL logiciel) à 1440 × 900 et 1366 × 768 : accroche, voile, brosse devant, film ; variante en deux temps ; boucles qui jouent quand elles sont visibles ; mouvements réduits (voile posé, chiffres fixes) ; sans script. `boucles.py` relancé : fichiers identiques.
- **Livraison / état** : branche `claude/vitrine-maquette` poussée, rien sur `main` ; maquette d'un seul tenant montrée à Franck. Reste avant publication : choix de la variante, écriture de `vitrine/donnees/<canal>.json` par la publication du dépôt source.
- **Suite (21 novembre, 12 h 51) : retours de deux assistants qui ont lu le site**, transmis par Franck. Vérifiés un à un sur la page publiée. Réels : « Bientôt disponible » dans la page telle qu'on la lit sans script (le lien n'était écrit que par le script) ; titre lu « Glacis –Ma classe » (espace manquante après le tiret masqué) ; films lus comme des chemins de fichiers ; pas de configuration ni de mot sur macOS et Linux ; avertissement de Windows présenté comme un contournement ; pas de code source public (export vers La Forge prévu). Non fondés : « Gratuit* » (aucun astérisque), balises meta lues comme du texte (en-tête correct), `alt` vides (seulement sur les images en double et l'icône voisine du nom, comme il se doit), captures en double (une version pour grand écran, une pour téléphone), chiffres collés aux noms d'outils (dessins déjà `aria-hidden`), PC sous Zorin OS (abandonné en octobre 2026). Corrigé sur la branche : `outils/chiffres.py` écrit aussi le lien de téléchargement et l'empreinte SHA-256 de l'installateur dans la page (repères `TELECHARGER`, `EMPREINTE`) ; espace dans le titre ; texte de repli (la description) dans chaque film ; configuration (Windows 10 ou 11, 64 bits, sans droits d'administrateur, 1366 × 768 au moins ; macOS et Linux à l'étude) ; avertissement de Windows expliqué ; section « questions » (6 questions, à valider par Franck). Validation : page servie avec la politique de contenu, avec et sans script (le vrai lien dans les deux cas), aucune erreur.

## 2026-11-21 — Claude — Essai 6.0.0-beta.28 publié (thème « Automne »)

- **Demande / Autorisation** : Franck, 21 novembre, 10 h 54 (« C'est mieux comme ça. Implémente ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à jour de `origin/main` ; dépôt source : `essai` à `bbdbfed`, garde de publication satisfaite (l'essai 6.0.0-beta.27 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` ; commit `9e2941a`, envoyé sur `main` par avance rapide.
- **Validation** : action `44895144007` réussie : « versions.json signé : essai 6.0.0-beta.28 », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `b31352a7`, production, `9e2941a`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-21 — Claude — Essai 6.0.0-beta.27 publié (thèmes de saison peints à l'aquarelle)

- **Demande / Autorisation** : Franck, 21 novembre, 9 h 51 (« Refais les thèmes puis implémente les tous nativement à Glacis ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `420ee11` (titre de la page de présentation, autre conversation), copie locale avancée sans conflit ; dépôt source : `essai` à `5f29e95`, garde de publication satisfaite (l'essai 6.0.0-beta.26 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `4d55ee0`, envoyé sur `main` par avance rapide.
- **Validation** : action `44890505781` réussie : « versions.json signé : essai 6.0.0-beta.27 », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `b1e64ffb`, production, `4d55ee0`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-21 — Claude — Page de présentation : « Conçu par un enseignant, pour la classe. »

- **Demande / Autorisation** : Franck, 21 novembre, 9 h 47 : « "Conçu en classe" ce qui est faux et peut attribuer les droits à l'éducation nationale. Modifie vite en "Conçu par un enseignant, pour la classe." »
- **Contrôle préalable** : `main` à `7752a57` (essai 6.0.0-beta.26 publié) ; branche `claude/credit-fin` depuis `main`.
- **Réalisation** : `index.html`, titre de la section « un logiciel libre » : « Conçu en classe, par un enseignant. » devient « Conçu par un enseignant, pour la classe. » Aucune autre occurrence dans le dépôt.
- **Validation** : relecture et contrôle du diff (une ligne, aucun script touché, empreintes inchangées).
- **Livraison / état** : publiée sur `main` (`6cc10d3`) ; action 44886560804 réussie (« Deployment complete ») ; Cloudflare Pages : déploiement de production `6cc10d3`, succès.

## 2026-11-21 — Claude — Essai 6.0.0-beta.26 publié (raccourcis modifiables, couleurs des paquets, impression agrandie)

- **Demande / Autorisation** : Franck, 20 novembre, 23 h 26 (raccourcis clavier modifiables dans les Réglages, paquets qui gardent les couleurs de leurs éléments, zone imprimable des tableaux maximisée) ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `18f00fd` (essai 6.0.0-beta.25 publié, autre conversation), copie locale à jour ; dépôt source : `essai` à `c4941ab`, garde de publication satisfaite (l'essai 6.0.0-beta.25, `e9d3f2f`, est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `a01d67c`, envoyé sur `main` par avance rapide.
- **Validation** : action `44841931539` réussie : « versions.json signé : essai 6.0.0-beta.26 », « applis.json signé : echecs 1.1.0 (essai) », « Glacis_6.0.0-beta.26_x64-setup-essai.exe signé, signature vérifiée comme dans l'application », « Deployment complete » (déploiement `4b2bb0c3` de Cloudflare Pages, lu dans le journal de l'action ; non relu par le connecteur Cloudflare).
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Essai 6.0.0-beta.25 publié (thèmes de saison livrés avec Glacis)

- **Demande / Autorisation** : Franck, 20 novembre, 22 h 57 (« Incorpore les dans l'appli » : « Saint-Nicolas », « Noël au coin du feu », « Hiver ») ; publication sur le canal d'essai : règle permanente.
- **Contrôle préalable** : `main` à `9589625` (page de présentation, autre conversation), copie locale avancée sans conflit ; dépôt source : `essai` à `e9d3f2f`, garde de publication satisfaite (l'essai 6.0.0-beta.24 est contenu).
- **Réalisation** : `build/publier-version.py --canal essai` et `build/publier-appli.py --canal essai` du dépôt source ; commit `ae9f206`, envoyé sur `main` par avance rapide.
- **Validation** : action `44829726233` réussie : « versions.json signé : essai 6.0.0-beta.25 », « applis.json signé », « signature vérifiée comme dans l'application », « Deployment complete » ; Cloudflare Pages : déploiement `28458d54`, production, `ae9f206`, succès.
- **Livraison / état** : publié sur glacis-classe.fr, canal d'essai seulement ; canal stable inchangé.

## 2026-11-20 — Claude — Page de présentation : voile de tissu et nouvelle accroche

- **Demande / Autorisation** : Franck, 20 novembre, 23 h 17 (« un voile transparent (comme un drap) qui se dépose sur le tableau blanc »), 23 h 25 (accroche « Tout ce qu'il faut au tableau, en un Glacis. »), 23 h 28 (retirer l'explication du glacis : « comme quand on explique une blague ») ; mise en ligne : « Publie » (23 h 29), après maquette.
- **Contrôle préalable** : `main` à `2846692` (essai 6.0.0-beta.24 publié) ; branche `claude/ouverture-voile` depuis `main`.
- **Réalisation** : `index.html` : la plaque de verre laisse place à un voile de tissu calculé en direct (WebGL : grille de 64 × 36 mailles, descente, grands plis, ondulation vers l'ourlet, bulle d'air qui se dégonfle, bords collés d'abord, ombre portée légère ; sans WebGL, un voile simple descend ; mouvements réduits : voile déjà posé) ; l'écran de Glacis s'y imprime puis le film `ouverture` démarre (inchangé) ; légende de définition du glacis retirée ; accroche « Tout ce qu'il faut au tableau, en un Glacis. » ; `DOCUMENTATION.md` § 1 bis.
- **Validation** : page servie en local avec la politique de contenu du site (empreintes calculées comme `outils/signer.py`) : aucun refus, aucune erreur ; Chrome (rendu WebGL logiciel) à 1440 px : voile, écran d'accueil puis film ; mouvements réduits : voile posé, film en attente ; sans script : le film seul avec ses commandes. Maquette validée par étapes (images fixes du voile à chaque étape de sa chute).
- **Livraison / état** : envoyée sur `main` ; résultat de l'action dans l'entrée suivante.

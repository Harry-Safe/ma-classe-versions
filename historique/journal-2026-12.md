# Journal des interventions — archives de 2026-12

Entrées rangées par `outils/ranger-journal.py` : le journal ne garde que les 15 plus récentes. Les plus récentes sont en tête ; liens relatifs corrigés pour ce dossier. Rien n'a été réécrit.

## 2026-12-01 — Claude — Audit de sécurité, lot B : secrets dans un environnement protégé — branche `claude/environnement-publication`

- **Demande / Autorisation** : Franck, 1er décembre 2026 : « Guide moi » puis « C'est fait » (environnement `publication` créé dans les réglages du dépôt, secrets saisis par lui). Aucune réunion dans `main`, aucun dégel, aucune publication.
- **Contrôle préalable** : branche créée depuis `origin/main` (`0c8f90f`) ; site gelé ; travail « publier » relu (seul travail qui lit des secrets, seulement sur `main`).
- **Périmètre / chevauchements** : `.github/workflows/publier.yml`, `DOCUMENTATION.md` (§ 6), `outils/signer.py` (texte d'un message d'erreur), ce journal. Aucun fichier servi.
- **Réalisation** : le travail « publier » déclare `environment: publication` (branche `main` seule, validation de Franck avant chaque exécution) ; message d'erreur et documentation mis à jour. `TAURI_SIGNING_PRIVATE_KEY`, `CLOUDFLARE_API_TOKEN` et `CLOUDFLARE_ACCOUNT_ID` sont dans l'environnement ; `MAJ_CLE_PRIVEE` reste parmi les secrets du dépôt (valeur introuvable ailleurs : ni suppression ni écrasement avant le lot C, changement de clé en deux temps).
- **Validation** : syntaxe du fichier de workflow lue (YAML valide) ; `python -m unittest discover -s outils/tests` : 62 tests, OK ; `black --check outils` : OK ; `outils/verifier-documentation.py` : 164 chemins cités, 0 introuvable. Le comportement réel de l'environnement (demande de validation, accès aux secrets) ne peut s'observer qu'au prochain envoi sur `main`, non fait.
- **Livraison / état** : branche poussée, puis **réunie dans `main` par avance rapide, sans dégel** (Franck, 22 h 18 : « Réunis ») ; commits marqués `[skip ci]`, rien n'est mis en ligne (site gelé). À faire : une publication réussie, puis suppression par Franck des anciens secrets du dépôt (sauf `MAJ_CLE_PRIVEE`) et de l'ancien jeton Cloudflare.

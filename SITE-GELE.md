# Site gelé

**Décision de Franck du 21 novembre 2026, 13 h 43** : « je ne veux plus que les prochains essais apparaissent sur le
site internet : on le gèle tel quel. »

- **glacis-classe.fr reste tel qu'il est** : la page de présentation du 21 novembre 2026 (commit `77600f3`), avec les
  retouches ponctuelles datées plus bas ; la bêta 6.0.0-beta.30 en téléchargement ; `versions.json` et `applis.json`
  inchangés depuis. L'état exact en ligne est celui du dernier déploiement de Cloudflare Pages (projet `glacis-classe`).
- **Dégel ponctuel du 22 novembre 2026** (Franck, 11 h 10 : « Publie la mention de marque ») : seule la mention de la
  marque Glacis™ a été ajoutée à la page (commit `9cdf17f`, action 45011178325) ; aucun nouvel essai ; site regelé aussitôt.
- **Dégel ponctuel du 22 novembre 2026, 16 h 41** (« Publie les fichiers pour les moteurs de recherche ») : `robots.txt`, `sitemap.xml` et adresse canonique (commit `a341866`, action 45039713776) ; aucun nouvel essai ; site regelé aussitôt.
- Tant que ce fichier existe, l'action « Publier les mises à jour » **échoue sur `main` avant toute fabrication,
  signature ou mise en ligne** (étape « Site gelé ? » de `.github/workflows/publier.yml`).
- Les essais suivants ne sont **plus publiés ici** : ils restent dans la branche `essai` du dépôt source et sont livrés
  à Franck en fichier (« Glacis - essai.html »). Les postes où un essai est installé ne reçoivent plus de mise à jour
  automatique tant que le site est gelé.
- Ne pas retirer ce fichier, ne pas contourner la garde (déploiement à la main, autre branche, `wrangler` lancé
  ailleurs) : le **dégel** se fait seulement sur une phrase explicite de Franck, en retirant ce fichier dans un envoi
  sur `main`.

- 2026-11-22 : dégel ponctuel (commit a7aca21, action 45045569495 réussie) pour les mentions légales, la partie données et la question sur la gratuité ; regel aussitôt.
- 2026-11-22 : dégel ponctuel (commit 44262ad, action 45071863214 réussie) pour les icônes PNG et ICO ; regel aussitôt.
- 2026-11-27 : dégel ponctuel (commit d524d00, action 46039609143 réussie) pour la bêta 6.0.0-beta.30 sur le canal d'essai de l'application, page de présentation inchangée ; regel aussitôt.
- 2026-11-28 : dégel ponctuel (commit e15194b, action 46192656538 réussie) pour la page de présentation en trois fichiers (lot S4 de l’audit de lisibilité : style et script dans `vitrine/`, rendu inchangé) ; aucun nouvel essai ; regel aussitôt.
- 2026-11-29 : dégel ponctuel (commits 6f80499 à 9570c70, action 46242573402 réussie ; deux envois intermédiaires arrêtés par les tests avant toute signature) pour le lot S3 de l’audit de lisibilité et la correction des chiffres de la page (section « les applis » visible) ; aucun nouvel essai ; regel aussitôt.
- 2026-11-30 : dégel ponctuel (commits 4ed4b6a et 50e0787, action 46514062872 réussie ; un premier envoi arrêté par le test de longueur du journal avant toute mise en ligne) pour les corrections d'interface de la page de présentation (contraste du pied de page, zones tactiles, carte d'installation) ; aucun nouvel essai ; regel aussitôt.
- 2026-12-02 : dégel ponctuel (commits 80ca5b4 et a89a3d8, action 46959195839 réussie ; une première action, 46956792289, arrêtée avant toute signature par un refus 403 de Cloudflare à la lecture de la page en ligne) pour la bêta 6.0.0-beta.31 (nouvelles clés de sécurité) et l'aide « signature refusée » de la page de présentation ; regel aussitôt.
- 2026-12-04 : dégel ponctuel (commit 85fd6d0, action 47258966481) pour la version candidate 6.0.0-rc.1 et le lot G (politique de contenu de la page Glacis) ; regel aussitôt, l'action attendant le clic de Franck publie son propre commit.
- 2026-12-04 (suite) : la première action (47258966481) s'est arrêtée avant toute signature (contrôle de clé et commentaire dans la page) ; second dégel ponctuel (commit 1dc1a5d, action 47289184507 réussie, déploiement Cloudflare de production) ; regel aussitôt.
- 2026-12-05 : dégel ponctuel (commit effb50d, action 47512782073) pour la version candidate 6.0.0-rc.2 (renommage des propriétés enregistrées et conversion du dossier sur le canal d'essai de l'application), page de présentation inchangée ; regel aussitôt, l'action attendant le clic de Franck publie son propre commit.
- 2026-12-05 : dégel ponctuel (commit 52b3af5, action 47532071601) pour le lien « Essayer en ligne » du bandeau et la version en ligne de démonstration (`/essayer/`) ; aucun nouvel essai ; regel aussitôt, l'action attendant le clic de Franck publie son propre commit.
- 2026-12-06 : dégel ponctuel (commit 8bba57d) pour la mise à jour de la version en ligne (`/essayer/` : la Prise en main s'ouvre dès l'arrivée) ; aucun nouvel essai ; regel aussitôt, l'action attendant le clic de Franck publie son propre commit.
- 2026-12-06 : dégel ponctuel (commit 48ef0be, action 47663722980) pour la version candidate 6.0.0-rc.3 (lots de lisibilité, rien de changé à l'écran) sur le canal d'essai de l'application, page de présentation inchangée ; regel aussitôt, l'action attendant le clic de Franck publie son propre commit.
- 2026-12-07 : dégel ponctuel (commit 7ce6649, action 47759186915) pour la version candidate 6.0.0-rc.4 (documents du cahier journal cliquables sur l'Accueil, sur le canal d'essai de l'application), page de présentation inchangée ; regel aussitôt, l'action attendant le clic de Franck publie son propre commit.

# Anthony Design System — Atlas × Blueprint

Version 1.0.0. Identité officielle des projets d’Anthony : la structure d’Engineering Atlas, la palette Blueprint validée, des interfaces modernes et animées sans esthétique IA générique.

## Démarrer
Ouvrir `docs/index.html` ou, pour une expérience complète (copie presse-papiers, stockage), servir localement :

```bash
python -m http.server 8000 --directory docs
```

Puis ouvrir http://localhost:8000. Le site et les deux exemples sont autonomes, sans dépendance d’exécution ni backend. Les exemples sont des démonstrations et non les applications existantes.

## Fichiers
- `CHARTE-GRAPHIQUE.md` : source de vérité éditoriale.
- `PROMPT-DESIGN.md` : consigne à joindre aux futures demandes.
- `design-tokens.json` : tokens portables.
- `docs/assets/tokens.css`, `components.css`, `ads.js` : fondations et comportements.
- `docs/index.html` : documentation, composants interactifs, laboratoire motion et checklist.
- `docs/examples/` : deux exemples, site éditorial et application d'entretien simulée.
- `skills/anthony-design-system/SKILL.md` : modèle de skill agentique (à installer selon l’outil et joindre la charte et les tokens).

## Intégration dans un projet
Copier `tokens.css`, `components.css` et, si nécessaire, `ads.js` dans les assets du nouveau site ; les charger dans cet ordre (JS en defer). Placer les styles spécifiques au projet après les composants. Garder les tokens sémantiques. Les polices déclarées sont des préférences ; le projet utilise des polices système en l’absence d’installation locale. Aucun fichier de police n’est distribué. Le thème est mémorisé par navigateur. La démonstration d’entretien stocke des données non chiffrées localement : ne pas saisir de données RH réelles.

## GitHub Pages
Créer un dépôt `anthony-design-system` puis publier les sources. Dans Settings → Pages, sélectionner GitHub Actions : le workflow fourni valide et publie `docs/`. Autre option : publication depuis `main` et `/docs`. Tous les liens sont relatifs. Le site est public ; ne jamais publier de données privées.

## Validation
```bash
python tests/validate.py
node --check docs/assets/ads.js
node --check docs/assets/site.js
```
Les tests statiques contrôlent les liens locaux, les ancres, les IDs et la correspondance des tokens. Les tests de navigateur éventuels sont indiqués dans le rapport de livraison. Avant de mettre en production un site dérivé, effectuer une recette complète, notamment accessibilité et données sensibles.

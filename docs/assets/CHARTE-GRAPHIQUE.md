# Anthony Design System (ADS)
**Version 1.0 — Atlas × Blueprint**

## Intention et source de vérité
ADS est l’identité commune des projets d’Anthony : sites vitrines, documentation, outils et applications techniques. Conserver la structure, les proportions et l’esprit éditorial d’Engineering Atlas, avec la palette bleu pétrole / bleu glacier de la variante Blueprint validée. La cohérence vient des fondations, pas de la répétition d’un template. La référence exécutable est `docs/assets/tokens.css`, associée à `components.css`, `ads.js` et aux exemples HTML. `design-tokens.json` fournit les valeurs pour les autres stacks.

## Principes non négociables
- Moderne, élégant, premium, technique, vivant et animé ; éviter l’apparence de landing page générée par IA.
- Présenter d’abord le contenu réel, les fonctionnalités, les captures du produit et les preuves. Éviter les slogans vides, illustrations abstraites gratuites, faux chiffres et faux témoignages.
- Utiliser des bordures fines, de la profondeur discrète, des compositions éditoriales et une hiérarchie nette. Les cartes servent à regrouper des informations, jamais à remplir l’espace.
- Maintenir une cohérence de navigation, de typographie, de couleurs, d’interactions et de langage dans chaque projet. Chaque produit conserve son propre nom et son monogramme.

## Palette
| Rôle | Clair | Sombre |
|---|---|---|
| Fond | #F3F8FC | #081A29 |
| Fond secondaire | #E8F1F8 | #102639 |
| Surface | #F8FBFF | #0D2132 |
| Surface interne | #E0EDF5 | #17344A |
| Texte | #153047 | #E1F3FC |
| Texte secondaire | #456276 | #A1BCCD |
| Métadonnées | #526D80 | #91ADBF |
| Bordures | #B8CEDD | #29495D |
| Accent | #006E82 | #67D3E2 |
| Accent survol | #00596B | #97E6F0 |
| Accent secondaire | #226582 | #85BCE4 |
| Texte sur accent | #FFFFFF | #081A29 |
| Succès | #126345 | #88DAB0 |
| Avertissement | #84500B | #F4CB82 |
| Erreur | #A12840 | #FFA3B2 |

Le thème sombre est bleu nuit, pas noir ou violet. Utiliser des couleurs sémantiques pour les états et les graphiques, toujours accompagnées d'un libellé ou d'une forme. Les bordures décoratives ne suffisent pas à signaler un contrôle interactif : utiliser `--line-strong` lorsque nécessaire. Ne pas coder les couleurs directement dans les composants. Les valeurs d’interface supplémentaires sont des extensions proposées du prototype validé.

## Typographie et mise en page
- Titres : Plus Jakarta Sans, 600–800, tracking légèrement resserré. Texte : Inter, 400–700. Code et repères : JetBrains Mono, 400–600. Les familles système sont les alternatives sans téléchargement ; les polices ne sont pas distribuées dans ce projet.
- H1 éditorial 34–52 px ; H1 applicatif 26–36 px ; H2 22–30 px ; H3 17–20 px ; texte 14–16 px ; introduction 17–18 px ; métadonnées 11–12 px ; code 13–14 px. Conserver une longueur de lecture de 60–80 caractères.
- Échelle d’espacement : 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Conteneur éditorial max 1240 px, header 68 px, sidebar applicative de référence 244 px.
- Rayons : 6 px petits contrôles, 9 px boutons, 12 px cartes, 14 px schémas. Bordures de 1 px et ombres légères. Pas de rayons gigantesques sauf éléments dont la forme le justifie.
- Site vitrine : header horizontal, hero à deux colonnes lorsque pertinent, sections lisibles, liens et aperçus produits. Application : sidebar sur desktop, navigation compacte mobile, actions rapides, formulaires, tableaux et états persistants.
- Responsive : replier la navigation, adapter la grille au contenu, pas de scroll horizontal hors blocs de code/tableaux ; tester à 375, 768, 1024, 1440 px.

## Motion design — obligatoire, mais maîtrisé
Une interface ADS doit être **vivante**, pas seulement statique. Prévoir des animations dès la conception, avec une finalité compréhensible.
| Interaction | Durée indicative | Intention |
|---|---:|---|
| Hover, focus, press | 120–160 ms | Retour immédiat, léger changement de surface ou position |
| Panneau, onglet, accordéon | 160–240 ms | Montrer le changement d'état |
| Toast, confirmation | 160–240 ms | Rendre le résultat visible |
| Apparition d’une section | 360–520 ms | Opacité + translation verticale 6–14 px |
| Entrée de page/hero | 520–700 ms | Introduire le contenu sans retarder l’usage |
| Séquence de schéma | Selon le sens | Montrer les flux ou une transition de système |

Courbe commune `cubic-bezier(.22,1,.36,1)`. Décalages de 40–80 ms entre éléments proches, limités à environ 200 ms. Utiliser principalement transform et opacity, pas d’animation de layout coûteuse. IntersectionObserver pour les révélations progressives, contenu visible sans JS. Pas de défilement capturé, pas de parallaxe agressive, pas de curseur personnalisé ni d’intro bloquante. Les animations infinies doivent être rares, utiles, et contrôlables si nécessaire. Respecter `prefers-reduced-motion` : supprimer les mouvements non essentiels et afficher le contenu immédiatement. Une animation ne doit jamais être le seul moyen de comprendre un état.

## Composants et états
Les boutons primaires utilisent l’accent pétrole/cyan ; secondaires bordés ; actions destructrices explicites. Fournir focus visible, hover, pressed, disabled, busy, erreur et succès selon le besoin. Formulaires avec vrais labels, erreurs actionnables et validation explicite. Navigation avec page active, lien d’évitement et menu accessible. Les filtres indiquent leurs résultats et permettent la remise à zéro. Prévoir états vides, chargement, erreur, succès, confirmation et restauration si pertinente. Les modales doivent rendre le focus à l'élément d’origine. Utiliser du HTML sémantique avant ARIA.

## Anti-esthétique IA
Pas de violet néon par défaut, glassmorphism systématique, bento grid répétitive, pictogrammes décoratifs dans chaque carte, badges partout, fond animé sans fonction, titres marketing creux, emojis comme système d’icônes, dégradés saturés ou illustrations pseudo-techniques aléatoires. Une grille ou un halo Blueprint est autorisé si discret et pertinent. Les schémas décrivent un vrai fonctionnement. Varier les compositions selon le contenu. Favoriser les vrais aperçus, un texte précis et une finition cohérente.

## Accessibilité, performance, sécurité
Cible WCAG 2.2 AA : vérifier contrastes (4,5:1 texte courant, 3:1 grand texte et éléments graphiques essentiels), parcours clavier, focus, noms accessibles, zoom et réduction du mouvement. Utiliser des zones tactiles confortables. Ne pas bloquer le rendu par une animation ou dépendance ; privilégier CSS et JS natifs, SVG utiles, chargement différé et assets locaux. Ne jamais présenter localStorage ou GitHub Pages comme un contrôle d’accès. Pas de données sensibles dans les sources, URL, logs ou stockage public. Toute authentification doit être conçue séparément.

## Critères d’acceptation d’un projet
1. Palette et typographies ADS appliquées aux deux thèmes, sans couleurs arbitraires.
2. Layout adapté au produit, lisibilité, cohérence et identité sans apparence de template IA.
3. Micro-interactions et entrées de sections fluides, reduced motion fonctionnel.
4. Navigation, boutons, filtres, formulaires, états vides/erreurs et persistance réellement fonctionnels selon le besoin.
5. Responsive et clavier vérifiés ; contrastes mesurés ; aucun débordement inattendu.
6. Pas de lien mort, d’erreur console ni de données fictives non signalées ; documentation et procédure de lancement incluses.
7. Montrer des captures réelles des écrans principaux et signaler les vérifications non effectuées.

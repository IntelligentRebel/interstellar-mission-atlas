<p align="center"><img src="docs/screenshots/fr/01_local.jpg" alt="Interstellar Mission Atlas" width="100%"></p>

<h1 align="center">Interstellar Mission Atlas</h1>
<p align="center"><b>Combien de temps pour aller à Tau Ceti ? Choisissez un moteur, une étoile, et vous saurez.</b><br>
25 systèmes de propulsion, de Voyager au moteur Epstein, envoyés vers 112 000 étoiles réelles, dans votre navigateur.</p>

<p align="center"><a href="https://intelligentrebel.github.io/interstellar-mission-atlas/"><b>▶ L'ouvrir dans le navigateur</b></a> · <a href="README.md">English version</a></p>

---

Voyager atteindrait Tau Ceti en 210 000 ans environ. Le vaisseau générationnel mormon de *The Expanse*, avec son moteur Epstein, met 99 ans. Le vaisseau à Astrophage de *Projet Dernière Chance* (*Project Hail Mary*) met 14 ans pour les gens restés sur Terre, et bien moins pour son équipage.

L'atlas fait ce calcul pour n'importe quelle étoile du catalogue HYG : Hipparcos, Yale Bright Star et Gliese, soit environ 112 000 étoiles aux positions mesurées, et jusqu'à 440 000 si vous chargez aussi le catalogue Gaia des étoiles proches. Chaque voyage est calculé avec la relativité restreinte, l'équation de la fusée et les vraies limites du vaisseau (carburant, poussée, accélération supportable par un équipage). Cliquez sur une étoile : la carte montre la route, la durée du voyage sur Terre et à bord, et la date d'arrivée.

<p align="center"><img src="docs/screenshots/fr/02_wave.jpg" width="100%"></p>

## Les 25 moteurs

| Famille | Moteurs | Vers Tau Ceti (11,9 années-lumière), réglages par défaut |
|---|---|---|
| Aujourd'hui | Falcon Heavy, Starship, Voyager, voile solaire, propulsion ionique à réacteur à fission, fusion directe | de 33 000 à 540 000 ans |
| Concepts étudiés | Daedalus, Icarus Firefly, Orion rapide, voile laser type Starshot, fusée à antimatière, statoréacteur de Bussard, labo de cinématique de 1 à 20 % de c | de 13 ans (Bussard, scénario de *Tau Zéro*) à 360 ans (Orion) |
| Vaisseaux générationnels | Enzmann, Torus World Ship, Bond–Martin, arche Orion de Dyson, *Aurora* (Kim Stanley Robinson) | de 130 à 4 100 ans |
| Fiction | *The Expanse* (Nauvoo, ou n'importe quelle masse avec le moteur Epstein), *Projet Dernière Chance*, Venture Star d'*Avatar*, flotte trisolarienne du *Problème à trois corps*, distorsion de *Star Trek TNG* | de quelques jours (distorsion) à 740 ans (Trisolariens) |
| Physique spéculative | Une bulle de distorsion en relativité générale, en bac à sable | environ un an |

Chaque préréglage donne sa source (article, livre, épisode) ainsi que la masse, le carburant et l'architecture du vaisseau. Vous pouvez tout modifier : doublez la masse à vide du Nauvoo, divisez l'Astrophage par deux, et regardez ce que ça change au voyage.

## Les outils

<p align="center"><img src="docs/screenshots/fr/03_habitable.jpg" width="49%"> <img src="docs/screenshots/fr/04_wait.jpg" width="49%"></p>

- **Cibles habitables** : les planètes confirmées classées par indice de similarité avec la Terre, avec la durée du voyage pour votre moteur. Filtres pour les étoiles de type solaire, les étoiles avec planètes et les planètes tempérées de la taille de la Terre.
- **Partir ou attendre ?** : si les vaisseaux deviennent plus rapides chaque année, celui qui part trop tôt se fait doubler par ceux qui partent après (le « piège de l'incitation » d'Andrew Kennedy). L'outil trouve la meilleure date de départ.
- **Vague de colonisation** : chaque colonie attend, grandit, puis envoie un vaisseau vers l'étoile convenable la plus lointaine à sa portée. La vague avance d'étoile en étoile sur un modèle de la Voie lactée, suit le disque et les bras, et s'arrête là où les étoiles sont trop espacées pour les vaisseaux. Avec le moteur de *Projet Dernière Chance*, une portée de 10 années-lumière et 500 ans entre deux départs, elle remplit la galaxie en 4 millions d'années environ, moins d'un deux-millième de son âge. C'est le paradoxe de Fermi.
- **Itinéraire** : un voyage en plusieurs étapes, tracé sur la carte, avec la durée de chaque tronçon.
- **Calendrier humain** : dates de départ et d'arrivée, âge du voyageur à l'arrivée (30 ans au départ, réglable) et nombre de générations à bord.
- **Comparatif** : tous les moteurs vers la même étoile, côte à côte ; un clic sur l'un d'eux le sélectionne.
- **Lien** : copie un lien qui rouvre exactement votre simulation (moteur, réglages, étoile, itinéraire).
- **Recherche** par nom, numéro HIP ou Gliese, même avec des fautes (« Toseti » trouve Tau Ceti).

## Ce qui est calculé, et ce qui ne l'est pas

Calculé : la durée des voyages en relativité restreinte (accélération propre constante, croisière, freinage), l'équation de la fusée avec la vraie vitesse d'éjection et le vrai rapport de masse du vaisseau, les limites de poussée et d'accélération, et la position des étoiles d'après l'astrométrie mesurée.

Non calculé : les fenêtres de lancement, les orbites planétaires, la poussière interstellaire, l'assistance gravitationnelle, le mouvement des étoiles pendant le voyage (sauf en mode interception, qui utilise les vitesses mesurées). La vue de la Voie lactée est une reconstruction schématique (100 000 particules dessinées), pas une carte d'étoiles mesurées. Les moteurs de fiction reprennent les chiffres des livres et des films, lus aussi littéralement que possible. Le panneau « Données & modèles » donne chaque source et chaque hypothèse.

## L'utiliser

- **En ligne** : [intelligentrebel.github.io/interstellar-mission-atlas](https://intelligentrebel.github.io/interstellar-mission-atlas/), rien à installer.
- **Téléchargé** : récupérez `interstellar-mission-atlas-<version>.html` sur la page [Releases](https://github.com/IntelligentRebel/interstellar-mission-atlas/releases) et double-cliquez dessus. Au premier lancement, il télécharge une fois le catalogue d'étoiles HYG, que votre navigateur garde ensuite. Une copie téléchargée regarde sur GitHub si une version plus récente existe quand elle s'ouvre (un clic suffit à désactiver cette vérification).
- **Entièrement hors ligne** : une fois le catalogue chargé, « Copie hors ligne » enregistre un seul fichier HTML qui contient le simulateur et le catalogue, pour un ordinateur sans réseau.

Souris : glisser pour tourner, molette pour zoomer, clic droit pour déplacer, clic pour choisir une étoile, double clic pour centrer dessus. Touches : **1** vue 3D, **2** vue de dessus, **3** vue en tranche, **R** retour au Soleil, **Espace** lecture ou pause, **F** plein écran, **H** masquer les panneaux, **?** aide.

L'interface est en français et en anglais ; elle suit la langue de votre navigateur.

## Modifier le fichier

Le simulateur tient dans un seul fichier HTML, sans dépendance. Il refuse d'exécuter tout script intégré qui n'est pas listé, par son empreinte, dans sa Content-Security-Policy. Après avoir modifié un script, mettez les empreintes à jour, sinon la page reste vide :

```
py tools/csp.py index.html --fix
```

(`python3` au lieu de `py` hors Windows.) Une vérification GitHub fait le même test à chaque pull request, et chaque nouvelle version (la balise meta `application-version`) est publiée automatiquement dans les Releases.

## Licence et données

Le simulateur est un logiciel libre sous [licence GNU GPL v3](LICENSE) ou ultérieure. Les catalogues d'étoiles et de planètes ne sont pas dans ce dépôt : ils sont téléchargés depuis leurs sources et gardent leur propre licence, voir [THIRD_PARTY.md](THIRD_PARTY.md).

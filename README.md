# La Juste Conso contre l'IA

Une voiture s'affiche avec son poids, sa puissance et sa cylindrée. Vous devinez sa consommation aux 100 km,
une IA propose aussi la sienne, puis la vraie valeur est révélée : le plus proche marque le point.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `juste_conso.ipynb` | Le notebook du lundi au mercredi : conversion des données, exploration, IA à la main, puis avec scikit-learn |
| `game.py` | Le jeu en console (jeudi) |
| `cars.csv` | 392 voitures de 1970 à 1982 en unités françaises (créé par la première cellule du notebook) |
| `cars_raw.csv` | Le fichier brut Auto MPG en unités américaines (398 voitures) |

## Installation

```
pip install pandas matplotlib scikit-learn
```

## Lancer le jeu

Dans un terminal, depuis le dossier du projet :

```
python game.py
```

Le jeu tire 5 voitures que l'IA n'a jamais vues. Pour chacune, tapez votre estimation en L/100 km
(la virgule est acceptée, par exemple `8,5`). À la fin, le jeu affiche votre erreur moyenne et celle de l'IA.

## Lancer le notebook

Ouvrez `juste_conso.ipynb` dans Jupyter ou VS Code et exécutez les cellules de haut en bas.
La première cellule convertit `cars_raw.csv` (miles par gallon, livres, pouces cubes) en `cars.csv`
(L/100 km, kg, cm³) et garde les 392 voitures et les 6 colonnes de l'énoncé.

## Ce que j'ai compris de ce qu'est une IA

1. Une IA, ici, c'est une formule avec quelques nombres : consommation = a × poids + b × puissance + c × cylindrée + d.
2. « Apprendre », c'est trouver les nombres qui font le moins d'erreurs sur des exemples connus, à la main, par une recherche sur une grille, ou avec une bibliothèque comme scikit-learn.
3. On mesure l'IA sur des voitures qu'elle n'a jamais vues (le test), sinon on se ment sur sa qualité.
4. Notre IA se trompe d'environ 1,2 L/100 km, contre 3,0 pour une « IA » qui répond toujours la moyenne : c'est cette comparaison qui montre qu'elle est bonne.
5. Elle ne connaît que des voitures de 1970 à 1982 : elle ne saurait rien dire d'une voiture d'aujourd'hui.

## Données

Jeu de données [Auto MPG](https://archive.ics.uci.edu/dataset/9/auto+mpg) (UCI Machine Learning Repository, licence CC BY 4.0).

# Problème du sac à dos par backtracking

Exercice Python qui calcule la valeur maximale des objets à emporter sans dépasser la capacité d’un sac. Chaque objet ne peut être retenu qu’une fois.

## Utilisation

```bash
python backpack_backtrack.py
```

Le script n’utilise que la bibliothèque standard. Il affiche trois exemples générés aléatoirement : objets, poids, valeurs, capacité et meilleure valeur trouvée. Les exemples sont des démonstrations, pas une suite de tests automatisés.

## Fonctionnement

[backpack_backtrack.py](backpack_backtrack.py) compare récursivement deux choix pour chaque objet : le laisser ou le prendre, s’il reste assez de place. Il retourne la meilleure valeur, sans reconstruire la liste des objets retenus. Le nombre de combinaisons croît rapidement avec le nombre d’objets.

[backtracking_prez.ipynb](backtracking_prez.ipynb) contient la présentation et les graphiques. Pour réexécuter le notebook, prévoir un environnement Jupyter avec Matplotlib.

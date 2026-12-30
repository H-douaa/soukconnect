# Rapport de mesures · TP5

Prof: Mouhsine Lakhdissi, NOM Prénom :Habraoui Douaa · Date : 30/12/2026 · Machine : processeur Intel Core i5-8350U (1,70 GHz), mémoire 8Go, Python 3.14.6

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n) | environ 1,67 unité |
| Liste triée + bisect | O(log n) | environ 1,67 unité |
| Construction de l'arbre avec des prix déjà triés | O(n) | doubler n multiplie le temps par 2 |

Remarque : ce tableau a été rempli après le lancement des mesures.

## 2. Mesures

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0,3895 | 0,0174 | 0,0015 |
| 10 000 | 30 | 3,0768 | 0,0053 | 0,0015 |
| 100 000 | 39 | 17,1071 | 0,0049 | 0,0021 |

Arbre dégénéré (prix déjà triés) : 111,5 ms pour n = 1 000 ; 709,3 ms pour 2 000 ; 3 203,7 ms pour 4 000.

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

1. Les mesures montrent que lorsque n est multiplié par 100, le temps de recherche linéaire est multiplié par environ 44 au lieu de 100 prévus. Pour l'arbre binaire, le rapport mesuré est de 0,3 au lieu de 1,67, et pour bisect, il est de 1,4 au lieu de 1,67.

2. L'arbre binaire et bisect ont des temps de recherche très petits. Le rapport de 0,3 pour l'arbre est principalement dû aux variations des mesures et au bruit expérimental. Le premier essai donnait un rapport proche de 1. Les écarts peuvent aussi s'expliquer par le cache du processeur et les allocations mémoire. Pour la construction de l'arbre trié, les rapports mesurés sont de 6,4 puis 4,5 lorsque n double, au lieu de 2 prévus.

3. Pour l'écran de produits entre 100 et 300 DH, je recommande une liste triée avec bisect si les données changent rarement, car la recherche est rapide en O(log n). Pour l'arbre binaire, il faut maintenir son équilibre afin de conserver une recherche efficace. Lorsqu'on insère des produits déjà triés dans un arbre non équilibré, chaque insertion peut être plus longue que la précédente. Si n double, il y a deux fois plus d'insertions et chacune peut prendre deux fois plus de temps. Le coût total est donc multiplié par 4, ce qui correspond à une complexité O(n²).

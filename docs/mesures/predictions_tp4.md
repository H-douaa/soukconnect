# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | pile | retirer | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | file | retirer | O(1) |
| Retrouver un produit par sa référence (SKU) | dictionnaire | chercher | O(1) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | retirer | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra environ 100 unités pour 100 000 produits, car sa complexité est O(n).

Remarque : ce tableau a été rempli après le lancement des mesures.
## Mesures

        n | linéaire (ms) |    index (ms) |   pop(0) (ms) |  popleft (ms)
         1000 |       0.06994 |       0.00017 |       0.12400 |       0.06390
        10000 |       2.70661 |       0.00059 |      20.56530 |       3.20510
       100000 |      51.32270 |       0.00043 |    1343.97750 |       7.32900

## Interprétation

- Recherche linéaire : quand n est multiplié par 10, le temps est multiplié par environ 39, puis par 19. J'avais prédit une multiplication par 100 entre 1 000 et 100 000 produits, mais j'ai mesuré environ 734. Le temps augmente bien avec n, mais plus que prévu. Cela peut être dû au cache du processeur ou aux autres tâches exécutées par le PC.
- Index : quand n est multiplié par 100, le temps passe seulement de 0,00017 à 0,00043 ms. Il reste presque constant et ne suit donc pas proportionnellement n. Cela confirme une complexité O(1) en moyenne.
- pop(0) et popleft : pour n = 100 000, pop(0) prend environ 1 344 ms alors que popleft prend seulement 7 ms. pop(0) est donc beaucoup plus lent, car il faut décaler tous les éléments restants, comme lorsqu'on demande à toutes les personnes assises sur des chaises de se déplacer pour libérer la première chaise. Avec popleft, on retire directement le premier élément sans déplacer les autres.
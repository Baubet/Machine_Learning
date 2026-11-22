# Projet 1 : Système expert - Tours de Hanoï

Auteur : Xavier BAUBET

cf. [Notebook associé : Projet_1.ipynb](Projet_1.ipynb)

## Résultats

On part de la situation initiale où les 3 disques sont empilés sur le pic 0 : `[3 2 1] [0 0 0] [0 0 0]`.

L'objectif est d'arriver à la situation finale où les 3 disques sont empilés sur le pic 2 : `[0 0 0] [0 0 0] [3 2 1]`.

Rappel des règles :
- Règle 1 : déplacer du pic 0 vers le pic 1 si possible.
- Règle 2 : déplacer du pic 1 vers le pic 2 si possible.
- Règle 3 : déplacer du pic 2 vers le pic 1 si possible.
- Règle 4 : déplacer du pic 1 vers le pic 0 si possible.
- Métarègle : en cas de conflit, appliquer la règle au plus petit indice.

Avec ses règles, le système expert résout le jeu en **26 coups**, alors que le nombre optimal est de **7 coups** (2^n − 1 pour n disques, soit 2^3 − 1). 

## Ajout de règles

Nouvelles règles :
- Règle 5 : déplacer du pic 0 vers le pic 2 si possible.
- Règle 6 : déplacer du pic 2 vers le pic 0 si possible.

> Ordre par défaut : 1, 2, 3, 4, 5, 6.

Résultats observés :
- A la suite des autres (ordre par défaut), les règles 5 et 6 ne changent rien avec 26 coups.
- En échangeant les règles 1 et 5, le moteur se bloque après 10 coups sur le pic 1 : `[0 0 0] [3 2 1] [0 0 0]`, un mauvais ordre des règles peut donc empêcher le système de trouver une solution.
- En échangeant 1 et 6, le système trouve une solution en 13 coups.

Meilleure configuration observé  : en plaçant la règle 5 en premier (ordre 5, 1, 2, 3, 4, 6), on descend à 9 coups.

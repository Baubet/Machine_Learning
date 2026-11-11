# Projet 3 - Q-learning tabulaire & Deep Q-learning

## Annexe – Formulaire de réponse

Auteur : BAUBET Xavier

## 0. Réglages utilisés
graine, α, γ, ε (formule), nombre de parties, coups au plus, récompenses, pour chaque expérience.

## 1. Environnement

#### 1. Comment avez-vous représenté le plateau ? Quels cas avez-vous testés pour application_action?

cf. [Notebook associé : 1_Environnement_jeu.ipynb](1_Environnement_jeu.ipynb)

> Le plateau est représenté par un tableau contenant deux informations par cellules, un type et la récompoense.  ex : ("dragon", R_dragon)

> Les 4 tests demandés apparaissent à la fin du document.


## 2. Q-learning

#### 1. Résumez votre implémentation (choose_action, onestep, boucle d’apprentissage).

#### 2. Courbe d’apprentissage avec les réglages de référence, table Q finale commentée et politique dessinée.

#### 3. Effet de la pénalité par coup : parcours et nombre de parties pour dépasser 50 % de victoires.

#### 4. Effet de α, γ et ε (courbes moyennes sur au moins 5 apprentissages).


## 3. Deep Q-learning

#### 1. Schéma des blocs : codage de l’état, réseau, ε-greedy, cible, perte, mise à jour, réseau cible.

#### 2. Courbe d’apprentissage et parcours obtenu avec chaque jeu de récompenses.

#### 3. Avec ou sans réseau cible : effet sur la stabilité.

#### 4. Comparaison avec le Q-learning tabulaire (vitesse, temps de calcul, stabilité, valeurs Q).


## 4. Bonus

Résultats et commentaires.


## 5. Perspectives

Des idées d’évolution.
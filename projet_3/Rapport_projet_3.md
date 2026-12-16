# Projet 3 - Q-learning tabulaire & Deep Q-learning

## Annexe – Formulaire de réponse

Auteur : BAUBET Xavier

## 0. Réglages utilisés

Réglages par défaut, utilisés dans toutes les expériences sauf mention contraire :

| Paramètre | Q-learning tabulaire | Deep Q-learning |
|---|---|---|
| Graine | `np.random.seed(0)` | `np.random.seed(0)`, `tf.random.set_seed(0)` |
| Nombre de parties | 1 000 | 1 000 |
| Coups au plus par partie | 10 | 10 |
| α (pas d'apprentissage) | 0,81 | Adam, taux 10^-2 |
| γ (actualisation) | 0,96 | 0,96 |
| ε (exploration) | N / (N + partie), N = 100 | N / (N + partie), N = 200 |
| Récompenses (R_dragon, R_case, R_tresor) | (-1, 0, +1) | (-1, 0, +1) |
| Sortie du plateau (R_case2) | -2 | -2 |
| Réseau | - | 16, 16 (Relu), 4 |

> **Sortie du plateau** : nous utilisons −2 pour que l'agent distingue directement une sortie d'un déplacement sur une case vide, au lieu de l'apprendre seulement par la perte d'un coup.


## 1. Environnement

#### 1. Comment avez-vous représenté le plateau ? Quels cas avez-vous testés pour application_action?

cf. [Notebook associé : 1_Environnement_jeu.ipynb](1_Environnement_jeu.ipynb)

> Le plateau est représenté par un tableau contenant deux informations par cellules, un type et la récompense.  ex : ("dragon", R_dragon)

> Les 4 tests demandés apparaissent à la fin du document.


## 2. Q-learning tabulaire

cf. [Notebook associé : 2_QLearning_tabulaire.ipynb](2_QLearning_tabulaire.ipynb)

#### 2.1. Résumez votre implémentation (choose_action, onestep, boucle d’apprentissage).


> **États** : `mat_q` (16 × 4) est indexée par `num = 4 × ligne + colonne` (l'état `s` du sujet) ; `pos_vers_num` et `num_vers_pos` convertissent avec les positions du plateau.

> **choose_action** : ε-greedy. Avec la probabilité ε, on explore (mouvement aléatoire) ou on exploite avec la meilleure action selon mat_q, et si égalités tirées, on tire au hasard.

> **onestep** : choisit une action, l'applique, puis on applique la mise à jour du Q-learning, cf rappel :`Q(s, a) ← Q(s, a) + α [ r + γ (1 − fin) max Q(s′, ·) − Q(s, a) ]`.

> **apprentissage** : pour chaque partie, ε = N / (N + partie), départ en (0, 0), `onestep` jusqu'à un dragon, le trésor ou 10 coups. On enregistre la victoire et le nombre de coups. `jouer` fait une partie de démonstration après l'apprentissage : toujours la meilleure action (ε = 0), sans modifier `mat_q`, et renvoie le parcours suivi.


#### 2.2. Courbe d’apprentissage avec les réglages de référence, table Q finale commentée et politique dessinée.

![Courbe d'apprentissage](ressources/QLearning_tabulaire_reglages_ref.png)

> **Courbe** : aucune victoire pendant les ~250 premières parties. ε est encore élevé, l'agent joue surtout au hasard et n'atteint jamais le trésor en 10 coups. Dès que le trésor est trouvé, la récompense se propage en arrière de case en case et le taux de victoire monte très vite : 50 % sont dépassés vers la partie 350. La courbe atteint ensuite un plateau entre 70 et 80 % entre les parties 500 et 900 puis après elle augmente pour atteindre un nouveau plateau vers 90% de victoires mais elle reste clairement sous les 100 %.

```py
- Table Q finale :
[[-1.21724221  0.8153727  -1.         -1.21724221]
 [-1.1846273   0.78275779  0.84934656  0.78275779]
 [-1.24549982  0.49302468 -1.          0.8153727 ]
 [-2.         -2.          0.          0.75450023]
 [ 0.          0.          0.          0.        ]
 [ 0.8153727  -1.          0.884736   -1.        ]
 [ 0.          0.          0.          0.        ]
 [ 0.         -1.9278     -0.99995295 -0.9999983 ]
 [-0.99975239  0.884736    0.73090359 -1.986282  ]
 [ 0.84934656  0.9216     -1.          0.84934656]
 [-1.         -1.          0.96        0.884736  ]
 [ 0.          0.          0.          0.        ]
 [ 0.84262299 -0.81       -1.62       -1.9278    ]
 [ 0.          0.          0.          0.        ]
 [ 0.9216      1.         -1.04       -1.        ]
 [ 0.          0.          0.          0.        ]]
```
> **Table Q finale** (lignes = cases `num`, colonnes = haut, droite, bas, gauche) :
> - Les lignes 4, 6, 11, 13 (dragons) et 15 (trésor) restent nulles : la partie s'arrête sur ces cases.
> - On observe que les actions qui sortent du plateau sont en dessous de -1, car nous avons choisis d'ajouter une valeur de -2 pour une sortie hors plateau.
> - Les cases éloignées du chemin (2, 3, 7, 12) sont moins bien estimées, car rarement visitées. Par exemple, l'action de la case 2 et aller vers la case 3 est noté ~0.49, qui est la plus faible valeur positive, donc le système a bien compris que cette action ne faisait pas perdre la partie mais devait le rallonger.

![Politique gloutonne](ressources/politique_reference.png)

> **Politique dessinée** : chaque flèche indique la meilleure action de la case selon la table Q.
> - Toutes les flèches mènent au trésor sans traverser de dragon ni sortir du plateau : quelle que soit la case de départ, l'agent sait rejoindre le trésor.
> - Hors du chemin, les flèches ramènent vers lui : depuis (0,2) et (0,3), l'agent revient par la gauche ; (1,3) remonte en (0,3) ; (2,0) part à droite et (3,0) remonte en (2,0).
> - Depuis le départ, les flèches donnent le parcours (0,0) → (0,1) → (1,1) → (2,1) → (2,2) → (3,2) → (3,3), identique à celui de `jouer` : c'est le plus court chemin (6 coups) et le seul de cette longueur.


#### 2.3. Effet de la pénalité par coup : parcours et nombre de parties pour dépasser 50 % de victoires.

![Effet de la pénalité par coup](ressources/QLearning_tabulaire_penalités_diff.png)

```txt
Résultats : 
R_case = 0 | 50 % dépassés à la partie : [358] | parcours : [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]
R_case = -0.01 | 50 % dépassés à la partie : [228] | parcours : [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]
R_case = -0.05 | 50 % dépassés à la partie : [228] | parcours : [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]
R_case =  -0.2 | 50 % dépassés à la partie : [230] | parcours : [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]
R_case =  -0.4 | 50 % dépassés à la partie : [None] | parcours : [(0, 0), (1, 0)]
```

> **Vitesse** : une pénalité faible (de −0,01 à −0,2) accélère nettement l'apprentissage : 50 % de victoires sont dépassés environ 130 parties plus tôt qu'avec R_case = 0.

> **Parcours** : il ne change pas tant que la pénalité reste faible, car le plus court chemin était déjà le meilleur.

> **Limite** : on remarque qu'avec un taux de pénalité trop élévé, l'agent trouve un résultat où sa meilleur solution est de se diriger sur le premier dragon, car les autres cases doivent avoir une valeur plus inférieur que celles du dragon (-1). 


#### 2.4. Effet de α, γ et ε (courbes moyennes sur au moins 5 apprentissages).


**Effet de α et γ**

![Effet de α et γ](ressources/effet_alpha_gamma.png)

> **Effet sur l'apprentissage** : changer α ou γ ne change rien à la vitesse d'apprentissage : les quatre réglages donnent exactement la même courbe. Les valeurs de la table Q changent, mais pas leur ordre, donc l'agent fait les mêmes choix et joue les mêmes parties.

> **Effet de γ** : baisser γ fait fortement diminuer les valeurs de la table, surtout loin du trésor : depuis le départ, le trésor vaut 0,82 avec γ = 0,96 mais seulement 0,03 avec γ = 0,5. 

> **Effet de α** : baisser α ralentit seulement la correction des valeurs. Le plateau étant déterministe (une action donne toujours le même résultat), cela ne change pas les choix de l'agent.

**Effet de ε**

![Effet de ε](ressources/effet_epsilon.png)

> **ε = 1 (exploration pure)** : l'agent joue toujours au hasard et ne gagne jamais (courbe à 0 %). Faute de victoire, la table n'apprend qu'à éviter les dragons et les sorties : la politique obtenue tourne en rond sans atteindre le trésor.

> **ε = 0 (exploitation pure)** : c'est le réglage le plus rapide qui atteint 100 % de victoires après environ 150 parties.


## 3. Deep Q-learning

#### 3.1. Schéma des blocs : codage de l’état, réseau, ε-greedy, cible, perte, mise à jour, réseau cible.


```mermaid
flowchart LR
    S["Case s<br>(ligne, colonne)"] --> V["Codage one-hot<br>vecteur de 16"]
    V --> Q["Réseau Qθ<br>16 → 16 (ReLU) → 4"]
    Q --> E["ε-greedy<br>hasard ou argmax"]
    E -->|action a| ENV["Plateau<br>application_action"]
    ENV -->|"r, s', fin"| C["Réseau cible Qθ'<br>max Q(s', ·)"]
    C --> Y["Cible<br>y = r + γ(1−fin) max Q(s', ·)"]
    Q -->|"Qθ(s, a)"| L["Perte<br>(y − Qθ(s, a))²"]
    Y --> L
    L --> U["Mise à jour des poids<br>GradientTape + Adam"]
    U -->|nouveaux poids θ| Q
    U -.->|"tous les C coups : θ' ← θ"| C
```
> La case est codée en vecteur one-hot, le réseau donne une valeur Q par action, et ε-greedy choisit l'action. Après le coup, la cible y est calculée avec le réseau cible ; la perte compare y à la seule sortie de l'action jouée, et Adam corrige les poids. Sans réseau cible, Qθ' est le réseau Qθ lui-même.

#### 3.2. Courbe d’apprentissage et parcours obtenu avec chaque jeu de récompenses.

![DQL (−1, 0, +1)](ressources/dql_recompenses_1.png)

> **(−1, 0, +1)** : l'agent ne gagne aucune partie. Il ne trouve jamais le trésor et finit par faire des allers-retours entre deux cases du haut. Le réseau démarre avec des valeurs au hasard, et comme il calcule lui-même ses cibles, il garde des valeurs positives sur des cases qui ne rapportent rien. L'agent croit donc qu'il gagne quelque chose à tourner en rond.

![DQL (−20, −1, +100)](ressources/dql_recompenses_100.png)

> **(−20, −1, +100), sortie −40** : cette fois l'agent apprend et trouve le plus court chemin. Comme chaque coup coûte −1, il n'a plus intérêt à tourner en rond, et une fois le trésor trouvé, le +100 l'attire fortement. Les résultats restent quand même moins bons et plus irréguliers qu'avec la table.

![Perte](ressources/dql_perte_echelle.png)

> **Effet de l'échelle sur la perte** : avec des récompenses 100 fois plus grandes, la perte est beaucoup plus élevée et fait de gros pics. Les erreurs du réseau sont plus grandes, donc les poids sont corrigés plus brutalement et l'apprentissage est moins stable. La perte finit tout de même par baisser vers la fin.


#### 3.3. Avec ou sans réseau cible : effet sur la stabilité.

*Récompenses (−20, −1, +100), sortie −40, graines 0 à 2.*

![Avec ou sans réseau cible](ressources/dql_reseau_cible.png)

> Le réseau cible n'apporte pas d'amélioration visible ici. Les deux versions trouvent le plus court chemin et finissent autour de 65-70 % de victoires, avec autant d'écart entre les graines. Avec le réseau cible, l'apprentissage est même un peu plus lent : la cible n'étant mise à jour que tous les 10 coups, la valeur du trésor remonte moins vite vers le départ.

> Le plateau est sûrement trop petit pour que le réseau cible soit utile. De plus, dans la méthode Deep QLearning d'origine, le réseau cible est toujours utilisé avec une mémoire de rejeu, qui fait apprendre le réseau sur des coups passés tirés au hasard plutôt que sur le dernier coup joué. C'est l'association des deux qui stabilise l'apprentissage ; le réseau cible seul a peu d'effet.


#### 3.4. Comparaison avec le Q-learning tabulaire (vitesse, temps de calcul, stabilité, valeurs Q).

*Mêmes récompenses pour les deux méthodes : (−20, −1, +100), sortie −40, graines 0 à 2.*

| | Q-learning tabulaire | Deep Q-learning |
|---|---|---|
| 50 % de victoires dépassés | vers la partie 250 | vers la partie 450 |
| Temps d'un apprentissage | moins d'une seconde | environ 2 minutes |
| Victoires en fin d'apprentissage | 82 à 87 % | 65 à 70 % |

> **Vitesse et temps de calcul** : la table apprend deux fois plus vite en nombre de parties, et des centaines de fois plus vite en temps. Mettre à jour une case de la table est immédiat, alors que le réseau doit faire un passage et un calcul de gradient à chaque coup.

> **Stabilité** : les deux méthodes trouvent le plus court chemin avec toutes les graines, mais le Deep Q-learning finit plus bas et ses courbes sont plus irrégulières.

> **Valeurs Q** : sur le chemin suivi par l'agent, le réseau retrouve presque exactement les mêmes valeurs que la table (100, 95, 90… jusqu'à environ 77 au départ). En revanche, il se trompe sur les actions peu jouées, comme les sorties du plateau qu'il surestime fortement. Comme les cases partagent les mêmes poids, une correction sur une case modifie aussi les autres. Sur les cases de dragons et le trésor, jamais entraînées, il donne des valeurs sans signification, là où la table reste à 0.

> Sur un plateau de 16 cases, la table est donc plus simple, plus rapide et plus précise. 

cf. [Résultats](ressources/comparaison_tabulaire_deep.txt)
# Projet 2 : les réseaux de neurones

Xavier BAUBET

## Sommaire

1. [Algorithme Perceptron Simple](#1-algorithme-perceptron-simple)
2. [Apprentissage Widrow : ensemble Test 1 / Test 2](#2-apprentissage-widrow--ensemble-test-1--test-2)
3. [Mise en place d'un perceptron Multicouche](#3-mise-en-place-dun-perceptron-multicouche)
4. [Volet Chargement des descripteurs](#4-volet-chargement-des-descripteurs)
5. [Classification par Full Connected](#5-classification-par-full-connected)
6. [Classification par Deep](#6-classification-par-deep)


## 1. Algorithme Perceptron Simple 

cf. [Notebook associé : 1_Perceptron_simple.ipynb](1_Perceptron_simple.ipynb)

### Résultat du code avec logique du OU

#### Sortie console 
```py
Entrées x =  [0, 0]
Potentiel v =  -0.5
Sortie y = -1.0

Entrées x =  [0, 1]
Potentiel v =  0.5
Sortie y = 1.0

Entrées x =  [1, 0]
Potentiel v =  0.5
Sortie y = 1.0

Entrées x =  [1, 1]
Potentiel v =  1.5
Sortie y = 1.0
```

#### Figure
![Plot avec les quatres éléments et la droite de séparation](ressources/Plot_peceptron_simple_logique_OU.png "Plot : Perceptron simple - Logique OU")


## 2. Apprentissage Widrow : ensemble Test 1 / Test 2 

cf. [Notebook associé : 2_Widrow_Hoff.ipynb](2_Widrow_Hoff.ipynb)

### Test 1 - Résultats

Dans ce test, les classes sont linéairement séparables.

* **Pour `batch_size = 1` :** L'erreur décroît de manière continue et progressive, passant de ~6.06 à la première époque à ~0.31 à la 50ᵉ époque. Les poids sont réajustés après chaque exemple individuel, ce qui garantit une descente progressive et stable vers la solution.
* **Pour `batch_size = 50` :** La convergence est nettement plus rapide. L'erreur chute drastiquement dès la première époque (passant de 71.72 à 0.016) pour s'approcher très rapidement de zéro (~0.011 à la 50ᵉ époque). En calculant le gradient sur l'ensemble du jeu de données à chaque époque, l'algorithme trouve la direction d'optimisation globale optimale beaucoup plus efficacement.

#### Sortie console

Pour epoch = 50 et batch_size = 1
```py 
Poids finaux : [0.13782867  2.76123603 -0.33700216]
Erreurs par époque : [6.06568645 2.23004976 1.79508259 1.56224563 1.4033725  1.28190097
 1.18398904 1.10263104 1.03353752 0.97384648 0.9215594  0.87523394
 0.83379997 0.79644422 0.7625355  0.73157483 0.70316135 0.67696842
 0.65272649 0.63021069 0.60923148 0.58962774 0.57126135 0.55401309
 0.53777938 0.52246963 0.50800428 0.49431299 0.4813334  0.46900989
 0.45729273 0.44613726 0.43550324 0.4253543  0.41565748 0.40638282
 0.39750301 0.38899311 0.38083027 0.37299354 0.36546365 0.35822283
 0.3512547  0.34454411 0.33807702 0.33184041 0.32582218 0.32001108
 0.31439661 0.308969]
 ```

Pour epoch = 50 et batch_size = 50
```py 
Poids finaux : [0.52352855  8.02734483 -0.03485558]
Erreurs par époque : [7.17181520e+01 1.62051059e-02 1.60708924e-02 1.59388522e-02
 1.58089331e-02 1.56810846e-02 1.55552576e-02 1.54314046e-02
 1.53094798e-02 1.51894386e-02 1.50712377e-02 1.49548354e-02
 1.48401909e-02 1.47272650e-02 1.46160194e-02 1.45064170e-02
 1.43984218e-02 1.42919988e-02 1.41871140e-02 1.40837346e-02
 1.39818284e-02 1.38813642e-02 1.37823119e-02 1.36846420e-02
 1.35883258e-02 1.34933356e-02 1.33996442e-02 1.33072254e-02
 1.32160535e-02 1.31261034e-02 1.30373511e-02 1.29497727e-02
 1.28633453e-02 1.27780464e-02 1.26938542e-02 1.26107473e-02
 1.25287051e-02 1.24477073e-02 1.23677342e-02 1.22887666e-02
 1.22107856e-02 1.21337731e-02 1.20577112e-02 1.19825825e-02
 1.19083700e-02 1.18350571e-02 1.17626277e-02 1.16910660e-02
 1.16203566e-02 1.15504843e-02]
```

 #### Figure
![Plot - Test 1 (p2_d1)](ressources/Plot_Widrow_test1.png "Plot - Test 1 (p2_d1)")
![Plot - Test 1 - Comparaison batch_size (1 et 50)](ressources/Plot_Widrow_test1_Comparaison_batch_size.png "Plot - Test 1 - Comparaison batch_size (1 et 50)")
![Plot - Test 1 - Evolution Erreur](ressources/Plot_Widrow_test1_Evolution_Erreur.png "Plot - Test 1 - Evolution Erreur")


### Résultats - test 2

Dans ce test, les classes ne sont pas linéairement séparables.

#### Sortie console
Pour epoch = 50 et batch_size = 1
```py 
Poids finaux : [-0.45610518  2.57497643 -0.12952557]
Erreurs par époque : [15.4749993  12.006794   11.98273739 11.86092907 11.74339595 11.64215239
 11.55568371 11.48092249 11.41522745 11.35658779 11.30351287 11.25489655
 11.20990933 11.16792045 11.12844315 11.09109629 11.05557734 11.02164305
 10.98909548 10.95777185 10.92753694 10.89827738 10.86989734 10.84231523
 10.81546104 10.78927439 10.76370286 10.73870069 10.7142278  10.69024887
 10.66673266 10.64365147 10.62098062 10.59869805 10.57678399 10.55522067
 10.53399207 10.51308372 10.49248248 10.47217645 10.45215474 10.43240745
 10.41292548 10.39370049 10.3747248  10.35599131 10.33749346 10.31922516
 10.30118072 10.28335487]
 ```

 #### Figure
![Plot - Test 2 (p2_d2)](ressources/Plot_Widrow_test2.png "Plot - Test 2 (p2_d2)")
![Plot - Test 2 - Evolution Erreur](ressources/Plot_Widrow_test2_Evolution_Erreur.png "Plot - Test 2 - Evolution Erreur")


### Comparaison Test 1 et Test 2 

La courbe du Test 1 chute vers zéro, confirmant un apprentissage effectif, tandis que celle du Test 2 tend vers 10, illustrant la limite d'un modèle linéaire face à un jeu de données plus complexe.

![Plot -Comparaison Evolution 2 - Test 1 & 2](ressources/Plot_Widrow_Comparaison_Evolution_Erreur.png "Plot -Comparaison Evolution 2 - Test 1 & 2")

## 3. Mise en place d’un perceptron Multicouche 

cf. [Notebook associé : 3_Perceptron_multicouche.ipynb](3_Perceptron_multicouche.ipynb)

J’ai complété x par la valeur 1 pour qu’il contienne trois valeurs. J’ai ensuite calculé les sorties des deux neurones cachés, puis celle du neurone de sortie, en appliquant la fonction sigmoïde à chaque fois.

```txt
Pour x = (1, 1) :

Neurone caché 1 :
Somme = -0.5×1 + 2×1 + (-1)×1 = 0.5
Sortie = sigmoïde(0.5) ≈ 0.6225

Neurone caché 2 :
Somme = 0.5×1 + 1×1 + 0.5×1 = 2
Sortie = sigmoïde(2) ≈ 0.8808

Neurone de sortie :
Somme = 2×1 + (-1)×0.6225 + 1×0.8808 ≈ 2.2583
Sortie = sigmoïde(2.2583) ≈ 0.9054

Le résultat numérique obtenu est donc y ≈ 0.9054.
```

Résultats console : 
```py
Résultat multi_perceptron :  0.9053673095402572
```


## 4. Volet Chargement des descripteurs 

cf. [Notebook associé : 4_Descripteurs.ipynb](4_Descripteurs.ipynb)

J’ai employé la méthode fournie pour lire chaque feuille du fichier Excel, chacune correspondant à un descripteur appliqués sur toutes les images. Les données sont ensuite stockées dans une matrice dont le nombre de lignes correspond au nombre d’images et le nombre de colonnes au nombre de caractéristiques du descripteur en question. Enfin, on crée le tableau label qui associe à chaque ligne sa classe, entre 0 et 9 compris.


## 5. Classification par Full Connected

cf. [Notebook associé : 4_Descripteurs.ipynb](4_Descripteurs.ipynb)

### Comparaison qualité de discrimination

> **Configuration** (pour cette sous-partie) : une couche cachée de 16 neurones (relu), adam, 10 epochs, batch_size 32.

Exemple résultat taux d'erreur :
```txt
JCD : accuracy = 0.760, taux d'erreur = 24 %
PHOG : accuracy = 0.335, taux d'erreur = 66 %
CEDD : accuracy = 0.785, taux d'erreur = 21 %
FCTH : accuracy = 0.720, taux d'erreur = 27 %
Fuzzy : accuracy = 0.125, taux d'erreur = 87 %
Tous : accuracy = 0.260, taux d'erreur = 74 %
```

Avec cette configuration, seuls CEDD (78,5 %), JCD (76 %) et FCTH (72 %) obtiennent des résultats corrects. PHOG (33,5 %), Fuzzy (12,5 %) et la concaténation (26 %) échouent : le réseau prédit presque toujours la même classe.


---


Exemple matrice de confusion (descripteur PHOG) :
```txt
PHOG : accuracy = 0.335, taux d'erreur = 66 %
[[ 0  1 13  0  2  0  4  0  0  0]
 [ 0 12  3  1  4  0  0  0  0  0]
 [ 0  4 13  2  1  0  0  0  0  0]
 [ 0  4 10  6  0  0  0  0  0  0]
 [ 0  2  1  1 16  0  0  0  0  0]
 [ 0  2 13  0  2  0  1  0  2  0]
 [ 0  0  1  0  2  0 17  0  0  0]
 [ 0  3 15  0  0  0  0  2  0  0]
 [ 0  7  6  0  2  0  4  0  1  0]
 [ 0  2 12  0  0  0  4  0  2  0]] 
 ```
 
 Ici on peut voir qu'avec le descripteur PHOG, seules 33,5 % des images sont bien classées. La matrice montre un fort biais : la troisième colonne qui représente les monuments est surreprésenté tandis que les classes 0, 5 et 9 ne sont jamais prédites. 
 Ainsi ce descripteur qui décris la forme des contours semble adapté pour reconnaitre les éléments au contours nets (fleurs, dinosaures (les images ont des fonds simples avec deux couleurs), monuments etc) mais beaucoup moins bien pour reconnaitre les espaces trop larges et variées comme les paysages ou scènes de vie.

### Vérification surapprentissage et disparition du gradient

![Plot - Evolution de la loss - Descripteur JCD](ressources/Evolution_loss__Descripteur_JCD.png "Plot - Evolution de la loss - Descripteur JCD")

> La loss d’apprentissage descend jusqu’à presque 0 : le réseau apprend bien, il n’y a donc pas de disparition du gradient.

> La loss de validation atteint son minimum entre les époques 20 et 40, puis remonte légèrement, il y a donc un surapprentissage après ces valeurs. (donc 30 époques = idéal)


### Meilleures combinaisons de mesures

cf. [Fichiers des configurations testées et résultats](ressources/Test_configs_descripteurs.txt "Fichiers des configurations testées et résultats")

> Paramètres étudiés : 
- nombres de neuronnes (couche caché)
- epochs
- batch_size 
- normalisation des données 

**\*Référence** : couche cachée de 64 neurones, 30 epochs, batch_size 32, données normalisées.
Avec les fonctions :
- activation de la couche cachée : relu
- activation de la couche de sortie : softmax
- optimiseur : adam
- fonction de coût : sparse_categorical_crossentropy

| Configuration | Accuracy moyenne*\* | Meilleure accuracy |
|---|---|---|
| ***Référence** | 81.8 | 90.0% (JCD) |
| Sans normalisation | 78.7 % | 89.5% (CEDD) |
| 16 neurones | 78.2% | 88.5% (Tous) |
| 128 neurones | 81.7% | 88.5% (JCD) |
| 10 epochs | 77.6% | 87.0% (Tous) |
| 50 epochs | 82.1% | 89.0% (JCD) |
| batch_size 16 | 80.7% | 89.5% (CEDD) |
| batch_size 128 | 79.7% | 88.0% (Tous) |


> Valeur = Accuracy (%) sur l'ensemble de test (200 images)
**\*\*Accuracy moyenne** : sur les 6 cas (5 descripteurs + concaténation).

Remarques : 
- Nous avons gardé la normalisation comme 'paramètres' de références, car elle était indispensable pour certains descripteurs avec des grandes variations de valeurs (PHOG, Fuzzy). 
- 30 époques ont été choisies par défaut d'après la courbe de loss (cf. figure ci-dessus).

Conclusion :
- Les écarts entre configurations sont faibles. Deux paramètres se distinguent : un nombre d’époques trop faible (10) et l’absence de normalisation font fortement baissé les résultats. 
- JCD apparaît comme le meilleur descripteur : il obtient la meilleure accuracy dans la plupart des configurations et reste stable d’une configuration à l’autre. De plus, ces matrices de confusion montrent qu'il ne bloque pas sur une catégorie, il arrive plutôt bien à reconnaitre n'importe quelles classes.
- La configuration retenue (optimale) est celle de référence : une couche cachée de 64 neurones (relu), 30 epochs, batch_size 32 et des données normalisées. Associée au descripteur JCD, elle donne le meilleur résultat (90 % d’accuracy).


### Analyse par classe (JCD, configuration optimale)

Résultat configuration optimal, descripteur JCD : 
```txt
JCD : accuracy = 0.900, taux d'erreur = 10.0%
[[13  1  5  0  0  0  0  0  0  1]
 [ 0 17  0  1  0  0  0  0  2  0]
 [ 0  1 19  0  0  0  0  0  0  0]
 [ 0  0  0 20  0  0  0  0  0  0]
 [ 0  0  0  0 20  0  0  0  0  0]
 [ 0  0  0  0  0 19  0  0  1  0]
 [ 0  0  0  0  0  0 20  0  0  0]
 [ 0  0  0  0  0  0  0 20  0  0]
 [ 0  4  1  0  0  1  0  0 14  0]
 [ 1  0  0  0  0  0  1  0  0 18]]
 ```

Avec le meilleur discriminateur JCD et la configuration optimale/de référence, 90 % des images de test sont bien classées. 
Quatre classes sont parfaitement reconnues (Bus, Dinosaures, Fleurs, Chevaux). 
Les classes 'Afrique' et 'Montagnes' sont les classes avec le plus d'erreurs, avec respectivement 7 et 6 erreurs.
Les Montagnes sont surtout confondues avec les Plages (4 fois).
L’Afrique est la classe la moins bien reconnue, principalement confondue avec les Monuments (5 fois).


### Comparaison avec l'algorithme KppV

Résultats avec l'algo KppV (avec normalisation) :
```txt
JCD : {'metric': 'manhattan', 'n_neighbors': 3}, accuracy = 77.0%, taux d'erreur = 23.0%
PHOG : {'metric': 'manhattan', 'n_neighbors': 7}, accuracy = 55.5%, taux d'erreur = 44.5%
CEDD : {'metric': 'manhattan', 'n_neighbors': 3}, accuracy = 79.5%, taux d'erreur = 20.5%
FCTH : {'metric': 'manhattan', 'n_neighbors': 5}, accuracy = 72.0%, taux d'erreur = 28.0%
Fuzzy : {'metric': 'euclidean', 'n_neighbors': 1}, accuracy = 66.0%, taux d'erreur = 34.0%
Tous : {'metric': 'manhattan', 'n_neighbors': 1}, accuracy = 79.0%, taux d'erreur = 21.0%
```

Remarques : 
- Pour chaque descripteur, plusieurs valeurs de k (1, 3, 5, 7, 9, 15) et deux distances (euclidienne et Manhattan) ont été testées par validation croisée sur l’ensemble d’apprentissage. 
- Seule la meilleure combinaison est affichée. La distance de Manhattan est retenue dans presque tous les cas, avec de petites valeurs de k (1 à 7), ce qui signifie que seuls les voisins les plus proches sont fiables pour classer une image.
- Ainsi, le KppV obtient de moins bons résultats que la méthode du perceptron multicouche pour tous les descripteurs. 


## 6. Classification par Deep

cf. [Notebook associé : 5_Deep.ipynb](5_Deep.ipynb)


### Comparaison selon les caractéristiques du réseau

Configuration commune : images 128×128, filtres 3×3 (relu), max pooling 2×2, 30 époques, batch_size 32.

- **Nombre de blocs (1, 2, 3)** : les trois réseaux surapprennent (100 % en apprentissage, 79 à 85 % en validation). Chaque bloc ajouté divise le nombre de poids et ralentit la mémorisation. Avec 3 blocs, l'erreur sur la validation augmente au fil des époques : le réseau se trompe de plus en plus sur des images qu'il ne connait pas.
>**On retient 2 blocs** : meilleure accuracy de validation (≈ 85 %) et courbes plus stables.

- cf. résultats :
    - [Conv2D(32) - 1 blocs](ressources/Plot_Deep_1bloc_Conv2D(32).png)
    - [Conv2D(32) - 2 blocs](ressources/Plot_Deep_2bloc_Conv2D(32).png)
    - [Conv2D(32) - 3 blocs](ressources/Plot_Deep_3bloc_Conv2D(32).png)

- **Nombre de filtres (16, 32, 64), avec 2 blocs** : avec 16 filtres, la validation est plus basse (≈ 76 %) et très instable. Avec 64 filtres, le réseau surapprend davantage : l'erreur sur la validation augmente au fil des époques et l'accuracy reste à ≈ 76 %.
>**On retient 32 filtres**

- cf. résultats :
    - [Conv2D(16) - 2 blocs](ressources/Plot_Deep_2bloc_Conv2D(16).png)
    - [Conv2D(32) - 2 blocs](ressources/Plot_Deep_2bloc_Conv2D(32).png)
    - [Conv2D(64) - 2 blocs](ressources/Plot_Deep_2bloc_Conv2D(64).png)

**Réseau retenu** : 2 blocs de convolution + pooling, 32 filtres.

Exemple résultats (2 blocs - 32 filtres) : 
```txt
accuracy = 77.0%, taux d'erreur = 23.0%
[[ 9  1  6  0  0  1  0  0  0  3]
 [ 0 13  4  1  0  0  0  0  2  0]
 [ 3  3 14  0  0  0  0  0  0  0]
 [ 0  0  2 17  0  0  0  0  0  1]
 [ 0  0  0  0 20  0  0  0  0  0]
 [ 0  2  1  1  0 16  0  0  0  0]
 [ 1  0  0  0  0  0 18  0  0  1]
 [ 0  0  0  0  0  0  0 20  0  0]
 [ 0  3  3  0  0  1  0  0 13  0]
 [ 3  0  1  1  0  0  1  0  0 14]]
 ```

Nous avons testé manuellement les paramètres, un par un. Il aurait été possible d'utiliser une recherche par grille pour tester toutes les combinaisons de paramètres, avec l'arrêt précoce (`EarlyStopping`) pour arrêter chaque entraînement au minimum de l'erreur de validation.

---

### Comparaison avec le Full Connected

Les deux méthodes sont évaluées sur les mêmes 200 images de test.

| Méthode | Entrée | Taux d'erreur test |
|---|---|---|
| MLP | tous les descripteurs | 12 % |
| MLP | JCD seul | 14 % |
| Deep (2 blocs, 32 filtres) | images | 23 % |

Deep est moins bon que le MLP. Une partie de l'écart vient du surapprentissage, mais même au meilleur moment de l'apprentissage, Deep reste à environ 15 % d'erreur en validation : il reste en dessous de la méthode Full Connected.

---

### Qualité de la discrimination selon la classe

Réseau Deep retenu (2 blocs, 32 filtres), sur les 200 images de test :

| Classe | Bien classées | Principale confusion |
|---|---|---|
| Afrique | 9/20 | Monuments (6) |
| Plages | 13/20 | Monuments (4) |
| Monuments | 14/20 | Afrique (3), Plages (3) |
| Bus | 17/20 | Monuments (2) |
| Dinosaures | 20/20 | - |
| Éléphants | 16/20 | Plages (2) |
| Fleurs | 18/20 | - |
| Chevaux | 20/20 | - |
| Montagnes | 13/20 | Plages (3), Monuments (3) |
| Plats | 14/20 | Afrique (3) |

Les classes représentant un objet net, souvent sur un fond simple (Dinosaures, Chevaux, Fleurs), sont très bien reconnues. Les erreurs concernent surtout les scènes (Afrique, Plages, Monuments, Montagnes), qui partagent des couleurs/textures proches et sont donc confondues entre elles.

---

### Data augmentation

Ajout de 3 couches de modifications aléatoires au début du réseau : 
```py
layers.RandomFlip("horizontal"),   # retournement gauche-droite
layers.RandomRotation(0.1),        # rotation +/-10 % d'un tour
layers.RandomZoom(0.1),            # zoom +/-10 %
```

Avec modifications aléatoires :
> accuracy = 76.0%, taux d'erreur = 24.0%
![Avec modifications - Conv2D(32) - 2 blocs](ressources/Plot_Deep_2bloc_Conv2D(32)_DataAugment.png)

Sans modifications aléatoires :
> accuracy = 77.0%, taux d'erreur = 23.0%
![Sans modifications - Conv2D(32) - 2 blocs](ressources/Plot_Deep_2bloc_Conv2D(32).png)

Pour 30 epoques : l'accuracy d'apprentissage n'atteint plus 100 % donc le réseau n'apprend plus ses images par cœur et le surapprentissage diminue. Néanmoins, les résultats ne progressent pas (même taux d'erreur). 

Pour 50 époques : l'accuracy de validation reste autour de 80 %, mais sur le test, le taux d'erreur descend à 17 % (contre 23 % sans augmentation).

---

### Limiter le surapprentissage et la disparition du gradient

Réseau de départ : 2 blocs, 32 filtres, data augmentation, 50 époques (17 % d'erreur).

- **Disparition du gradient** : non observée. La loss d'apprentissage diminue dès les premières époques, donc toutes les couches apprennent. Le réseau utilise relu.
- **Surapprentissage** : encore présent (≈ 96 % en apprentissage contre ≈ 80 % en validation). Deux méthodes testés :

| Stratégie | Taux d'erreur test |
|---|---|
| Aucune | 17 % |
| Arrêt précoce (`EarlyStopping`, patience = 5) | 24,5 % |
| Dropout (0.5) | 20 % |
| Dropout (0.2) | 16.5 % |

L'arrêt précoce s'arrête trop tôt (14 époques), la loss de validation varie beaucoup d'une époque à l'autre (80 images seulement). Avec la data augmentation, un Dropout fort (0.5) limite trop l'apprentissage. Un Dropout léger (0.2) donne un résultat équivalent, voir légèrement meilleur.
> **On garde le réseau avec data augmentation seule** (16,5 % d'erreur), même si le gain par rapport à la data augmentation seule reste faible.

---

### Transfer learning

On utilise **ResNet50**, un réseau convolutif déjà entraîné avec ImageNet. On garde ses filtres tels quels (gelés) et on entraîne seulement une nouvelle couche de décision sur nos images.

> accuracy = 98 %, taux d'erreur = **2 %** (4 erreurs sur 200)

![Transfer learning - ResNet50](ressources/Plot_Deep_ResNet50.png)

| Méthode | Taux d'erreur test |
|---|---|
| MLP (Descripteurs JCD) | 12 % |
| Deep | 16,5 % |
| Transfer learning (ResNet50) | **2 %** |

Notre réseau devait apprendre ses filtres avec seulement 800 images. ResNet50 les a appris sur 1,2 million d'images : il sait déjà reconnaître des formes et des objets. Il ne reste qu'à apprendre la décision, ce qui donne de bien meilleurs résultats sans surapprentissage.

Remarques : on garde ses filtres tels quels pour ne pas perdre ce qu'il a appris et éviter un surapprentissage.
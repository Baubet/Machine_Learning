# Projet 2 : les réseaux de neurones

Xavier BAUBET

## 1. Algorithme Perceptron Simple 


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


### Test 1 - Résultats

Dans ce test, les classes sont linéairement séparables.

* **Pour `batch_size = 1` :** L'erreur décroît de manière continue et progressive, passant de ~6.06 à la première époque à ~0.31 à la 50ᵉ époque. Les poids sont réajustés après chaque exemple individuel, ce qui garantit une descente progressive et stable vers la solution.
* **Pour `batch_size = 50` :** La convergence est nettement plus rapide. L'erreur chute drastiquement dès la première époque (passant de 71.72 à 0.016) pour s'approcher très rapidement de zéro (~0.011 à la 50ᵉ époque). En calculant le gradient sur l'ensemble du jeu de données à chaque époque, l'algorithme trouve la direction d'optimisation globale optimale beaucoup plus efficacement.

#### Sortie console

Pour epoch = 50 et batch_size = 1
```py 
Poids finaux : [ 0.13782867  2.76123603 -0.33700216]
Erreurs par époque : [6.06568645 2.23004976 1.79508259 1.56224563 1.4033725  1.28190097
 1.18398904 1.10263104 1.03353752 0.97384648 0.9215594  0.87523394
 0.83379997 0.79644422 0.7625355  0.73157483 0.70316135 0.67696842
 0.65272649 0.63021069 0.60923148 0.58962774 0.57126135 0.55401309
 0.53777938 0.52246963 0.50800428 0.49431299 0.4813334  0.46900989
 0.45729273 0.44613726 0.43550324 0.4253543  0.41565748 0.40638282
 0.39750301 0.38899311 0.38083027 0.37299354 0.36546365 0.35822283
 0.3512547  0.34454411 0.33807702 0.33184041 0.32582218 0.32001108
 0.31439661 0.308969  ]
 ```

Pour epoch = 50 et batch_size = 50
```py 
Poids finaux : [ 0.52352855  8.02734483 -0.03485558]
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

La courbe du Test 1 chute vers zéro, confirmant un apprentissage effectif, tandis que celle du Test 2 forme un plateau, illustrant la limite d'un modèle linéaire face à un jeu de données plus complexe.

![Plot -Comparaison Evolution 2 - Test 1 & 2](ressources/Plot_Widrow_Comparaison_Evolution_Erreur.png "Plot -Comparaison Evolution 2 - Test 1 & 2")

## 3. Mise en place d’un perceptron Multicouche 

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
# Règles classique
import numpy as np
import copy

class Jeu_Hanoi:
  def __init__(self):
    self.pic = np.zeros([3,3],dtype= int)
    self.nombre_palet = np.zeros(3,dtype=int)
    pass

jeu = Jeu_Hanoi()
jeu.nombre_palet[0] = 3
jeu.pic[0,0] = 3
jeu.pic[0,1] = 2
jeu.pic[0,2] = 1
#print(jeu.pic)
#print(jeu.nombre_palet[1])

def convert_uniq(pic):
    total = 0
    for palet in pic:
        if palet == 3:
            total += 100
        elif palet == 2:
            total += 10
        elif palet == 1:
            total += 1
    return total

#convert_uniq(jeu.pic[0])
#convert_uniq(jeu.pic[1])

def nombre_situation(jeu):
  binary = ""
  for pic in jeu.pic:
    tot = convert_uniq(pic)
    if(tot == 0):
      binary += "000"
    elif(tot == 1):
      binary += "001"
    elif(tot == 10):
      binary += "010"
    elif(tot == 11):
      binary += "011"
    elif(tot == 100):
      binary += "100"
    elif(tot == 101):
      binary += "101"
    elif(tot == 110):
      binary += "110"
    elif(tot == 111):
      binary += "111"
    else:
      print("erreur conversion binary")
  #print(binary)
  return int(binary, 2)

# nombre_situation(jeu)

def pic_vide(indice_pic, jeu):
  if jeu.nombre_palet[indice_pic] == 0:
    return True
  else:
    return False

#pic_vide(0,jeu)

def regle_jeu(pic1, pic2, jeu):
  if pic_vide(pic1, jeu):
    return False
  elif pic_vide(pic2, jeu):
    return True
  else:
    disque_pic1 = jeu.pic[pic1, jeu.nombre_palet[pic1] - 1]
    disque_pic2 = jeu.pic[pic2, jeu.nombre_palet[pic2] - 1]

    if disque_pic1 < disque_pic2:
        return True
    else:
        return False

#regle_jeu(0,1,jeu)

def effectue_deplacement(pic1, pic2, jeu):
  #print("- Déplacement : ")
  #print(jeu.pic)
  if regle_jeu(pic1, pic2, jeu):
    disque_pic1 = jeu.pic[pic1, jeu.nombre_palet[pic1]-1]
    jeu.pic[pic1, jeu.nombre_palet[pic1] - 1] = 0
    jeu.pic[pic2, jeu.nombre_palet[pic2]] = disque_pic1
    jeu.nombre_palet[pic1] -= 1
    jeu.nombre_palet[pic2] += 1
    print(jeu.pic[0], jeu.pic[1], jeu.pic[2])
  else:
    print(" - Pas de déplacement ")


# effectue_deplacement(0,2,jeu)
# effectue_deplacement(0,1,jeu)

def situation_non_vue(pic1, pic2, jeu, situation_etudiee):
  temp = copy.deepcopy(jeu)
  effectue_deplacement(pic1, pic2, temp)
  actual = nombre_situation(temp)
  for situ in situation_etudiee :
    if situ == actual:
      return False
  return True

def moteur(jeu):

  situation_etudiee = []
  nombre_coups = 0

  # situation initiale
  situation_etudiee.append(nombre_situation(jeu))

  while True:

      # Règle 1 : 0 -> 1
      if regle_jeu(0, 1, jeu) and situation_non_vue(0, 1, jeu, situation_etudiee):
          effectue_deplacement(0, 1, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 2 : 1 -> 2
      elif regle_jeu(1, 2, jeu) and situation_non_vue(1, 2, jeu, situation_etudiee):
          effectue_deplacement(1, 2, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 3 : 2 -> 1
      elif regle_jeu(2, 1, jeu) and situation_non_vue(2, 1, jeu, situation_etudiee):
          effectue_deplacement(2, 1, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 4 : 1 -> 0
      elif regle_jeu(1, 0, jeu) and situation_non_vue(1, 0, jeu, situation_etudiee):
          effectue_deplacement(1, 0, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      else:
          break

  return nombre_coups


print("Situation initiale :")
print(jeu.pic[0], jeu.pic[1], jeu.pic[2])
print("\n")
nombre_coups = moteur(jeu)
print("Nombre de coups :", nombre_coups)
print("Situation final :")
print(jeu.pic[0], jeu.pic[1], jeu.pic[2])

# Règle avec optimisation
import numpy as np
import copy

class Jeu_Hanoi:
  def __init__(self):
    self.pic = np.zeros([3,3],dtype= int)
    self.nombre_palet = np.zeros(3,dtype=int)
    pass

jeu = Jeu_Hanoi()
jeu.nombre_palet[0] = 3
jeu.pic[0,0] = 3
jeu.pic[0,1] = 2
jeu.pic[0,2] = 1
#print(jeu.pic)
#print(jeu.nombre_palet[1])

def convert_uniq(pic):
    total = 0
    for palet in pic:
        if palet == 3:
            total += 100
        elif palet == 2:
            total += 10
        elif palet == 1:
            total += 1
    return total

#convert_uniq(jeu.pic[0])
#convert_uniq(jeu.pic[1])

def nombre_situation(jeu):
  binary = ""
  for pic in jeu.pic:
    tot = convert_uniq(pic)
    if(tot == 0):
      binary += "000"
    elif(tot == 1):
      binary += "001"
    elif(tot == 10):
      binary += "010"
    elif(tot == 11):
      binary += "011"
    elif(tot == 100):
      binary += "100"
    elif(tot == 101):
      binary += "101"
    elif(tot == 110):
      binary += "110"
    elif(tot == 111):
      binary += "111"
    else:
      print("erreur conversion binary")
  #print(binary)
  return int(binary, 2)

# nombre_situation(jeu)

def pic_vide(indice_pic, jeu):
  if jeu.nombre_palet[indice_pic] == 0:
    return True
  else:
    return False

#pic_vide(0,jeu)

def regle_jeu(pic1, pic2, jeu):
  if pic_vide(pic1, jeu):
    return False
  elif pic_vide(pic2, jeu):
    return True
  else:
    disque_pic1 = jeu.pic[pic1, jeu.nombre_palet[pic1] - 1]
    disque_pic2 = jeu.pic[pic2, jeu.nombre_palet[pic2] - 1]

    if disque_pic1 < disque_pic2:
        return True
    else:
        return False

#regle_jeu(0,1,jeu)

def effectue_deplacement(pic1, pic2, jeu):
  #print("- Déplacement : ")
  #print(jeu.pic)
  if regle_jeu(pic1, pic2, jeu):
    disque_pic1 = jeu.pic[pic1, jeu.nombre_palet[pic1]-1]
    jeu.pic[pic1, jeu.nombre_palet[pic1] - 1] = 0
    jeu.pic[pic2, jeu.nombre_palet[pic2]] = disque_pic1
    jeu.nombre_palet[pic1] -= 1
    jeu.nombre_palet[pic2] += 1
    print(jeu.pic[0], jeu.pic[1], jeu.pic[2])
  else:
    print(" - Pas de déplacement ")


# effectue_deplacement(0,2,jeu)
# effectue_deplacement(0,1,jeu)

def situation_non_vue(pic1, pic2, jeu, situation_etudiee):
  temp = copy.deepcopy(jeu)
  effectue_deplacement(pic1, pic2, temp)
  actual = nombre_situation(temp)
  for situ in situation_etudiee :
    if situ == actual:
      return False
  return True

def moteur(jeu):

  situation_etudiee = []
  nombre_coups = 0

  # situation initiale
  situation_etudiee.append(nombre_situation(jeu))

  while True:

      # Règle 1 : 0 -> 1
      if regle_jeu(0, 1, jeu) and situation_non_vue(0, 1, jeu, situation_etudiee):
          effectue_deplacement(0, 1, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 2 : 1 -> 2
      elif regle_jeu(1, 2, jeu) and situation_non_vue(1, 2, jeu, situation_etudiee):
          effectue_deplacement(1, 2, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 3 : 2 -> 1
      elif regle_jeu(2, 1, jeu) and situation_non_vue(2, 1, jeu, situation_etudiee):
          effectue_deplacement(2, 1, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 4 : 1 -> 0
      elif regle_jeu(1, 0, jeu) and situation_non_vue(1, 0, jeu, situation_etudiee):
          effectue_deplacement(1, 0, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 5 : 0 -> 2
      elif regle_jeu(0, 2, jeu) and situation_non_vue(0, 2, jeu, situation_etudiee):
          effectue_deplacement(0, 2, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      # Règle 6 : 2 -> 0
      elif regle_jeu(2, 0, jeu) and situation_non_vue(2, 0, jeu, situation_etudiee):
          effectue_deplacement(2, 0, jeu)
          situation_etudiee.append(nombre_situation(jeu))
          nombre_coups += 1

      else:
          break

  return nombre_coups


print("Situation initiale :")
print(jeu.pic[0], jeu.pic[1], jeu.pic[2])
print("\n")
nombre_coups = moteur(jeu)
print("Nombre de coups :", nombre_coups)
print("Situation final :")
print(jeu.pic[0], jeu.pic[1], jeu.pic[2])
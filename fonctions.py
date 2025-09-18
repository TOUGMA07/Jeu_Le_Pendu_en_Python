"""Module des fonctions contenant des fonctions pour le jeu pendu"""

from random import randrange # import du module pour générer le nombre aléatoire
from donnees import * # import du module donnees contenant les mots secrets
import os
import pickle

motSecret = ""
motTrouve =""
nom = ""
nombreDeCoupRestant = 8
score = 0
score1 = 0
score_joueur = {}
nombreDeCoup = 0
lettre = False

nombreAleatoire = randrange(len(mots))# Génère un nombre aléatoire en fonction de la liste des mots

listeMotDecouvert = []
motSecret = mots[nombreAleatoire]# Choix du mot secret dans la liste des mots

#Récupération des noms des joueurs et leurs scores sous la forme d'un dictionnaire
def charger_scores():
        if os.path.exists("scores"):    # Vérifie si le fichier scores existe
                scores = {}             # Création d'un dictionnaire vide  
                try:
                        with open("scores", "r") as score_joueur:       # Ouvre le fichier en mode lecture
                                #print('aaaa')
                                #print(score_joueur.read())
                                for ligne in score_joueur:              # Pour chaque ligne du fichier
                                        if '=' in ligne:                # Si la ligne contient "="
                                                nom, score = ligne.strip().split("=",1) # ligne.strip(): supprime les espaces et les sauts de ligne
                                                                                        # .split("=", 1): separe la ligne au premier "=" rencontré
                                                                                        # nom,score=... : Affectation destructurée
                                                scores[nom] = int(score)# On met à jour le dictionnaire scores
                                                print('bbbb')
                                                print(score_joueur.read())
                                        
                                                
                except (KeyError):
                        print("Vous êtes un nouveau joueur")
                except (FileNotFoundError):     # Si le fichier n'existe pas
                        pass                    # Continue silencieusement(pas d'erreur)
        return scores

mon_score = charger_scores()                    # Charge le score le score du joueur
print("score.pkl:",mon_score)
print("type:",type(mon_score))

i = 0
while i < len(motSecret):                       # Detremine le nombre de caractère du motSecret
        listeMotDecouvert.insert(i,"*")         # Remplace les lettres du mot secret avec *
        i += 1
motTrouve = "".join(listeMotDecouvert)          # Fusionne une liste de caractère en une seule
print(listeMotDecouvert)
print(motTrouve)

print("******__ Bienvenue sur le jeu le pendu __*******")
print("Deviner les mots secrets à hui(8) lettres et gagner des points")
print("         ")
print("Quel est votre nom?: ", end=" ")
nom = input()


def verifie_nom_joueur(dictionnaire,nom_joueur):        # fonction vérifiant si le joueur existe dans liste du score
        try:
                for cle, valeur in dictionnaire.items():
                        if nom_joueur == cle:
                                print("Bonjour M.{}, votre dernier score est:{}".format(cle, valeur))
                                return valeur
                        else:
                                dictionnaire[nom_joueur]
        except KeyError:
                print("Bonjour {}! vous êtes un nouveau joueur".format(nom_joueur))
                return 0
score1 = verifie_nom_joueur(mon_score, nom)     # Recupère le score du joueur 
nombreDeCoupRestant += score1 
print("Vous debutez le jeu avec un score: ", nombreDeCoupRestant)

while(motTrouve != motSecret and nombreDeCoupRestant >0):       # Boucle vérifiant si le motSecret est trouvé ou s'il
        while(lettre == False):                                 # reste des coups à jouer.
                print("Quel est le mot secret?:",end=" ")
                caractereEntre = input()
                caractereEntre = caractereEntre[0]              # Selectionne le premier caractère
                if caractereEntre.isalpha() :                   # Vérifie si le caractère est une lettre ou chaine
                        lettre = True
                else :
                        print("Vous devrez saisir une chaine caractere")
                        lettre = False
        i = 0
        lettre = False
        #La boucle while test si le caractère entré se trouve dans le mot secret
        for elt in motSecret:
                if(caractereEntre == elt):
                        listeMotDecouvert[i] = elt
                        lettre = True
                        nombreDeCoup += 1
                i += 1  #on incremente i pour la boucle for
                        # fin du boucle for      
        if(lettre == False):
                nombreDeCoupRestant -= 1
                nombreDeCoup += 1
        lettre = False

        motTrouve = "".join(listeMotDecouvert)
        print(motTrouve)
        print("Le nombre d'essai restant:", nombreDeCoupRestant)# fin de la boucle while

if(motTrouve == motSecret):
        print("Félecitation, vous avez trouvé le mot secret:", motSecret)
        print("M.{} vous avez obtenu un score :{}".format(nom,nombreDeCoupRestant))
        
else:
        print("Desolé,M.",nom," vous n'avez pas trouvé le mot secret:",motSecret)
score = nombreDeCoupRestant

#Mise à jour des scores des  joueurs
def mise_a_jour_score(nom_joueur, points):
        mon_score[nom_joueur] = score
        return mon_score
mon_score = mise_a_jour_score(nom,score)

#mise_a_jour_score(mon_score, nom = score,)
print(type(mon_score))
print(mon_score)
#Enregistrer le nouveau score et le joueur
with open("scores","w") as nouveau_score:
        #nouveau_score[nom] = score
        for nom, score in mon_score.items():
                nouveau_score.write("{}={}\n".format(nom,score))




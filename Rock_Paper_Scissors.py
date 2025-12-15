# Module random

import random

# Rock Paper Scissors
# les variables
paper = '''
           ___..__
  __..--""" ._ __.'
              "-..__
            '"--..__";
 ___        '--...__"";
    `-..__ '"---..._;"
          """"----'         '''    



scissors = '''     
    | | / )
    | |/ /
   _|__ /_
  / __)-' )
  \  `(.-')
   > ._>-'
  / \/
 '''


rock = '''     _
       .'@/   \@'.
      //  \___/  \\
     |@\__/a@a\__/a|
     |a/  \@@@/  \@|
      \\__/   \__//
       `.a\___/a.'   
         '''
# Liste des elements de jeu
elements_jeu = [rock, paper, scissors] 

# choix  ordianteur et joueur avec le code ASCII
# 1.Choix de joueur
choix_1 = int (input (" What do you choose ? Type 0 for rock, 1 for paper or 2 for scissors\n")) 
# 2.Affichage de code ASII
if choix_1 >= 0 and choix_1 <= 2 :
    print (elements_jeu[choix_1])
# 3. Choix de l'ordinateur
choix_2 =   random.randint(0 , 2)
# 4.Affichage de code ASII
print ("Computer choose ")
print (elements_jeu[choix_2])

# Regle de jeu
if choix_1 >= 3 or choix_1 < 0 : # si le joureur a entré un num != de 0 1 2
    print ("Invalid number ! Computer wins")
elif choix_1 == 0 and choix_2 == 2 :
    print ("You win !")
elif choix_2 > choix_1 :
    print ("You lose")
elif choix_1 == 2 and choix_2 == 0 :
    print ("You win !")
elif choix_1 > choix_2 :
    print ("You win")
elif choix_1 == choix_2 :
    print ("It's a draw")
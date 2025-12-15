import random

# commencer le jeu :
pv_user = 50
pv_ennemi = 50
potions = 3
new_potions = ""
score_ennemi = ""
attaque = 0
degats_infliges_ennemi = 0
 
while pv_ennemi > 0 and pv_user > 0:
       
    choix_utilisateur = input("Souhaitez-vous attaquer (1) ou utiliser une potion (2) ? \n")
 
    if choix_utilisateur == "1":
        # 1. Stocker la valeur aléatoire des dégâts
        degats_infliges_user = random.randint(5, 10)   # 5 à 10
        degats_infliges_ennemi = random.randint(5, 15) # 5 à 15
 
        # 2. Appliquer ces dégâts
        pv_user -= degats_infliges_ennemi

        # ta logique  'attaque' 
        if attaque == 0:
            pv_ennemi -= degats_infliges_user
     
 
        # 3. Afficher le résultat
        print(f"Vous avez infligé **{degats_infliges_user}** points de dégâts à l'ennemi.")
        print(f"L'ennemi vous a infligé **{degats_infliges_ennemi}** points de dégâts.")
        print(f"Il vous reste {pv_user} point(s) de vie")
        print(f"Il reste {pv_ennemi} point(s) de vie à l'ennemi")
        print("-" * 50)
 
    elif choix_utilisateur == "2":
        # vérifier d'abord s'il reste des potions
        if potions <= 0:
            print("Vous n'avez plus de potions ...")
            # on revient au début du tour
            continue
       
        # 4. Stocker la valeur aléatoire des potions
        pv_user_bonus = random.randint(15, 50)
        pv_user += pv_user_bonus
        potions -= 1
        new_potions = potions
       
        # 5. Afficher la valeur de potion
        print(f"Vous avez récupéré {pv_user_bonus} points de vie ({new_potions} potion(s) restante(s))")
        print(f"Il vous reste {pv_user} point(s) de vie")
        print(f"Il reste {pv_ennemi} point(s) de vie à l'ennemi")
        print("-" * 50)
 
    else:
        print("Choix invalide, veuillez taper 1 ou 2.")
        continue  # on ne laisse pas l’ennemi jouer si le choix est mauvais

# 👉 Ici, la boucle est terminée : soit le joueur, soit l'ennemi est mort

if pv_ennemi <= 0 and pv_user > 0:
    print("FÉLICITATIONS ! Vous avez vaincu l'ennemi. **Vous avez gagné !**")
elif pv_user <= 0 and pv_ennemi > 0:
    print("L'ennemi vous a vaincu. **Vous avez perdu !**")
else:
    # Cas très rare si les deux tombent à 0 en même temps avec ta logique actuelle
    print("Fin du jeu.")

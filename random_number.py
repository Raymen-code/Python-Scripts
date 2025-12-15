import random

# Definir le nombre d'essai
nombre_essai = 5
nombre_alea = random.randint(1, 100) # AJOUT NÉCESSAIRE

print("*** Le jeu du nombre mystère ***")

# Boucle principale
while nombre_essai > 0 :
    print (f'Il te reste {nombre_essai} essai')
    choix = input("devine le nombre : ")

    # Validation et conversion
    if not choix.isdigit():
        print ("Veuillez entrez un nombre valide")
        continue # NE CONSOMME PAS d'essai pour une entrée non numérique

    choix_entier = int(choix) # CONVERSION D'UN STR EN INT

    # DÉCRÉMENTATION (L'essai est consommé)
    nombre_essai -= 1
    
    # LOGIQUE DE COMPARAISON (DOIT ÊTRE DANS LA BOUCLE)
    if choix_entier == nombre_alea:
        print (f"\nBravo! Le nombre mystére était {nombre_alea}.")
        print (f"Tu as trouvé le nombre en {5 - nombre_essai} essais.") # Calcul des essais réussis
        print ("Fin de jeu.")
        break # Sort de la boucle car le joueur a gagné
        
    elif choix_entier > nombre_alea:
        print (f"Le nombre mystére est plus petit que {choix_entier}") # Indice : le nombre mystère est plus petit
        
    elif choix_entier < nombre_alea:
        print (f"Le nombre mystére est plus grand que {choix_entier}") # Indice : le nombre mystère est plus grand

# Vérifier si le joueur a perdu après la sortie de la boucle
if nombre_essai == 0 and choix_entier != nombre_alea:
    print(f"\nDommage, vous n'avez plus d'essais. Le nombre mystère était {nombre_alea}.")
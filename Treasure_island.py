# affichier le message de bienvenue 

print ("Welcome to Treasure Island")

# affichier le message de l'objectif

print ("You mission is to find the treasure")

# affichier le message You're at a cross road. Where do you want to go ? 

print ("You're at a cross road. Where do you want to go ? ")

# Choisir entre "left ou right"

print("""Type "left" or "right" """)
input ("")

if input == "right":
    print("Fall into a hole.Game Over.")
else : 
    print ("You've come to a lake.There is an island in the middle of the lake")

#Choisir entre "swim ou wait"

print ("""Type "wait" to wait for a boat.Type "swim" to swim across""")
input ("")

if input == "swim":
    print ("Attacked by trout.Game Over.")
else :
    print ("""You arrive at the island unharmed. There is a house with 3 doors\n One red, one yellow and one blue.Which colour do you choose?""")

# Choisir entre "bleu , red ou yellow"
choice = input ("")
if choice == "bleu":
    print("Eaten by beasts.Game Over.")
elif choice == "red":
    print ("Burned by fire.Game Over.")
elif choice == "yellow":
    print ("you win !")
else : 
    print ("Game Over.")
                         ## PY_password generator##
# 1. random
import random 
##################### EASY WAY #####################
# 2. variables
lettres = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*']

# 3. input de la mdp
print("Welcome to password generator")
user_nb_letters =int (input ("How many letter do you want \n"))
user_nb_numbers =int (input ("How many number do you want \n"))
user_nb_symbols =int (input ("How many symbol do you want \n"))

# variable password
password = ""
# boucle
for i in range (0, user_nb_letters) :         
    password = password + random.choice(lettres)
for i in range (0, user_nb_numbers) :
    password = password + random.choice(numbers)
for i in range (0, user_nb_symbols) :
    password = password + random.choice(symbols)
print (password)


##################### HARD WAY #####################

# variable password
liste_password = []
password =""
# boucle
for i in range (0, user_nb_letters) :         
    liste_password.append (random.choice(lettres))
for i in range (0, user_nb_numbers) :
    liste_password.append (random.choice(numbers))
for i in range (0, user_nb_symbols) :
    liste_password.append (random.choice(symbols))
print (liste_password)
random.shuffle(liste_password)
print (liste_password)

for i in liste_password :
    password += i
print (password)
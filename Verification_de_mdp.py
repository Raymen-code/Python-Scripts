mdp = input("Entrez un mot de passe (min 8 caractères) : ")
mdp_trop_court = "votre mot de passe est trop court."

## les condition
# 1 cas de figure : si le mdp est vide
if mdp == "" :
    print(mdp_trop_court.upper())
# 2 cas de figure : si le mdp trop court
elif len(mdp) < 8 :
    print(mdp_trop_court.capitalize())
# 3 cas de figure : si il y a que des nombres
elif mdp.isdigit() : 
    print(mdp_trop_court.replace ("est trop court." , "ne contient que des nombres."))
# 4 cas de figure : le mdp est bon = Inscription OK
else :
    print ("Inscription terminer")
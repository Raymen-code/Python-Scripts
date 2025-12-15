
stages = [ """ 

_______
|/ |
| (_)
| \|/
|  |
| / / 
| _|___ 
""",
"""
_____
|/ |
| (_)
| \|/
|  |
| / 
|
_|___
""",
"""
______
|/      |
|      (_)
|      \|/
|       |
|      
|
_|___
""",
"""
        _______
     |/      |
     |      (_)
     |      \|
     |       |
     |      
     |
    _|___
""",
"""
        _______
     |/      |
     |      (_)
     |       |
     |       |
     |      
     |
    _|___
""",
"""
        _______
     |/      |
     |      (_)
     |       
     |       
     |      
     |
    _|___ 
""",
"""
 _______
|/      |
|      
|       
|       
|      
|
_|___ 
""" ]
# appeler le modul import
import random 
print (''' _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                      ''')
word_list = ['aardvark', 'baboon', 'camel'] 
lives = 6
# choisir un mot au hasard et affichier ce mot                                 
chosen_word = random.choice(word_list)  
print (chosen_word)                     

# palceholder est un variable qui , suite à une condition , va affichier _ selon le nb de mot 
placeholder = ""  

word_len = len(chosen_word)             
for letter_position in range (word_len) : 
    placeholder += "_"                   
print (placeholder)                 
# Condition pour lancer notre boucle 
game_over = False
# Liste qui va contenir les lettres correctes choisi
correct_letter = []

while not game_over :
    guess = input ("Guess a letter \n")  
    print (guess.lower)

    display = ""                      # Variable qui va affichier aprés le choix de user                    
    for i in chosen_word :            # si la lettre est dans le mot donc 
        if i == guess :                      
            display += i              # la lettre va apparetre 
            correct_letter.append(i)  #la liste prend cette lettre                           
        elif i in correct_letter :    # si non si la lettre choisi est dans la liste de lettre choisi (une lettre a ete choisi) donc 
            display+= i               # display prend cette lettre ( continuer a affichier cette lettre)
        else :                        # si non display prend _
            display += "_"   

    print (display)

    if  guess not in chosen_word : # compteur des vies : si user a choisi la mauvaise lettre
        lives-=1                   # lives -1
        if lives == 0 :            # si lives = 0 => game over 
            game_over = True
            print("You lose !")
    
    if "_"not in display :            # si _ n'est pas dans display 
        game_over = True              # condition = le jeu est terminé
        print ("You win.")

    print (stages[lives])

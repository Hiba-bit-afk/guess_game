# Initialisation du nombre à deviner
a = 20

# Initialisation du score du joueur
score = 40

# Boucle principale qui continue tant que le joueur n'a pas deviné ou que le score > 0
while x != a and score > 0:
    
    # Vérifie si l'entrée est hors limites
    if x < 0 or x > 100:
        print("le nombre entre 0 et 100:")  # message d'erreur
    
    # Vérifie si l'entrée est plus grande que le nombre à deviner
    elif x > a:
        print("Oups, entrer un nombre plus petit.")  # conseil pour l'utilisateur
    
    # Vérifie si l'entrée est plus petite que le nombre à deviner
    elif x < a:
        print("Oups, entrer un nombre plus grand.")  # conseil pour l'utilisateur
    
    # Demande une nouvelle entrée à l'utilisateur
    x = int(input("donner a:"))
    
    # Réduit le score de 10 points à chaque essai
    score = score - 10

# Après la boucle, vérifie si le joueur a encore des points
if score > 0:
    print("bravo, votre score est", score)  # félicitations
else:
    print("vous avez perdu votre score est", score)  # message de défaite

    # Demande à l'utilisateur s'il veut rejouer
    reponse = input("voulez-vous jouer encore ? (oui/non): ")
    
    # Si la réponse est non, affiche au revoir
    if reponse == "non":
        print("bye")
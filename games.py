
import keyboard
import time

niveaux = [
    [
        "#######",
        "#     #",
        "# @$. #",
        "#     #",
        "#######",
    ],

    [
        "########",
        "#      #",
        "#  .   #",
        "#  $   #",
        "#  @   #",
        "#      #",
        "########",
    ],

    [
        "########",
        "#      #",
        "# ..   #",
        "# $$   #",
        "#  @   #",
        "#      #",
        "########",
    ]
]

numero_niveau = 0

# On commence le jeu
while numero_niveau < len(niveaux):

    niveau = [list(ligne) for ligne in niveaux[numero_niveau]]

    # On cherche les cibles et le joueur
    cibles = []

    for y in range(len(niveau)):
        for x in range(len(niveau[y])):

            if niveau[y][x] == ".":
                cibles.append((x, y))

            elif niveau[y][x] == "@":
                joueur_x = x
                joueur_y = y

    print("\n============================")
    print("BIENVENUE AU NIVEAU", numero_niveau + 1)
    print("============================")

    # Boucle du jeu
    while True:

        print("\n")

        for ligne in niveau:
            print("".join(ligne))

        print("Utilise les flèches pour jouer")
        print("Appuie sur ECHAP pour quitter")

        # On attend une flèche du clavier
        touche = ""

        while touche == "":
            if keyboard.is_pressed("up"):
                touche = "up"
            elif keyboard.is_pressed("down"):
                touche = "down"
            elif keyboard.is_pressed("left"):
                touche = "left"
            elif keyboard.is_pressed("right"):
                touche = "right"
            elif keyboard.is_pressed("esc"):
                print("Fin du jeu !")
                raise SystemExit

            time.sleep(0.05)

        nouveau_x = joueur_x
        nouveau_y = joueur_y

        # Déplacements avec les flèches
        if touche == "up":
            nouveau_y -= 1
        elif touche == "left":
            nouveau_x -= 1
        elif touche == "down":
            nouveau_y += 1
        elif touche == "right":
            nouveau_x += 1

        # On attend que la touche soit relâchée
        while keyboard.is_pressed(touche):
            time.sleep(0.05)

        # Vérification des limites
        if (nouveau_y < 0 or nouveau_y >= len(niveau)
                or nouveau_x < 0
                or nouveau_x >= len(niveau[nouveau_y])):
            continue

        case = niveau[nouveau_y][nouveau_x]

        # Le joueur avance sur une case vide ou une cible
        if case == " " or case == ".":

            if (joueur_x, joueur_y) in cibles:
                niveau[joueur_y][joueur_x] = "."
            else:
                niveau[joueur_y][joueur_x] = " "

            niveau[nouveau_y][nouveau_x] = "@"

            joueur_x = nouveau_x
            joueur_y = nouveau_y

        # Le joueur rencontre une caisse
        elif case == "$":

            derriere_x = nouveau_x + (nouveau_x - joueur_x)
            derriere_y = nouveau_y + (nouveau_y - joueur_y)

            # Vérification des limites derrière la caisse
            if (derriere_y >= 0 and derriere_y < len(niveau)
                    and derriere_x >= 0
                    and derriere_x < len(niveau[derriere_y])):

                derriere = niveau[derriere_y][derriere_x]

                if derriere == " " or derriere == ".":

                    niveau[derriere_y][derriere_x] = "$"

                    if (joueur_x, joueur_y) in cibles:
                        niveau[joueur_y][joueur_x] = "."
                    else:
                        niveau[joueur_y][joueur_x] = " "

                    niveau[nouveau_y][nouveau_x] = "@"

                    joueur_x = nouveau_x
                    joueur_y = nouveau_y

        # Vérification de la victoire
        caisses_placees = 0

        for x, y in cibles:
            if niveau[y][x] == "$":
                caisses_placees += 1

        if caisses_placees == len(cibles):

            print("\nBRAVO ! TU AS GAGNÉ LE NIVEAU", numero_niveau + 1)
            break

    # Passage au niveau suivant
    numero_niveau += 1

    if numero_niveau < len(niveaux):

        input("\nAppuie sur Entrée pour continuer...")

        print("\n************************")
        print("FÉLICITATIONS !")
        print("TU PASSES AU NIVEAU", numero_niveau + 1)
        print("************************")

# Fin du jeu
print("\n================================")
print("FÉLICITATIONS !")
print("TU AS TERMINÉ TOUS LES NIVEAUX !")
print("================================")

from graphics_nsi import*


def main1():
    init_graphic(600,800,"exemple introductif")

# On définit notre fenetre graphique

    draw_fill_rectangle(Point(300,400),600,800,gray)

# On établit un fond de couleur argenté

    draw_fill_rectangle(Point(300,400),300,600,silver)


# On dessine la base de la calculatrice

    draw_fill_rectangle(Point(300,200),300,100,silver)
    draw_fill_rectangle(Point(300,600),300,100,silver)
    draw_fill_rectangle(Point(150,400),100,500,silver)
    draw_fill_rectangle(Point(450,400),100,500,silver)

# On dessine un rectangle au-dessus et un rectangle en-dessous afin de créer plus tard des bords arrondis
# On crée les bords arrondis à l'aide de cercle

    draw_fill_circle(Point(150,150),50,silver)
    draw_fill_circle(Point(450,150),50,silver)
    draw_fill_circle(Point(150,650),50,silver)
    draw_fill_circle(Point(450,650),50,silver)

# On défini une nouvelle couleur pour l'affichage de la calculatrice

    def couleur_RGB(r,g,b) :
        r=pygame.Color(255,0,0)
        g=pygame.Color(0,255,0)
        b=pygame.Color(0,0,255)
        return pygame.Color(211,235,207)


    draw_fill_rectangle(Point(300,250),300,150,pygame.Color(211,235,207))


    draw_rectangle(Point(300,250),300,150,black)
    draw_fill_rectangle(Point(300,300),300,50,white)


# On dessine l'écran de le calculatrice (l'endroit où le nombres de mouvements, l'objectif à atteindre, le niveau et les calculs seront affichés)

    draw_rectangle(Point(300,300),300,50,black)
    draw_line(Point(300,275),Point(300,325),black)

# On crée les cases pour les nombres et les additions, soustractions, Multiplications, résultat, AC et Menu

    b=400
    for i in range(1,4):
        i=100+100*i
        draw_fill_rectangle(Point(i,b),90,90,gold)
        draw_rectangle(Point(i,b),90,90,black)
    c=500
    for i in range(1,4):
        i=100+100*i
        draw_fill_rectangle(Point(i,c),90,90,gold)
        draw_rectangle(Point(i,c),90,90,black)

    d=600
    for i in range(1,2):
        i=100+100*i
        draw_fill_rectangle(Point(i,d),90,90,gold)
        draw_rectangle(Point(i,d),90,90,black)

    draw_fill_rectangle(Point(300,600),90,90,gray)
    draw_rectangle(Point(300,600),90,90,black)

    draw_fill_rectangle(Point(400,600),90,90,orange)
    draw_rectangle(Point(400,600),90,90,black)

# On ajoute du texte dans les cases

    aff_pol("Menu",30,Point(260,575),black)
    aff_pol("Objectif:-74",18,Point(325,285),black)
    aff_pol("AC",30,Point(375,575),black)
    aff_pol("0",60,Point(158,188),black)

# On crée les différentes variables qui seront affichés

    NombreMouvements="7"
    Mouvements="Mouvements:"
    Nombre1="2"
    Nombre2="5"
    Nombre3="9"
    Addition="+"
    Soustraction="-"
    Multiplication="*"
    Resultat="="

    aff_pol(Nombre1,33,Point(190,375),black)
    aff_pol(Nombre2,33,Point(290,375),black)
    aff_pol(Nombre3,33,Point(390,375),black)
    aff_pol(Addition,33,Point(190,475),black)
    aff_pol(Soustraction,33,Point(290,475),black)
    aff_pol(Multiplication,33,Point(390,475),black)
    aff_pol(Resultat,33,Point(190,575),black)

    aff_pol(NombreMouvements,18,Point(275,285),black)
    aff_pol(Mouvements,18,Point(155,285),black)

# On crée une chaîne de caractère

    Liste=""

# Mise en place du nombre de mouvements qui baisse

    compteur=8

# Coordonnées des clicks

    for i in range(0,99999999999999999):

# -1 au compteur (mouvements)

        compteur=compteur-1

# On re-dessine un rectangle sur les mouvements pour réécrire le texte et les mouvements -1

        draw_fill_rectangle(Point(225,300),148,48,white)
        aff_pol(str(compteur),18,Point(275,285),black)
        aff_pol(Mouvements,18,Point(155,285),black)

# On affiche dans la console ou en est le compteur et les calculs produits par l'utilisateur


        print("compteur:"+str(compteur))
        print("expression:"+Liste)
        P=wait_clic()

# Touche "Menu" et affiche "Menu"

        if (255 < P.x < 345) and (555 < P.y < 645):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol("Menu",50,Point(158,188),black)
            compteur=compteur+1

# Touche "2" et affiche le nombre dans la calculatrice

        elif (155 < P.x < 245) and (355 < P.y < 445):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol(Nombre1,60,Point(158,188),black)
            if (len(Liste)==0 or Liste[-1] not in "0123456789") and compteur!=0:
                Liste=Liste+Nombre1
            else:
                compteur=compteur+1

# Touche "5" et affiche le nombre dans la calculatrice

        elif (255 < P.x < 345) and (355 < P.y < 445):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol(Nombre2,60,Point(158,188),black)
            if (len(Liste)==0 or Liste[-1] not in "0123456789") and compteur!=0:
                Liste=Liste+Nombre2
            else:
                compteur=compteur+1

# Touche "9" et affiche le nombre dans la calculatrice

        elif (355 < P.x < 445) and (355 < P.y < 445):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol(Nombre3,60,Point(158,188),black)
            if (len(Liste)==0 or Liste[-1] not in "0123456789") and compteur!=0:
                Liste=Liste+Nombre3
            else:
                compteur=compteur+1

# Touche "+" et permet de faire une addition

        elif (155 < P.x < 245) and (455 < P.y < 545):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol(Addition,60,Point(158,188),black)
            if len(Liste)!=0 and Liste[-1] in "0123456789" and compteur!=0:
                Liste=Liste+Addition
            else:
                compteur=compteur+1

# Touche "-" et permet de faire une soustraction

        elif (255 < P.x < 345) and (455 < P.y < 545):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol(Soustraction,60,Point(158,188),black)
            if len(Liste)!=0 and Liste[-1] in "0123456789" and compteur!=0:
                Liste=Liste+Soustraction
            else:
                compteur=compteur+1

# Touche "*" et permet de faire une multiplication

        elif (355 < P.x < 445) and (455 < P.y < 545):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol(Multiplication,60,Point(158,188),black)
            if len(Liste)!=0 and Liste[-1] in "0123456789" and compteur!=0:
                Liste=Liste+Multiplication
            else:
                compteur=compteur+1

# Touche "AC" qui reset la calculatrice, le compteur repart à 8 et tout recommence à 0

        elif (355 < P.x < 445) and (555 < P.y < 645):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            aff_pol("0",60,Point(158,188),black)
            Liste=""
            compteur=8

# Touche "=" qui permet de donner le résultat
# Si le résultat est bon, alors "Bien joué" est affiché
# Au contraire, il faut recommencer

        elif (155 < P.x < 245) and (555 < P.y < 645):
            draw_fill_rectangle(Point(300,226),298,99,pygame.Color(211,235,207))
            compteur=compteur+1
            res = eval(Liste)
            if res==-74:
                aff_pol("Bien joué",60,Point(158,188),black)
            else:
                aff_pol(str(res),60,Point(158,188),black)
        else:
            draw_fill_rectangle(Point(1,1),1,1,gray)
            compteur=compteur+1

    wait_escape()
    return 0
main1()


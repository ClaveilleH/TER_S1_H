#genere labyrinthe symetrique avec boucles sans dead end et ghost house
# labyrinthe representer pas un graphe chaque case = un sommet chaque passage = une arrete pas d'arret = un mur 
#structure de données = liste d'adjacence sous forme de dictionaire 
"""
pb quand on ajoute un circuit ferme on creer des dead end on les supprime mais ducoup ca peut casser un autre circuit ferme (pas tres grave)
pb on laisse des limites de tailles arbitraires dans create_closed_area ou on les mets en parametres 
futur: tunnel (comment faire sans utiliser de coordonees negatifs?) 
"""


import random
import copy
import json
from json_generator import *
import qualite


donnees = {
        "nom" : "labyrinthe pacman"
    }



def listeAdjacence(height : int, width : int) -> dict:
    """
    Fonction qui crée une liste d'adjacence pour un labyrinthe de taille height x width.
    ----------
    :height: hauteur du labyrinthe
    :width: largeur du labyrinthe
    :return: dictionnaire représentant la liste d'adjacence du labyrinthe
    """
    graphe = {} #dictionnaire
    for x in range (width) :
        for y in range (height) :
            graphe[(x,y)] = [] #key -> tuple de coordonnées, value une liste de tuplesr
  
    return graphe


def init_maze(width: int, height: int) -> dict:
    """
    Initialise un labyrinthe vide avec des murs partout.
    ----------
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :return: dictionnaire représentant la liste d'adjacence du labyrinthe
    """
    maze = {
        "width": width,
        "height": height,
        "adjList": {},
        "closedSpaces": [],
        "ghostHouse": [],

    }
    maze["adjList"] = listeAdjacence(height, width)
    return maze

def suppListeVide(listeAdj : dict) -> None:
    """
    Fonction qui supprime les listes vides du dictionnaire de labyrinthe.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: dictionnaire représentant le labyrinthe
    """
    for key in list(listeAdj.keys()):
        if len(listeAdj[key]) == 0 :
            del listeAdj[key]

def get_neighbors(cell: tuple, width: int, height: int) -> list:
    """
    Fonction qui retourne les cellules voisines de cell dans un labyrinthe de taille width x height.
    ----------
    :cell: tuple (x,y) coordonnees de la cellule
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :return: liste des cellules voisines (x,y)
    """
    x,y=cell 
    neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)] #voisins de cell
    valid_neighbors= [(nx,ny) for (nx,ny) in neighbors if 0 <= nx < width and 0 <= ny < height ] #voisins de cell dans la grille
    return valid_neighbors


def link_cells(liste_adj: dict, cella: tuple, cellb: tuple) -> None:
    """
    Creer un passage (une arrete ) entre cella et cellb
    ----------
    :cella: tuple (x,y) coordonnees de la cellule a relier
    :cellb: tuple (x,y) coordonnees de la cellule a relier
    :maze:  liste d'adjacence du labyrinthe
    """
    liste_adj.setdefault(cella, []).append(cellb) #si cella deja dans le dico maze on ajoute a la liste qui lui est asociee cellb sinon on la cree 
    liste_adj.setdefault(cellb, []).append(cella) #si cellb deja dans le dico maze on ajoute a la liste qui lui est asociee cella sinon on la cree 
    

def create_wall(maze: dict, cella: tuple, cellb: tuple) -> None:
    """
    Creer un mur ( pas d'arrete )entre cella et cellb
    -----------
    :cella: tuple (x,y) coordonnees de la cellule a relier
    :cellb: tuple (x,y) coordonnees de la cellule a relier
    :maze:  liste d'adjacence du labyrinthe
    """
    assert cella in maze and cellb in maze, "Both cells must be in the maze."
    assert cellb in maze[cella], "Cells must be connected to create a wall."
    assert cella in maze[cellb], "Cells must be connected to create a wall."
    maze[cella].remove(cellb) #on supprime l arrete entre cella et cellb
    maze[cellb].remove(cella) #on supprime l arrete entre cellb et cella


def random_choice(cell: tuple, cell_precedente: tuple, liste: list) -> tuple:
    """
    essaie pour faire un random ponderé
    ----------
    :cell: tuple (x,y) coordonnees de la cellule
    :cell_precedente: tuple (x,y) coordonnees de la cellule precedente
    :liste: liste des cellules voisines (x,y)
    :return: cellule choisie (x,y)
    """
    cell_tout_droit = (2 * cell[0] - cell_precedente[0], 2 * cell[1] - cell_precedente[1])
    poid_gauche = 1
    poid_droite = 3
    poid_tout_droit = 10
    weights = []
    for neighbor in liste:
        if neighbor == cell_tout_droit:
            weights.append(poid_tout_droit)
        elif (neighbor[0] == cell[0] and neighbor[1] != cell[1]) or (neighbor[0] != cell[0] and neighbor[1] == cell[1]):
            # Voisin à gauche ou à droite
            if (neighbor[0] == cell[0] and neighbor[1] > cell[1]) or (neighbor[0] > cell[0] and neighbor[1] == cell[1]):
                weights.append(poid_droite)  # Voisin à droite
            else:
                weights.append(poid_gauche)  # Voisin à gauche
        else:
            weights.append(1)  # Poids par défaut pour les autres voisins
    # weights = [1 / (abs(cell[0] - neighbor[0]) + abs(cell[1] - neighbor[1]) + 1) for neighbor in liste]
    if cell_tout_droit in liste:
        index = liste.index(cell_tout_droit)
        # weights[index] *= 20  # Double le poids pour la cellule tout droit
    return random.choices(liste, weights=weights)[0]

def create_maze(width: int, height: int) -> dict:
    """
    Génère un labyrinthe parfait (sans boucles ni impasses) en utilisant l'algorithme de backtracking.
    ----------
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :return: dictionnaire représentant la liste d'adjacence du labyrinthe
    """
    res = init_maze(width, height)
    stack = [(0, 0)]
    visited = [(0, 0)]
    cell_precedente = (0,0)
    while stack:
        current_cell= stack[-1]  
        neighbors = get_neighbors(current_cell,width,height)
        unvisited_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in visited ]  # creer conexion avec un voisin pas encore parcouru 
        if unvisited_neighbors:
            # new_cell = random.choice(unvisited_neighbors)
            new_cell = random_choice(current_cell, cell_precedente, unvisited_neighbors)
            visited.append(new_cell)
            link_cells(res["adjList"],current_cell,new_cell)
            stack.append(new_cell)
        else:
            stack.pop()
        cell_precedente = current_cell
    return res


def remove_dead_end(maze: dict, cell: tuple) -> None:
    """
    Supprime un cul-de-sac en cassant un mur aléatoire.
    ----------
    :maze: liste d'adjacence du labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :cell: tuple (x,y) coordonnees de la cellule cul-de-sac
    """
    neighbors = get_neighbors(cell, maze["width"], maze["height"])
    unlinked_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in maze["adjList"][cell]] #liste des murs (pas de conexion = mur )
    new_neighbor = random.choice(unlinked_neighbors) #on casse un mur au hasard (=creer une conexion)
    link_cells(maze["adjList"],cell,new_neighbor)


def is_dead_end(liste_adj: list) -> bool:
    """
    Renvoie True si la cellule est une impasse (1 seul voisin).
    ----------
    :liste_adj: liste des cellules adjacentes (voisines)
    :return: booléen
    """
    return (len(liste_adj)==1) # cellules qui ont 1 voisin donc 3 murs donc dead end 


def create_no_dead_ends_maze(maze: dict) -> None:
    """
    Supprime tous les cul-de-sacs du labyrinthe en cassant des murs aléatoires.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: liste d'adjacence du labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :return: liste d'adjacence du labyrinthe sans cul-de-sacs
    """
    dead_ends = [cell for cell, liste_adj in (maze["adjList"]).items() if  is_dead_end(liste_adj)] # cellules sans issues
    for cell in dead_ends: # on casse un mur au hasard
        remove_dead_end(maze, cell)


def add_closed_area(maze: dict, width_area: int, height_area: int, left_x: int, top_y: int) -> list:
    """
    Ajouter un circuit fermé au labyrinthe en modifiant la liste d'adjacence.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: liste d'adjacence du labyrinthe
    :width_area: largeur du circuit fermé
    :height_area: hauteur du circuit fermé
    :left_x: coordonnée x du coin supérieur gauche du circuit fermé
    :top_y: coordonnée y du coin supérieur gauche du circuit fermé
    :return: liste d'adjacence du labyrinthe avec le circuit fermé ajouté
    """
    closedSpace = listeAdjacence(maze["width"], maze["height"])
    bottom_y = top_y + height_area
    right_x = left_x + width_area 
    for x in range(left_x, right_x ): #on parcour toutes les cases a l interieur du circuit
        for y in range(top_y,bottom_y ):
            current_cell = (x, y)

            if current_cell in maze["adjList"]: #on verifie au cas ou le circuit ferme sort de la grille
                neighbors = get_neighbors(current_cell,maze["width"],maze["height"])
                for neighbor in neighbors: #pour chaque case on veut definir ses murs donc on check ses voisins
                    nx, ny = neighbor
                    if not (left_x <= nx < right_x and bottom_y > ny >= top_y): #si voisin a l exterieur du circuit  on veut un mur 
                        if neighbor in maze["adjList"].get(current_cell, []): #si pas de mur on le construit 
                            create_wall(maze["adjList"],current_cell,neighbor)
                            if len(maze["adjList"][neighbor]) == 1: #si on creer un dead end on le supprime
                                n_neighbors=get_neighbors(neighbor,maze["width"],maze["height"])  #on va casser un mur donc on check la situation actuelle avec les vosins
                                #on garde les voisins qui sont separes de neighbor par un mur donc pas dans la liste d'adjacence associe a neigbor et qui ne sont pas dans le circuit ferme
                                valid_n_neigbhors = [(nnx,nny) for( nnx ,nny )in n_neighbors if( nnx,nny) not in maze["adjList"][neighbor] and not (left_x <= nnx < right_x and bottom_y > nny >= top_y)]
                                new_co=random.choice(valid_n_neigbhors)
                                link_cells(maze["adjList"],new_co,neighbor)
                                # link_cells(closedSpace,new_co,neighbor)
                    else:
                        if neighbor not in maze["adjList"].get(current_cell, []): #a l'interieur du circuit fermé tout est connexe 
                            link_cells(maze["adjList"],current_cell,neighbor)
                            link_cells(closedSpace,current_cell,neighbor)
    suppListeVide(closedSpace) #on supprime les listes vides du circuit ferme
    lst = [ key for key in closedSpace.keys()]
    maze["closedSpaces"].append(lst)
    return closedSpace


def add_closed_area2(maze: dict, width_area: int, height_area: int, left_x: int, top_y: int) -> list:
    """
    Ajouter un circuit fermé au labyrinthe en modifiant la liste d'adjacence.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: liste d'adjacence du labyrinthe
    :width_area: largeur du circuit fermé
    :height_area: hauteur du circuit fermé
    :left_x: coordonnée x du coin supérieur gauche du circuit fermé
    :top_y: coordonnée y du coin supérieur gauche du circuit fermé
    :return: liste d'adjacence du labyrinthe avec le circuit fermé ajouté
    """
    closedSpace = listeAdjacence(maze["width"], maze["height"])
    bottom_y = top_y + height_area
    right_x = left_x + width_area 
    for x in range(left_x, right_x ): #on parcour toutes les cases a l interieur du circuit
        for y in range(top_y,bottom_y ):
            current_cell = (x, y)

            if not current_cell in maze["adjList"]: #on verifie au cas ou le circuit ferme sort de la grille
                continue

            neighbors = get_neighbors(current_cell,maze["width"],maze["height"])
            for neighbor in neighbors: #pour chaque case on veut definir ses murs donc on check ses voisins
                check_neighbour(maze, left_x, top_y, closedSpace, bottom_y, right_x, current_cell, neighbor)
                
    suppListeVide(closedSpace) #on supprime les listes vides du circuit ferme
    maze["closedSpaces"].append(closedSpace)
    return closedSpace

def check_neighbour(maze, left_x, top_y, closedSpace, bottom_y, right_x, current_cell, neighbor):
    """
    Check and update the connection between the current cell and its neighbor.d
    """
    nx, ny = neighbor
    if not (left_x <= nx < right_x and bottom_y > ny >= top_y): #si voisin a l exterieur du circuit  on veut un mur 
        if neighbor in maze["adjList"].get(current_cell, []): #si pas de mur on le construit 
            create_wall(maze["adjList"],current_cell,neighbor)
            if len(maze["adjList"][neighbor]) == 1: #si on creer un dead end on le supprime
                n_neighbors=get_neighbors(neighbor,maze["width"],maze["height"])  #on va casser un mur donc on check la situation actuelle avec les vosins
                            #on garde les voisins qui sont separes de neighbor par un mur donc pas dans la liste d'adjacence associe a neigbor et qui ne sont pas dans le circuit ferme
                valid_n_neigbhors= [(nnx,nny) for( nnx ,nny )in n_neighbors if( nnx,nny) not in maze["adjList"][neighbor] and not (left_x <= nnx < right_x and bottom_y > nny >= top_y)]
                new_co=random.choice(valid_n_neigbhors)
                link_cells(maze["adjList"],new_co,neighbor)
                            # link_cells(closedSpace,new_co,neighbor)
    else:
        if neighbor not in maze["adjList"].get(current_cell, []): #a l'interieur du circuit fermé tout est connexe 
            link_cells(maze["adjList"],current_cell,neighbor)
            link_cells(closedSpace,current_cell,neighbor)



def create_closed_area_maze(maze: dict,housse_width,housse_height, num: int = 1):
    
    assert num >= 1
    width = maze["width"]
    height = maze["height"]
    alignement = random.choice(["horizontal", "vertical"])
    print("Alignement choisi :", alignement)

    margin= 2  # Pour éviter d'être collé aux bords + eviter dead end 
    spacing = 0

    if alignement == "horizontal":
        max_zone_width = (width - (num + 1) * margin) // num
        zone_width = random.randint(2,  max_zone_width)
        zone_height = random.randint(2, height // 4) #arbitraire 

        total_zone_width = num * zone_width
        space = width - total_zone_width
        spacing = space // (num + 1)

        assert (spacing >= margin),"erreur espace réduit "
        midy=height//2

        y = random.choice([i for i in range(2,midy-(housse_height//2)-2)]+[j for j in range(midy+(housse_height//2)+2,height-zone_height-2)])

        for i in range(num):
            x = spacing + i * (zone_width + spacing)
            add_closed_area(maze, zone_width, zone_height, x, y)

    else:  # vertical
        max_zone_height = (height - (num + 1) * margin) // num
        zone_height = random.randint(2, max_zone_height)
        zone_width = random.randint(2,  width // 4)

        total_zones_height = num * zone_height
        remaining_space = height - total_zones_height
        spacing = remaining_space // (num + 1)

        assert (spacing >= margin)
            
        x = random.choice([i for i in range(2,width-(housse_width//2+1)-zone_width-2)])
        print("x",x)

        for i in range(num):
            y = spacing + i * (zone_height + spacing)
            add_closed_area(maze, zone_width, zone_height, x, y)


def create_ghost_house_maze(maze: dict, house_width: int = 1, house_height: int = 1) -> None:
    """
    Ajouter la maison des fantômes au labyrinthe en modifiant la liste d'adjacence.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: liste d'adjacence du labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :return: liste d'adjacence du labyrinthe avec la maison des fantômes
    """
    left_x = maze["width"] - house_width//2 -1
    top_y =  maze["height"] // 2 - house_height // 2
    closedSpace = add_closed_area(maze , house_width,house_height, left_x, top_y)
    # ajoutJson(("GhostHouse"), suppListeVide(closedSpace), donnees)
    # print(closedSpace)
    ghost_houses_cells = [ key for key in closedSpace.keys()]
    # print(ghost_houses_cells)
    maze["ghostHouse"] = ghost_houses_cells
    # return maze


def miroir(mazeDict: dict, fullWidth: int, impair: bool) -> dict:
    """
    Applique une symétrie horizontale à un demi-labyrinthe à partir d'une liste d'adjacence
    pour construire le labyrinthe complet (maze).
    
    :listeA:    liste d'adjacence
    :width:     largeur du demi-labyrinthe ( width = (widthOriginal // 2) + 1)
    :impaire:   booléen

    :return:    labyrinthe complet (maze)
    """
    maze = {}
    listeA = mazeDict["adjList"]
    width = mazeDict["width"]
    if impair :
        for (x,y), voisins in listeA.items():
            maze[(x, y)] = list(voisins)
            for (vx, vy) in voisins:
                maze.setdefault((vx, vy), []).append((x, y))
            if x == width -1 : 
                if (x-1,y) in voisins :
                    maze[(x,y)].append((x+1,y)) 
                    maze.setdefault((x+1,y), []).append((x,y)) 

            else :
                for (vx, vy) in voisins:
                    maze.setdefault((2 * width - 2 - x,  y ),[]).append((2 * width - 2 - vx, vy))
                    maze.setdefault((2 * width - 2 - vx,vy), []).append((2 * width - 2 - x,  y )) 
                
    else : #pair
        for (x,y), voisins in listeA.items():
            if x != width-1 : 
                maze[(x,y)] = list(voisins) #cellule d'origine
                for (vx, vy) in voisins:
                    maze.setdefault((vx,vy), []).append((x,y))

                for (vx, vy) in voisins:
                    maze.setdefault((2 * width - 3 - x,  y ),[]).append((2 * width - 3 - vx, vy))
                    maze.setdefault((2 * width - 3 - vx,vy), []).append((2 * width - 3 - x,  y )) 
    # Nettoyage : suppression des doublons
    for key in maze:
        maze[key] = list(set(maze[key]))

    mazeDict["adjList"] = maze
    mazeDict["width"] = fullWidth

    # miroir sur les closedSpaces
    # new_closedSpaces = []
    # for closedSpace in mazeDict["closedSpaces"]:
    #     new_closedSpace = {}
    #     for (x, y), voisins in closedSpace.items():
    #         new_closedSpace[(x, y)] = list(voisins)
    #         for (vx, vy) in voisins:
    #             new_closedSpace.setdefault((vx, vy), []).append((x, y))
    #         if x == width -1 and impair : 
    #             if (x-1,y) in voisins :
    #                 new_closedSpace[(x,y)].append((x+1,y)) 
    #                 new_closedSpace.setdefault((x+1,y), []).append((x,y)) 

    #         else :
    #             for (vx, vy) in voisins:
    #                 new_closedSpace.setdefault((2 * width - 2 - x,  y ),[]).append((2 * width - 2 - vx, vy))
    #                 new_closedSpace.setdefault((2 * width - 2 - vx,vy), []).append((2 * width - 2 - x,  y )) 
    #     # Nettoyage : suppression des doublons
    #     for key in new_closedSpace:
    #         new_closedSpace[key] = list(set(new_closedSpace[key]))
    #     new_closedSpaces.append(new_closedSpace)
    # mazeDict["closedSpaces"] = new_closedSpaces
    # # miroir sur ghostHouse
    # new_ghostHouse = []
    # for (x, y) in mazeDict["ghostHouse"]:
    #     new_ghostHouse.append((x, y))
    #     if x == width -1 and impair : 
    #         new_ghostHouse.append((x+1,y)) 
    #     else :
    #         new_ghostHouse.append((2 * width - 2 - x,  y ))
    # mazeDict["ghostHouse"] = new_ghostHouse
    

def create_pacman_maze(tailleX: int, tailley: int,house_width=3,house_height=3) -> dict:
    """
    Fonction principale pour créer un labyrinthe de type Pacman.
    ----------
    :taillex: largeur du labyrinthe
    :tailley: hauteur du labyrinthe
    :return: liste d'adjacence du labyrinthe 
    """
    impair = 0
    if ( tailleX % 2 == 1 ) :
        impair = 1
    taillex_demi = tailleX//2 +1
    maze = create_maze(taillex_demi, tailley)
    create_no_dead_ends_maze(maze)
    create_closed_area_maze(maze, random.randint(1,3),house_width, house_height) #entre 1 et 3 circuits fermes
    create_ghost_house_maze(maze, house_width, house_height)
    # maze["adjList"] = miroir(maze["adjList"],taillex_demi, impair)
    # maze["width"] = tailleX
    miroir(maze, tailleX, impair)
    # print("maze generated")
    # print(maze)
    # afficher_maze(maze)
    
    return maze
import validator

def afficher_maze(maze: dict) -> None:
    """
    Affiche le labyrinthe sous forme de liste d'adjacence.
    ----------
    :maze: liste d'adjacence du labyrinthe
    """
    print("Largeur du labyrinthe :", maze["width"], "Hauteur du labyrinthe :", maze["height"])
    print("Liste d'adjacence du labyrinthe :")
    for cell, neighbors in maze["adjList"].items():
        print(f"{cell}: {neighbors}")
    print("\n")
    print("Ghost House cells:", maze.get("ghostHouse", []))
    print("Closed Spaces:", len(maze.get("closedSpaces", [])))
    for i, space in enumerate(maze.get("closedSpaces", [])):
        print(f" Closed Space {i+1}:")
        for cell, neighbors in space.items():
            print(f"  {cell}: {neighbors}")
        print("\n")
    

if __name__ == "__main__":
    import main
    main.main()



    from qualite import *

    # 28 colonnes × 31 lignes
    width = 22
    height = 22
    width, height = 5, 5  # pour test
    width, height = 10, 10  # pour test
    
    maze = create_pacman_maze(width, height)

    quality(maze)    

    ajoutJson("maze",dicoToStr(maze) , donnees)
    # faire pareil pour ghosthouse
    # zones inaccessibles
    # zones accessibles
    # Sauvegarder
    with open("out/maze.json", "w") as f:
        json.dump(donnees, f, indent=4)


    print("✅ Fichier maze.json créé avec succès.")
    #import afficher
    #afficher.Game(create_pacman_maze).main_loop()
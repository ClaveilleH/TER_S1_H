"""
generer labyrinthes symetriques avec boucles zones fermees ghost house sans dead end 
structure de données  = un dico avec comme elements 
    maze un graphe representé par sa liste d'adjacence (un dico)
    height (un entier)
    width (un entier)
    closedSpaces liste des zones fermées = liste des cases appartenant à chaque zone  ( liste de listes de tuples)
    ghost house = liste des cases apartenant à la ghost house (liste de tuples)
"""
# --- compatibilité exécution directe ---
import os, sys
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.api"

import random
import copy
from .qualite import * 
from ..validator import *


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
            graphe[(x,y)] = [] #key -> tuple de coordonnées, value une liste de tuples
    return graphe


def suppListeVide(listeAdj : dict) -> None:
    """
    Fonction qui supprime les listes vides du dictionnaire de labyrinthe.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :listeAdj: dictionnaire représentant le labyrinthe
    """
    for key in list(listeAdj.keys()):
        if len(listeAdj[key]) == 0 :
            del listeAdj[key]


def link_cells(listeAdj: dict, cella: tuple, cellb: tuple) -> None:
    """
    Creer un passage (une arrete ) entre cella et cellb
    ----------
    :cella: tuple (x,y) coordonnees de la cellule a relier
    :cellb: tuple (x,y) coordonnees de la cellule a relier
    :listAdj:  liste d'adjacence du labyrinthe
    """
    assert cella in listeAdj and cellb in listeAdj, "Both cells must be in the maze."
    listeAdj.setdefault(cella, []).append(cellb) #si cella deja dans le dico maze on ajoute a la liste qui lui est asociee cellb sinon on la cree 
    listeAdj.setdefault(cellb, []).append(cella) #si cellb deja dans le dico maze on ajoute a la liste qui lui est asociee cella sinon on la cree 
    

def create_wall(listeAdj: dict, cella: tuple, cellb: tuple) -> None:
    """
    Creer un mur ( pas d'arrete )entre cella et cellb
    -----------
    :cella: tuple (x,y) coordonnees de la cellule a relier
    :cellb: tuple (x,y) coordonnees de la cellule a relier
    :listAdj:  liste d'adjacence du labyrinthe
    """
    assert cella in listeAdj and cellb in listeAdj, "Both cells must be in the maze."
    listeAdj[cella].remove(cellb) #on supprime l arrete entre cella et cellb
    listeAdj[cellb].remove(cella) #on supprime l arrete entre cellb et cella


def get_neighbors(maze: dict,cell: tuple) -> list:
    """
    Fonction qui retourne les cellules voisines de cell dans un labyrinthe de taille width x height.
    ----------
    :cell: tuple (x,y) coordonnees de la cellule
    :maze: le labyrinthe
    :return: liste des cellules voisines (x,y)
    """
    width=maze["width"]
    height=maze["height"]
    closedSpaces=maze["closedSpaces"]
    ghosthouse=maze["ghostHouse"]
    inaccessible=[c for zone in closedSpaces for c in zone]+ghosthouse #ensemble des cellules innacessibles 
    x,y=cell
    neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)] #voisins de cell
    valid_neighbors= [(nx,ny) for (nx,ny) in neighbors if 0 <= nx < width and 0 <= ny < height ] #voisins de cell dans la grille
    accesibles_neighbors = [n for n in valid_neighbors if not n in inaccessible]  # voisins de cell dans la grille est accessibles
    return accesibles_neighbors


def add_closed_area(maze: dict, width_area: int, height_area: int, left_x: int, top_y: int, is_ghost_house=0) -> None:
    """
    Ajouter un circuit fermé au labyrinthe .
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze:  labyrinthe
    :width_area: largeur du circuit fermé
    :height_area: hauteur du circuit fermé
    :left_x: coordonnée x du coin supérieur gauche du circuit fermé
    :top_y: coordonnée y du coin supérieur gauche du circuit fermé
    :is_ghost_house : booleen
    """
    closedSpace = []
    bottom_y = top_y + height_area
    right_x = left_x + width_area 
    for x in range(left_x, right_x ): 
        for y in range(top_y,bottom_y ):
            current_cell = (x, y)
            closedSpace.append((x,y))
            neighbors = get_neighbors(maze,current_cell)
            for neighbor in neighbors: #pour chaque case on veut definir ses murs donc on check ses voisins
                nx, ny = neighbor
                if  (left_x <= nx < right_x and bottom_y > ny >= top_y): #si voisin a l interieur du circuit  on conecte 
                    link_cells(maze["adjList"],current_cell,neighbor)    
    if is_ghost_house:
        maze["ghostHouse"]=closedSpace
    else:
        maze["closedSpaces"].append(closedSpace)

         
def create_closed_area(maze: dict,house_width: int,house_height : int,zone_width: int,zone_height: int,alignement:str, num:int):
    """
    Ajouter des zones fermees alignées  au labyrinthes .
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze:  labyrinthe
    :house_width: largeur de la ghostHouse
    :house_height: hauteur de la ghostHouse
    :zone_width: largeur des zones fermées
    :zone_height: hauteur des zones fermées 
    :alignement : horyzontal ou vertical
    :num :nb de zones fermées
    """
    assert num >=0 ,"ereur : le nombre de zones fermées ne peut être négtaif"
    if num==0:
        return
    width = maze["width"]
    height = maze["height"]
    margin= 1  # Pour éviter d'être collé aux bords + eviter dead end 
    if alignement == "horizontal": 
        max_zone_width = (width - (num + 1) * margin) // num # taille max pour garantir un espacement suffisant entre chaque zone et le contour 
        max_zone_height=( height-house_height)//2-(margin*2) #taille max pour garantir un espacement suffiant avezc la ghosthouse et le contour du maze
        # assert 2<=zone_width and zone_width<=max_zone_width,"erreur: zone width"
        assert 2<=zone_width, "erreur : zone width trop petite"
        assert zone_width<=max_zone_width, "erreur : zone width trop grande"
        # assert 2<=zone_height and zone_height<=max_zone_height, "erreur : zone height"
        assert 2<=zone_height, "erreur : zone height trop petite"
        assert zone_height<=max_zone_height, "erreur : zone height trop grande"
        total_zone_width = num * zone_width
        space = width - total_zone_width
        spacing = space // (num + 1)
        assert (spacing >= margin),"erreur : pas assez d'espace entre chaque zone "
        midy=height//2
        y = random.choice([i for i in range(2,midy-(house_height//2)-2)]+[j for j in range(midy+(house_height//2)+2,height-zone_height-2)])
        for i in range(num):
            x = spacing + i * (zone_width + spacing)
            add_closed_area(maze, zone_width, zone_height, x, y)
    else:  # vertical
        max_zone_height = (height - (num + 1) * margin) // num
        max_zone_width=width-house_width//2 - (margin*2)
        assert 2<=zone_height and zone_height<=max_zone_height, "erreur: zone_heigth"
        assert 2 <= zone_width and zone_width<=max_zone_width,"erreur : zone_width"
        total_zones_height = num * zone_height
        space = height - total_zones_height
        spacing = space // (num + 1)
        assert (spacing >= margin),"erreur : pas asser d'espace entre chaque zone "
        x = random.choice([i for i in range(2,width-(house_width//2+1)-zone_width-2)])
        for i in range(num):
            y = spacing + i * (zone_height + spacing)
            add_closed_area(maze, zone_width, zone_height, x, y)

            
def create_ghost_house(maze: dict, house_width: int , house_height: int ) -> None:
    """
    Ajouter la maison des fantômes au labyrinthe en modifiant la liste d'adjacence.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: le labyrinthe
    :house_width: largeur de la ghostHouse
    :house_height: hauteur de la ghostHouse
    """
    left_x = maze["width"] - house_width//2 -1
    top_y =  maze["height"] // 2 - house_height // 2
    add_closed_area(maze , house_width//2+1,house_height, left_x, top_y,1)


def init_maze(width: int, height: int,house_width: int, house_height: int,zone_width: int,zone_height: int,alignement: str,nb_zone: int) -> dict:
    """
    Initialise un labyrinthe vide avec des murs partout.
    ----------
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :house_width: largeur ghostHouse
    :house_height: hauteur ghostHouse
    :zone_width: largeur zones fermées
    :zone_height: hauteur zones fermées
    :alignement: horizontal ou vertical
    :nb_zone: nombre de zones fermées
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
    print("zone_width:", zone_width, "zone_height:", zone_height)
    create_closed_area(maze,house_width,house_height,zone_width,zone_height,alignement, nb_zone)
    create_ghost_house(maze,house_width,house_height)
    return maze


def random_choice(cell: tuple, cell_precedente: tuple, liste: list) -> tuple:
    """
    faire un random ponderé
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


def create_maze(width: int, height: int,house_width, house_height,zone_width,zone_height,alignement,nb_zone) -> dict:
    """
    Génère un labyrinthe parfait (sans boucles ni impasses) en utilisant l'algorithme de backtracking dans une grille qui contient des zones inaccessibles.
    ----------
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :house_width: largeur ghostHouse
    :house_height: hauteur ghostHouse
    :zone_width: largeur zones fermées
    :zone_height: hauteur zones fermées
    :alignement: horizontal ou vertical
    :nb_zone: nbde zones fermées
    :return: dictionnaire représentant le labyrinthe
    """
    res = init_maze(width,height,house_width, house_height,zone_width,zone_height,alignement,nb_zone)
    stack = [(0, 0)]
    visited = {(0, 0)}
    cell_precedente = (0,0)
    while stack:
        current_cell= stack[-1]  
        neighbors = get_neighbors(res, current_cell)
        unvisited_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in visited ]  # creer conexion avec un voisin pas encore parcouru 
        if unvisited_neighbors:
            # new_cell = random.choice(unvisited_neighbors)
            new_cell = random_choice(current_cell, cell_precedente, unvisited_neighbors)
            visited.add(new_cell)
            link_cells(res["adjList"],current_cell,new_cell)
            stack.append(new_cell)
        else:
            stack.pop()
        cell_precedente = current_cell
    return res


def is_dead_end(liste_adj: list) -> bool:
    """
    Renvoie True si la cellule est une impasse (1 seul voisin).
    ----------
    :liste_adj: liste des cellules adjacentes (voisines)
    :return: booléen
    """
    return (len(liste_adj)==1) # cellules qui ont 1 voisin donc 3 murs donc dead end 


def remove_dead_end(maze: dict, cell: tuple) -> None:
    """
    Supprime un cul-de-sac en cassant un mur aléatoire.
    ----------
    :maze: labyrinthe
    :cell: tuple (x,y) coordonnees de la cellule cul-de-sac
    """
    neighbors = get_neighbors(maze,cell)
    unlinked_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in maze["adjList"][cell]] #liste des murs (pas de conexion = mur )
    new_neighbor = random.choice(unlinked_neighbors) #on casse un mur au hasard (=creer une conexion)
    link_cells(maze["adjList"],cell,new_neighbor)


def create_no_dead_ends_maze(maze: dict) -> None:
    """
    Supprime tous les cul-de-sacs du labyrinthe en cassant des murs aléatoires.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: liste d'adjacence du labyrinthe
    """
    dead_ends = [cell for cell, liste_adj in (maze["adjList"]).items() if  is_dead_end(liste_adj)] # cellules sans issues
    for cell in dead_ends: # on casse un mur au hasard
        remove_dead_end(maze, cell)


def add_closed_area(maze: dict, width_area: int, height_area: int, left_x: int, top_y: int, is_ghost_house=0) -> list:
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
    closedSpace = []
    bottom_y = top_y + height_area
    right_x = left_x + width_area 
    for x in range(left_x, right_x ): #on parcour toutes les cases a l interieur du circuit
        for y in range(top_y,bottom_y ):
            current_cell = (x, y)
            closedSpace.append((x,y))
            if current_cell in maze["adjList"]: #on verifie au cas ou le circuit ferme sort de la grille
                neighbors = get_neighbors(maze, current_cell)
                for neighbor in neighbors: #pour chaque case on veut definir ses murs donc on check ses voisins
                    nx, ny = neighbor
                    if not (left_x <= nx < right_x and bottom_y > ny >= top_y): #si voisin a l exterieur du circuit  on veut un mur 
                        if neighbor in maze["adjList"].get(current_cell, []): #si pas de mur on le construit 
                            create_wall(maze["adjList"],current_cell,neighbor)
                            if len(maze["adjList"][neighbor]) == 1: #si on creer un dead end on le supprime
                                n_neighbors=get_neighbors(maze, neighbor)  #on va casser un mur donc on check la situation actuelle avec les vosins
                                #on garde les voisins qui sont separes de neighbor par un mur donc pas dans la liste d'adjacence associe a neigbor et qui ne sont pas dans le circuit ferme
                                valid_n_neigbhors = [(nnx,nny) for( nnx ,nny )in n_neighbors if( nnx,nny) not in maze["adjList"][neighbor] and not (left_x <= nnx < right_x and bottom_y > nny >= top_y)]
                                new_co=random.choice(valid_n_neigbhors)
                                link_cells(maze["adjList"],new_co,neighbor)
                    else:
                        if neighbor not in maze["adjList"].get(current_cell, []): #a l'interieur du circuit fermé tout est connexe 
                            link_cells(maze["adjList"],current_cell,neighbor)
    if is_ghost_house:
        maze["ghostHouse"]=(closedSpace)
    else:
        maze["closedSpaces"].append(closedSpace)

                
def create_closed_area_maze(maze: dict,house_width,house_height,zone_width,zone_height,alignement, num):
    assert num >0 ,"ereur : le nombre de zones fermées ne peut être négtaif"
    width = maze["width"]
    height = maze["height"]
    margin= 2  # Pour éviter d'être collé aux bords + eviter dead end 
    if alignement == "horizontal": 
        max_zone_width = (width - (num + 1) * margin) // num # taille max pour garantir un espacement suffisant entre chaque zone et le contour 
        max_zone_height=( height-house_height)//2-(margin*2) #taille max pour garantir un espacement suffiant avezc la ghosthouse et le contour du maze
        assert 2<=zone_width and zone_width<=max_zone_width,"erreur: largeur des zones fermées non compatible avec la taille du labyrinthe et le nb de zones demandées"
        assert 2<=zone_height and zone_height<=max_zone_height, "erreur : hauteur des zones fermées non compatible avec la taile du labyrinthe et la taille de la ghosthouse"
        total_zone_width = num * zone_width
        space = width - total_zone_width
        spacing = space // (num + 1)
        assert (spacing >= margin),"erreur : pas assez d'espace entre chaque zone "
        midy=height//2
        y = random.choice([i for i in range(2,midy-(house_height//2)-2)]+[j for j in range(midy+(house_height//2)+2,height-zone_height-2)])
        for i in range(num):
            x = spacing + i * (zone_width + spacing)
            add_closed_area(maze, zone_width, zone_height, x, y)
    else:  # vertical
        max_zone_height = (height - (num + 1) * margin) // num
        max_zone_width=width-house_width//2 - (margin*2)
        assert 2<=zone_height and zone_height<=max_zone_height, "erreur: zone_heigth"
        assert 2 <= zone_width and zone_width<=max_zone_width,"erreur : zone_width"
        total_zones_height = num * zone_height
        space = height - total_zones_height
        spacing = space // (num + 1)
        assert (spacing >= margin),"erreur : pas asser d'espace entre chaque zone "
        x = random.choice([i for i in range(2,width-(house_width//2+1)-zone_width-2)])
        for i in range(num):
            y = spacing + i * (zone_height + spacing)
            add_closed_area(maze, zone_width, zone_height, x, y)
            
            
def create_ghost_house_maze(maze: dict, house_width: int , house_height: int ) -> None:
    """
    Ajouter la maison des fantômes au labyrinthe en modifiant la liste d'adjacence.
    Modifications : le dictionnaire est modifié en place.
    ----------
    :maze: liste d'adjacence du labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    :return: liste d'adjacence du labyrinthe avec la maison des fantômes
    """
    assert house_width
    left_x = maze["width"] - house_width//2 -1
    top_y =  maze["height"] // 2 - house_height // 2
    add_closed_area(maze , house_width//2+1,house_height, left_x, top_y,1)
  
  
def miroir_list_de_list(closedSpaces,impair,width):
    if impair :
        for closedSpace in list(closedSpaces):
            closedSpace_miroir=[]
            for (x,y) in closedSpace:
                if x == width -1 and (x-1,y) in closedSpace :
                    closedSpace_miroir.append((x+1,y)) 
                else:
                    closedSpace_miroir.append((2 * width - 2 - x,  y ))
            closedSpaces.append(closedSpace_miroir)        
    else : #pair
        for closedSpace in list( closedSpaces):
            closedSpace_miroir=[]
            for (x,y) in closedSpace:
                if x != width-1 : 
                    closedSpace_miroir.append((2 * width - 3 - x,  y ))
            closedSpaces.append(closedSpace_miroir)
            

def miroir_list(ghostHouse: list,impair:bool,width:int)-> None:
    """
    ghostHouse (list): liste des cases de la ghostHouse
    impair (bool): parité de la largeur
    width (int): largeur du labyrinthe
    """
    if impair :
            for (x,y) in list(ghostHouse):
                if x == width -1 and (x-1,y) in ghostHouse :
                    ghostHouse.append((x+1,y)) 
                else:
                    ghostHouse.append((2 * width - 2 - x,  y ))

    else : #pair
            for (x,y) in list(ghostHouse):
                ghostHouse.append((2 * width - 3 - x,  y ))
    
    
def miroir(mazeDict: dict, fullWidth: int, impair: bool) -> dict:
    """
    Applique une symétrie horizontale à un demi-labyrinthe à partir d'une liste d'adjacence
    pour construire le labyrinthe complet (maze).
    :mazeDict:   le labyrinthe
    :fullWidth:     largeur du labyrinthe 
    :impaire:   booléen    :return:    labyrinthe complet (maze)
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
    miroir_list_de_list(mazeDict["closedSpaces"],impair,width)
    miroir_list(mazeDict["ghostHouse"],impair,width)
    mazeDict["adjList"] = maze
    mazeDict["width"] = fullWidth
   

def create_parameters_by_default(tailleX,tailleY,house_width=None,house_height=None,zone_width=None,zone_height=None,alignement="horizontal",nb_zones=None):
    # Hauteur de la ghost house
    if  house_height is None:
        house_height = 1

    # Largeur de la ghost house
    if house_width is None:
        if tailleX >= 10 and tailleX % 2 == 0:
            house_width = 4
        elif tailleX >= 9 and tailleX % 2 == 1:
            house_width = 3
        else:
            house_width = 2

    # Nombre de zones
    if nb_zones is None:
        if tailleX < 16 or tailleY < 16 :
            nb_zones = 0
            zone_width = 0
            zone_height = 0

        else :
            max_zone = max(2, int(tailleX / 4 - 2))
            nb_zones = random.randint(2, max_zone)

            margin = 2
            num = max(1, (nb_zones // 2))
            # Si alignement horizontal
            if alignement == "horizontal":
                max_zone_width = (tailleX//2 - (num + 1) * margin) // num
                max_zone_height = (tailleY - house_height) // 2 - (margin * 2)
            else:  # vertical
                max_zone_width = tailleX//2 - house_width // 2 - (margin * 2)
                max_zone_height = (tailleY - (num + 1) * margin) // num

            if zone_width is None:
                if max_zone_width <= 4 :
                    zone_width = 2
                else :
                    zone_width = random.randint(2, max_zone_width-2)
            
            if zone_height is None:
                if max_zone_height <= 4:
                    zone_height = 2
                else :
                    zone_height = random.randint(2, max_zone_height-2)
   

    # Retour des paramètres choisis
    return tailleX, tailleY, house_width, house_height, zone_width, zone_height, alignement, nb_zones

    
  
def create_pacman_maze(tailleX=31, tailleY=28,house_width=None,house_height=None,zone_width=None,zone_height=None,alignement="horizontal",nb_zone=None) -> dict:
    """
    Fonction principale pour créer un labyrinthe de type Pacman.
    ----------
    :taillex: largeur du labyrinthe
    :tailley: hauteur du labyrinthe
    :house_width: largeur ghostHouse
    :house_height: hauteur ghostHouse
    :zone_width: largeur zones fermées
    :zone_height: hauteur zones fermées
    :alignement: horizontal ou vertical
    :nb_zone: nbde zones fermées
    :return: dictionnaire représentant le labyrinthe
    """    
    impair = 0
    if ( tailleX % 2 == 1 ) :
        impair = 1
    taillex_demi = tailleX//2 +1
    tailleX, tailleY,house_width,house_height,zone_width,zone_height,alignement,nb_zone = create_parameters_by_default(tailleX, tailleY,house_width,house_height,zone_width,zone_height,alignement,nb_zone)
    maze = create_maze(taillex_demi, tailleY, house_width, house_height,zone_width,zone_height,alignement,nb_zone//2)
    create_no_dead_ends_maze(maze)
    miroir(maze, tailleX, impair)
    if not quality(maze):
        maze=create_pacman_maze(tailleX, tailleY,house_width,house_height,zone_width,zone_height,alignement,nb_zone) 
    check_maze(maze, tailleX, tailleY)
    print("maze generated")
    # afficher_maze(maze)
    return maze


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
    tailleX = 31
    tailleY = 28
    maze = create_pacman_maze(tailleX, tailleY)
    # afficher_maze(maze)
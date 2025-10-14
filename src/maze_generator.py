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


donnees = {
        "nom" : "labyrinthe pacman"
    }


def listeAdjacence(height : int, width : int) -> dict:
    """
    Fonction qui crée une liste d'adjacence pour un labyrinthe de taille height x width.

    """
    graphe = {} #dictionnaire
    for x in range (width) :
        for y in range (height) :
            graphe[(x,y)] = [] #key -> tuple de coordonnées, value une liste de tuples
  
    return graphe

def suppListeVide(maze : dict) -> dict:
    """
    Fonction qui supprime les listes vides du dictionnaire de labyrinthe.
    """
    mazeSub = copy.copy(maze)
    for key, value in maze.items():
        if len(value) == 0 :
            del mazeSub[key]
    return mazeSub

def get_neighbors(cell: tuple, width: int, height: int) -> list:
    """
    Fonction qui retourne les cellules voisines de cell dans un labyrinthe de taille width x height.
    cell : tuple (x,y) coordonnees de la cellule
    width : largeur du labyrinthe
    height : hauteur du labyrinthe
    """
    x,y=cell 
    neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)] #voisins de cell
    valid_neighbors= [(nx,ny) for (nx,ny) in neighbors if 0 <= nx < width and 0 <= ny < height ] #voisins de cell dans la grille
    return valid_neighbors


def link_cells(maze,cella,cellb):
    # creer un passage (une arrete ) entre cella et cellb
    maze.setdefault(cella, []).append(cellb) #si cella deja dans le dico maze on ajoute a la liste qui lui est asociee cellb sinon on la cree 
    maze.setdefault(cellb, []).append(cella) #si cellb deja dans le dico maze on ajoute a la liste qui lui est asociee cella sinon on la cree 
    

def create_wall(maze,cella,cellb): # creer un mur ( pas d'arrete )entre cella et cellb
    maze[cella].remove(cellb) #on supprime l arrete entre cella et cellb
    maze[cellb].remove(cella) #on supprime l arrete entre cellb et cella
    
    
def create_maze(width, height): #generer un labyrinthe avec l'algorithme de backtracking
    res = {}
    stack = [(0, 0)]
    visited = [(0, 0)]
    while stack:
        current_cell= stack[-1]  
        neighbors = get_neighbors(current_cell,width,height)
        unvisited_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in visited ]  # creer conexion avec un voisin pas encore parcouru 
        if unvisited_neighbors:
            new_cell = random.choice(unvisited_neighbors)
            visited.append(new_cell)
            link_cells(res,current_cell,new_cell)
            stack.append(new_cell)
        else:
            stack.pop()
    return res


def remove_dead_end(maze,width,height,cell): #fonction auxiliaire pour supprimer un cul de sac 
    neighbors = get_neighbors(cell,width,height)
    unlinked_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in maze[cell]] #liste des murs (pas de conexion = mur )
    new_neighbor = random.choice(unlinked_neighbors) #on casse un mur au hasard (=creer une conexion)
    link_cells(maze,cell,new_neighbor)


def is_dead_end(cell,liste_adj): # renvoie true si il s'agit d'une impasse
    return (len(liste_adj)==1) # cellules qui ont 1 voisin donc 3 murs donc dead end 


def create_no_dead_ends_maze(maze,width,height): # supprimer les deads ends + ca va creer des boucles
    loop_maze=maze.copy()
    dead_ends = [cell for cell, liste_adj in loop_maze.items() if  is_dead_end(cell,liste_adj)] # cellules sans issues 
    for cell in dead_ends: # on casse un mur au hasard 
        remove_dead_end(loop_maze,width,height,cell)
    return loop_maze
    

def add_closed_area(maze, width_maze,height_maze,width_area, height_area, left_x, top_y): #fonction auxiliaire pour ajouter  un circuit fermé au labyrinthe 
    closedSpace = listeAdjacence(width_maze,height_maze)
    closed_area = copy.copy(maze)
    bottom_y = top_y + height_area
    right_x= left_x + width_area 
    for x in range(left_x, right_x ): #on parcour toutes les cases a l interieur du circuit
        for y in range(top_y,bottom_y ):
            current_cell = (x, y)
            if current_cell in closed_area: #on verifie au cas ou le circuit ferme sort de la grille
                neighbors = get_neighbors(current_cell,width_maze,height_maze)
                for neighbor in neighbors: #pour chaque case on veut definir ses murs donc on check ses voisins
                    nx, ny = neighbor
                    if not (left_x <= nx < right_x and bottom_y > ny >= top_y): #si voisin a l exterieur du circuit  on veut un mur 
                        if neighbor in closed_area.get(current_cell, []): #si pas de mur on le construit 
                            create_wall(closed_area,current_cell,neighbor)
                            if len(closed_area[neighbor]) == 1: #si on creer un dead end on le supprime 
                                n_neighbors=get_neighbors(neighbor,width_maze,height_maze)  #on va casser un mur donc on check la situation actuelle avec les vosins 
                                #on garde les voisins qui sont separes de neighbor par un mur donc pas dans la liste d'adjacence associe a neigbor et qui ne sont pas dans le circuit ferme 
                                valid_n_neigbhors= [(nnx,nny) for( nnx ,nny )in n_neighbors if( nnx,nny) not in closed_area[neighbor] and not (left_x <= nnx < right_x and bottom_y > nny >= top_y)]
                                new_co=random.choice(valid_n_neigbhors)
                                link_cells(closed_area,new_co,neighbor)
                    else:
                        if neighbor not in closed_area.get(current_cell, []): #a l'interieur du circuit fermé tout est connexe 
                            link_cells(closed_area,current_cell,neighbor)
                            link_cells(closedSpace,current_cell,neighbor)
    return closed_area, closedSpace


def create_closed_area_maze(maze,width,height): # ajouter des circuits fermés au labyrinthe peut creer des zones inaccesibles 
    closed_area_maze = copy.copy(maze) #on ajoute un nombre aleatoire de circuits fermes de tailles aleatoires 
    for i in range(random.randint(1, 3)):#arbitraire
        width_closed_area = random.randint(2,width // 3)  
        height_closed_area = random.randint(2,height // 3) #arbitraire
        top_left_x = random.randint(1, width-width_closed_area-1) # pas coller aux extremites on peut toutner autour 
        top_left_y = random.randint(1, height-height_closed_area -1  )# pas coller aux extremites on peut toutner autour 
        closed_area_maze, closedSpace = add_closed_area(closed_area_maze,width,height , width_closed_area,height_closed_area, top_left_x, top_left_y)
        ajoutJson(("closed area " + str(i)), suppListeVide(closedSpace), donnees)
    return closed_area_maze
    

def create_ghost_home_maze(maze,width,height): # ajouter la maison des fantomes au milieu du labyrinthe 
    ghost_home_maze = copy.copy(maze)
    width_home = width // 5  #arbitraire
    height_home = height // 5 #arbitraire
    left_x = width-width_home//2 -1
    top_y =  height // 2 - height_home // 2
    ghost_home_maze, closedSpace = add_closed_area(ghost_home_maze,width,height , width_home,height_home, left_x, top_y)
    ajoutJson(("GhostHouse"), suppListeVide(closedSpace), donnees)
    return ghost_home_maze


#on applique une symmétrie horizontale
def miroir ( listeA, width, impair ) : 
    """
    Applique une symétrie horizontale à un demi-labyrinthe à partir d'une liste d'adjacence
    pour construire le labyrinthe complet (maze).
    
    listeA : liste d'adjacence
    width : largeur du demi-labyrinthe ( width = (widthOriginal // 2) + 1)
    impaire : booléen

    """
    maze = {}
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

    
    return maze
    
            
def create_pacman_maze(taillex, tailley): # creer un labyrinthe pacman  
    impair = 0
    if ( width % 2 == 1 ) :
        impair = 1
    taillex_demi = width//2 +1
    maze = create_maze(taillex_demi, tailley)
    maze = create_no_dead_ends_maze(maze,taillex_demi,tailley)
    maze = create_closed_area_maze(maze,taillex_demi,tailley)
    maze = create_ghost_home_maze(maze,taillex_demi,tailley)
    maze = miroir(maze,taillex_demi, impair)
    return maze


if __name__ == "__main__":
    from qualite import *

    # 28 colonnes × 31 lignes
    width = 22
    height = 22
    
    maze = create_pacman_maze(width, height)

    quality(maze,width,height)    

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
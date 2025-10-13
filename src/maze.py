#genere labyrinthe symetrique avec boucles et zones fermees sans dead end  avec la ghost house et le tunel
# labyrinthe representer pas un graphe chaque case = un sommet chaque passage = une arrete pas d'arret = un mur 
#structure de données = liste d'adjacence sous forme de dictionaire 
"""pb quand on ajoute un circuit ferme on creer des dead end on les supprime mais ducoup ca peut casser un autre circuit ferme (pas tres grave)"""
"""pb on laisse des limites de tailles arbitraires dans create_closed_area ou on les mets en parametres """

import random
import copy
import sys 
import qualite 


def Neighbors(cell,width,height): # retourner les  cellules voisines de cell dans un labyrinthe de taille width x height 
    x,y=cell 
    neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)] #voisins de cell
    valid_neighbors= [(nx,ny) for (nx,ny) in neighbors if 0 <= nx < width and 0 <= ny < height ] #voisins de cell dans la grille
    return valid_neighbors


def Build_co(maze,cella,cellb): # creer un passage (une arrete ) entre cella et cellb
    assert cellb not in maze.get(cella, []) #on verifie que l'arrete n'existe pas deja
    assert cella not in maze.get(cellb, [])
    assert cella != cellb #on verifie que ce ne sont pas les memes cellules
    assert cella in maze.keys() or cella not in maze.keys() #on verifie que cella et cellb sont dans la grille
    maze.setdefault(cella, []).append(cellb) #si cella deja dans le dico maze on ajoute a la liste qui lui est asociee cellb sinon on la cree 
    maze.setdefault(cellb, []).append(cella) #si cellb deja dans le dico maze on ajoute a la liste qui lui est asociee cella sinon on la cree 
    

def Build_wall(maze,cella,cellb): # creer un mur ( pas d'arrete )entre cella et cellb
    maze[cella].remove(cellb) #on supprime l arrete entre cella et cellb
    maze[cellb].remove(cella) #on supprime l arrete entre cellb et cella
    
    
def Create_maze(width, height): #generer un labyrinthe avec l'algorithme de backtracking
    res = {}
    stack = [(0, 0)]
    visited = [(0, 0)]
    while stack:
        current_cell= stack[-1]  
        neighbors = Neighbors(current_cell,width,height)
        unvisited_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in visited ]  # creer conexion avec un voisin pas encore parcouru 
        if unvisited_neighbors:
            new_cell = random.choice(unvisited_neighbors)
            visited.append(new_cell)
            Build_co(res,current_cell,new_cell)
            stack.append(new_cell)
        else:
            stack.pop()
    return res


def Remove_dead_end(maze,width,height,cell): #fonction auxiliaire pour supprimer un cul de sac 
    neighbors = Neighbors(cell,width,height)
    unlinked_neighbors = [(nx, ny) for (nx, ny) in neighbors if (nx, ny) not in maze[cell]] #liste des murs (pas de conexion = mur )
    new_neighbor = random.choice(unlinked_neighbors) #on casse un mur au hasard (=creer une conexion)
    Build_co(maze,cell,new_neighbor)


def Is_dead_end(cell,liste_adj): # renvoie true si il s'agit d'une impasse
    return (len(liste_adj)==1) # cellules qui ont 1 voisin donc 3 murs donc dead end 


def Create_no_dead_ends_maze(maze,width,height): # supprimer les deads ends + ca va creer des boucles
    loop_maze=maze.copy()
    dead_ends = [cell for cell, liste_adj in loop_maze.items() if  Is_dead_end(cell,liste_adj)] # cellules sans issues 
    for cell in dead_ends: # on casse un mur au hasard 
        Remove_dead_end(loop_maze,width,height,cell)
    return loop_maze
    

def Add_closed_area(maze, width_maze,height_maze,width_area, height_area, left_x, top_y): #fonction auxiliaire pour ajouter  un circuit fermé au labyrinthe 
    closed_area = copy.copy(maze)
    bottom_y = top_y + height_area
    right_x= left_x + width_area 
    for x in range(left_x, right_x ): #on parcour toutes les cases a l interieur du circuit
        for y in range(top_y,bottom_y ):
            current_cell = (x, y)
            if current_cell in closed_area: #on verifie au cas ou le circuit ferme sort de la grille
                neighbors =Neighbors(current_cell,width_maze,height_maze)
                for neighbor in neighbors: #pour chaque case on veut definir ses murs donc on check ses voisins
                    nx, ny = neighbor
                    if not (left_x <= nx < right_x and bottom_y > ny >= top_y): #si voisin a l exterieur du circuit  on veut un mur 
                        if neighbor in closed_area.get(current_cell, []): #si pas de mur on le construit 
                            Build_wall(closed_area,current_cell,neighbor)
                            if len(closed_area[neighbor]) == 1: #si on creer un dead end on le supprime 
                                n_neighbors=Neighbors(neighbor,width_maze,height_maze)  #on va casser un mur donc on check la situation actuelle avec les vosins 
                                #on garde les voisins qui sont separes de neighbor par un mur donc pas dans la liste d'adjacence associe a neigbor et qui ne sont pas dans le circuit ferme 
                                valid_n_neigbhors= [(nnx,nny) for( nnx ,nny )in n_neighbors if( nnx,nny) not in closed_area[neighbor] and not (left_x <= nnx < right_x and bottom_y > nny >= top_y)]
                                new_co=random.choice(valid_n_neigbhors)
                                Build_co(closed_area,new_co,neighbor)
                    else:
                        if neighbor not in closed_area.get(current_cell, []): #a l'interieur du circuit fermé tout est connexe 
                            Build_co(closed_area,current_cell,neighbor)
    return closed_area


def Create_closed_area_maze(maze,width,height): # ajouter des circuits fermés au labyrinthe peut creer des zones inaccesibles 
    closed_area_maze = copy.copy(maze) #on ajoute un nombre aleatoire de circuits fermes de tailles aleatoires 
    for i in range(random.randint(1, 3)):#arbitraire
        width_closed_area = random.randint(2,width // 3)  #arbitraire
        height_closed_area = random.randint(2,height // 3) #arbitraire
        top_left_x = random.randint(1, width-width_closed_area-1) # pas coller aux extremites on peut toutner autour 
        top_left_y = random.randint(1, height-height_closed_area -1  )# pas coller aux extremites on peut toutner autour 
        closed_area_maze = Add_closed_area(closed_area_maze,width,height , width_closed_area,height_closed_area, top_left_x, top_left_y)
    return closed_area_maze
    

def Create_ghost_home_maze(maze,width,height): # ajouter la maison des fantomes au milieu du labyrinthe 
    ghost_home_maze = copy.copy(maze)
    width_home = width // 5  #arbitraire
    height_home = height // 5 #arbitraire
    left_x = width-width_home//2 -1
    top_y =  height // 2 - height_home // 2
    ghost_home_maze = Add_closed_area(ghost_home_maze,width,height , width_home,height_home, left_x, top_y)
    return ghost_home_maze

    
"""a modifier pour gerer paire et impaire """
def Create_mirror_maze(maze,width): #rendre le labyrinthe symetrique verticalement 
    mirror_maze = {}
    for (x,y), voisins in maze.items():
        mirror_maze[(x,y)] = list(voisins) #cellule d'origine
        voisinsMiroirs = [] #on crée les voisins miroirs
        if x == (width - 1) :   #On ajoute une arête entre (width-1,y) et (2 * width - 1 - x,  y ) afin d'enlever le mur du milieu
            voisinsMiroirs.append((x,y))
            mirror_maze[(x,y)].append((2 * width - 1 - x,  y ))
        for (vx, vy) in voisins:
            voisinsMiroirs.append((2 * width - 1 - vx, vy))        
        mirror_maze[(2 * width - 1 - x,  y )] = voisinsMiroirs
    return mirror_maze
    
    
def Create_wrap_around_maze(maze,width,height): # Ajouter le tunel qui relie le centre gauche au centre droit 
    center_y= height//2
    left_cell=(0,center_y)
    right_cell=(width-1,center_y)
    Build_co(maze,right_cell,left_cell)
    return maze           
            
          
def Create_pacman_maze(taillex, tailley): # creer un labyrinthe pacman  
    taillex_demi=taillex//2
    maze = Create_maze(taillex_demi, tailley)
    maze = Create_no_dead_ends_maze(maze,taillex_demi,tailley)
    maze = Create_closed_area_maze(maze,taillex_demi,tailley)
    maze = Create_ghost_home_maze(maze,taillex_demi,tailley)
    maze = Create_mirror_maze(maze,taillex_demi)
    maze=Create_wrap_around_maze(maze,taillex,tailley)
    if not qualite.quality(maze,taillex,tailley):
        maze=Create_pacman_maze(taillex,tailley)
    return maze


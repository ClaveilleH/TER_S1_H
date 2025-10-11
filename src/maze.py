import random
import copy

def create_maze(width, height): #generer un labyrinthe avec l'algorithme de backtracking
    res = {}
    stack = [(0, 0)]
    visited = [(0, 0)]
    while stack:
        x, y = stack[-1]  
        neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        unvisited_neighbors = [
            (nx, ny) for (nx, ny) in neighbors
            if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited
        ] # ajoute les voisins si ils sont dans la grille et pas encore visités
        if unvisited_neighbors:
            new_cell = random.choice(unvisited_neighbors)
            visited.append(new_cell)
            res.setdefault((x, y), []).append(new_cell)
            res.setdefault(new_cell, []).append((x, y))
            stack.append(new_cell)
        else:
            stack.pop()
    return res



def create_no_dead_ends_maze(maze): # supprimer les deads ends + ca va creer des boucles
    loop_maze=maze.copy()
    dead_ends = [cell for cell, liste_adj in loop_maze.items() if len( liste_adj) == 1]
    for cell in dead_ends:
        x, y = cell
        neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        unlinked_neighbors = [
            (nx, ny) for (nx, ny) in neighbors
            if (nx, ny) in loop_maze and (nx, ny) not in loop_maze[cell]
        ]
        new_neighbor = random.choice(unlinked_neighbors)
        loop_maze.setdefault(cell, []).append(new_neighbor)
        loop_maze.setdefault(new_neighbor, []).append(cell)
    return loop_maze
        

""""
def create_mirror_maze(maze): #rendre un labyrinthe symetrique impaire 
    mirror = maze.copy()
    for (x, y), liste_adj in maze.items():
        if x != 0:  
            mirror_cell = (-x, y)
            for (nx, ny) in liste_adj:
                if nx == 0:
                    mirror.setdefault((0, ny), []).append(mirror_cell)
                mirror.setdefault(mirror_cell, []).append((-nx, ny)) 
    return mirror"""


def create_mirror_maze(maze):
    width= max(x for x, y in maze.keys()) + 1
    mirror_maze = {}
    for (x,y), voisins in maze.items():
        mirror_maze[(x,y)] = list(voisins) #cellule d'origine
        #cellule miroir
        #on crée les voisins miroirs
        voisinsMiroirs = []
        #On ajoute une arête entre (width-1,y) et (2 * width - 1 - x,  y ) afin d'enlever le mur du milieu
        if x == (width - 1) : 
            voisinsMiroirs.append((x,y))
            mirror_maze[(x,y)].append((2 * width - 1 - x,  y ))
        for (vx, vy) in voisins:
            voisinsMiroirs.append((2 * width - 1 - vx, vy))
        mirror_maze[(2 * width - 1 - x,  y )] = voisinsMiroirs
    return mirror_maze
    

def add_closed_area(maze, height, width, top_left_x, top_left_y): #fonction auxiliaire pour ajouter  un circuit fermé au labyrinthe 
    closed_area = copy.copy(maze)
    bottom_y = top_left_y - height + 1
    for x in range(top_left_x, top_left_x + width):
        for y in range(bottom_y, top_left_y + 1):
            current_cell = (x, y)
            if current_cell in closed_area:
                neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
                for neighbor in neighbors:
                    nx, ny = neighbor
                    if not (top_left_x <= nx < top_left_x + width and bottom_y <= ny <= top_left_y):
                        if neighbor in closed_area.get(current_cell, []):
                            closed_area[current_cell].remove(neighbor)
                            closed_area[neighbor].remove(current_cell)
                            if len(closed_area[neighbor]) == 1: #si on creer un dead end on le supprime 
                                for nnx, nny in [(nx+1, ny), (nx-1, ny), (nx, ny+1), (nx, ny-1)]:
                                    if (
                                        (nnx, nny) in closed_area and
                                        (nnx, nny) not in closed_area[neighbor] and
                                        not (top_left_x <= nnx < top_left_x + width and bottom_y <= nny <= top_left_y)
                                    ):
                                        closed_area[neighbor].append((nnx, nny))
                                        closed_area[nnx, nny].append(neighbor)
                                        break

                    else:
                        if neighbor not in closed_area.get(current_cell, []):
                            closed_area.setdefault(current_cell, []).append(neighbor)
                            closed_area.setdefault(neighbor, []).append(current_cell)
    return closed_area

def create_closed_area_maze(maze): # ajouter des circuits fermés au labyrinthe peut creer des zones inaccesibles 
    closed_area_maze = copy.copy(maze)
    width_maze = max(x for x, y in maze.keys()) + 1
    height_maze = max(y for x, y in maze.keys()) + 1
    for i in range(random.randint(1, 3)):#arbitraire
        width_closed_area = random.randint(2,width_maze // 3)  #arbitraire
        height_closed_area = random.randint(2,height_maze // 3) #arbitraire
        top_left_x = random.randint(0, width_maze-width_closed_area)
        top_left_y = random.randint(0, height_maze-height_closed_area   )
        closed_area_maze = add_closed_area(closed_area_maze, height_closed_area, width_closed_area, top_left_x, top_left_y)
    return closed_area_maze


def create_ghost_home_maze(maze): # ajouter la maison des fantomes au milieu du labyrinthe 
    ghost_home_maze = copy.copy(maze)
    width_maze = max(x for x, y in maze.keys())  + 1
    height_maze = max(y for x, y in maze.keys()) + 1
    centerx = width_maze//2
    centery = height_maze // 2
    width_home = (width_maze // 5)  if width_maze // 5 % 2 == 0 else (width_maze // 5+1) #arbitraire
    height_home = height_maze // 5 #arbitraire
    top_left_x = centerx+ width_home//2
    top_left_y = centery + height_home // 2
    ghost_home_maze = add_closed_area(ghost_home_maze, height_home, width_home, top_left_x, top_left_y)
    # door= (centerx, top_left_y-height_home)
    # above_door= (centerx, top_left_y -1)
    # if above_door not in ghost_home_maze.get(door, []):
    #     ghost_home_maze.setdefault(door, []).append(above_door)
    #     ghost_home_maze.setdefault(above_door, []).append(door)
    return ghost_home_maze

def create_pacman_maze(taillex, tailley): # creer un labyrinthe pacman  
    
    maze = create_maze(taillex, tailley)
    maze = create_no_dead_ends_maze(maze)
    maze = create_closed_area_maze(maze)
    maze = create_ghost_home_maze(maze)
    maze = create_mirror_maze(maze)
    return maze


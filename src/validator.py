

def check_aretes(maze, width, height):
    """
    Vérifie que chaque arête est bidirectionnelle dans le labyrinthe.
    ---------
    :maze: dictionnaire représentant le labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    """
    for (x, y), voisins in maze["adjList"].items():
        for (vx, vy) in voisins:
            if (vx, vy) not in maze["adjList"]:
                print(f"Erreur: la cellule ({vx}, {vy}) n'existe pas dans le labyrinthe.")
                return False
            if (x, y) not in maze["adjList"][(vx, vy)]:
                print(f"Erreur: la connexion entre ({x}, {y}) et ({vx}, {vy}) n'est pas bidirectionnelle.")
                return False
    # print("Toutes les arêtes sont bidirectionnelles.")
    return True

def check_negative_positions(maze):
    """
    Vérifie qu'aucune cellule du labyrinthe n'a de coordonnées négatives.
    ---------
    :maze: dictionnaire représentant le labyrinthe
    """
    for (x, y) in maze["adjList"].keys():
        if x < 0 or y < 0:
            print(f"Erreur: la cellule ({x}, {y}) a des coordonnées négatives.")
            return False
        for (vx, vy) in maze["adjList"][(x, y)]:
            if vx < 0 or vy < 0:
                print(f"Erreur: le voisin ({vx}, {vy}) de la cellule ({x}, {y}) a des coordonnées négatives.")
                return False
    # print("Toutes les cellules ont des coordonnées non négatives.")
    return True

def check_size(maze, width, height):
    """
    Vérifie que toutes les cellules du labyrinthe sont dans les dimensions spécifiées.
    ---------
    :maze: dictionnaire représentant le labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    """
    for (x, y) in maze["adjList"].keys():
        if x >= width or y >= height:
            print(f"Erreur: la cellule ({x}, {y}) est en dehors des dimensions spécifiées ({width}, {height}).")
            return False
        for (vx, vy) in maze["adjList"][(x, y)]:
            if vx >= width or vy >= height:
                print(f"Erreur: le voisin ({vx}, {vy}) de la cellule ({x}, {y}) est en dehors des dimensions spécifiées ({width}, {height}).")
                return False
    # print("Toutes les cellules sont dans les dimensions spécifiées.")
    return True

def check_impasse(maze):
    """
    Vérifie que il n'y a pas d'impasse.
    ---------
    :maze: dictionnaire représentant le labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    """
    closedSpaces=maze["closedSpaces"]
    ghosthouse=maze["ghostHouse"]
    couloir=maze["couloir"]
    inaccessible=[c for zone in closedSpaces for c in zone]+ghosthouse+couloir #ensemble des cellules innacessibles 
    for (x, y), voisins in maze["adjList"].items():
        if len(voisins)==1 and not (x,y) in inaccessible:
            print(f"Erreur: impasse au niveau de la cellule ({x}, {y}).")
            return False
    # print("Pas d'impasse.")
    return True
            

def check_ghost_doors(maze):    
    """
    Vérifie que les portes de la ghost house sont correctement définies.
    ---------
    :maze: dictionnaire représentant le labyrinthe
    """
    ghostHouse = maze.get("ghostHouse", [])
    ghostDoors = maze.get("ghostDoors", [])
    if not ghostHouse:
        print("Erreur: la ghost house n'est pas définie.")
        return False
    if not ghostDoors:
        print("Erreur: les portes de la ghost house ne sont pas définies.")
        return False
    for door in ghostDoors:
        cell1, cell2 = door
        if (cell1 in ghostHouse and cell2 in ghostHouse) or (cell1 not in ghostHouse and cell2 not in ghostHouse):
            print(f"Erreur: la porte entre {cell1} et {cell2} n'est pas correctement définie.")
            return False
    # print("Toutes les portes de la ghost house sont correctement définies.")
    return True
    
def check_maze(maze, width, height):
    """
    Vérifie que chaque cellule du labyrinthe a au moins une connexion.
    ---------
    :maze: dictionnaire représentant le labyrinthe
    :width: largeur du labyrinthe
    :height: hauteur du labyrinthe
    """
    if not check_negative_positions(maze):
        return False
    if not check_aretes(maze, width, height):
        return False
    if not check_size(maze, width, height):
        return False
    if not check_impasse(maze):
        return False
    if not check_ghost_doors(maze):
        return False
    print("Maze OK")
    return True
    
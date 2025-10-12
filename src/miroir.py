from maze import *

debug = True

def miroir_impair_to_impair(maze, tailleX, tailleY):
    """
    copie les x-1 premieres colonnes du labyrinthe et les colle en miroir
    tailleX et tailleY sont les dimensions de la liste d'adjacence en entree
    1ere colonne = x=0
    derniere colonne = x=tailleX-1
    """
    mirror_maze = {}
    for (x, y), voisins in maze.items():
        mirror_maze[(x, y)] = list(voisins)  # cellule d'origine
        if x == tailleX: continue  # on ne fait rien pour la derniere colonne
        mirror_cell = (tailleX - x - 1, y)  # cellule miroir
        for (nx, ny) in voisins:
            if nx == tailleX:  # si le voisin est dans la derniere colonne
                mirror_maze.setdefault((tailleX - x - 1, ny), []).append(mirror_cell)
            else:
                mirror_maze.setdefault(mirror_cell, []).append((tailleX - nx - 1, ny))
    return mirror_maze

    
def miroir_impair_to_pair(maze, tailleX, tailleY):
    """
    copie les x premieres colonnes du labyrinthe et les colle en miroir en ecrasant la derniere colonne
    tailleX et tailleY sont les dimensions de la liste d'adjacence en entree
    1ere colonne = x=0
    derniere colonne = x=tailleX-1
    """
    mirror_maze = {}
    if debug: print(maze)
    if debug: print(f"tailleX: {tailleX}, tailleY: {tailleY}")
    for (x, y), voisins in maze.items():
        if x == tailleX//2 :  # on ne fait rien pour la derniere colonne
            continue
        mirror_maze[(x, y)] = list(voisins)  # cellule d'origine
        mirror_cell = ((tailleX-1) - x, y)  # cellule miroir
        if debug: print(f"Cellule miroir de ({x},{y}) est {mirror_cell}")
        for (nx, ny) in voisins:
            # mirror_maze.setdefault(mirror_cell, []).append(((tailleX-1) - nx, ny))
            # mirror_maze.setdefault(((tailleX-1) - nx, ny), []).append(mirror_cell)
            if nx == x-1: # si le voisin est a gauche
                # on genere la pos de la case a droite de la cellule miroir
                nMirror = (mirror_cell[0] + 1, ny)
                mirror_maze.setdefault(mirror_cell, []).append(nMirror)
            elif nx == x+1: # si le voisin est a droite
                # on genere la pos de la case a gauche de la cellule miroir
                nMirror = (mirror_cell[0] - 1, ny)
                mirror_maze.setdefault(mirror_cell, []).append(nMirror)
            else: # si le voisin est en haut ou en bas
                if ny == y-1: # si le voisin est en haut
                    nMirror = (mirror_cell[0], mirror_cell[1] - 1)
                else: # si le voisin est en bas
                    nMirror = (mirror_cell[0], mirror_cell[1] + 1)
                mirror_maze.setdefault(mirror_cell, []).append(nMirror)
                
        if debug: print(f"    Voisins de la cellule :  {mirror_maze[(x,y)]}")
        if debug: print(f"    Voisins de la cellule miroir :  {mirror_maze.get(mirror_cell)}")
    return mirror_maze


def get_maze(tailleX, tailleY):
    import validator
    maze = {
        (0, 0): [(0, 1)],
        (0, 1): [(0, 0), (1, 1)],
        (0, 2): [(0, 3)],
        (0, 3): [(0, 2)],
        (1, 0): [],
        (1, 1): [(0, 1), (1, 2), (2, 1)],
        (1, 2): [(1, 1)],
        (1, 3): [(2, 3)],
        (2, 0): [(2, 1)],
        (2, 1): [(1, 1), (2, 2), (2, 0)],
        (2, 2): [(2, 1), (2, 3)],
        (2, 3): [(1, 3), (2, 2)]
    }
    maze = create_maze(tailleX//2 + 1, tailleY)
    validator.check_maze(maze, tailleX//2+1, tailleY)
    if tailleX % 2 == 0:
        maze = miroir_impair_to_pair(maze, tailleX, tailleY)
    else:
        maze = miroir_impair_to_impair(maze, tailleX, tailleY)
    # maze = miroir_impair_to_impair(maze, tailleX, tailleY)
    # maze = miroir_impair_to_pair(maze, tailleX, tailleY)
    for (x, y), voisins in maze.items():
        print(f"({x},{y}): {voisins}")
    validator.check_maze(maze, tailleX*2-1, tailleY)
    return maze

def test():
    global debug
    debug = True
    tailleX = 6
    tailleY = 6
    # maze = create_maze(tailleX//2 + 1, tailleY)
    
    # print(maze)
    # print(maze.keys())
    import afficher
    import validator
    # game = afficher.Game(create_maze)
    game = afficher.Game(get_maze)
    game.tailleX = tailleX
    game.tailleY = tailleY
    game.set_newSize(tailleX, tailleY)
    game.main_loop()

def test2():
    import main
    # main.maze_generator_main(10, 10)
    main.main()

if __name__ == "__main__":
    import afficher
    # # maze = maze.create_maze(5, 5)
    # test()
    test2()
    # import main
    # main.main()
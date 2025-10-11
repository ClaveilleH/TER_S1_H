from maze import *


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
    print(maze)
    print(f"tailleX: {tailleX}, tailleY: {tailleY}")
    for (x, y), voisins in maze.items():
        if x == tailleX - 2:  # on ne fait rien pour la derniere colonne
            # mirror_maze[(x, y)] = list(voisins)  # cellule d'origine
            continue
        mirror_maze[(x, y)] = list(voisins)  # cellule d'origine
        mirror_cell = ((tailleX-1) - x, y)  # cellule miroir
        print(f"Cellule miroir de ({x},{y}) est {mirror_cell}")
        mirror_maze[mirror_cell] = []  # initialisation de la cellule miroir
        # for (nx, ny) in voisins:
        #     # mirror_maze.setdefault((0,0), [])
        #     if nx == tailleX - 1:  # si le voisin est dans la derniere colonne
        #         mirror_maze.setdefault((tailleX * 2 - x - 2, ny), []).append(mirror_cell)
        #     else:
        #         mirror_maze.setdefault(mirror_cell, []).append((tailleX * 2 - nx, ny))
        print(f"Voisins de la cellule :  {mirror_maze[mirror_cell]}")
        print(f"Voisins de la cellule miroir :  {mirror_maze.get(mirror_cell)}")        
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
    # maze = create_maze(tailleX//2 + 1, tailleY)
    validator.check_maze(maze, tailleX//2+1, tailleY)
    # maze = miroir_impair_to_impair(maze, tailleX, tailleY)
    maze = miroir_impair_to_pair(maze, tailleX, tailleY)
    validator.check_maze(maze, tailleX*2-1, tailleY)
    return maze

def test():
    tailleX = 4
    tailleY = 4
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


if __name__ == "__main__":
    import afficher
    # maze = maze.create_maze(5, 5)
    test()


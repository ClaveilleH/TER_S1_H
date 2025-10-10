from maze import *


def miroir_impair_to_pair(maze, tailleX, tailleY):
    """
    copie les x-1 premieres colonnes du labyrinthe et les colle en miroir en ecrasant la derniere colonne
    tailleX et tailleY sont les dimensions de la liste d'adjacence en entree
    1ere colonne = x=0
    derniere colonne = x=tailleX-1
    """
    mirror_maze = {}
    for (x, y), voisins in maze.items():
        mirror_maze[(x, y)] = list(voisins)  # cellule d'origine
        if x == tailleX: continue  # on ne fait rien pour la derniere colonne
        mirror_cell = (tailleX - x - 1, y)  # cellule miroir
        # if mirror_cell[1] == tailleY - 2:  # si la cellule miroir est dans la derniere ligne



        for (nx, ny) in voisins:
            if nx == tailleX:  # si le voisin est dans la derniere colonne
                mirror_maze.setdefault((tailleX - x - 1, ny), []).append(mirror_cell)
            else:
                mirror_maze.setdefault(mirror_cell, []).append((tailleX - nx - 1, ny))
    return mirror_maze

    

def test():
    tailleX = 5
    tailleY = 5
    maze = create_maze(tailleX//2 + 1, tailleY)
    maze = {
        (0, 0): [(0, 1)],
        (0, 1): [(0, 0), (1, 1)],
        (0, 2): [(0, 3)],
        (0, 3): [(0, 2)],
        (1, 0): [],
        (1, 1): [(0, 1), (1, 2), (2, 1)],
        (1, 2): [(1, 1)],
        (1, 3): [(2, 3)],
        (2, 0): [(1, 1)],
        (2, 1): [(1, 1), (2, 2)],
        (2, 2): [(2, 1), (2, 3)],
        (2, 3): [(1, 3), (2, 2)]
    }
    print(maze)
    print(maze.keys())
    import afficher
    game = afficher.Game(create_maze)
    game.tailleX = tailleX
    game.tailleY = tailleY
    game.set_newSize(tailleX, tailleY)
    game.main_loop()


if __name__ == "__main__":
    import afficher
    # maze = maze.create_maze(5, 5)
    test()


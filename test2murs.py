"""
On essaie de générer un labyrinthe pour Pacman en enlevant 2 murs a chaques cases
"""

import random


TAILLE_X = 5  # taille du labyrinthe en nombre de cases
TAILLE_Y = 5  

def create_maze():
    res = {}
    for i in range(TAILLE_X):
        for j in range(TAILLE_Y):
            res[(i, j)] = []
            if i > 0:
                res[(i, j)].append((i-1, j))
            if i < TAILLE_X - 1:
                res[(i, j)].append((i+1, j))
            if j > 0:
                res[(i, j)].append((i, j-1))
            if j < TAILLE_Y - 1:
                res[(i, j)].append((i, j+1))
    print(res)
    for i in range(TAILLE_X):
        for j in range(TAILLE_Y):
            voisins = res[(i, j)]
            if len(voisins) > 2:
                for _ in range(len(voisins) - 2):
                    v = random.choice(voisins)
                    voisins.remove(v)
                    res[v].remove((i, j))
    return res


if __name__ == "__main__":
    maze = create_maze()
    print(maze)
    import visualiser
    visualiser.visualize_maze_from_dict(maze, TAILLE_X, TAILLE_Y)
    visualiser.finish_turtle()
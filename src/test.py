import afficher
import maze_generator as maze_fiona
import src.maze_jade as maze_jade
import random


"""
Comment utiliser :
il y a juste a modifier la fonction par celle qui genere la liste d'adjacence et run le script

"""

def func_fiona(tailleX, tailleY):
    """
    pas sur que ca s'utilise comme ca
    """
    width = tailleX
    height = tailleY

    tree = maze_fiona.listeAdjacence ( height, width )
    firstCell = (random.randint(0,width-1),random.randint(0,height-1))
    visited = set()
    
    maze_fiona.recDFS(tree, firstCell, width, height, visited)
    return tree

def convert_jade_jsp_pk_tu_mets_des_positions_negatives(maze):
    new_maze = {}
    min_x = min(x for (x, y) in maze.keys())
    min_y = min(y for (x, y) in maze.keys())
    for (x, y), voisins in maze.items():
        new_x = x - min_x
        new_y = y - min_y
        new_maze[(new_x, new_y)] = [(vx - min_x, vy - min_y) for (vx, vy) in voisins]
    return new_maze

def func_jade(tailleX, tailleY):
    maze = maze_jade.create_pacman_maze(tailleX, tailleY)
    maze = convert_jade_jsp_pk_tu_mets_des_positions_negatives(maze)
    return maze

if __name__ == "__main__":
    function = maze_jade.create_maze
    function = func_fiona
    function = func_jade
    game = afficher.Game(maze_fiona.labyrinthe)
    print(type(game))
    game.main_loop()

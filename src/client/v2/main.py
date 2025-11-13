# --- compatibilité exécution directe ---
import os, sys
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.client"

from .. import validator
from ..api.maze_generator import *
import afficher
import request

# import validator
# from src.api import validator
# from src.api.maze_generator import *
# from maze_generator import *


def get_sample_maze():
    dico = {
        (0, 0): [(0, 1)],
        (0, 1): [(0, 0), (0, 2)],
        (0, 2): [(0, 1), (1, 2)],
        (1, 0): [(1, 1)],
        (1, 1): [(1, 2), (2, 1), (1, 0)],
        (1, 2): [(0, 2), (1, 1)],
        (2, 0): [],
        (2, 1): [(1, 1), (2, 2)],
        (2, 2): [(2, 1)]
    }
    return dico


def main():
    
    # game = afficher.Game(request.request_maze_from_server, tailleX=31, tailleY=28)
    # game = afficher.Game(create_pacman_maze, tailleX=31, tailleY=28)
    game = afficher.Game(create_pacman_maze, tailleX=17, tailleY=19)
    # game.tailleX = 13
    # game.tailleY = 13
    # game.set_newSize(game.tailleX, game.tailleY)
    # # game = afficher.Game(maze_generator.labyrinthe)
    game.main_loop()


def test_maze_generator():
    tailleX = 11
    tailleY = 10
    maze = maze_generator_main(tailleX, tailleY)
    validator.check_maze(maze, tailleX, tailleY)




if __name__ == "__main__":
    main()
    # test_maze_generator()
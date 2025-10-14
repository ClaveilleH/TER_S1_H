# import maze_generator
# import maze as maze_jade 
import afficher
import validator
import miroir as miroir__
from maze_generator import *
from maze import *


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

def maze_generator_main(tailleX, tailleY):
    print("1 :", end="")
    maze = Create_maze(tailleX//2+1, tailleY)
    validator.check_maze(maze, tailleX//2+1, tailleY)

    print("2 :", end="")
    maze = Create_no_dead_ends_maze(maze, tailleX//2+1, tailleY)
    validator.check_maze(maze, tailleX//2+1, tailleY)

    print("3 :", end="")
    maze = Create_closed_area_maze(maze, tailleX//2+1, tailleY)
    validator.check_maze(maze, tailleX//2+1, tailleY)

    print("4 :", end="")
    maze = Create_ghost_home_maze(maze, tailleX//2+1, tailleY)
    validator.check_maze(maze, tailleX//2+1, tailleY)

    # maze_generator.ghostHouse(maze, tailleX//2 + 1, tailleY)
    
    print("5 :", end="")
    maze = miroir(maze, tailleX//2+1, tailleX%2)
    # if tailleX % 2 == 1:
    #     maze = miroir__.miroir_impair_to_impair(maze, tailleX, tailleY)
    # else:
    #     maze = miroir__.miroir_impair_to_pair(maze, tailleX, tailleY)
    validator.check_maze(maze, tailleX, tailleY)

    return maze


def main():
    
    game = afficher.Game(maze_generator_main)
    game.tailleX = 10
    game.tailleY = 10
    game.set_newSize(game.tailleX, game.tailleY)
    # game = afficher.Game(maze_generator.labyrinthe)
    game.main_loop()


def test_maze_generator():
    tailleX = 11
    tailleY = 10
    maze = maze_generator_main(tailleX, tailleY)
    validator.check_maze(maze, tailleX, tailleY)

if __name__ == "__main__":
    main()
    # test_maze_generator()
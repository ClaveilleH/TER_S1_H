# import maze_generator
# import maze as maze_jade 
import afficher
import validator
import miroir as miroir__
from maze_generator_refactor import *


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
    maze = create_maze(tailleX//2+1, tailleY)
    validator.check_maze(maze, tailleX, tailleY)

    print("2 :", end="")
    maze = create_no_dead_ends_maze(maze)
    validator.check_maze(maze, tailleX, tailleY)

    print("3 :", end="")
    maze = create_closed_area_maze(maze)
    validator.check_maze(maze, tailleX, tailleY)

    print("4 :", end="")
    maze = create_ghost_home_maze(maze)
    validator.check_maze(maze, tailleX, tailleY)

    # maze_generator.ghostHouse(maze, tailleX//2 + 1, tailleY)
    
    print("5 :", end="")
    # maze = miroir(maze, tailleX, tailleY)
    if tailleX % 2 == 1:
        maze = miroir__.miroir_impair_to_impair(maze, tailleX, tailleY)
    else:
        maze = miroir__.miroir_impair_to_pair(maze, tailleX, tailleY)
    # mmaze = miroir__.miroir_impair_to_pair(maze, tailleX//2 + 1, tailleY)
    validator.check_maze(maze, tailleX, tailleY)



    # maze = create_maze(taillex, tailley)œ
    # maze = create_no_dead_ends_maze(maze)
    # maze = create_closed_area_maze(maze)
    # maze = create_ghost_home_maze(maze)
    # maze = create_mirror_maze(maze)
    return maze


def main():
    game = afficher.Game(maze_generator_main)
    game.tailleX = 10
    game.tailleY = 10
    game.set_newSize(game.tailleX, game.tailleY)
    # game = afficher.Game(maze_generator.labyrinthe)
    game.main_loop()



if __name__ == "__main__":
    main()
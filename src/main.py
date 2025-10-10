import maze_generator
import maze as maze_jade 
import afficher
import validator

def maze_generator_main(tailleX, tailleY):
    maze = maze_jade.create_maze(tailleX, tailleY)
    validator.check_maze(maze, tailleX, tailleY)
    maze = maze_jade.create_no_dead_ends_maze(maze)
    validator.check_maze(maze, tailleX, tailleY)
    maze = maze_generator.miroir(maze, tailleX//2 + 1, tailleX % 2)
    validator.check_maze(maze, tailleX, tailleY)
    return maze


def main():
    game = afficher.Game(maze_generator_main)
    game.main_loop()



if __name__ == "__main__":
    main()
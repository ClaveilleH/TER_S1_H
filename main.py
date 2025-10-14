
import afficher
import maze
import validator
import qualite 

def main():
    game = afficher.Game(maze.Create_pacman_maze)
    game.main_loop()

if __name__ == "__main__":
    main()




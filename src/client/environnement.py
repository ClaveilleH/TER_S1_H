import random
import json
from maze_generator import create_pacman_maze

"""
def loadJson(fichier) :
    with open(str(fichier)+".json") as f:
        data = json.load(f)
    return data
"""


def create_pellets(maze,environment):
    ghostHouse = [tuple(elem) for elem in maze["ghostHouse"]]
    closedSpaces = [tuple(elem) for elem in maze["closedSpaces"]]
    height = maze["height"]
    width = maze["width"]
    Power_pellets = [[0,0], [0,height-1], [width-1,0], [width-1,height-1]]
    environment["Powerpellets"] = Power_pellets
    pellets = []
    for cell in maze["adjList"].keys():
        if cell not in ghostHouse and cell not in closedSpaces and cell not in Power_pellets:
            pellets.append(cell)
    environment["Pac-dots"] = pellets

def create_pacman(maze,environment):
    width= maze["width"]
    height= maze["height"]
    house_height= maze["houseHeight"]
    pacman_start= width//2+1,height // 2 +  house_height //2 +1
    status="alive"
    environment["Pacman"]={"position":pacman_start,"status":status}

def create_ghosts(maze,nb_ghosts,environment):
    width= maze["width"]
    height= maze["height"]
    house_height= maze["houseHeight"]
    ghost_start= width//2+1, height //2 - house_height //2 -1
    ghosts=[]
    for i in range (nb_ghosts):
        ghost={"id":i,"position":ghost_start,"status":"alive"}
        ghosts.append(ghost)
    environment["Ghosts"]=ghosts
    
    
def init_environment(maze):
    environment={}
    environment["score"]=0
    environment["Pac-dots"]=[]
    environment["Powerpellets"]=[]
    environment["Pacman"]={}
    environment["Ghosts"]=[]
    return environment    


def create_environment(maze,nb_ghosts):
    house_height= maze["houseHeight"]
    environment=init_environment(maze)
    create_pacman(maze,environment)
    create_ghosts(maze,nb_ghosts,environment)
    create_pellets(maze,environment)
    return environment


def saveJson(filename, data):
    """Save the dictionary as a nicely formatted JSON file."""
    with open(f"{filename}.json", "w") as f:
        json.dump(data, f)

def afficher_environment(environment):
    print("Environnement:")
    for key, value in environment.items():
        print(f"{key}: {value}")
        
        
if __name__ == "__main__":
    maze = create_pacman_maze(31, 28)
    env = create_environment(maze,3)
    afficher_environment(env)




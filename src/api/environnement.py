import random
import json


def loadJson(fichier) :
    with open(str(fichier)+".json") as f:
        data = json.load(f)
    return data



def create_pellets(maze):
    ghostHouse = [tuple(elem) for elem in maze["ghostHouse"]]
    closedSpaces = [tuple(elem) for elem in maze["closedSpaces"]]
    height = maze["height"]
    width = maze["width"]
    #positions aléatoire dans le maze mais pas dans les zones inaccessibles 
    pellets = []
    i = 0
    while i < 240 :
        cell = (random.randint(0,width-1), random.randint(0,height-1))
        if cell not in ghostHouse and cell not in closedSpaces and cell not in [(width-1,height-1),(0,height-1),(0,0),(width-1,height-1)]:
            pellets.append(list(cell))
            i+=1
    maze["Pac-dots"] = pellets
    # 4 coins du labyrinthe 
    maze["PowerPellets"] = [[0,0], [0,height-1], [width-1,0], [width-1,height-1]]


def saveJson(filename, data):
    """Save the dictionary as a nicely formatted JSON file."""
    with open(f"{filename}.json", "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    maze = loadJson("maze")
    create_pellets(maze)
    saveJson("maze",maze)





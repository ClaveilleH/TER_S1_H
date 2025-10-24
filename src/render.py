#! /usr/bin/env python3
import maze_generator
import sys
import json
from flask import Flask, jsonify, request
import time


def get_lab(tailleX: int = 10, tailleY: int = 10) -> dict:
    maze = maze_generator.create_pacman_maze(tailleX, tailleY)
    return maze

def convert_maze_to_json(maze):
    dico = {}
    dico["type"] = "PacmanMaze"
    dico["name"] = f"Pacman Maze {maze['width']}x{maze['height']}"
    dico["width"] = maze["width"]
    dico["height"] = maze["height"]
    dico["adjList"] = {}
    for (x, y), voisins in maze["adjList"].items():
        dico["adjList"][f"({x},{y})"] = list(map(lambda v: list(v), voisins))
    
    dico["closedSpaces"] = []
    for liste in maze.get("closedSpaces", []):
        dico["closedSpaces"].append( list(map(lambda v: list(v), liste)) )

    dico["ghostHouse"] = list(map(lambda v: list(v), maze.get("ghostHouse", [])))
    # print(dico)
    return dico
    # return json.dumps(dico, indent=4, sort_keys=True)

#évite width ou/et length < 10 qui déclenche un out of range et on limite la grandeur du labyrinthe
def check_parameters(tailleX,tailleY,house_height,house_width, zone_width, zone_height, alignement,nb_zone) :
    """
    Vérifie que les paramètres entrés par l'utilasateur sont corrects
    ----
    tailleX : largeur maze int 
    tailleY : hauteur maze int
    house_height : hauteur ghosthouse int
    house_width : largeur ghosthouse int
    zone_width : largeur closed area int
    zone_height : hauteur closed area int
    alignement : int
    nb_zone : nombre de closed area int
    """

    if not(3 <= tailleX ) :
        return False, "The width of the maze must be at least of 3"
    if not(3 <= tailleY ) :
        return False, "The height of the maze must be at least of 3"
    if not(1<= house_height <= tailleX -2) :
        return False, "The height of the ghost house  must be at least of 1 and less than the maze size -2"
    if not(1<= house_width <= tailleY-2) :
        return False, "The width of the ghost house  must be at least of 1 and less than the maze size -2"
    if not ((tailleX%2== 0 and house_width%2== 0) or (tailleX%2==1 and house_width%2==1)):
        return False, "The maze and the ghost house need to be of the same parity"
    if  (alignement == "horizontal") :
        max_zone_width = (tailleX - (nb_zone + 1) * 2) // nb_zone # taille max pour garantir un espacement suffisant entre chaque zone et le contour 
        max_zone_height=( tailleY-house_height)//2-(2*2)
        if not( 2<=zone_width and zone_width<=max_zone_width) :
            return False, "Error: largeur des zones fermées non compatible avec la taille du labyrinthe et le nb de zones demandées"
        if not (2<=zone_height and zone_height<=max_zone_height) :
            return False, "erreur : hauteur des zones fermées non compatible avec la taile du labyrinthe et la taille de la ghosthouse"
        if ( nb_zone <= 2*(tailleX/4 - 2)):
            return False, "Error the number of closed area is too high"
    if  (alignement == "vertical") :
        max_zone_height = (tailleY - (nb_zone + 1) * 2) // nb_zone
        max_zone_width=tailleX-house_width//2 - (2*2)
        if not( 2<=zone_height and zone_height<=max_zone_height) :
            return False, "Error: zone_heigth"
        if not (2 <= zone_width and zone_width<=max_zone_width) :
            return False, "Error : zone_width"
        if ( 0 <= tailleY - (4*nb_zone+2)):
            return False, "Error the number of closed area is too high"
        
    return True,""

app = Flask(__name__)

@app.route('/sum')
def sum_numbers():
    a = request.args.get('a', type=int)
    b = request.args.get('b', type=int)
    if a is None or b is None:
        return jsonify({"error": "You must provide a and b"}), 400
    try: # pas sur d'en avoir besoin
        a = int(a)
        b = int(b)
    except ValueError:
        return jsonify({"error": "a and b must be integers"}), 400
    
    valid, msg = check_parameters(a, b)
    if not valid:
        return jsonify({"error": msg}), 400
    
    maze = get_lab(a, b)
    json_maze = convert_maze_to_json(maze)
    return jsonify(json_maze)



@app.route('/data', methods=['POST'])
def receive_data():
    data = request.get_json()
    a = data.get('a')
    b = data.get('b')
    if a is None or b is None:
        return jsonify({"error": "You must provide a and b"}), 400
    try:
        a = int(a)
        b = int(b)
    except ValueError:
        return jsonify({"error": "a and b must be integers"}), 400
    now = time.time()
    
    maze = get_lab(a, b)


    json_maze = convert_maze_to_json(maze)
    duration = time.time() - now
    print(f"Maze generated in {duration:.4f} seconds")
    return jsonify(json_maze)


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


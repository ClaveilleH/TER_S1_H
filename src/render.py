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
def check_size(a, b) :
    """
    Vérifie que la largeur et la longueur entrée en paramètre par l'utilisateur 
    """
    if not(10 <= a <= 50) :
        return False, "10 <= a <= 50"
    if not(10 <= b <= 50) :
        return False, "10 <= a <= 50"
    return True,""

def verif_params():
    pass


app = Flask(__name__)

@app.route('/sum')
def sum_numbers():
    tailleX = request.args.get('width', type=int)
    tailleY = request.args.get('height', type=int)
    house_width = request.args.get('house_width', type=int, default=4)
    house_height = request.args.get('house_height', type=int, default=4)
    alignement = request.args.get('alignment', type=str, default='horizontal')
    nb_zones = request.args.get('nb_zones', type=int, default=4)

    if tailleX is None or tailleY is None:
        return jsonify({"error": "You must provide width and height"}), 400
    try: # pas sur d'en avoir besoin
        tailleX = int(tailleX)
        tailleY = int(tailleY)
    except ValueError:
        return jsonify({"error": "width and height must be integers"}), 400

    valid, msg = check_size(tailleX, tailleY)
    if not valid:
        return jsonify({"error": msg}), 400

    maze = get_lab(tailleX, tailleY)
    json_maze = convert_maze_to_json(maze)
    return jsonify(json_maze)



@app.route('/data', methods=['POST'])
def receive_data():
    data = request.get_json()
    tailleX = data.get('width', 28)
    tailleY = data.get('height', 31)
    house_width = data.get('house_width', 4)
    house_height = data.get('house_height', 4)
    alignement = data.get('alignment', 'horizontal')
    nb_zones = data.get('nb_zones', 4)

    if not isinstance(tailleX, int) or not isinstance(tailleY, int):
        return jsonify({"error": "width and height must be integers"}), 400
    valid, msg = check_size(tailleX, tailleY)
    if not valid:
        return jsonify({"error": msg}), 400

    maze = get_lab(tailleX, tailleY)
    json_maze = convert_maze_to_json(maze)

    return jsonify(json_maze)


@app.route('/')
def index():
    return jsonify({"status": "ok", "service": "Pacmaze"}), 200

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


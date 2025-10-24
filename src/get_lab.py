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
    
    valid, msg = check_size(a, b)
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


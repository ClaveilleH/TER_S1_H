#! /usr/bin/env python3
import maze_generator
import sys
import json
from flask import Flask, jsonify, request
import time

import os
from pymongo import MongoClient
from bson.objectid import ObjectId
from bson.json_util import dumps
from mongo import mazes_collection

print("Connecting to MongoDB Atlas...")
MONGO_URI = os.environ.get("MONGO_URI")
client = MongoClient(MONGO_URI)
db =client["pacman"]
recorded_collection = db["recorded_games"]

try:
    client.admin.command('ping')
    print("MongoDB Atlas connection OK")
except Exception as e:
    print("Connection failed:", e)

print("Connected to MongoDB Atlas.")

def _get_lab(tailleX,tailleY,house_width, house_height, zone_width, zone_height, alignement,nb_zones) -> dict:
    maze = maze_generator.create_pacman_maze(tailleX,tailleY, house_width, house_height, zone_width, zone_height, alignement,nb_zones)
    return maze

def convert_maze_to_json(maze):
    dico = {}
    dico["type"] = "PacmanMaze"
    dico["name"] = f"Pacman Maze {maze['width']}x{maze['height']}"
    dico["width"] = maze["width"]
    dico["height"] = maze["height"]
    dico["adjList"] = {}
    dico["couloir"] = list(map(lambda v: list(v), maze["couloir"]))
    dico["wrapCell1"] = list(maze["wrapCell1"])
    dico["wrapCell2"] = list(maze["wrapCell2"])
    for (x, y), voisins in maze["adjList"].items():
        dico["adjList"][f"({x},{y})"] = list(map(lambda v: list(v), voisins))
    
    dico["closedSpaces"] = []
    for liste in maze.get("closedSpaces", []):
        dico["closedSpaces"].append( list(map(lambda v: list(v), liste)) )

    dico["ghostHouse"] = list(map(lambda v: list(v), maze.get("ghostHouse", [])))
    dico["ghostDoors"] = []
    assert "ghostDoors" in maze, "ghostDoor key missing in maze in convert_maze_to_json"
    assert maze["ghostDoors"] is not None, "ghostDoor is None in maze in convert_maze_to_json"
    assert maze["ghostDoors"] != [], "ghostDoor is empty in maze in convert_maze_to_json"
    for door in maze.get("ghostDoors", []):
        dico["ghostDoors"].append( [list(door[0]), list(door[1])] )
    # dico["Grade"] = maze["Grade"]
    # print(dico)
    return dico
    # return json.dumps(dico, indent=4, sort_keys=True)


def check_parameters(tailleX,tailleY,house_height,house_width, zone_width, zone_height, alignement,nb_zones) :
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
    
    Retourne (True, "") si tout va bien, sinon (False, "message d'erreur").
    """
    #taille labyrinthe
    if tailleX is None or tailleY is None:
        return False, "You must provide width and height"
    try:
        tailleX = int(tailleX)
        tailleY = int(tailleY)
    except (ValueError,TypeError):
        return False, "Width and height must be integers"

    if tailleX < 3:
        return False, "The width of the maze must be at least 3"
    if tailleY < 3:
        return False, "The height of the maze must be at least 3"
    #taille ghost thouse
    if house_height :
        try:
            house_height = int(house_height)
        except (ValueError,TypeError):
            return False, "House height must be an integer"
        if not(1<= house_height <= tailleY -2) :
            return False, "House height must be between 3 and maze height - 2"

    if house_width :
        try : 
            house_width = int(house_width)
        except (ValueError,TypeError) :
            return False, "House width must be an integer"
        if not(3<= house_width <= tailleX-2) :
            return False, "House width must be between 1 and maze width - 2"
        if not ((tailleX%2== 0 and house_width%2== 0) or (tailleX%2==1 and house_width%2==1)):
            return False, "The maze and the ghost house need to be of the same parity"
    #check alignement
    if alignement :
        if alignement not in ("horizontal", "vertical"):
            return False, "Alignement must be 'horizontal' or 'vertical'"
    #on vérifie les param de closed areas
    if nb_zones :
        try :
            nb_zones = int(nb_zones)
        except (ValueError,TypeError) :
            return False, "The number of zone must be an integer"
        max_nb_zone = int(2 * (tailleX / 4 - 2))
        if nb_zones > max_nb_zone:
            return False, f"Too many closed areas (max {max_nb_zone})"
        #on vérifie les dimensions des zones    
        if zone_height and zone_width:
            try: 
                zone_height = int(zone_height)
                zone_width = int(zone_width)
            except (ValueError,TypeError):
                return False, "Zone width and height must be integers"
            
            if alignement == "horizontal":
                max_zone_width = (tailleX - (nb_zones + 1) * 2) // nb_zones if nb_zones else tailleX // 2
                max_zone_height = (tailleY - (house_height or 1)) // 2 - 4
            else:  # vertical
                max_zone_height = (tailleY - (nb_zones + 1) * 2) // nb_zones if nb_zones else tailleY // 2
                max_zone_width = tailleX - (house_width or 1) // 2 - 4

            if not (2 <= zone_width <= max_zone_width):
                return False, "Zone width incompatible with maze size or number of zones"
            if not (2 <= zone_height <= max_zone_height):
                return False, "Zone height incompatible with maze size or ghost house"
        
    return True,""


app = Flask(__name__)


@app.route('/sum')
def sum_numbers():
    # ex : /sum?a=3&b=5
    tailleX = request.args.get('width', type=int)
    tailleY = request.args.get('height', type=int)
    house_width = request.args.get('house_width', type=int)
    house_height = request.args.get('house_height', type=int)
    zone_width = request.args.get('zone_width', type=int)
    zone_height = request.args.get('zone_height', type=int)
    alignement = request.args.get('alignement', type=str, default='horizontal')
    nb_zones = request.args.get('nb_zones', type=int)


    valid, msg = check_parameters(tailleX,tailleY,house_height,house_width, zone_width, zone_height, alignement,nb_zones)
    if not valid:
        return jsonify({"error": msg}), 400

    maze = _get_lab(tailleX,tailleY,house_height,house_width, zone_width, zone_height, alignement,nb_zones)
    assert maze is not None, "Maze generation failed in /sum endpoint"
    assert "ghostDoors" in maze, "ghostDoors key missing in generated maze."
    assert maze.get("ghostDoors", None) is not None, "ghostDoor is None in generated maze in /sum endpoint"
    assert maze.get("ghostDoors", None) != [], "ghostDoor is empty in generated maze in /sum endpoint"
    json_maze = convert_maze_to_json(maze)
    assert json_maze["ghostDoors"] is not None, "ghostDoor is None in convert_maze_to_json"
    # Générer un ident unique et stocker dans MongoDB
    from uuid import uuid4
    from datetime import datetime
    import copy
    
    ident = str(uuid4())
    json_maze["ident"] = ident
    json_maze["rating"] = None
    
    # Enregistrer le labyrinthe dans MongoDB
    result = mazes_collection.insert_one(copy.deepcopy(json_maze))
    ident = str(result.inserted_id)  # Convertir l’ObjectId en string

    # Renvoyer une réponse JSON propre
    
    return jsonify(json_maze)



@app.route('/data', methods=['POST'])
def receive_data():
    """
    Accept JSON body (preferred) or query params as fallback.
    Returns helpful 400 JSON errors when params are missing/invalid.
    """
    #! DEPRECATED ENDPOINT
    return jsonify({"error": "This endpoint is deprecated. Please use /get_lab instead."}), 410
    # try JSON body first
    payload = request.get_json(silent=True)

    if payload is not None:
        # use .get so missing keys return None
        tailleX     = payload.get("width")
        tailleY     = payload.get("height")
        house_width = payload.get("house_width")
        house_height= payload.get("house_height")
        zone_width  = payload.get("zone_width")
        zone_height = payload.get("zone_height")
        alignement  = payload.get("alignement", "horizontal")
        nb_zones    = payload.get("nb_zones")
    else:
        # fallback to query params
        tailleX     = request.args.get('width', type=int)
        tailleY     = request.args.get('height', type=int)
        house_width = request.args.get('house_width', type=int)
        house_height= request.args.get('house_height', type=int)
        zone_width  = request.args.get('zone_width', type=int)
        zone_height = request.args.get('zone_height', type=int)
        alignement  = request.args.get('alignement', type=str, default='horizontal')
        nb_zones    = request.args.get('nb_zones', type=int)

    # Quick check for required params
    if tailleX is None or tailleY is None:
        return jsonify({"error": "You must provide width and height"}), 400

    # optionally coerce types if JSON provided strings
    try:
        if isinstance(tailleX, str): tailleX = int(tailleX)
        if isinstance(tailleY, str): tailleY = int(tailleY)
        if isinstance(house_width, str): house_width = int(house_width)
        if isinstance(house_height, str): house_height = int(house_height)
        if isinstance(zone_width, str): zone_width = int(zone_width)
        if isinstance(zone_height, str): zone_height = int(zone_height)
        if isinstance(nb_zones, str): nb_zones = int(nb_zones)
    except ValueError:
        return jsonify({"error": "Numeric parameters must be integers"}), 400

    # IMPORTANT: call check_parameters with keyword args to avoid order bugs
    valid, msg = check_parameters(
        tailleX=tailleX,
        tailleY=tailleY,
        house_width=house_width,
        house_height=house_height,
        zone_width=zone_width,
        zone_height=zone_height,
        alignement=alignement,
        nb_zones=nb_zones
    )
    if not valid:
        return jsonify({"error": msg}), 400

    maze = _get_lab(tailleX, tailleY, house_width, house_height, zone_width, zone_height, alignement, nb_zones)
    json_maze = convert_maze_to_json(maze)

    # Générer un ident unique et stocker dans MongoDB
    from uuid import uuid4
    from datetime import datetime
    import copy
    
    ident = str(uuid4())
    json_maze["ident"] = ident
    json_maze["rating"] = None
    
    # Enregistrer le labyrinthe dans MongoDB
    result = mazes_collection.insert_one(copy.deepcopy(json_maze))
    ident = str(result.inserted_id)  # Convertir l’ObjectId en string

    # Renvoyer une réponse JSON propre
    
    
    return jsonify(json_maze)


@app.route('/get_lab', methods=['POST'])
def get_lab():
    """
    Accept JSON body (preferred) or query params as fallback.
    Returns helpful 400 JSON errors when params are missing/invalid.
    """
    # try JSON body first
    print(f"Lab requested at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    payload = request.get_json(silent=True)
    if payload is not None:
        # use .get so missing keys return None
        tailleX     = payload.get("width")
        tailleY     = payload.get("height")
        house_width = payload.get("house_width")
        house_height= payload.get("house_height")
        zone_width  = payload.get("zone_width")
        zone_height = payload.get("zone_height")
        alignement  = payload.get("alignement", "horizontal")
        nb_zones    = payload.get("nb_zones")
    else:
        # fallback to query params
        tailleX     = request.args.get('width', type=int)
        tailleY     = request.args.get('height', type=int)
        house_width = request.args.get('house_width', type=int)
        house_height= request.args.get('house_height', type=int)
        zone_width  = request.args.get('zone_width', type=int)
        zone_height = request.args.get('zone_height', type=int)
        alignement  = request.args.get('alignement', type=str, default='horizontal')
        nb_zones    = request.args.get('nb_zones', type=int)

    # Quick check for required params
    if tailleX is None or tailleY is None:
        return jsonify({"error": "You must provide width and height"}), 400

    # optionally coerce types if JSON provided strings
    try:
        if isinstance(tailleX, str): tailleX = int(tailleX)
        if isinstance(tailleY, str): tailleY = int(tailleY)
        if isinstance(house_width, str): house_width = int(house_width)
        if isinstance(house_height, str): house_height = int(house_height)
        if isinstance(zone_width, str): zone_width = int(zone_width)
        if isinstance(zone_height, str): zone_height = int(zone_height)
        if isinstance(nb_zones, str): nb_zones = int(nb_zones)
    except ValueError:
        return jsonify({"error": "Numeric parameters must be integers"}), 400

    # IMPORTANT: call check_parameters with keyword args to avoid order bugs
    valid, msg = check_parameters(
        tailleX=tailleX,
        tailleY=tailleY,
        house_width=house_width,
        house_height=house_height,
        zone_width=zone_width,
        zone_height=zone_height,
        alignement=alignement,
        nb_zones=nb_zones
    )
    if not valid:
        return jsonify({"error": msg}), 400

    maze = _get_lab(tailleX, tailleY, house_width, house_height, zone_width, zone_height, alignement, nb_zones)
    json_maze = convert_maze_to_json(maze)

    # Générer un ident unique et stocker dans MongoDB
    from uuid import uuid4
    from datetime import datetime
    import copy
    
    # ident = str(uuid4())
    # json_maze["ident"] = ident
    json_maze["rating"] = None
    
    # Enregistrer le labyrinthe dans MongoDB
    result = mazes_collection.insert_one(copy.deepcopy(json_maze))
    ident = str(result.inserted_id)  # Convertir l’ObjectId en string
    print(f"Inserted maze with id {ident}")
    # on ajoute l'identifiant MongoDB au labyrinthe
    json_maze["ident"] = ident    
    
    # Renvoyer une réponse JSON propre
    return jsonify(json_maze)


@app.route('/get_lab/<id>', methods=['GET'])
def get_lab_by_id(id):
    # Retrieve the maze from MongoDB using the ident
    maze = mazes_collection.find_one({"_id": ObjectId(id)})
    maze = json.loads(dumps(maze))  # Convert ObjectId to string for JSON serialization
    if maze is None:
        return jsonify({"error": "Maze not found"}), 404
    return jsonify(maze)


@app.route('/get_lab_list', methods=['GET'])
def get_lab_list():
    # Retrieve a list of all mazes from MongoDB
    # lst = [doc["_id"].__str__() for doc in mazes_collection.find({}, {"_id": 1})]
    # liste de {"id": ..., "name": ..., "rating": ...}
    lst = []
    for doc in mazes_collection.find({}, {"_id": 1}):
        maze = json.loads(dumps(doc))
        lst.append({
            "id": maze["_id"],
            "name": maze.get("name", ""),
            "rating": maze.get("rating", None)
        })
    return jsonify(lst)

@app.route('/get_all_by_rating/<rating>', methods=['GET'])
def get_all_by_rating(rating):
    try:
        rating = int(rating)
    except ValueError:
        return jsonify({"error": "Rating must be an integer"}), 400

    if not (1 <= rating <= 5):
        return jsonify({"error": "Rating must be between 1 and 5"}), 400

    mazes = mazes_collection.find({"rating": rating})
    maze_list = [json.loads(dumps(maze)) for maze in mazes]
    return jsonify(maze_list)

# @app.route('/get_by_rating/<rating>/<int:limit>', methods=['GET'])
# def get_by_rating(rating, limit):
#     try:
#         rating = int(rating)
#     except ValueError:
#         return jsonify({"error": "Rating must be an integer"}), 400

#     if not (1 <= rating <= 5):
#         return jsonify({"error": "Rating must be between 1 and 5"}), 400

#     mazes = mazes_collection.find({"rating": rating}).limit(limit)
#     maze_list = [json.loads(dumps(maze)) for maze in mazes]
#     return jsonify(maze_list)

# @app.route('/get_by_rating/<rating>/<int:from>/<int:limit>', methods=['GET'])
# def get_by_rating(rating, from_, limit):
#     try:
#         rating = int(rating)
#     except ValueError:
#         return jsonify({"error": "Rating must be an integer"}), 400

#     if not (1 <= rating <= 5):
#         return jsonify({"error": "Rating must be between 1 and 5"}), 400

#     mazes = mazes_collection.find({"rating": rating}).skip(from_).limit(limit)
#     maze_list = [json.loads(dumps(maze)) for maze in mazes]
#     return jsonify(maze_list)

@app.route('/get_by_rating/<rating>', methods=['GET'])
def get_by_rating(rating):
    from_ = request.args.get('from', default=0, type=int)
    limit = request.args.get('limit', default=9, type=int)
    try:
        rating = int(rating)
    except ValueError:
        return jsonify({"error": "Rating must be an integer"}), 400
    if rating == 0:
        # special case: return all mazes without filtering
        mazes = mazes_collection.find().skip(from_).limit(limit)
        maze_list = [json.loads(dumps(maze)) for maze in mazes]
        return jsonify(maze_list)


    if not (1 <= rating <= 5):
        return jsonify({"error": "Rating must be between 1 and 5"}), 400
    mazes = mazes_collection.find({"rating": rating}).skip(from_).limit(limit)
    maze_list = [json.loads(dumps(maze)) for maze in mazes]
    return jsonify(maze_list)
    


@app.route('/rate/<id>', methods=['POST'])
def rate(id):
    data = request.get_json()
    rating = data.get("rating")
    if rating is None or not (1 <= rating <= 5):
        return jsonify({"error": "Rating must be an integer between 1 and 5"}), 400

    try:
        id = str(id)
        obj_id = ObjectId(id)
    except Exception as e:
        print(f"Error converting id to ObjectId: {e}")
        return jsonify({"error": "Invalid ID format"}), 400

    maze = mazes_collection.find_one({"_id": obj_id})
    if maze is None:
        return jsonify({"error": "Maze not found"}), 404

    mazes_collection.update_one(
        {"_id": obj_id},           # <---- ici était l’erreur !
        {"$set": {"rating": rating}}
    )

    return jsonify({"message": "Rating updated"})


@app.route('/record/<maze_ident>', methods=['POST'])
def record(maze_ident):
    data = request.get_json()
    recorded_session = data.get("recorded")
    if recorded_session is None:
        return jsonify({"error": "The record of the session does not exist"}), 400
    
    try:
        obj_id = ObjectId(maze_ident)
    except:
        return jsonify({"error": "Invalid maze ID format"}), 400


    maze = mazes_collection.find_one({"_id": obj_id})
    if maze is None:
        return jsonify({"error": "Maze not found"}), 404

    # on supprime les anciens enregistrements pour ce maze_ident
    recorded_collection.delete_many({"maze_ident": obj_id})
   
    document = {
        "maze_ident": obj_id,
        "recorded": recorded_session,
    }

    recorded_collection.insert_one(document)
    return jsonify({"message": "Recorded play added"})


@app.route('/replay/<maze_ident>', methods=['GET'])
def replay(maze_ident):
    try:
        obj_id = ObjectId(maze_ident)
    except:
        return jsonify({"error": "Invalid maze ID format"}), 400

    maze = mazes_collection.find_one({"_id": obj_id})
    if maze is None:
        return jsonify({"error": "Maze not found"}), 404

    recorded_session = recorded_collection.find_one({"maze_ident": obj_id})
    if recorded_session is None:
        return jsonify({"error": "No recorded session found for this maze"}), 404

    return jsonify({
        "maze_ident": maze_ident,
        "recorded": recorded_session["recorded"]
    })



if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


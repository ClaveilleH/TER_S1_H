import requests
import json
URL = "https://pacmaze-S1-h.onrender.com/"
# URL = "http://127.0.0.1:8080/"

def convert_json_to_maze_dict(json_maze):
    maze = {"adjList": {}}
    for cell_str, neighbors in json_maze["adjList"].items():
        cell = tuple(map(int, cell_str.strip("()").split(",")))

        # maze["adjList"][cell] = neighbors
        maze["adjList"][cell] = tuple(map(tuple, neighbors))
        # print
    maze["width"] = json_maze["width"]
    maze["height"] = json_maze["height"]
    # maze["closedSpaces"] = json_maze.get("closedSpaces", [])
    maze["closedSpaces"] = [ tuple(map(tuple, lst)) for lst in json_maze.get("closedSpaces", []) ]
    maze["ghostHouse"] = tuple(map(tuple, json_maze.get("ghostHouse", [])))
    maze["ghostDoors"] = tuple( (tuple(map(tuple, door)) for door in json_maze.get("ghostDoors", [])) )
    maze["couloir"] = set( tuple(map(int, cell_str.strip("()").split(","))) for cell_str in json_maze.get("couloir", []) )
    maze["wrapCell1"] = tuple(map(int, json_maze.get("wrapCell1", [])))
    maze["wrapCell2"] = tuple(map(int, json_maze.get("wrapCell2", [])))
    for key in ["ident", "name", "rating"]:
        if key in json_maze:
            maze[key] = json_maze[key]
    # maze["ghostHouse"] = json_maze.get("ghostHouse", [])
    return maze


def request_maze_from_server(width, height, house_width=None, house_height=None, zone_width=None, zone_height=None, alignement=None, nb_zones=None):
    print(f"Requesting maze of size {width}x{height} from server...")
    print (f"house_width: {house_width}, house_height: {house_height}")
    url = f"{URL}get_lab"
    # url = f"http://127.0.0.1:8080/data"
    
    # https://pacmaze-S1-h.onrender.com/?width=15&height=15
    data = {
        "width": width,
        "height": height,
        "house_width": house_width,
        "house_height": house_height,
        "zone_width": zone_width,
        "zone_height": zone_height,
        "alignement": alignement,
        "nb_zones": nb_zones,
    }
    response = requests.post(url, json=data)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        # print("Maze received from server.")
        # print(response.text)
        maze = response.json()
        maze = convert_json_to_maze_dict(maze)
        # print(maze)
        return maze
    else:        
        print(f"Error fetching maze: {response.status_code}")
        print(response.text)
        return None
    
def request_maze_list_from_server():
    print("Requesting maze list from server...")
    url = f"{URL}get_lab_list"
    response = requests.get(url)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        print(response.json())
        mazes_id_list = response.json()
        return mazes_id_list
    else:
        print(f"Error fetching maze list: {response.status_code}")
        return None

def request_rate_maze(id, rating):
    print(f"Rating maze {id} with rating {rating}...")
    url = f"{URL}rate/{id}"
    data = {
        "rating": rating
    }
    response = requests.post(url, json=data)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        return result
    else:
        print(f"Error rating maze: {response.status_code}")
        return None
    
def request_recorded_session(id, recorded):
    print(f"recorded session maze {id}...")
    url = f"https://pacmaze-S1-h.onrender.com/record/{id}"
    data = recorded
    response = requests.post(url, json=data)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        return result
    else:
        print(f"Error recorded maze: {response.status_code}")
        return None


def request_get_maze_by_id(id):
    print(f"Requesting maze with id {id} from server...")
    url = f"{URL}get_lab/{id}"
    response = requests.get(url)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        maze = response.json()
        maze = convert_json_to_maze_dict(maze)
        return maze
    else:
        print(f"Error fetching maze by id: {response.status_code}")
        return None
    
def request_get_mazes_by_rating(rating, from_=0, limit=9):
    """
    Liste de {'id': ..., 'rating': ..., 'name': ...}
    url = f"{URL}get_by_rating/{rating}?from={from_}&limit={limit}"
    """
    if limit is not None:
        print(f"Requesting {from_} up to {limit} mazes with rating {rating} from server...")
        url = f"{URL}get_by_rating/{rating}?from={from_}&limit={limit}"
    else:
        print(f"Requesting all mazes with rating {rating} from server...")
        url = f"{URL}get_all_by_rating/{rating}"
    response = requests.get(url)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        mazes_json = response.json()
        mazes = [convert_json_to_maze_dict(m) for m in mazes_json]
        return mazes
        return mazes_json
    else:
        print(f"Error fetching mazes by rating: {response.status_code}")
        return None

# ============== ENREGISTREMENT DE SESSIONS ==============
def request_recorded_session(maze_ident, recorded):
    print(f"recorded session maze {maze_ident}...")
    recorded_json = [list(move) for move in recorded]

    url = f"{URL}record/{maze_ident}"
    data = {"recorded": recorded_json}

    response = requests.post(url, json=data)
    print(f"Response status code recorded session: {response.status_code}")

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error recording session: {response.status_code} {response.text}")
        return None
    

def request_replay_session(maze_ident):
    print(f"Requesting replay session for maze {maze_ident}...")
    url = f"{URL}replay/{maze_ident}"
    response = requests.get(url)
    print(f"Response status code replay session: {response.status_code}")

    if response.status_code == 200:
        replay_data = response.json()
        replay_moves = [tuple(move) for move in replay_data.get("recorded", [])]
        return replay_moves
    else:
        print(f"Error fetching replay session: {response.status_code} {response.text}")
        return None



# @app.route('/get_lab/<id>', methods=['GET'])
# @app.route('/get_lab_list', methods=['GET'])
# @app.route('/get_all_by_rating/<rating>', methods=['GET'])
# @app.route('/get_by_rating/<rating>/<int:limit>', methods=['GET'])
# @app.route('/rate/<id>', methods=['POST'])


if __name__ == "__main__":
    width = 20
    height = 20
    maze = request_maze_from_server(width, height)
    # print(maze)
    # import afficher
    # afficher.Game(request_maze_from_server, tailleX=width, tailleY=height).main_loop()
    # print(json.dumps(maze, indent=2))


"""
width
height
house_width
house_height
zone_width
zone_height
alignement
nb_zones
"""


import requests
import json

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
    # maze["ghostHouse"] = json_maze.get("ghostHouse", [])
    return maze


def request_maze_from_server(width, height, house_width=None, house_height=None, zone_width=None, zone_height=None, alignement=None, nb_zones=None):
    print(f"Requesting maze of size {width}x{height} from server...")
    url = f"https://pacmaze-S1-h.onrender.com/data"
    # url = f"http://127.0.0.1:8080/data"
    
    # https://pacmaze-S1-h.onrender.com/?width=15&height=15
    data = {
        "width": width,
        "height": height,
        "house_width": None,
        "house_height": None,
        "zone_width": None,
        "zone_height": None,
        "alignement": None,
        "nb_zones": None,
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
        return None
    


if __name__ == "__main__":
    width = 20
    height = 20
    maze = request_maze_from_server(width, height)
    print(maze)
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
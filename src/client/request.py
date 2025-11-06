import requests
import json

def convert_json_to_maze_dict(json_maze):
    maze = {"adjList": {}}
    for cell_str, neighbors in json_maze["adjList"].items():
        cell = tuple(map(int, cell_str.strip("()").split(",")))

        maze["adjList"][cell] = maze["adjList"].get(cell, [])
    
    maze["width"] = json_maze["width"]
    maze["height"] = json_maze["height"]
    maze["closedSpaces"] = json_maze.get("closedSpaces", [])
    maze["ghostHouse"] = json_maze.get("ghostHouse", [])
    return maze


def request_maze_from_server(width, height):
    print(f"Requesting maze of size {width}x{height} from server...")
    url = f"https://pacmaze-S1-h.onrender.com/data"
    # https://pacmaze-S1-h.onrender.com/?width=15&height=15
    data = {
        "width": width,
        "height": height,
        "house_width": 4,
        "house_height": 4,
        "alignement": "horizontal",
        "nb_zones": 4
    }
    response = requests.post(url, json=data)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200:
        maze = response.json()
        maze = convert_json_to_maze_dict(maze)
        return maze
    else:        
        print(f"Error fetching maze: {response.status_code}")
        return None
    

if __name__ == "__main__":
    width = 20
    height = 20
    maze = request_maze_from_server(width, height)
    print(maze)
    import afficher
    afficher.Game(request_maze_from_server, tailleX=width, tailleY=height).main_loop()
    # print(json.dumps(maze, indent=2))
import requests
import json

def convert_json_to_maze_dict(json_maze):
    maze = {"adjList": {}}
    for cell_str, neighbors in json_maze["adjList"].items():
        cell = tuple(map(int, cell_str.strip("()").split(", ")))
        maze["adjList"][cell] = [tuple(map(int, n.strip("()").split(", "))) for n in neighbors]
    return maze


def request_maze_from_server(width, height):
    url = f"https://pacmaze-S1-h.onrender.com/"
    # https://pacmaze-S1-h.onrender.com/?width=15&height=15
    data = {
        "width": width,
        "height": height,
        "house_width": 4,
        "house_height": 4,
        "alignment": "horizontal",
        "nb_zones": 4
    }
    response = requests.post(url, json=data)
    if response.status_code == 200:
        maze = response.json()
        return maze
    else:        
        print(f"Error fetching maze: {response.status_code}")
        return None
    

if __name__ == "__main__":
    width = 15
    height = 15
    maze = request_maze_from_server(width, height)
    print(json.dumps(maze, indent=2))
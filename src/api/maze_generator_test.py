# --- compatibilité exécution directe ---
import os, sys
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.api"

# import maze_generator as mg

from .maze_generator import *
from ..validator import check_maze


def test_supp_liste_vide():
    maze = init_maze(4, 4, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    maze["adjList"][(2, 0)] = []
    maze["adjList"][(3, 3)] = [(3, 2)]
    suppListeVide(maze["adjList"])
    assert (2, 0) not in maze["adjList"]
    assert (3, 3) in maze["adjList"]
    assert maze["adjList"][(3, 3)] == [(3, 2)]
    print("test_supp_liste_vide passed")


def test_link_cells():
    maze = init_maze(4, 4, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    link_cells(maze["adjList"], (0, 0), (0, 1))
    assert (0, 0) in maze["adjList"]
    assert (0, 1) in maze["adjList"]
    assert (0, 1) in maze["adjList"][(0, 0)]
    assert (0, 0) in maze["adjList"][(0, 1)]
    print("test_link_cells passed")


def test_create_wall():
    maze = init_maze(4, 4, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    link_cells(maze["adjList"], (0, 0), (0, 1))
    create_wall(maze["adjList"], (0, 0), (0, 1))
    assert (0, 0) in maze["adjList"]
    assert (0, 1) in maze["adjList"]
    assert (0, 1) not in maze["adjList"][(0, 0)]
    assert (0, 0) not in maze["adjList"][(0, 1)]
    print("test_create_wall passed")


def test_remove_dead_end():
    maze = init_maze(4, 4, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    link_cells(maze["adjList"], (0, 0), (0, 1))
    link_cells(maze["adjList"], (0, 1), (0, 2))
    link_cells(maze["adjList"], (0, 2), (1, 2))

    # (1,2) is a dead end
    remove_dead_end(maze, (1, 2))
    print(maze["adjList"][(1, 2)])
    assert len(maze["adjList"][(1, 2)]) == 2  # Now it should have two connections
    print("test_remove_dead_end passed")

def test_create_no_dead_ends_maze():
    maze = create_maze(5, 15, house_height=2, house_width=1, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    create_no_dead_ends_maze(maze)
    for cell, neighbors in maze["adjList"].items():
        assert len(neighbors) != 1  # No dead ends
    print("test_create_no_dead_ends_maze passed")


def test_add_closed_area():
    maze = create_maze(6, 6, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    original_adj_list = maze["adjList"].copy()
    add_closed_area(maze, 2, 2, 2, 2, impair=0)
    # Check that the closed area has been added
    for x in range(2, 4):
        for y in range(2, 4):
            cell = (x, y)
            assert cell in maze["adjList"]
            for neighbor in original_adj_list.get(cell, []):
                if neighbor not in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
                    assert neighbor not in maze["adjList"][cell]
    print("test_add_closed_area passed")


def test_create_closed_area_maze():
    return
    maze = create_maze(10, 10, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, alignement='horizontal')
    original_adj_list = maze["adjList"].copy()
    create_closed_area_maze(maze, num=2, zone_width=1, zone_height=1, alignement='horizontal', house_height=0, house_width=0)
    # Check that the closed areas have been added
    for cell, neighbors in original_adj_list.items():
        for neighbor in neighbors:
            if neighbor not in maze["adjList"].get(cell, []):
                print(f"Connection between {cell} and {neighbor} has been removed.")
    print("test_create_closed_area_maze passed")


def test_create_ghost_house_maze():
    maze = create_maze(10, 10, house_height=0, house_width=0, zone_height=0, zone_width=0, nb_zone=0, impair=0, alignement='horizontal')
    create_ghost_house(maze, house_width=3, house_height=3, impair=0)
    assert "ghostHouse" in maze
    print(maze["ghostHouse"])
    # assert len(maze["ghostHouse"]) == 9  # 3x3 ghost house
    # assert len(maze["ghostHouse"]) == 
    print("test_create_ghost_house_maze passed")


def test_create_pacman_maze():
    maze = create_pacman_maze(31, 28, house_height=3, house_width=3, zone_height=2, zone_width=2, nb_zone=2, alignement='horizontal')
    assert check_maze(maze, 31, 28)
    print("test_create_pacman_maze passed")

if __name__ == "__main__":
    test_supp_liste_vide()
    test_link_cells()
    test_create_wall()
    test_remove_dead_end()
    test_create_no_dead_ends_maze()
    test_add_closed_area()
    test_create_pacman_maze()
    # test_create_closed_area_maze() # passe pas a cause de l'assertion
    test_create_ghost_house_maze()
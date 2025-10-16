import maze_generator as mg



def test_supp_liste_vide():
    maze = mg.init_maze(4, 4)
    maze["adjList"][(2, 0)] = []
    maze["adjList"][(3, 3)] = [(3, 2)]
    mg.suppListeVide(maze["adjList"])
    assert (2, 0) not in maze["adjList"]
    assert (3, 3) in maze["adjList"]
    assert maze["adjList"][(3, 3)] == [(3, 2)]
    print("test_supp_liste_vide passed")


def test_link_cells():
    maze = mg.init_maze(4, 4)
    mg.link_cells(maze["adjList"], (0, 0), (0, 1))
    assert (0, 0) in maze["adjList"]
    assert (0, 1) in maze["adjList"]
    assert (0, 1) in maze["adjList"][(0, 0)]
    assert (0, 0) in maze["adjList"][(0, 1)]
    print("test_link_cells passed")


def test_create_wall():
    maze = mg.init_maze(4, 4)
    mg.link_cells(maze["adjList"], (0, 0), (0, 1))
    mg.create_wall(maze["adjList"], (0, 0), (0, 1))
    assert (0, 0) in maze["adjList"]
    assert (0, 1) in maze["adjList"]
    assert (0, 1) not in maze["adjList"][(0, 0)]
    assert (0, 0) not in maze["adjList"][(0, 1)]
    print("test_create_wall passed")


def test_remove_dead_end():
    maze = mg.init_maze(4, 4)
    mg.link_cells(maze["adjList"], (0, 0), (0, 1))
    mg.link_cells(maze["adjList"], (0, 1), (0, 2))
    mg.link_cells(maze["adjList"], (0, 2), (1, 2))

    # (1,2) is a dead end
    mg.remove_dead_end(maze, (1, 2))
    print(maze["adjList"][(1, 2)])
    assert len(maze["adjList"][(1, 2)]) == 2  # Now it should have two connections
    print("test_remove_dead_end passed")

def test_create_no_dead_ends_maze():
    maze = mg.create_maze(4, 4)
    mg.create_no_dead_ends_maze(maze)
    for cell, neighbors in maze["adjList"].items():
        assert len(neighbors) != 1  # No dead ends
    print("test_create_no_dead_ends_maze passed")


def test_add_closed_area():
    maze = mg.create_maze(6, 6)
    original_adj_list = maze["adjList"].copy()
    mg.add_closed_area(maze, 2, 2, 2, 2)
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
    maze = mg.create_maze(10, 10)
    original_adj_list = maze["adjList"].copy()
    mg.create_closed_area_maze(maze, num=2)
    # Check that the closed areas have been added
    for cell, neighbors in original_adj_list.items():
        for neighbor in neighbors:
            if neighbor not in maze["adjList"].get(cell, []):
                print(f"Connection between {cell} and {neighbor} has been removed.")
    print("test_create_closed_area_maze passed")


def test_create_ghost_house_maze():
    maze = mg.create_maze(10, 10)
    mg.create_ghost_house_maze(maze, house_width=3, house_height=3)
    assert "ghostHouse" in maze
    print(maze["ghostHouse"])
    # assert len(maze["ghostHouse"]) == 9  # 3x3 ghost house
    # assert len(maze["ghostHouse"]) == 
    print("test_create_ghost_house_maze passed")


if __name__ == "__main__":
    test_supp_liste_vide()
    test_link_cells()
    test_create_wall()
    test_remove_dead_end()
    test_create_no_dead_ends_maze()
    test_add_closed_area()
    test_create_closed_area_maze()
    test_create_ghost_house_maze()
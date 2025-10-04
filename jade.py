# Jade Frelat jade.frelat@etu.univ-cotedazur.fr via unice.onmicrosoft.com 
	
# 16:32 (il y a 0 minute)
	
# À Hugo
# Ce message semble être en anglais
import random

def create_maze(width, height):
    res = {}
    stack = [(0, 0)]
    visited = [(0, 0)]

    while stack:
        x, y = stack[-1]  
        neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
       
        unvisited_neighbors = [
            (nx, ny) for (nx, ny) in neighbors
            if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited
        ]

        if unvisited_neighbors:
            new_cell = random.choice(unvisited_neighbors)
            visited.append(new_cell)

            res.setdefault((x, y), []).append(new_cell)
            res.setdefault(new_cell, []).append((x, y))

            stack.append(new_cell)
        else:
            stack.pop()

    return res

print(create_maze(4, 4))


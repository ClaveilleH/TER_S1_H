import pygame
import time 
import heapq

def pacman_move(maze,environment,dircetion):
        pacman=environment["Pacman"]
        pac_man_pos= pacman["position"]
        x,y=pac_man_pos
        if dircetion=="UP":
            new_pos= (x,y-1)
        elif dircetion=="DOWN":
            new_pos= (x,y+1)   
        elif dircetion=="LEFT":
            new_pos= (x-1,y)
        elif dircetion=="RIGHT":
            new_pos= (x+1,y)
        if new_pos in maze["adjList"][pac_man_pos]:
            environment["Pacman"]["position"]=new_pos  
        pacman_pos=environment["Pacman"]["position"]
        if pacman_pos in environment["Pac-dots"]:
                     environment["score"]+=10
                     environment["Pac-dots"].remove(pacman_pos)
        if pacman_pos in  environment["Powerpellets"]:
                      environment["score"]+=50
                      environment["Powerpellets"].remove(pacman_pos)
                      environment["Pacman"]["status"]="powered"
        pos_ghosts=[ghost["position"] for ghost in   environment["Ghosts"] if ghost["status"]=="alive"]
        if pacman_pos in pos_ghosts:
                if   environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in   environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                          environment["Pacman"]["status"]="dead"


def dijkstra(graph, start, end):
    dist = {node: float('inf') for node in graph}
    prev = {node: None for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        current_dist, u = heapq.heappop(heap)
        if current_dist > dist[u]:
            continue  
        for v in graph[u]:
            new_dist = dist[u] + 1  
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))
    if dist[end] == float('inf'):
        return None  
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = prev[node]
    return list(reversed(path))


            
  


def ghost_move(maze,environment,ghost):
    if environment["Pacman"]["status"]=="dead":
        return
    goal=environment["Pacman"]["position"]
    current_pos=ghost["position"]
    graph=maze["adjList"]
    path=dijkstra(graph,current_pos,goal)
    next_step=path[1]
    ghost["position"]=next_step
    pacman_pos=   environment["Pacman"]["position"]
    pos_ghosts=[ghost["position"] for ghost in    environment["Ghosts"] if ghost["status"]=="alive"]
    if pacman_pos in pos_ghosts:
                if    environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in    environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                           environment["Pacman"]["status"]="dead"
  
    
    
    
    
def game(maze,environment):
    direction="DOWN"
    while  True:
        if environment["Pacman"]["status"]=="dead":
            break
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    direction = "UP"
                elif event.key == pygame.K_DOWN:
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT:
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT:
                    direction = "RIGHT"
        pacman_move(maze,environment,direction)
        for ghost in[ ghost for ghost  in  environment["Ghosts"] if ghost["status"]=="alive"]  :
                ghost_move(maze,environment,ghost)    
        pacman_pos=environment["Pacman"]["position"]
        if pacman_pos in environment["Pac-dots"]:
                environment["score"]+=10
                environment["Pac-dots"].remove(pacman_pos)
        if pacman_pos in environment["Powerpellets"]:
                environment["score"]+=50
                environment["Powerpellets"].remove(pacman_pos)
                environment["Pacman"]["status"]="powered"
        pos_ghosts=[ghost["position"] for ghost in environment["Ghosts"] if ghost["status"]=="alive"]
        if pacman_pos in pos_ghosts:
                if environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in environment["Ghosts"]:
                        if ghost["position"]==pacman_pos:
                            ghost["status"]="eaten"
                else:
                    environment["Pacman"]["status"]="dead"
    
        time.sleep(0.4)
        
        

        
        
        
        
   
    
    
        

        
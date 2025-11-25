import pygame
import time 
import heapq


def pacman_move(maze,environment,dircetion):
        pacman=environment["Pacman"]
        if pacman["status"]=="dead":
                return
        if pacman["status"]=="powered":
            if  pacman["power_timer"] ==5:
                 pacman["status"]="alive"
            else:
                pacman["power_timer"]+=1
        if len(environment["Pac-dots"])==0 and len (environment["Powerpellets"])==0:
            return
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
        if new_pos in maze["adjList"][pac_man_pos]and not( new_pos in maze["ghostHouse"]):
            environment["Pacman"]["position"]=new_pos  
        pacman_pos=environment["Pacman"]["position"]
        if pacman_pos in environment["Pac-dots"]:
                     environment["score"]+=10
                     environment["Pac-dots"].remove(pacman_pos)
        if pacman_pos in  environment["Powerpellets"]:
                      environment["score"]+=50
                      environment["Powerpellets"].remove(pacman_pos)
                      environment["Pacman"]["status"]="powered"
                      environment["Pacman"]["power_timer"]=0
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
                          print("looser")
                          print("score: ",environment["score"])
        if len(environment["Pac-dots"])==0 and len (environment["Powerpellets"])==0:
                print("winner")
                print("score: ",environment["score"])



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


            
  


def ghost_move1(maze,environment,ghost):
    if environment["Pacman"]["status"]=="dead":
        return
    goal=environment["Pacman"]["position"]
    current_pos=ghost["position"]
    graph=maze["adjList"]
    path=dijkstra(maze["adjList"],current_pos,goal)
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
                            print("looser")
                            print("score:", environment["score"])
                            environment["Pacman"]["status"]="dead"
  
def manathan(graph,start,end):
    xstart,ystart=start
    xend,yend=end
    if xend>xstart and( xstart+1, ystart) in graph:
        new_pos=( xstart+1, ystart)
    elif xend<xstart and( xstart-1, ystart) in graph:
        new_pos=( xstart-1, ystart)
    elif yend<ystart and( xstart, ystart-1) in graph:
        new_pos=(  xstart, ystart-1)
    elif yend>ystart and( xstart, ystart+1) in graph:
        new_pos=(  xstart, ystart+1)
    elif  (xstart+1, ystart )in graph:
        new_pos=( xstart+1, ystart)
    elif( xstart-1, ystart) in graph:
        new_pos=( xstart-1, ystart)
    elif( xstart, ystart-1) in graph:
        new_pos=(  xstart, ystart-1)
    elif ( xstart, ystart+1) in graph:
        new_pos=(  xstart, ystart+1)
    return new_pos
    
    
def ghost_move2(maze,environment,ghost):
    if environment["Pacman"]["status"]=="dead":
        return
    goal=environment["Pacman"]["position"]
    current_pos=ghost["position"]
    graph=maze["adjList"]
    next_step=manathan(graph,current_pos,goal)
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
                            print("looser")
                            print("score:", environment["score"])
                            environment["Pacman"]["status"]="dead"
                            
                            
def free_ghost(ghost,maze,environment):
    house_height= maze["houseHeight"]
    height=maze["height"]
    width=maze["width"]
    goal=width//2,height//2-house_height//2-1
    current_pos=ghost["position"]
    graph=maze["adjList"]
    path=dijkstra(graph,current_pos,goal)
    next_step=path[1]
    ghost["position"]=next_step
    if next_step==goal:
        ghost["status"]="alive"
        pacman_pos=environment["Pacman"]["position"]
        if pacman_pos ==next_step:
                if    environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in    environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                            print("looser")
                            print("score:", environment["score"])
                            environment["Pacman"]["status"]="dead"
        
    
def game(maze,environment,direction):
        pacman_move(maze,environment,direction)
        alive_ghosts=[ ghost for ghost  in  environment["Ghosts"] if ghost["status"]=="alive"]  
        home_ghosts=[ ghost for ghost  in  environment["Ghosts"] if ghost["status"]=="home"]  
        for ghost in alive_ghosts:
            if ghost["id"]%2==0:
                ghost_move1(maze,environment,ghost) 
            else:
                ghost_move2(maze,environment,ghost) 
        if len(home_ghosts)==0:
            close_door(maze)
        else:
            free_ghost(home_ghosts[0],maze,environment)
                
def open_door(maze):
    ghost_house=maze["ghostHouse"]
    if not ghost_house:
        return
    house_height= maze["houseHeight"]
    height=maze["height"]
    width=maze["width"]
    door= width//2,height//2-house_height//2
    exit= width//2,height//2-house_height//2-1
    listeAdj=maze["adjList"]
    listeAdj.setdefault(door, []).append(exit) #si cella deja dans le dico maze on ajoute a la liste qui lui est asociee cellb sinon on la cree 
    listeAdj.setdefault(exit, []).append(door) #si cellb deja dans le dico maze on ajoute a la liste qui lui est asociee cella sinon on la cree 
        
def close_door(maze):
    ghost_house=maze["ghostHouse"]
    if not ghost_house:
        return
    house_height= maze["houseHeight"]
    height=maze["height"]
    width=maze["width"]
    door= width//2,height//2-house_height//2
    exit= width//2,height//2-house_height//2-1
    listeAdj=maze["adjList"]
    if  door in listeAdj[exit]:
        listeAdj[door].remove(exit) #on supprime l arrete entre cella et cellb
        listeAdj[exit].remove(door) #on supprime l arrete entre cellb et cella

    



    
    
        
        
        

        
        
        
        
   
    
    
        

        
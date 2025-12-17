from collections import deque
import heapq
import random
directionsInv = {
        (0, -1) : "UP" ,
        (0, 1) : "DOWN",
        (-1, 0) : "LEFT",
        (1, 0) : "RIGHT", 
        }


def getLegalPositions(pos, maze_adjlist):  
    x = pos[0]
    y = pos[1]
    possibility = {
        (x + 1, y): "RIGHT",
        (x - 1, y): "LEFT",
        (x, y - 1): "UP",
        (x,y + 1): "DOWN"
    }

    neighbors = maze_adjlist.get(pos, [])
    poss = [x for x in neighbors  if x in possibility]
    return poss
 

def manhattanDistance(x1, y1, x2, y2):
    """Retourne la distance de Manhattan entre (x1, y1) et (x2, y2)."""
    return abs(x1 - x2) + abs(y1 - y2)

def manatthan(start,end):
   if start[0] > end[0]:
         return "LEFT"
   elif start[0] < end[0]:
            return "RIGHT"
   elif start[1] > end[1]:
            return "UP"
   else:
            return "DOWN"
    
def bfs(maze_adjlist, start, end):
    queue = deque([(start, [start])])
    visited = set([start])
    
    while queue:
        node, path = queue.popleft()
    
        if node == end:
             return len(path) - 1, path 
       
        for neighbor in maze_adjlist.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return float('inf'), []


def distanceScores(ghost_pos, pac_pos, data):
    # calcul de la distance selon la distanceEval pour chaque action  
        scores = []  
        for action in data["legal"]:  
            dx, dy = data["directions"][action]  
            next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)  
            dist = data["distanceEval"](next_pos[0], next_pos[1], pac_pos[0], pac_pos[1])  
            scores.append(dist)
        return scores


def distancePath(ghost_pos, pac_pos, legal, maze_adjlist, distanceEval):
    # calcul meilleur chemin jusqu'à pac_pos 
    dist, path = distanceEval(maze_adjlist,ghost_pos, pac_pos) 
    if dist == float("inf") or len(path) < 2:
        # mouvement par défaut
        return legal[0]
    
    next_pos = path[1]

    dx = next_pos[0] - ghost_pos[0]
    dy = next_pos[1] - ghost_pos[1]

    action = directionsInv.get((dx, dy))

    if action in legal : 
        return action
    else : 
        return legal[0] 
    
    
    
def no_pacman_pos(self,ghost_pos, pac_pos,maze_adjlist,legal,current_dir="UP"):
    
    if ghost_pos[0]==pac_pos[0] or ghost_pos[1]==pac_pos[1]:
       dist, path = bfs(maze_adjlist,ghost_pos, pac_pos) 
       if dist == manhattanDistance(ghost_pos[0], ghost_pos[1], pac_pos[0], pac_pos[1]) :#on le voit :
              #print("vu")
              self.pac_pos=pac_pos
              #print(self.pac_pos)
              if pac_pos[0]>ghost_pos[0]:
                  return "RIGHT"
              elif pac_pos[0]<ghost_pos[0]:   
                    return "LEFT"
              elif pac_pos[1]>ghost_pos[1]:
                    return "DOWN"
              elif pac_pos[1]<ghost_pos[1]:
                    return "UP"
    if current_dir in legal:
        return current_dir
    return random.choice(legal)



           
def a_star(listAdj,start,end,heuristique):
    dist = {}
    x,y = start 
    dist[start] = 0
    visited=set()
    node=None
    Q =[(0,0,x,y)] #heuristique, distance,x, y 
    prev={} #pour reconstruire le chemin 
    while Q:
        heuristique_to_en,dist_from_start,x,y=heapq.heappop(Q)
        visited.add((x,y))
        if (x,y)==end:
            node = end

            break
        voisins=listAdj[(x,y)]
        for (vx,vy) in voisins:
            if (vx,vy) not in visited:
                if  (vx,vy) not in dist or   dist_from_start+1 <dist[(vx,vy)] :
                    prev[(vx,vy)]=(x,y)
                    dist[(vx,vy)] = dist_from_start+1
                    vheuristiqiue= dist_from_start+1 +heuristique(vx,vy,end[0],end[1])
                    heapq.heappush(Q,(vheuristiqiue,dist_from_start+1,vx,vy))
    path = []
    if node:
        while node !=start:
                path.append(node)
                node = prev[node]
        path.append(start)
        path.reverse()
        return dist[end], path
    return 0,[]

def a_star_next_move(listAdj,start,end,heuristique):
    dist, path = a_star(listAdj,start,end,heuristique)
    if dist is None or len(path) < 2:
        return None  
    next_pos = path[1]
    dx = next_pos[0] - start[0]
    dy = next_pos[1] - start[1]
    action = directionsInv.get((dx, dy))
    return action
            
                  
        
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
    path.reverse()
    return dist[end], path

def heuristiquePowerPellets(pac_pos, data) :
    corners = [(0,0), (0,data["tailleY"]-1), (data["tailleX"]-1,0), (data["tailleX"]-1,data["tailleY"]-1)]
    unvisited_corners = [c for c in corners if c not in getattr(data, "visited_corners", [])]
    if unvisited_corners:
        min_corner_dist = min(manhattanDistance(pac_pos[0], pac_pos[1], c[0], c[1]) for c in unvisited_corners)
        score_corners = (data["tailleX"] + data["tailleY"]) - min_corner_dist
    else:
        score_corners = 0
    return score_corners

def heuristic_manhattan(pos,opp_pos,isMax,data) :
    dist = manhattanDistance(pos[0], pos[1], opp_pos[0], opp_pos[1])
    if data["agentIndex"] == 0 and isMax:
        if data["powered"]: 
            score = -dist  
        else:  
            score = dist  
        X, Y = data["tailleX"], data["tailleY"]
    else: 
        if data["powered"] :
            score = dist
        else :
            score = -dist  
    return score

def heuristic_visited(pos,data):
    visited = getattr(data, "visited_positions", set())
    if pos not in visited:
        score_unvisited = 5  # case non visitée
    else:
        score_unvisited = 0
    return score_unvisited

def recent_position (data, pos) :
    recent_positions = getattr(data, "recent_positions", set())
    if pos not in recent_positions:
        score = 5  # bonus
    else:
        score = -2  # pénalité pour revenir
    return score

def heuristic_score(pos,opp_pos,isMax,data) :
    w_dist = 1.0
    w_corners = 0.5
    w_unvisited = 0.2
    w_repeted = 0.3
    score = heuristic_manhattan(pos,opp_pos,isMax,data) * w_dist  
    + heuristiquePowerPellets(pos, data) + w_corners + heuristic_visited(pos,data) * w_unvisited + recent_position (data, pos) * w_repeted
    return score
    


def minMaxValue(pos, opp_pos, depth, isMax, data):
    maze_adjlist = data["maze"]
    if depth == 0:
        return heuristic_score(pos,opp_pos,isMax,data) #exemple manhattan
    #on verra après pour les winning losing position 
    if isMax: 
        best = -float("inf")
        moves = getLegalPositions(pos, maze_adjlist)
        for next_pos in moves :
            val = minMaxValue(next_pos, opp_pos, depth - 1,False, data)
            best = max(best, val)
        return best

    else:  
        best = float("inf")
        moves = getLegalPositions(opp_pos, maze_adjlist)
        for next_pos in moves :
            val = minMaxValue(pos, next_pos, depth - 1,True, data)
            best = min(best, val)
        return best


def decisionMinMax(pos, opp_pos, depth, isMax, data):

    directions = {
        (1, 0): "RIGHT",
        (-1, 0): "LEFT",
        (0, -1): "UP",
        (0, 1): "DOWN"
    }
    maze_adjlist = data["maze"]
    bestAction = None
    if isMax:
        bestValue = -float("inf")
        moves = getLegalPositions(pos, maze_adjlist)
        for next_pos in moves :
            value = minMaxValue(next_pos, opp_pos, depth - 1,False, data)
            if value > bestValue:
                bestValue = value
                dx = next_pos[0] - pos[0]
                dy = next_pos[1] - pos[1]
                bestAction = directions[(dx, dy)]
        return bestAction

    else:
        bestValue = float("inf")
        moves = getLegalPositions(opp_pos, maze_adjlist)
        for next_pos in moves :
            value = minMaxValue(opp_pos, next_pos, depth - 1,True, data)
            if value < bestValue:
                bestValue = value
                dx = next_pos[0] - opp_pos[0]
                dy = next_pos[1] - opp_pos[1]
                bestAction = directions[(dx, dy)]
        return bestAction


def alphaBetaValue(pos, opp_pos, alpha, beta, depth, isMax, data):
    maze_adjlist = data["maze"]
    if depth == 0:
        return heuristic_score(pos,opp_pos,isMax,data) #exemple manhattan
    #on verra après pour les winning losing position 
   
    if isMax: 
        moves = getLegalPositions(pos, maze_adjlist)
        for next_pos in moves :
            alpha = alphaBetaValue(next_pos, opp_pos, alpha, beta, depth - 1,False, data)
            if alpha >= beta : return alpha #beta cut
        return alpha 

    else:  
        moves = getLegalPositions(opp_pos, maze_adjlist)
        for next_pos in moves :
            beta = alphaBetaValue(pos, next_pos,alpha, beta, depth - 1,True, data)
            if beta <= alpha : return beta #alpha cut    
        return beta


def decisionAlphaBeta(pos, opp_pos, depth, isMax, data):
    #decide the best move to play for player in the position pos
    directions = {
        (1, 0): "RIGHT",
        (-1, 0): "LEFT",
        (0, -1): "UP",
        (0, 1): "DOWN"
    }
    maze_adjlist = data["maze"]
    bestAction = None
    if isMax:
        alpha = -float("inf")
        moves = getLegalPositions(pos, maze_adjlist)
        for next_pos in moves :
            value = alphaBetaValue(next_pos, opp_pos, alpha, float("inf"), depth - 1,False, data)
            if value > alpha:
                alpha = value
                dx = next_pos[0] - pos[0]
                dy = next_pos[1] - pos[1]
                bestAction = directions[(dx, dy)]
        return bestAction

    else:
        beta = float("inf")
        moves = getLegalPositions(opp_pos, maze_adjlist)
        for next_pos in moves :
            value = alphaBetaValue(opp_pos, next_pos, -float("inf"), beta, depth - 1,True, data)
            if value < beta:
                beta = value
                dx = next_pos[0] - opp_pos[0]
                dy = next_pos[1] - opp_pos[1]
                bestAction = directions[(dx, dy)]
        return bestAction
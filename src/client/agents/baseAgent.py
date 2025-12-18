from .utils import distanceScores, manhattanDistance, distancePath, bfs, dijkstra,manatthan,no_pacman_pos,a_star_next_move, decisionMinMax, decisionAlphaBeta,a_star
import random
from collections import deque



class BaseAgent:
    directions = {
        "UP": (0, -1),
        "DOWN": (0, 1),
        "LEFT": (-1, 0),
        "RIGHT": (1, 0), 
        }
    
    def __init__(self, index=0, maximize=True, distanceEval = manhattanDistance):
        self.index = index
        self.maximize = maximize  # True = fuir, False = chasser
        self.distanceEval = distanceEval
        self.recent_positions = deque(maxlen=3)
        self.visited_positions = set()

    def chooseMove(self, state, legal, home):
        # surcharge dans les sous-classes fantômes
        data = {
            "maze": state.maze_adjlist,
            "tailleX" : state.tailleX,
            "tailleY" : state.tailleY,
            "alive_phantoms" : state.alive_phantoms,
            "ghost_house": state.ghost_house,
            "legal": legal,
            "directions": self.directions,
            "distanceEval": self.distanceEval,
            "powered" : state.powered,
            "agentIndex" : self.index,
            "recent_positions": self.recent_positions
        }

        ghost_pos = state.ghost_positions[self.index-1] 

        if home :
            home_pos = data["ghost_house"][0]
            move = manatthan(ghost_pos,home_pos)
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)
            return move
        
        else :
            pac_pos = state.pacman_pos  
            scores = distanceScores(ghost_pos, pac_pos, data)

            legal_no_back = []
            for action in legal:
                dx, dy = self.directions[action]
                next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)
                if next_pos not in self.recent_positions:
                    legal_no_back.append(action)
            if not legal_no_back:
                legal_no_back = legal

            # fuir Pac-Man → maximise la distance  
            # chasser Pac-Man → minimise la distance  
            best_val = max(scores) if self.maximize else min(scores)
            best_actions = [legal_no_back[i] for i, score in enumerate(scores) if score == best_val]  
            #print("Ghost", self.index, "best_actions:", best_actions, flush=True)
            # retourne une action aléatoire parmi les meilleures  
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return random.choice(best_actions)


    def getAction(self, state, home):
        legal = state.getLegalActions(self.index)
        return self.chooseMove(state, legal, home)


class BlinkyAgent(BaseAgent): #rouge
        # ”chaser” : poursuit directement Pac-Man
        # chasser Pac-Man → minimiser la distance 
        def __init__(self, index):
            super().__init__(index, maximize=False)
        #sucharge
        def chooseMove(self, state, legal, home):
            data = {
                "maze": state.maze_adjlist,
                "tailleX" : state.tailleX,
                "tailleY" : state.tailleY,
                "alive_phantoms" : state.alive_phantoms,
                "ghost_house": state.ghost_house,
                "legal": legal,
                "directions": self.directions,
                "distanceEval": self.distanceEval,
                "powered" : state.powered,
                "agentIndex" : self.index,
                "recent_positions": self.recent_positions
                
            }

            ghost_pos = state.ghost_positions[self.index-1]
           
            if home :
                x,y = data["ghost_house"][0]
                home_pos = (x,y)
                move = manatthan(ghost_pos,home_pos)

            else :
                pac_pos = state.pacman_pos
                legal_no_back = []
                for action in legal:
                    dx, dy = self.directions[action]
                    next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)
                    if next_pos not in self.recent_positions:
                        legal_no_back.append(action)
                if not legal_no_back:
                    legal_no_back = legal
                
                move = a_star_next_move(data["maze"],ghost_pos,pac_pos,manhattanDistance)
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return move if move else random.choice(legal_no_back)



class InkyAgent(BaseAgent): #cyan
     # plus imprévisible, dépend de Blinky + (Pinky?) Pac-Man
    def __init__(self, index):
        super().__init__(index, maximize=False)
        self.current_dir="UP"
    #sucharge
    def chooseMove(self, state, legal, home):
        data = {
            "maze": state.maze_adjlist,
            "tailleX" : state.tailleX,
            "tailleY" : state.tailleY,
            "alive_phantoms" : state.alive_phantoms,
            "ghost_house": state.ghost_house,
            "legal": legal,
            "directions": self.directions,
            "distanceEval": self.distanceEval,
            "powered" : state.powered,
            "agentIndex" : self.index,
            "recent_positions": self.recent_positions
        }

        ghost_pos = state.ghost_positions[self.index-1]
        maze_adjlist = state.maze_adjlist

        if home :
            x,y = data["ghost_house"][1]
            home_pos = (x,y)
            move = manatthan(ghost_pos,home_pos)
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return move    

        else :
            
            pac_pos = state.pacman_pos 
            blinky_pos = state.ghost_positions[0]

            legal_no_back = []
            for action in legal:
                dx, dy = self.directions[action]
                next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)
                if next_pos not in self.recent_positions:
                    legal_no_back.append(action)
            if not legal_no_back:
                legal_no_back = legal

            move = no_pacman_pos(self,ghost_pos, pac_pos,maze_adjlist,legal_no_back,self.current_dir)
            self.current_dir=move
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return move
    

class ClydeAgent(BaseAgent): #orange
     # alterne entre poursuite et fuite
    def __init__(self, index):
        super().__init__(index, maximize=True)
    
    #sucharge
    def chooseMove(self, state, legal, home):
        data = {
            "maze": state.maze_adjlist,
            "tailleX" : state.tailleX,
            "tailleY" : state.tailleY,
            "alive_phantoms" : state.alive_phantoms,
            "ghost_house": state.ghost_house,
            "legal": legal,
            "directions": self.directions,
            "distanceEval": self.distanceEval,
            "powered" : state.powered,
            "agentIndex" : self.index,
            "recent_positions": self.recent_positions
        }
        ghost_pos = state.ghost_positions[self.index-1]
        
        if home :
            maze_adjlist = state.maze_adjlist
            x,y = data["ghost_house"][3]
            home_pos = (x,y)
            move = manatthan(ghost_pos,home_pos)
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return move
        
        else :
            
            pac_pos = state.pacman_pos 
            legal_no_back = []
            for action in legal:
                dx, dy = self.directions[action]
                next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)
                if next_pos not in self.recent_positions:
                    legal_no_back.append(action)
            if not legal_no_back:
                legal_no_back = legal

            dist = manhattanDistance(ghost_pos[0], ghost_pos[1], pac_pos[0], pac_pos[1])
            self.maximize = dist < 4  # fuit si trop proche, chasse sinon
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return super().chooseMove(state, legal_no_back, False)


class PinkyAgent(BaseAgent): #rose
    #”ambusher” : tente de se placer devant Pac-Man
    def __init__(self, index):
        super().__init__(index, maximize=False)
    
    #sucharge
    def chooseMove(self, state, legal, home): 
        data = {
            "maze": state.maze_adjlist,
            "tailleX" : state.tailleX,
            "tailleY" : state.tailleY,
            "alive_phantoms" : state.alive_phantoms,
            "ghost_house": state.ghost_house,
            "legal": legal,
            "directions": self.directions,
            "distanceEval": self.distanceEval,
            "powered" : state.powered,
            "agentIndex" : self.index,
            "recent_positions": self.recent_positions
        }
        avance = 4 #prévoit position pacman 4 coups dans le futur
        ghost_pos = state.ghost_positions[self.index-1]

        if home :
            x,y = data["ghost_house"][2]
            home_pos = (x,y)
       
            if ghost_pos == home_pos :
                return "UP"
            move = manatthan(ghost_pos,home_pos)
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)

            return move
        else :
            pac_pos = state.pacman_pos 
            legal_no_back = []
            for action in legal:
                dx, dy = self.directions[action]
                next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)
                if next_pos not in self.recent_positions:
                    legal_no_back.append(action)
            if not legal_no_back:
                legal_no_back = legal

            pac_pos = state.pacman_pos 
            #prévoit la future position du pacman
            #futurPacPos = [(pac_pos[0]+avance,pac_pos[1]),(pac_pos[0],pac_pos[1]+avance),(pac_pos[0]-avance,pac_pos[1]),(pac_pos[0],pac_pos[1]-avance)]
            #pac_pos_futur = pac_pos
            #for elem in futurPacPos :
            #    if elem in state.maze_adjlist :
            #        pac_pos_futur = elem
            #move = distancePath(ghost_pos, pac_pos_futur, legal, maze_adjlist, bfs)
            move = decisionMinMax(ghost_pos, pac_pos, 5, True, data)
            self.recent_positions.append(ghost_pos)
            self.visited_positions.add(ghost_pos)


            return move

      
        
class PacmanAgent(BaseAgent):  # Pac-Man
    def __init__(self, index):
        super().__init__(0, maximize=False)
        self.current_dir = "DOWN"
        self.visited_corners = []
        self.last_pos = None
        self.recent_positions = deque(maxlen=5)  # mémorise les 3 dernières positions

    def chooseMove(self, state, legal, powered):
        data = {
            "maze": state.maze_adjlist,
            "tailleX" : state.tailleX,
            "tailleY" : state.tailleY,
            "alive_phantoms" : state.alive_phantoms,
            "ghost_house": state.ghost_house,
            "legal": legal,
            "directions": self.directions,
            "distanceEval": self.distanceEval,
            "powered" : state.powered,
            "agentIndex" : self.index,
            "recent_positions": self.recent_positions
        }
      
        pac_pos = state.pacman_pos
        maze_adjlist = state.maze_adjlist
        ghosts_pos = state.ghost_positions
        target = None

       
        closest_ghost = None
        min_dist = float("inf")
        for i in range(len(ghosts_pos)):
            if state.alive_phantoms[i]:
                ghost_pos = ghosts_pos[i]
                dist = manhattanDistance(pac_pos[0], pac_pos[1], ghost_pos[0], ghost_pos[1])
                if dist < min_dist:
                    min_dist = dist
                    closest_ghost = ghost_pos

        
        legal_no_back = []
        for action in legal:
            dx, dy = self.directions[action]
            next_pos = (pac_pos[0] + dx, pac_pos[1] + dy)
            if next_pos not in self.recent_positions:
                legal_no_back.append(action)
        if not legal_no_back:
            legal_no_back = legal 

        
        if powered and closest_ghost:
            move = a_star_next_move(maze_adjlist, pac_pos, closest_ghost, manhattanDistance)
            if move not in legal_no_back or move is None:
                move = random.choice(legal_no_back)
            self.last_pos = pac_pos
            self.recent_positions.append(pac_pos)
            self.visited_positions.add(pac_pos)

            self.current_dir = move
            return move

       
        if not powered and closest_ghost and min_dist <= 10:
            scores = []
            for action in legal_no_back:
                dx, dy = self.directions[action]
                next_pos = (pac_pos[0] + dx, pac_pos[1] + dy)
                d = manhattanDistance(next_pos[0], next_pos[1], closest_ghost[0], closest_ghost[1])
                scores.append(d)

            best_val = max(scores)  # fuir = maximiser distance
            best_actions = [legal_no_back[i] for i, s in enumerate(scores) if s == best_val]
            move = random.choice(best_actions)

            self.last_pos = pac_pos
            self.recent_positions.append(pac_pos)
            self.visited_positions.add(pac_pos)

            self.current_dir = move
            return move
        
        X, Y = state.tailleX, state.tailleY
        corners = [(0,0), (0,Y-1), (X-1,0), (X-1,Y-1)]
        min_dist = float("inf")
        for corner in corners:
            if corner not in self.visited_corners:
                dist = manhattanDistance(pac_pos[0], pac_pos[1], corner[0], corner[1])
                if dist < min_dist:
                    min_dist = dist
                    closest_corner = corner
                    
        if closest_corner and min_dist <= 10:
            target = closest_corner
        
        else:
            neighbors = maze_adjlist.get(pac_pos, [])
            unvisited = [pos for pos in neighbors if pos not in self.visited_positions]
            if unvisited:
                target = random.choice(unvisited)
            else:
                target = random.choice(neighbors)


        move = a_star_next_move(maze_adjlist, pac_pos, target, manhattanDistance) if target else random.choice(legal_no_back)
        if not move or move not in legal_no_back:
            move = random.choice(legal_no_back)

        if pac_pos in [(0,0), (0,Y-1), (X-1,0), (X-1,Y-1)] :
            self.visited_corners.append(closest_corner)


        self.recent_positions.append(pac_pos)
        self.visited_positions.add(pac_pos)

        self.current_dir = move
        return move



        
   




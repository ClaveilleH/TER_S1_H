from .utils import distanceScores, manhattanDistance, distancePath, bfs, dijkstra
import random

class BaseGhost:
    directions = {
        "UP": (0, -1),
        "DOWN": (0, 1),
        "LEFT": (-1, 0),
        "RIGHT": (1, 0), 
        }
    
    def __init__(self,phantom,index=0, maximize=True, distanceEval = manhattanDistance):
        self.index = index
        self.maximize = maximize  # True = fuir, False = chasser
        self.distanceEval = distanceEval
        self.phantom = phantom 
    def chooseMove(self, state, legal):
        # surcharge dans les sous-classes fantômes
        ghost_pos,ghost_status = state.ghosts[self.index-1] 
        if ghost_status=="home":
            return 
        pac_pos = state.pacman_pos  

        scores = distanceScores(ghost_pos, pac_pos, legal, self.directions, self.distanceEval)

        # fuir Pac-Man → maximise la distance  
        # chasser Pac-Man → minimise la distance  
        best_val = max(scores) if self.maximize else min(scores)
        best_actions = [legal[i] for i, score in enumerate(scores) if score == best_val]  
        #print("Ghost", self.index, "best_actions:", best_actions, flush=True)

        # retourne une action aléatoire parmi les meilleures  
        return random.choice(best_actions)


    def getAction(self, state):
        legal = state.getLegalActions(self.index)
        return self.chooseMove(state, legal)



class BlinkyAgent(BaseGhost): #rouge
        # ”chaser” : poursuit directement Pac-Man
        # chasser Pac-Man → minimiser la distance 
        def __init__(self, phantom):
            super().__init__(phantom, maximize=False)
        #sucharge
        def chooseMove(self, state, legal):
            door_pos=state.door
            ghost_pos ,ghost_status= state.ghosts[self.index-1]
            pac_pos = state.pacman_pos
            maze_adjlist = state.maze_adjlist
            if ghost_pos == door_pos and self.phantom.status == "home":
                self.phantom.status = "alive"  
               
        
                
            if self.phantom.status=="home":
                move= distancePath(ghost_pos, door_pos, legal, maze_adjlist, bfs)
                return move
                
            move = distancePath(ghost_pos, pac_pos, legal, maze_adjlist, bfs)
        
            return move


class InkyAgent(BaseGhost): #cyan
     # plus imprévisible, dépend de Blinky + Pac-Man
    def __init__(self, phantom):
        super().__init__(phantom, maximize=False)
    #sucharge
    def chooseMove(self, state, legal):
        ghost_pos,status = state.ghosts[self.index-1]
        pac_pos = state.pacman_pos
        blinky_pos,blinky_status = state.ghosts[0]
        maze_adjlist = state.maze_adjlist
        door_pos=state.door

        
    
        if ghost_pos == door_pos and self.phantom.status == "home":
                self.phantom.status = "alive"  
               
        
                
        if self.phantom.status=="home":
                move= distancePath(ghost_pos, door_pos, legal, maze_adjlist, bfs)
                return move
        dist = manhattanDistance(ghost_pos[0], ghost_pos[1], pac_pos[0], pac_pos[1])
        if dist < 8 : # fuit si trop proche, chasse sinon
            self.maximize = True 
            return super().chooseMove(state, legal)
        # inky suit blinky "chase" ensemble 
        else :
            move = distancePath(ghost_pos, blinky_pos, legal, maze_adjlist, bfs)
            return move    
        
    
class ClydeAgent(BaseGhost): #orange
     # alterne entre poursuite et fuite
    def __init__(self, phantom):
        super().__init__(phantom, maximize=True)
    
    #sucharge
    def chooseMove(self, state, legal):
        ghost_pos,ghost_status = state.ghosts[self.index-1]
        pac_pos = state.pacman_pos
        door_pos=state.door

        
        maze_adjlist = state.maze_adjlist
        if ghost_pos == door_pos and self.phantom.status == "home":
                self.phantom.status = "alive"  
               
        
                
        if self.phantom.status=="home":
                move= distancePath(ghost_pos, door_pos, legal, maze_adjlist, bfs)
                return move
        dist = manhattanDistance(ghost_pos[0], ghost_pos[1], pac_pos[0], pac_pos[1])
        self.maximize = dist < 4  # fuit si trop proche, chasse sinon
        
        return super().chooseMove(state, legal)


class PinkyAgent(BaseGhost): #rose
    #”ambusher” : tente de se placer devant Pac-Man
    def __init__(self, phantom):
        super().__init__(phantom, maximize=False)
    
    #sucharge
    def chooseMove(self, state, legal): 
        avance = 3 #prévoit position pacman 3 coups dans le futur
        ghost_pos,ghost_status = state.ghosts[self.index-1]
        door_pos=state.door
        maze_adjlist = state.maze_adjlist

        pac_pos = state.pacman_pos
        if ghost_pos == door_pos and self.phantom.status == "home":
                self.phantom.status = "alive"  
               
        
                
        if self.phantom.status=="home":
                move= distancePath(ghost_pos, door_pos, legal, maze_adjlist, bfs)
                return move
        #prévoit la future position du pacman
        futurPacPos = [(pac_pos[0]+avance,pac_pos[1]),(pac_pos[0],pac_pos[1]+avance),(pac_pos[0]-avance,pac_pos[1]),(pac_pos[0],pac_pos[1]-avance)]
        for elem in futurPacPos :
            if elem in state.maze_adjlist :
                pac_pos_futur = elem
        state.pacman_pos = pac_pos_futur
        return super().chooseMove(state, legal)

        
    




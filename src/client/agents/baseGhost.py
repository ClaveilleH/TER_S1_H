from .utils import distanceScores, manhattanDistance
import random

class BaseGhost:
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
    
    def chooseMove(self, state, legal):
        # surcharge dans les sous-classes fantômes
        ghost_pos = state.ghost_positions[self.index-1]  
        pac_pos = state.pacman_pos  

        scores = distanceScores(ghost_pos, pac_pos, legal, self.directions, self.distanceEval)

        # fuir Pac-Man → maximise la distance  
        # chasser Pac-Man → minimise la distance  
        best_val = max(scores) if self.maximize else min(scores)
        best_actions = [legal[i] for i, score in enumerate(scores) if score == best_val]  
        print("Ghost", self.index, "best_actions:", best_actions, flush=True)

        # retourne une action aléatoire parmi les meilleures  
        return random.choice(best_actions)


    def getAction(self, state):
        legal = state.getLegalActions(self.index)
        return self.chooseMove(state, legal)



class BlinkyAgent(BaseGhost): #rouge
        # ”chaser” : poursuit directement Pac-Man
        # chasser Pac-Man → minimiser la distance 
        def __init__(self, index):
            super().__init__(index, maximize=False)
 

class InkyAgent(BaseGhost): #cyan
     # plus imprévisible, dépend de Blinky + Pac-Man
    def __init__(self, index):
        super().__init__(index, maximize=False)
        
    
class ClydeAgent(BaseGhost): #orange
     # alterne entre poursuite et fuite
    def __init__(self, index):
        super().__init__(index, maximize=True)


class PinkyAgent(BaseGhost): #rose
        #”ambusher” : tente de se placer devant Pac-Man
    def __init__(self, index):
        super().__init__(index, maximize=False)
    




from .utils import distanceScores, manhattanDistance, distancePath, bfs, dijkstra,manatthan,no_pacman_pos,a_star_next_move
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
    def chooseMove(self, state, legal, home):
        # surcharge dans les sous-classes fantômes
        ghost_pos = state.ghost_positions[self.index-1] 
        if home :
            maze_adjlist = state.maze_adjlist
            home_pos = state.ghost_house[0]
            if ghost_pos == home_pos :
                return legal[0]
            move = manatthan(ghost_pos,home_pos)
            return move
        else :
            pac_pos = state.pacman_pos  
            scores = distanceScores(ghost_pos, pac_pos, legal, self.directions, self.distanceEval)

            # fuir Pac-Man → maximise la distance  
            # chasser Pac-Man → minimise la distance  
            best_val = max(scores) if self.maximize else min(scores)
            best_actions = [legal[i] for i, score in enumerate(scores) if score == best_val]  
            #print("Ghost", self.index, "best_actions:", best_actions, flush=True)

            # retourne une action aléatoire parmi les meilleures  
            return random.choice(best_actions)


    def getAction(self, state, home):
        legal = state.getLegalActions(self.index)
        return self.chooseMove(state, legal, home)


class BlinkyAgent(BaseGhost): #rouge
        # ”chaser” : poursuit directement Pac-Man
        # chasser Pac-Man → minimiser la distance 
        def __init__(self, index):
            super().__init__(index, maximize=False)
        #sucharge
        def chooseMove(self, state, legal, home):
            ghost_pos = state.ghost_positions[self.index-1]
            maze_adjlist = state.maze_adjlist
            if home :
                x,y = state.ghost_house[0]
                home_pos = (x,y)
                if ghost_pos == home_pos :
                    return "UP"
                move = manatthan(ghost_pos,home_pos)
            else :
                move = a_star_next_move(maze_adjlist,ghost_pos,state.pacman_pos,manhattanDistance)
            if move  :
                return move
            else:
                return legal[0]


class InkyAgent(BaseGhost): #cyan
     # plus imprévisible, dépend de Blinky + (Pinky?) Pac-Man
    def __init__(self, index):
        super().__init__(index, maximize=False)
        self.current_dir="UP"
    #sucharge
    def chooseMove(self, state, legal, home):
        ghost_pos = state.ghost_positions[self.index-1]
        maze_adjlist = state.maze_adjlist
        if home :
                x,y = state.ghost_house[1]
                home_pos = (x,y)
                if ghost_pos == home_pos :
                    return "UP"
                move = manatthan(ghost_pos,home_pos)
                return move    

        else :
            pac_pos = state.pacman_pos 
            blinky_pos = state.ghost_positions[0]
            
            
            move = no_pacman_pos(self,ghost_pos, pac_pos,maze_adjlist,legal,self.current_dir)
            self.current_dir=move
            return move
    
class ClydeAgent(BaseGhost): #orange
     # alterne entre poursuite et fuite
    def __init__(self, index):
        super().__init__(index, maximize=True)
    
    #sucharge
    def chooseMove(self, state, legal, home):
        ghost_pos = state.ghost_positions[self.index-1]
        if home :
            maze_adjlist = state.maze_adjlist
            x,y = state.ghost_house[3]
            home_pos = (x,y)
            if ghost_pos == home_pos :
                return "UP"
            move = manatthan(ghost_pos,home_pos)

            return move
        
        else :
            pac_pos = state.pacman_pos 
            dist = manhattanDistance(ghost_pos[0], ghost_pos[1], pac_pos[0], pac_pos[1])
            self.maximize = dist < 4  # fuit si trop proche, chasse sinon
            return super().chooseMove(state, legal, False)


class PinkyAgent(BaseGhost): #rose
    #”ambusher” : tente de se placer devant Pac-Man
    def __init__(self, index):
        super().__init__(index, maximize=False)
    
    #sucharge
    def chooseMove(self, state, legal, home): 
        avance = 4 #prévoit position pacman 4 coups dans le futur
        ghost_pos = state.ghost_positions[self.index-1]
        if home :
            maze_adjlist = state.maze_adjlist
            x,y = state.ghost_house[2]
            home_pos = (x,y)
            print(home_pos)
            if ghost_pos == home_pos :
                return "UP"
            move = manatthan(ghost_pos,home_pos)
            return move
        else :
            pac_pos = state.pacman_pos 
            #prévoit la future position du pacman
            futurPacPos = [(pac_pos[0]+avance,pac_pos[1]),(pac_pos[0],pac_pos[1]+avance),(pac_pos[0]-avance,pac_pos[1]),(pac_pos[0],pac_pos[1]-avance)]
            for elem in futurPacPos :
                if elem in state.maze_adjlist :
                    pac_pos_futur = elem
            state.pacman_pos = pac_pos_futur
            return super().chooseMove(state, legal, False)

        
    




from .agent import Agent
import random
import sys

class GhostReflexAgent(Agent):
    DIR2DELTA = {
    "UP": (0, -1),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
    "RIGHT": (1, 0), 
    }

    def __init__(self, entity, index=None):  
        self.entity = entity  
        # index correspond à la position du fantôme dans ghost_positions  
        self.index = index if index is not None else 0  

    def getAction(self, state):  
        """Retourne une action parmi les legal moves pour fuir Pac-Man."""  
        # Vérification sécurité : au cas où ghost_index > len(state.ghost_positions)  
        if self.index > len(state.ghost_positions):  
            # retourne un mouvement par défaut si l’index n’existe pas  
            return random.choice(["UP", "DOWN", "LEFT", "RIGHT"])  

        ghost_pos = state.ghost_positions[self.index-1]  
        pac_pos = state.pacman_pos  

        legal = state.getLegalActions(self.index) 
        
        # calcul de la distance de Manhattan pour chaque action  
        scores = []  
        for action in legal:  
            dx, dy = self.DIR2DELTA[action]  
            next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)  
            dist = abs(next_pos[0] - pac_pos[0]) + abs(next_pos[1] - pac_pos[1])  
            scores.append(dist)  
     
        # fuir Pac-Man → maximise la distance  
        max_dist = min(scores)  
        best_actions = [legal[i] for i in range(len(scores)) if scores[i] == max_dist]  
        print("Ghost", self.index, "best_actions:", best_actions, flush=True)

        # retourne une action aléatoire parmi les meilleures  
        return random.choice(best_actions)
        



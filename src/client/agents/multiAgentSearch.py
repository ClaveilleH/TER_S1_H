from .baseAgent import BaseAgent
import random

def manhattanDistance(x1, y1, x2, y2):
    """Retourne la distance de Manhattan entre (x1, y1) et (x2, y2)."""
    return abs(x1 - x2) + abs(y1 - y2)


class MultiAgentSearchAgent(BaseAgent):
    def __init__(self, index, evalFn, depth=2):
        super().__init__(index=index, maximize=False)
        self.evaluationFunction = evalFn
        self.depth = depth

class GhostMinimaxAgent(MultiAgentSearchAgent):
    def getAction(self, state):
        # à compléter
        pass

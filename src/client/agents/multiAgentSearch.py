from .baseAgent import BaseAgent
import random

def manhattanDistance(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)


class MultiAgentSearchAgent(BaseAgent):
    def __init__(self, index, evalFn, depth=2):
        super().__init__(index=index, maximize=False)
        self.evaluationFunction = evalFn
        self.depth = depth

#à revoir
        
class GhostMinimaxAgent(MultiAgentSearchAgent):

    def heuristic_score(self, state):
        pac = state.getPacmanPosition()
        ghost = state.getGhostPosition(self.index)
        return manhattanDistance(ghost[0], ghost[1], pac[0], pac[1]) * 3

    def minMaxValue(self, state, depth, isMax):
        if depth == 0 or state.isWin() or state.isLose():
            return self.heuristic_score(state)

        if isMax:  
            best = -float("inf")
            for action in state.getLegalActions(0):
                successor = state.generateSuccessor(0, action)
                best = max(best,
                           self.minMaxValue(successor, depth, False))
            return best

        else:  
            best = float("inf")
            for action in state.getLegalActions(self.index):
                successor = state.generateSuccessor(self.index, action)
                best = min(best,
                           self.minMaxValue(successor, depth - 1, True))
            return best


    def getAction(self, state):
        bestValue = float("inf")
        bestAction = None

        for action in state.getLegalActions(self.index):
            successor = state.generateSuccessor(self.index, action)
            value = self.minMaxValue(successor, self.depth, True)

            if value < bestValue:
                bestValue = value
                bestAction = action

        return bestAction

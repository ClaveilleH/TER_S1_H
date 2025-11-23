def manhattanDistance(x1, y1, x2, y2):
    """Retourne la distance de Manhattan entre (x1, y1) et (x2, y2)."""
    return abs(x1 - x2) + abs(y1 - y2)


def distanceScores(ghost_pos, pac_pos, legal, directions, distanceEval):
    # calcul de la distance selon la distanceEval pour chaque action  
        scores = []  
        for action in legal:  
            dx, dy = directions[action]  
            next_pos = (ghost_pos[0] + dx, ghost_pos[1] + dy)  
            dist = distanceEval(next_pos[0], next_pos[1], pac_pos[0], pac_pos[1])  
            scores.append(dist)
        return scores
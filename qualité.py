import random

def BFS(dico):
        r= random.choice(dico.keys())
        q= [r]
        explored=[r]
        while q :
            v = q.pop
            print(v)
            neighbors= dico[v]
            for n in neighbors:
                if n not in explored:
                    q.append(n)
                    explored.append(n)
        return explored 
            

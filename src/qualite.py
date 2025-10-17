
def BFS(dico,r):
        q= [r]
        explored=[r]
        while q :
            v = q[0]
            q=q[1:]
            #print(v)
            neighbors= dico[v]
            for n in neighbors:
                if n not in explored:
                    q.append(n)
                    explored.append(n)
        return explored
    
def quality(mazeDict): 
    """on considere un labyrinthe bien si le pacman a une zone de jeu assez grande 
    et aussi les fantomes 
    comme chaqu'un a au moins acces a 50% du labyrinthe ils partagent forcement des zones 
    donc il est possible pour les fantomes d atraper  le pacman"""
    width= mazeDict["width"]
    height= mazeDict["height"]
    maze= mazeDict["adjList"]
    pacman_start= width//2+1,height // 2 +  height  // 10 +1  #coordonnes de depart = sous la ghost house 
    ghost_start= width//2+1,height // 2 -  height  // 10 -1 # coordonnes des fantomes = ils sortent par la porte au dessus de la ghost house
    zone_pacman=len(BFS(maze,pacman_start))*100/len(maze)
    zone_ghost=len(BFS(maze,ghost_start))*100/len(maze)
    print("fantomes",zone_ghost)
    print("pacman",zone_pacman)        
    if zone_pacman<50 or zone_ghost<50:
        return False
    print("maze jouable")
    return True
            
            
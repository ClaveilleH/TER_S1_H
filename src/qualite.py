from collections import deque 


def BFS(dico,r):
        q= deque([r])
        explored={r}
        while q :
            v = q.popleft()
            #print(v)
            neighbors= dico[v]
            for n in neighbors:
                if n not in explored:
                    q.append(n)
                    explored.add(n)
        return explored
    
    
def BFS_extended(dico):
    not_explored=set(dico.keys())
    explored=[]
    while not_explored:
        r=next(iter(not_explored))
        q= deque([r])
        tree={r}
        not_explored.remove(r)
        while q :
            v = q.popleft()
            #print(v)
            neighbors= dico[v]
            for n in neighbors:
                if n in not_explored:
                    q.append(n)
                    tree.add(n)
                    not_explored.remove(n)
        explored.append(tree) 
    return explored
    
    
def quality(mazeDict): 
    """on considere un labyrinthe bien si le pacman a une zone de jeu assez grande 
    et aussi les fantomes 
    comme chaqu'un a au moins acces a 50% du labyrinthe ils partagent forcement des zones 
    donc il est possible pour les fantomes d atraper  le pacman"""
    width= mazeDict["width"]
    height= mazeDict["height"]
    maze= mazeDict["adjList"]
    nb_zone_fermees=len(mazeDict["closedSpaces"])
    pacman_start= width//2+1,height // 2 +  height  // 10 +1  #coordonnes de depart = sous la ghost house 
    ghost_start= width//2+1,height // 2 -  height  // 10 -1 # coordonnes des fantomes = ils sortent par la porte au dessus de la ghost house
    zone_pacman=len(BFS(maze,pacman_start))*100/len(maze)
    zone_ghost=len(BFS(maze,ghost_start))*100/len(maze)
    conexité=BFS_extended(maze)
    if len(conexité)!= nb_zone_fermees+2 :# zones fermees + ghosthousse+ main
        print("maze non connexe")
        return False
    print("fantomes",zone_ghost)
    print("pacman",zone_pacman)        
    if zone_pacman<50 or zone_ghost<50:
        print ("maze non jouable")
        return False
    print("maze jouable")
    return True
            
            
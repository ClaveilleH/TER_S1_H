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
    
    
def quality(mazeDict,house_height): 
    """on considere un labyrinthe bien si il est connexe
    """
    width= mazeDict["width"]
    height= mazeDict["height"]
    maze= mazeDict["adjList"]
    ghost_house= mazeDict["ghostHouse"]
    nb_zone_fermees=len(mazeDict["closedSpaces"])
    pacman_start= width//2+1,height // 2 +  house_height //2 +1  #coordonnes de depart = sous la ghost house 
    zone_accessible=len(BFS(maze,pacman_start))*100/len(maze)
    conexité=BFS_extended(maze)
    if len(conexité)>nb_zone_fermees+2 :# zones fermees + ghosthousse+ main
        print("qualité = mauvaise (maze non connexe)")
        return 1
    print("zone accessible:",zone_accessible,"%")
    if len(mazeDict["ghostHouse"])==0:
        print("qualité = mauvaise (pas de ghost house)")
        return 1
    if zone_accessible < 50:
        print("qualité = moyenne (zone accessible inférieure à 50%)")
        return 2
    print("qualité = bonne (maze jouable)")
    return 3
            
            
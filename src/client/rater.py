# --- compatibilité exécution directe ---
import os, sys
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.api"


from math import floor
from collections import deque 

"""juge automatique"""
MAXI = 0
    
    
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
    
    
def conexity_judge(maze,points=10):
    global MAXI
    score=0
    listAdj=maze["adjList"]
    nb_zone_fermees=maze["nbZone"]
    conexité=BFS_extended(listAdj)
    if len(conexité)==nb_zone_fermees+2 :# zones fermees + ghosthousse+ main
        score== points
    MAXI=+ score
    return score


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
    
    
def area_judge(maze,points=10): 
    listAdj=maze["adjList"]
    width=maze["width"]
    height=maze["height"]
    house_height=maze["houseHeight"]
    pacman_start= width//2+1,height // 2 +  house_height //2 +1  #coordonnes de depart = sous la ghost house 
    global MAXI
    score=0
    area= len(BFS(listAdj,pacman_start))*100/ len(listAdj)
    if area >=75:
        score= points
    elif area >=50:
        score= points//2
    else :
        score= points//3
    MAXI+=score
    return score
 
           
def avg_wall(maze):
    listAdj= maze["adjList"]
    total_neighbors=0
    accessible= [cell for cell in listAdj if cell not in maze["ghostHouse"] and (cell not in zone for zone in maze["closedSpaces"])]
    for cell in accessible:
        total_neighbors+= len(listAdj[cell])
    avg= total_neighbors/len(accessible)
    avg_wall= 4 - avg
    return avg_wall


def avg_wall_judge(maze, points=10):
    global MAXI
    avg= avg_wall(maze)
    score=0
    if avg >=2.5:
        score= points//3
    elif avg >=2:
        score= points//2
    else :
        score= points
    MAXI += score
    return    score    


def cyclomaty(maze):
    listAdj= maze["adjList"]
    E=0
    accessible= [cell for cell in listAdj if cell not in maze["ghostHouse"] and (cell not in zone for zone in maze["closedSpaces"])]
    V = len(accessible)
    for cell in accessible:
        E+= len(listAdj[cell])
    E= E//2 #car graphe non orienté 
    C=1
    M= E - V + C
    return M


def cyclomaty_judge(maze, points=10):
    global MAXI
    score=0
    width= maze["width"]
    height= maze["height"]
    M= cyclomaty(maze)
    if M >=max(width, height)*2:
        score= points
    elif M  >= max(width, height):
        score= points//2
    else :
        score= points//3
    MAXI+=score
    return score


def balance(maze, ):
   total=0
   haut=0
   millieu=0
   bas=0
   accessible= [cell for cell in maze["adjList"] if cell not in maze["ghostHouse"] and (cell not in zone for zone in maze["closedSpaces"])]
   for (x,y) in accessible:
         total+=len(maze["adjList"][(x,y)])
         if y < maze["height"]//3:
              haut+=len(maze["adjList"][(x,y)])
         elif y < 2*maze["height"]//3:
              millieu+=len(maze["adjList"][(x,y)])
         else:
              bas+=len(maze["adjList"][(x,y)])
   avg_total=4-(total/len(accessible))
   avg_haut=4-(haut/len(accessible))
   avg_millieu=4-(millieu/len(accessible))
   avg_bas=4-(bas/len(accessible)) 
   diff= max(abs(avg_haut-avg_total), abs(avg_millieu-avg_total), abs(avg_bas-avg_total))
   return diff*100/avg_total


def balance_judge(maze, points=10):
    global MAXI
    score=0
    diff= balance(maze)
    if diff <=10:
        score= points
    elif diff <=20:
        score= points//2
    else :
        score= points//3
    MAXI+=score
    return score
                 
                      
def main_juge(maze): 
    global MAXI
    score=0
    score+= conexity_judge(maze)
    score += avg_wall_judge(maze)
    score+= area_judge(maze)
    score+= cyclomaty_judge(maze)
    score+= balance_judge(maze)
    note=floor(score/MAXI *5)
    return note

    
"""juge humain"""


def grading(maze):
    while True:
        try:
            grade = int(input("Entrez un entier entre 0 et 5 : (note conseillée {}) ".format(main_juge(maze))))
            if 0 <= grade <= 5:
                break
            else:
                print("Erreur : la note doit être entre 0 et 5.")
        except ValueError:
            print("Erreur : la note doit être un entier.")
    maze["Grade"] = grade
    return grade


if __name__ == "__main__":
    from ..api.maze_generator import create_pacman_maze
    maze = create_pacman_maze(31, 28)
    grading(maze)
    print("Note attribuée :", maze["Grade"])
# --- compatibilité exécution directe ---
import os, sys
from math import floor
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.api"

from collections import deque 
"""juge automatique"""
MAXI = 0

def avg_neighborhood(maze):
    listAdj= maze["adjList"]
    total_neighbors=0
    for cell in listAdj:
        total_neighbors+= len(listAdj[cell])
    avg= total_neighbors/len(listAdj)
    return avg

def juge_avg_neighborhood(maze, points=10):
    global MAXI
    avg= avg_neighborhood(maze)
    score=0
    if avg >=2:
        score= points//3
    elif avg >=1.5:
        score= points//2
    else :
        score= points
    MAXI += points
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
    
def juge_conexite(maze,points=10):
    global MAXI
    score=0
    width= maze["width"]
    height= maze["height"]
    listAdj= maze["adjList"]
    pacman_start= (width//2+1,height // 2 +  height  // 10 +1)  #coordonnes de depart = sous la ghost house 
    zone_accessible=len(BFS(listAdj,pacman_start))*100/len(maze)
    if zone_accessible >=80:
        score= points
    elif zone_accessible >=50:
        score= points//2
    else :
        score= points//3
    MAXI+=points
    return score

def main_juge(maze): 
    global MAXI
    score=0
    score += juge_avg_neighborhood(maze, points=10)
    score+= juge_conexite(maze, points=10)
    
    note=floor(score/MAXI *5)
    print("Note sur 5 : ", note, "score =", score, "/", MAXI)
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
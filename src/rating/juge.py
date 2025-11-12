# --- compatibilité exécution directe ---
import os, sys
from math import floor
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.api"

"""juge automatique"""
MAXI = 0

def avg_wall(maze):
    listAdj= maze["adjList"]
    total_neighbors=0
    accessible= [cell for cell in listAdj if cell not in maze["ghostHouse"] and (cell not in zone for zone in maze["closedSpaces"])]
    for cell in accessible:
        total_neighbors+= len(listAdj[cell])
    avg= total_neighbors/len(accessible)
    avg_wall= 4 - avg
    return avg_wall

def juge_avg_neighborhood(maze, points=10):
    global MAXI
    avg= avg_wall(maze)
    score=0
    if avg >=2.5:
        score= points//3
    elif avg >=2:
        score= points//2
    else :
        score= points
    MAXI += points
    print("moyenne des voisins :", avg, "score :", score)
    return score

def main_conexity(maze):
    listAdj= maze["adjList"]
    width= maze["width"]
    height= maze["height"]
    ghost_house= maze["ghostHouse"]
    closed_spaces= maze["closedSpaces"]
    taille_zone_accessible= width * height - len(ghost_house)
    for zone in closed_spaces:
        taille_zone_accessible -= len(zone)
    percentage=taille_zone_accessible *100 / (width * height)
    return percentage       
    
def juge_conexite(maze,points=10):
    global MAXI
    score=0
    conexity= main_conexity(maze)
    if conexity >=75:
        score= points
    elif conexity >=50:
        score= points//2
    else :
        score= points//3
    MAXI+=points
    print("conexite :", conexity,  "score:", score)
    return score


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

def juge_cyclomaty(maze, points=10):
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
    MAXI+=points
    print("cyclomaty :", M, "%", "score:", score)
    return score


def equilibre(maze, ):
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

def juge_equilibre(maze, points=10):
    global MAXI
    score=0
    diff= equilibre(maze)
    if diff <=10:
        score= points
    elif diff <=20:
        score= points//2
    else :
        score= points//3
    MAXI+=points
    print("equilibre :", diff, "%", "score:", score)
    return score
              
              
def main_juge(maze): 
    global MAXI
    score=0
    score += juge_avg_neighborhood(maze, points=10)
    score+= juge_conexite(maze, points=10)
    score+= juge_cyclomaty(maze, points=10)
    score+= juge_equilibre(maze, points=10)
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
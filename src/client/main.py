# --- compatibilité exécution directe ---
import os, sys
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    # définir __package__ correctement pour que les imports relatifs fonctionnent si besoin
    __package__ = "src.client.v2"


# Import résilient : utilise le package 'client' (src/ est dans sys.path)
    # from client.request import request_maze_from_server
# Si vous préférez garder l'import relatif, utilisez (après avoir défini __package__ ci‑dessus) :
from .request import request_maze_from_server

from src.client import game

def _request(width, height, house_width=None, house_height=None):
    zone_width = None
    zone_height = None
    alignement = None
    nb_zones = None
    zone_width=2
    zone_height=2
    return request_maze_from_server(width, height, house_width, house_height, zone_width, zone_height, alignement, nb_zones)


def main():    
    width = 19
    height = 16
    house_width = 5
    house_height = 1
    game.Main(_request, tailleX=width, tailleY=height, house_width=house_width, house_height=house_height).main_loop()

if __name__ == "__main__":
    main()
    # test_maze_generator()


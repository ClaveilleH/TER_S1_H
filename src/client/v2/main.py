# --- compatibilité exécution directe ---
import os, sys
if __package__ is None or __package__ == "":
    # ajoute src/ au PYTHONPATH
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    __package__ = "src.client"


from ..request import request_maze_from_server
import afficher

def _request(width, height):
    house_width = None
    house_height = None
    zone_width = None
    zone_height = None
    alignement = None
    nb_zones = None
    return request_maze_from_server(width, height, house_width, house_height, zone_width, zone_height, alignement, nb_zones)


def main():    
    width = 20
    height = 20
    afficher.Game(_request, tailleX=width, tailleY=height).main_loop()

if __name__ == "__main__":
    main()
    # test_maze_generator()

    
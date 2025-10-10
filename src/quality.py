"""Un autre pourrait réfléchir et écrire des tests qui pourraient être utilisés 
pour "qualifier" vos mazes : proportion de cellules faisant partie de la connnexité principale, 
dimension de la connexité principale (du jeu pour la différencier des blocs de cellules fermés)"""

dico = {
            (0, 0): [(0, 1)],
            (0, 1): [(0, 0), (0, 2)],
            (0, 2): [(0, 1), (1, 2)],
            (1, 0): [(1, 1)],
            (1, 1): [(1, 2), (2, 1), (1, 0)],
            (1, 2): [(0, 2), (1, 1)],
            (2, 0): [],
            (2, 1): [(1, 1), (2, 2)],
            (2, 2): [(2, 1)]
        }

def proportion (listeA):
    nombreCell = len(listeA)
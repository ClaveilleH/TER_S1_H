import random

# idée : chaque noeud du graphe est représenté par une cellule comme un tuple de coordonées (x,y) 
# chaque cellule à jusqu'à 4 voisins potentiels (N,O,S,E)

# Construction du labyrinthe 
# On commence par une liste vide car aucune connexion (murs partout)
# la liste d'adjacence permet de décrire quels voisins sont connectés
# en espace O(n+m) et optimal en requête de voisinage O(d(u)) (degré du noeud)
def listeAdjacence ( height, width ) :
    graphe = {} #dictionnaire
    for x in range (width) :
        for y in range (height) :
            graphe[(x,y)] = [] #key -> tuple de coordonnées, value une liste de tuples
  
    return graphe

# On "creuse" le labyrinthe avec un algorithme de recherche afin d'obtenir un arbre couvrant
# Le labyrinthe sera peu importe l'algorithme choisit parfait
# ici algo de parcours en profondeur DFS complexité O(n+m) n sommets et m arêtes
def recDFS(tree, cell, width, height, visited):
    x, y = cell #cellule courante
    visited.add(cell) #cellule déjà visitées

    # On mélange les directions pour rendre le labyrinthe aléatoire
    directions = [(0,1), (0,-1), (1,0), (-1,0)]
    random.shuffle(directions)

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        voisin = (nx, ny)
        if 0 <= nx < width and 0 <= ny < height and voisin not in visited: #on vérifie que ce soit un voisin qui existe bien (attention aux cellules aux bords) et non visité
            tree[cell].append(voisin) #on créé la connexion dans la liste d'adjacence
            tree[voisin].append(cell)
            recDFS(tree, voisin, width, height, visited)
 
   
# L'étape suivante est de rendre le labyrinthe imparfait ( braid maze ).
# L'arbre devient un graphe simple on ajoute des boucles, retire des connexités.
             
# Ajouter des boucles c'est retirer des murs et ajouter de la connexité
def ajouterBoucles ( listeA, width, height ) :

    nb_boucles = int(width * height * 0.6) #on peut augmenter/diminuer la connexité
    
    for i in range(nb_boucles) :
        cell = (random.randint(0,width-1),random.randint(0,height-1)) #on choisit une cellule au hasard
        x, y = cell

        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        random.shuffle(directions) #un voisin au hasard
        dx, dy = directions[0]

        nx, ny = x + dx, y + dy
        voisin = (nx, ny)
        #pour créer la nouvelle connexion, on vérifie d'abord si le voisin existe et s'il n'y a pas déjà une arête existante
        if voisin not in listeA[cell] and 0 <= nx < width and 0 <= ny < height :
            listeA[cell].append(voisin) #on ajoute la connexité à la liste d'adjacence
            listeA[voisin].append(cell)


#ajout d'espaces inaccessibles
#ici je teste l'idée sur une cellule, voisin de gauche, de droite inaccessibles
def inaccessibles ( listeA, width, height ) :
    nb_boucles = int(width * height * 0.05) #on peut augmenter/diminuer
    
    for i in range(nb_boucles) :
        cell = (random.randint(1,width-2),random.randint(1,height-2)) #on choisit une cellule au hasard
        x, y = cell

        for elem in listeA[cell] : #on retire toutes les arêtes entre cell et les noeuds connexes
            (listeA[elem]).remove(cell)

        listeA[cell] = [] #on réinitialise la liste de connexité de cell

        voisinG = (x - 1, y )
        voisinD = (x + 1, y )
    
        #on fait de même pour les voisins
        listeA[cell].append(voisinG)
        for elem in listeA[voisinG] :
            (listeA[elem]).remove(voisinG)
        listeA[voisinG] = [cell]
            
        listeA[cell].append(voisinD) 
        for elem in listeA[voisinD] :
            (listeA[elem]).remove(voisinD)
        listeA[voisinD] = [cell]


#placer la ghost house
def ghostHouse (listeA, width, height):
    L = int( 2/5 * width )
    l = int( 1/4 * height )

    x = (width - L) // 2
    y = (height - l) // 2
    print((x,y))

   #...
          

#on applique une symmétrie horizontale
def miroir ( listeA, width, impair ) : # rajouter si width impair
    maze = {}
    if impair :
        for (x,y), voisins in listeA.items():
            maze[(x,y)] = list(voisins) #cellule d'origine

            if (x,y) == (width -1,y) : 
                maze[(x,y)].append((x+1,y)) #cellule d'origine
                # maze[(x+1,y)].append((x,y)) #cellule d'origine
                maze.setdefault((x+1,y), []).append((x,y))

            else :
                # maze[(x,y)] = list(voisins) #cellule d'origine
                voisinsMiroirs = []
                #if x == (width - 1) : 
                #    voisinsMiroirs.append((x,y))
                #    maze[(x,y)].append((2 * width - 2 - x,  y ))
                for (vx, vy) in voisins:
                    voisinsMiroirs.append((2 * width - 2 - vx, vy))
                # maze[(2 * width - 2 - x,  y )] = voisinsMiroirs
                maze.setdefault((2 * width - 2 - x,  y ), []).extend(voisinsMiroirs)
            
    else : #pair
        for (x,y), voisins in listeA.items():
            if (x,y) != (width-1,y) : 
                maze[(x,y)] = list(voisins) #cellule d'origine
                voisinsMiroirs = []
                if x == (width - 1) : #si la cellule est dans la derniere colonne
                    voisinsMiroirs.append((x,y))
                    maze[(x,y)].append((2 * width - 3 - x,  y ))
                for (vx, vy) in voisins:
                    voisinsMiroirs.append((2 * width - 3 - vx, vy))
                maze[(2 * width - 3 - x,  y )] = voisinsMiroirs
                for voisin in voisinsMiroirs :
                    if voisin not in maze :
                        maze[voisin] = []
                    if (2 * width - 3 - x,  y ) not in maze[voisin] :
                        maze[voisin].append((2 * width - 3 - x,  y ))
    return maze
        


#transformer la grille pour json/ appercu visuel
#pas moi 
def affiche_ascii_grille(tree, width, height):
    # dimensions ASCII
    rows = 2 * height + 1
    cols = 2 * width + 1

    # initialise avec des murs partout
    grid = [[" "] * cols for _ in range(rows)]
    for y in range(rows):
        for x in range(cols):
            if y % 2 == 0 and x % 2 == 0:
                grid[y][x] = "+"
            elif y % 2 == 0:
                grid[y][x] = "-"
            elif x % 2 == 0:
                grid[y][x] = "|"

    # creuser les passages
    for (x, y), voisins in tree.items():
        ax, ay = 2 * x + 1, 2 * y + 1
        grid[ay][ax] = " "  # cellule
        for (nx, ny) in voisins:
            bx, by = 2 * nx + 1, 2 * ny + 1
            grid[by][bx] = " "
            mx, my = (ax + bx) // 2, (ay + by) // 2
            grid[my][mx] = " "

    # convertir en texte
    return "\n".join("".join(row) for row in grid)


def labyrinthe(width, height): 

    impair = 0
    if ( width % 2 == 1 ) :
        impair = 1
    width = width//2 +1

    tree = listeAdjacence ( height, width )
    firstCell = (random.randint(0,width-1),random.randint(0,height-1))
    visited = set()
    
    recDFS(tree, firstCell, width, height, visited)
    print(tree)
    print("\nLabyrinthe parfait :")
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe imparfait (avec boucles) :")
    ajouterBoucles( tree, width, height ) 
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe imparfait (avec inaccessibilité) :")
    inaccessibles( tree, width, height ) 
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe avec ghosthouse :")
    ghostHouse(tree, width, height ) 
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe symmétrie :")
    maze = miroir( tree, width, impair) 
    if impair :
        print(affiche_ascii_grille(maze, 2*width -1, height))
    else :
        print(affiche_ascii_grille(maze, 2*width -2, height))
    return maze


    


if __name__ == "__main__":
    # 28 colonnes × 31 lignes
    width = 4
    height = 5
    """
    tree = listeAdjacence ( height, width )
    firstCell = (random.randint(0,width-1),random.randint(0,height-1))
    visited = set()
    
    recDFS(tree, firstCell, width, height, visited)
    print(tree)
    print("\nLabyrinthe parfait :")
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe imparfait (avec boucles) :")
    ajouterBoucles( tree, width, height ) 
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe imparfait (avec inaccessibilité) :")
    inaccessibles( tree, width, height ) 
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe avec ghosthouse :")
    ghostHouse(tree, width, height ) 
    print(affiche_ascii_grille(tree, width, height))

    print("\n Labyrinthe symmétrie :")
    maze = miroir( tree, width ) 
    print(affiche_ascii_grille(maze, 2*width, height))

    """
    labyrinthe(width, height)

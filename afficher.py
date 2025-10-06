import turtle
import json
from maze import* 
# Constants
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 400

def init_turtle_screen():
    """Initialise la fenêtre Turtle avec les paramètres de base."""
    turtle.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
    turtle.title("Visualiseur de Labyrinthe")
    turtle.bgcolor("white")
    turtle.speed(0)

    turtle.hideturtle()
    turtle.penup()
    turtle.pensize(2)
    turtle.color("black")

def get_sample_data():
    """Retourne des données d'exemple pour le labyrinthe."""
    return [
        ['1011', '1000', '1010', '1100', '1101'],
        ['1001', '0010', '1110', '0001', '0010'],
        ['0011', '1010', '1100', '0011', '1100'],
        ['1011', '1000', '0110', '1101', '0101'],
        ['1011', '0010', '1110', '0111', '0111'],
        
        ['1011', '1000', '1110', '1101', '1101'],
        ['1011', '0010', '1100', '0111', '0101'],
        ['1001', '1010', '0110', '1001', '0110'],
        ['0011', '1000', '1110', '0001', '1000'],
        ['1011', '0010', '1010', '0110', '0111'],
    ]

def calculate_dimensions(data, margin=50):
    """Calcule les dimensions et positions pour le dessin du labyrinthe."""
    startX = SCREEN_WIDTH // 2 * -1 + margin
    startY = SCREEN_HEIGHT // 2 - margin
    lenX = len(data[0])
    lenY = len(data)
    cell_size = min((SCREEN_WIDTH - 2 * margin) // lenX, (SCREEN_HEIGHT - 2 * margin) // lenY)
    
    return startX, startY, lenX, lenY, cell_size

def draw_maze_border(startX, startY, lenX, lenY, cell_size):
    """Dessine le cadre extérieur du labyrinthe."""
    turtle.goto(startX, startY)
    turtle.pendown()
    turtle.goto(startX + cell_size * lenX, startY)  # Ligne du haut
    turtle.goto(startX + cell_size * lenX, startY - cell_size * lenY)  # Ligne de droite
    turtle.goto(startX, startY - cell_size * lenY)  # Ligne du bas
    turtle.goto(startX, startY)  # Ligne de gauche
    turtle.penup()

def draw_cell(i, j, cell, startX, startY, cell_size):
    """Dessine une cellule du labyrinthe en fonction de ses murs."""
    remplie_case(i, j, cell, startX, startY, cell_size)
    if cell[0] == '1':  # Mur en haut
        turtle.goto(startX + i * cell_size, startY - j * cell_size)
        turtle.pendown()
        turtle.goto(startX + (i + 1) * cell_size, startY - j * cell_size)
        turtle.penup()
    if cell[1] == '1':  # Mur à droite
        turtle.goto(startX + (i + 1) * cell_size, startY - j * cell_size)
        turtle.pendown()
        turtle.goto(startX + (i + 1) * cell_size, startY - (j + 1) * cell_size)
        turtle.penup()
    if cell[2] == '1':  # Mur en bas
        turtle.goto(startX + (i + 1) * cell_size, startY - (j + 1) * cell_size)
        turtle.pendown()
        turtle.goto(startX + i * cell_size, startY - (j + 1) * cell_size)
        turtle.penup()
    if cell[3] == '1':  # Mur à gauche
        turtle.goto(startX + i * cell_size, startY - (j + 1) * cell_size)
        turtle.pendown()
        turtle.goto(startX + i * cell_size, startY - j * cell_size)
        turtle.penup()

def convert_maze_to_cells(maze_dict, taillex, tailley):
    """Convertit un dictionnaire de labyrinthe en format de cellules avec murs."""
    cells = []
    for j in range(tailley):
        row = []
        for i in range(taillex):
            cell = ['1', '1', '1', '1']  # [top, right, bottom, left]
            if (i+1, j) in maze_dict.get((i, j), []):
                cell[1] = '0'  # Pas de mur à droite
            if (i-1, j) in maze_dict.get((i, j), []):
                cell[3] = '0'  # Pas de mur à gauche
            if (i, j+1) in maze_dict.get((i, j), []):
                cell[2] = '0'  # Pas de mur en bas
            if (i, j-1) in maze_dict.get((i, j), []):
                cell[0] = '0'  # Pas de mur en haut
            row.append(''.join(cell))
        cells.append(row)
    return cells
def convert_sym_maze_to_cells(maze_dict, taillex, tailley):
    """Convertit un dictionnaire de labyrinthe en format de cellules avec murs."""
    cells = []
    for j in range(tailley):
        row = []
        for i in range(-taillex//2+1, taillex//2+1):
            cell = ['1', '1', '1', '1']  # [top, right, bottom, left]
            if (i+1, j) in maze_dict.get((i, j), []):
                cell[1] = '0'  # Pas de mur à droite
            if (i-1, j) in maze_dict.get((i, j), []):
                cell[3] = '0'  # Pas de mur à gauche
            if (i, j+1) in maze_dict.get((i, j), []):
                cell[2] = '0'  # Pas de mur en bas
            if (i, j-1) in maze_dict.get((i, j), []):
                cell[0] = '0'  # Pas de mur en haut
            row.append(''.join(cell))
        cells.append(row)
    return cells

def draw_maze(data, startX, startY, lenX, lenY, cell_size):
    """Dessine tout le labyrinthe en parcourant toutes les cellules."""
    for j in range(lenY):
        for i in range(lenX):
            cell = data[j][i]
            draw_cell(i, j, cell, startX, startY, cell_size)

def remplie_case(i, j, cell, startX, startY, cell_size):
    """Remplit une cellule du labyrinthe."""
    turtle.goto(startX + i * cell_size + 1, startY - j * cell_size - 1)
    # print(cell)
    count = cell.count('0')
    if count == 0:
        turtle.fillcolor("green")
        turtle.pencolor("green")
    elif count == 1:
        turtle.fillcolor("blue")
        turtle.pencolor("blue")
    elif count == 2:
        turtle.fillcolor("yellow")
        turtle.pencolor("yellow")
    elif count == 3:
        turtle.fillcolor("orange")
        turtle.pencolor("orange")
    else:
        turtle.fillcolor("red")
        turtle.pencolor("red")

    turtle.pendown()
    turtle.begin_fill()
    for _ in range(4):
        turtle.forward(cell_size - 2)
        turtle.right(90)
    turtle.end_fill()
    turtle.penup()
    turtle.pencolor("black")


def visualize_maze_from_dict(maze_dict, taillex, tailley):
    """Visualise un labyrinthe à partir d'un dictionnaire de connexions."""
    # Initialisation
    init_turtle_screen()
    
    # Conversion en format de cellules
    data = convert_sym_maze_to_cells(maze_dict, taillex, tailley)
    
    # Calcul des dimensions
    startX, startY, lenX, lenY, cell_size = calculate_dimensions(data)
    
    # Dessin du cadre
    draw_maze_border(startX, startY, lenX, lenY, cell_size)
    
    # Dessin du labyrinthe
    draw_maze(data, startX, startY, lenX, lenY, cell_size)

def visualize_maze_from_data(data):
    """Visualise un labyrinthe à partir de données de cellules directes."""
    # Initialisation
    init_turtle_screen()
    
    # Calcul des dimensions
    startX, startY, lenX, lenY, cell_size = calculate_dimensions(data)
    
    # Dessin du cadre
    draw_maze_border(startX, startY, lenX, lenY, cell_size)
    
    # Dessin du labyrinthe
    draw_maze(data, startX, startY, lenX, lenY, cell_size)

def finish_turtle():
    """Finalise et ferme la fenêtre Turtle."""
    turtle.done()
    turtle.exitonclick()
    turtle.bye()

def main_jade():
    """Fonction principale pour tester le visualiseur."""
    # Test avec un labyrinthe généré
    
    taillex = 10
    tailley = 11
    if taillex % 2 == 0:
        taillex += 1
    maze= create_pacman_maze(taillex, tailley)
    visualize_maze_from_dict(maze, taillex, tailley)

    
    # Finalisation
    finish_turtle()

def main_data():
    """Fonction principale pour tester le visualiseur avec des données d'exemple."""
    data = get_sample_data()
    visualize_maze_from_data(data)
    finish_turtle()

    
if __name__ == "__main__":
    main_jade()
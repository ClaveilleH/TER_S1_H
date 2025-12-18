import pygame
import math
try:
    import objects
except ImportError:
    from . import objects

DEBUG = False
SPACING = 3
CORNER_SPACING = 10
LINE_COLOR = (20, 20, 155)
INNER_LINE_COLOR = (100, 20, 25)
DOOR_COLOR = (200, 200, 200)
BACKGROUND_COLOR = (50, 50, 50)


class Cell:
    def __init__(self, matrix, maze, posX, posY, btn_color):
        self.matrix = matrix
        self.btn_color = btn_color
        self.maze = maze["adjList"]
        self.posX = posX
        self.posY = posY
        self.x = posX * matrix.cell_size + matrix.offset_x
        self.y = posY * matrix.cell_size + matrix.offset_y
        self.size = matrix.cell_size
        closedSpaces = maze.get("closedSpaces", [])
        ghostHouse = maze.get("ghostHouse", [])
        ghostDoors = maze.get("ghostDoors", [])
        couloir = maze.get("couloir", [])
        self.pellet = True
        self.big_pellet = False
        self.door = False
        if (posX, posY) in ghostHouse or (posX, posY) in [cell for sublist in closedSpaces for cell in sublist]:
            self.pellet = False
        self.pellet_rect = pygame.Rect(self.x + self.size//2 -2, self.y + self.size//2 -2, 4, 4)

        self.walls = {"top": True, "right": True, "bottom": True, "left": True}
        self.inner_corners = {"top-left": None, "top-right": None, "bottom-right": None, "bottom-left": None}
        self.outer_corners = {"top-left": None, "top-right": None, "bottom-right": None, "bottom-left": None}

        self.is_closed_space = (posX, posY) in [cell for sublist in closedSpaces for cell in sublist]
        self.is_wrap_cell = (posX, posY) == maze.get("wrapCell1", (-1, -1)) or (posX, posY) == maze.get("wrapCell2", (-1, -1))
        self.is_wrap_cell1 = (posX, posY) == maze.get("wrapCell1", (-1, -1))
        self.is_wrap_cell2 = (posX, posY) == maze.get("wrapCell2", (-1, -1))
        if self.is_closed_space:
            self.walls = {"top": False, "right": False, "bottom": False, "left": False}
            return
        # Déterminer les murs en fonction des connexions dans le labyrinthe
        connections = self.maze.get((self.posX, self.posY), [])
        # print(f"Cell ({self.posX}, {self.posY}) connections: {connections}")
        if (self.posX, self.posY-1) in connections:  # Connexion en haut
            self.walls["top"] = False
        if (self.posX+1, self.posY) in connections:  # Connexion à droite
            self.walls["right"] = False
        if (self.posX, self.posY+1) in connections:  # Connexion en bas
            self.walls["bottom"] = False
        if (self.posX-1, self.posY) in connections:  # Connexion à gauche
            self.walls["left"] = False

        if self.is_wrap_cell:
            # enlever les murs gauche et droite
            self.walls["left"] = False
            self.walls["right"] = False
        
        # print(f"Cell ({self.posX}, {self.posY}) walls: {self.walls}")

        # Déterminer les coins intérieurs en fonction des murs
        self.inner_corners = {"top-left": self.walls["top"] and self.walls["left"],
                        "top-right": self.walls["top"] and self.walls["right"],
                        "bottom-right": self.walls["bottom"] and self.walls["right"],
                        "bottom-left": self.walls["bottom"] and self.walls["left"]}
        
        for tupl in ghostDoors:
            if (self.posX, self.posY) == tupl[0]:
                self.door = True
                other_cell = tupl[1]

            if (self.posX, self.posY) == tupl[1]:
                self.door = True
                other_cell = tupl[0]
            if self.door:
                # déterminer quel mur enlever en fonction de la position de l'autre cellule
                if other_cell[0] == self.posX and other_cell[1] == self.posY - 1:
                    self.walls["top"] = False
                elif other_cell[0] == self.posX + 1 and other_cell[1] == self.posY:
                    self.walls["right"] = False
                elif other_cell[0] == self.posX and other_cell[1] == self.posY + 1:
                    self.walls["bottom"] = False
                elif other_cell[0] == self.posX - 1 and other_cell[1] == self.posY:
                    self.walls["left"] = False
                # mettre à jour les coins intérieurs
                self.inner_corners = {"top-left": self.walls["top"] and self.walls["left"],
                                "top-right": self.walls["top"] and self.walls["right"],
                                "bottom-right": self.walls["bottom"] and self.walls["right"],
                                "bottom-left": self.walls["bottom"] and self.walls["left"]}
                break
        
        if self.pellet:
            self.matrix.nb_pellets += 1
        



    def init_outer_corners(self):
        if self.is_closed_space: 
            return
        maze_width = self.matrix.cols
        maze_height = self.matrix.rows
        x = self.posX
        y = self.posY
        # Coin haut-gauche
        if x == 0 or y == 0:
            self.outer_corners["top-left"] = True
        else:
            neighbor_walls = self.matrix.get_cell(y-1, x-1).walls
            if neighbor_walls is not None:  
                self.outer_corners["top-left"] = neighbor_walls["bottom"] and neighbor_walls["right"]
        # Coin haut-droit
        if x == maze_width - 1 or y == 0:
            self.outer_corners["top-right"] = True
        else:
            neighbor_walls = self.matrix.get_cell(y-1, x+1).walls
            if neighbor_walls is not None:
                self.outer_corners["top-right"] = neighbor_walls["bottom"] and neighbor_walls["left"]
        # Coin bas-droit
        if x == maze_width - 1 or y == maze_height - 1:
            self.outer_corners["bottom-right"] = True
        else:
            neighbor_walls = self.matrix.get_cell(y+1, x+1).walls
            if neighbor_walls is not None:
                self.outer_corners["bottom-right"] = neighbor_walls["top"] and neighbor_walls["left"]
        # Coin bas-gauche
        if x == 0 or y == maze_height - 1:
            self.outer_corners["bottom-left"] = True
        else:
            neighbor_walls = self.matrix.get_cell(y+1, x-1).walls
            if neighbor_walls is not None:
                self.outer_corners["bottom-left"] = neighbor_walls["top"] and neighbor_walls["right"]

    def init_outer_corners(self):
        if self.is_closed_space: 
            return
        pos = (self.posX, self.posY)
        pos_voisin_haut = (self.posX, self.posY - 1)
        voisin_haut = self.matrix.get_cell(self.posY - 1, self.posX)
        voisin_bas = self.matrix.get_cell(self.posY + 1, self.posX)
        voisin_gauche = self.matrix.get_cell(self.posY, self.posX - 1)
        voisin_droite = self.matrix.get_cell(self.posY, self.posX + 1)
        if not voisin_haut is None:
            if voisin_haut.walls["left"] and not self.walls["left"] and not self.walls["top"]:
                self.outer_corners["top-left"] = True
            if voisin_haut.walls["right"] and not self.walls["right"] and not self.walls["top"]:
                self.outer_corners["top-right"] = True
        if not voisin_bas is None:
            if voisin_bas.walls["left"] and not self.walls["left"] and not self.walls["bottom"]:
                self.outer_corners["bottom-left"] = True
            if voisin_bas.walls["right"] and not self.walls["right"] and not self.walls["bottom"]:
                self.outer_corners["bottom-right"] = True
        if not voisin_gauche is None:
            if voisin_gauche.walls["top"] and not self.walls["top"] and not self.walls["left"]:
                self.outer_corners["top-left"] = True
            if voisin_gauche.walls["bottom"] and not self.walls["bottom"] and not self.walls["left"]:
                self.outer_corners["bottom-left"] = True
        if not voisin_droite is None:
            if voisin_droite.walls["top"] and not self.walls["top"] and not self.walls["right"]:
                self.outer_corners["top-right"] = True
            if voisin_droite.walls["bottom"] and not self.walls["bottom"] and not self.walls["right"]:
                self.outer_corners["bottom-right"] = True


    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def draw(self, surface):
        rect = self.get_rect()
        if self.btn_color.state:
            if self.is_closed_space:
                pygame.draw.rect(surface, INNER_LINE_COLOR, (rect.x, rect.y, rect.width + 1, rect.height + 1))
                return
            
            if self.inner_corners["top-left"]:
                draw_arc_between_points(surface, INNER_LINE_COLOR, (rect.x - SPACING + 2, rect.y + CORNER_SPACING + 2),
                                        (rect.x + CORNER_SPACING + 1, rect.y - SPACING + 1), CORNER_SPACING + 3, 4, clockwise=True)


        if self.walls["top"]:
            from_pos = (rect.x + (CORNER_SPACING if self.inner_corners["top-left"] else 0), rect.y + SPACING)
            if self.is_wrap_cell1:
                from_pos = (rect.x + 3, rect.y + SPACING)    
            to_pos = (rect.x + rect.width - (CORNER_SPACING if self.inner_corners["top-right"] else 0), rect.y + SPACING)
            if self.is_wrap_cell2:
                to_pos = (rect.x + rect.width - 3, rect.y + SPACING)
            if self.btn_color.state :
                pygame.draw.line(surface, INNER_LINE_COLOR, (from_pos[0], from_pos[1] - 1), (to_pos[0], to_pos[1] - 1), 4)
            pygame.draw.line(surface, LINE_COLOR, from_pos, to_pos, 2)
        if self.walls["right"]:
            from_pos = (rect.x + rect.width - SPACING, rect.y + (CORNER_SPACING if self.inner_corners["top-right"] else 0))
            to_pos = (rect.x + rect.width - SPACING, rect.y + rect.height - (CORNER_SPACING if self.inner_corners["bottom-right"] else 0))
            if self.btn_color.state :
                pygame.draw.line(surface, INNER_LINE_COLOR, (from_pos[0] +1, from_pos[1]), (to_pos[0] +1, to_pos[1]), 4)
            pygame.draw.line(surface, LINE_COLOR, from_pos, to_pos, 2)
        if self.walls["bottom"]:
            from_pos = (rect.x + (CORNER_SPACING if self.inner_corners["bottom-left"] else 0), rect.y + rect.height - SPACING)
            if self.is_wrap_cell1:
                from_pos = (rect.x + 3, rect.y + rect.height - SPACING)
            to_pos = (rect.x + rect.width - (CORNER_SPACING if self.inner_corners["bottom-right"] else 0), rect.y + rect.height - SPACING)
            if self.is_wrap_cell2:
                to_pos = (rect.x + rect.width - 3, rect.y + rect.height - SPACING)
            if self.btn_color.state :
                pygame.draw.line(surface, INNER_LINE_COLOR, (from_pos[0], from_pos[1] +1), (to_pos[0], to_pos[1] +1), 4)
            pygame.draw.line(surface, LINE_COLOR, from_pos, to_pos, 2)
        if self.walls["left"]:
            from_pos = (rect.x + SPACING, rect.y + (CORNER_SPACING if self.inner_corners["top-left"] else 0))
            to_pos = (rect.x + SPACING, rect.y + rect.height - (CORNER_SPACING if self.inner_corners["bottom-left"] else 0))
            if self.btn_color.state :
                pygame.draw.line(surface, INNER_LINE_COLOR, (from_pos[0] -1, from_pos[1]), (to_pos[0] -1, to_pos[1]), 4)
            pygame.draw.line(surface, LINE_COLOR, from_pos, to_pos, 2)
        

        if self.inner_corners["top-left"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + SPACING, rect.y + CORNER_SPACING ),
                                    (rect.x + CORNER_SPACING, rect.y + SPACING), CORNER_SPACING, 2, clockwise=True)
        if self.inner_corners["top-right"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + rect.width - CORNER_SPACING, rect.y + SPACING),
                                    (rect.x + rect.width - SPACING + 1, rect.y + CORNER_SPACING), CORNER_SPACING, 2, clockwise=True)
        if self.inner_corners["bottom-right"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + rect.width - SPACING + 1, rect.y + rect.height - CORNER_SPACING + 1),
                                    (rect.x + rect.width - CORNER_SPACING + 1 , rect.y + rect.height - SPACING + 1), CORNER_SPACING, 2, clockwise=True)
        if self.inner_corners["bottom-left"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + SPACING, rect.y + rect.height - CORNER_SPACING + 1),
                                    (rect.x + CORNER_SPACING, rect.y + rect.height - SPACING + 1), CORNER_SPACING, 2, clockwise=False)
        

        

        # if self.btn_color.state:
        #     if self.outer_corners["top-left"]:
        #         draw_arc_between_points(surface, INNER_LINE_COLOR, (rect.x - SPACING + 1, rect.y + CORNER_SPACING + 1),
        #                                 (rect.x + CORNER_SPACING + 1, rect.y - SPACING + 1), 10, 4, clockwise=True)


        if self.outer_corners["top-left"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x, rect.y + SPACING),
                                    (rect.x + SPACING + 1, rect.y), -1, 2, clockwise=True)
        if self.outer_corners["top-right"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + rect.width - SPACING + 1, rect.y),
                                    (rect.x + rect.width, rect.y + SPACING), CORNER_SPACING, 2, clockwise=True)
        if self.outer_corners["bottom-right"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + rect.width - SPACING + 1, rect.y + rect.height),
                                    (rect.x + rect.width, rect.y + rect.height - SPACING + 1), 2, 2, clockwise=False)
        if self.outer_corners["bottom-left"]:
            draw_arc_between_points(surface, LINE_COLOR, (rect.x + SPACING + 1, rect.y + rect.height),
                                    (rect.x, rect.y + rect.height - SPACING + 1), CORNER_SPACING, 2, clockwise=True)


        # dessiner les pellets
        if self.pellet:
            center_x = rect.x + rect.width // 2
            center_y = rect.y + rect.height // 2
            if self.big_pellet:
                pygame.draw.circle(surface, (255, 255, 100), (center_x,  center_y), 5)
            else:
                pygame.draw.circle(surface, (255, 255, 100), (center_x, center_y), 2)



    def __repr__(self):
        txt = f"Cell({self.posX}, {self.posY}): walls={self.walls}, inner_corners={self.inner_corners}, outer_corners={self.outer_corners}"
        return txt
    

def draw_arc_between_points(surface, color, point1, point2, radius, thickness, clockwise=True):
        """
        Dessine un arc de cercle entre deux points avec un rayon donné
        
        Args:
            surface: Surface pygame
            color: Couleur de l'arc
            point1: (x, y) point de départ
            point2: (x, y) point d'arrivée
            radius: rayon de l'arc
            thickness: épaisseur du trait
            clockwise: sens de rotation (True = horaire, False = anti-horaire)
        """
        x1, y1 = point1
        x2, y2 = point2
        
        # Distance entre les deux points
        dx = x2 - x1
        dy = y2 - y1
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance == 0 or distance > 2 * radius:
            # Si les points sont trop éloignés ou identiques, tracer une ligne droite
            pygame.draw.line(surface, color, point1, point2, thickness)
            return
        
        # Point milieu
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        
        # Vecteur perpendiculaire
        perp_x = -dy
        perp_y = dx
        perp_length = math.sqrt(perp_x*perp_x + perp_y*perp_y)
        
        if perp_length == 0:
            pygame.draw.line(surface, color, point1, point2, thickness)
            return
        
        # Normaliser le vecteur perpendiculaire
        perp_x /= perp_length
        perp_y /= perp_length
        
        # Distance du milieu au centre du cercle
        h = math.sqrt(radius*radius - (distance/2)*(distance/2))
        
        # Inverser selon le sens de rotation
        if not clockwise:
            h = -h
        
        # Centre du cercle
        center_x = mid_x + perp_x * h
        center_y = mid_y + perp_y * h
        
        # Angles de départ et d'arrivée
        angle1 = math.atan2(y1 - center_y, x1 - center_x)
        angle2 = math.atan2(y2 - center_y, x2 - center_x)
        
        # S'assurer que l'angle est dans le bon sens
        if clockwise:
            if angle2 < angle1:
                angle2 += 2 * math.pi
        else:
            if angle2 > angle1:
                angle2 -= 2 * math.pi
        
        # Dessiner l'arc avec plusieurs segments pour l'épaisseur
        num_points = max(10, int(abs(angle2 - angle1) * radius / 5))
        
        for i in range(thickness):
            current_radius = radius + i - thickness // 2
            if current_radius <= 0:
                continue
            
            points = []
            for j in range(num_points + 1):
                t = j / num_points
                angle = angle1 + (angle2 - angle1) * t
                px = center_x + current_radius * math.cos(angle)
                py = center_y + current_radius * math.sin(angle)
                points.append((px, py))
            
            if len(points) > 1:
                pygame.draw.lines(surface, color, False, points, 1)

class Matrix:
    def __init__(self, drawer, maze):
        self.maze = maze
        self.drawer = drawer
        # print(maze.keys())
        self.cols = maze["width"]
        self.rows = maze["height"]
        self.cell_size = drawer.cell_size
        self.offset_y = drawer.grilleRect.y
        self.offset_x = drawer.grilleRect.x
        self.grid = []
        self.nb_pellets = 0

    def init_grid(self):
        for posY in range(self.rows):
            grid_row = []
            for posX in range(self.cols):
                cell = Cell(self, self.maze, posX, posY, self.drawer.btn_color)
                # si on est dans un coin, -> big pellet
                if (posX, posY) in [(0,0), (0,self.rows-1), (self.cols-1,0), (self.cols-1,self.rows-1)]:
                    cell.big_pellet = True
                grid_row.append(cell)
            self.grid.append(grid_row)
        
        for row in self.grid:
            for cell in row:
                cell.init_outer_corners()

    def get_cell(self, row, col):
        if row < 0 or row >= self.rows or col < 0 or col >= self.cols:
            return None
        return self.grid[row][col]

    def draw(self, surface):
        for row in self.grid:
            for cell in row:
                cell.draw(surface)

class MazeDrawer:
    def __init__(self, game):
        self.game = game
        self.main = game.main
        self.screen = game.screen
        self.settings = game.settings
        self.tailleX = game.tailleX
        self.tailleY = game.tailleY
        self.grilleRect = game.grilleRect
        self.cell_size = game.cell_size

        self.player = game.player
        self.btn_color = game.btn_color
        self.btn_color2 = game.btn_color2
        
        self.matrix = None
        if self.game.maze is None:
            return
        matrix = Matrix(self, self.main.maze)
        matrix.init_grid()
        self.matrix = matrix

    def is_initialized(self):
        return self.matrix is not None
    
    def update_maze(self):
        self.tailleX = self.game.tailleX
        self.tailleY = self.game.tailleY
        self.grilleRect = self.game.grilleRect
        self.cell_size = self.game.cell_size
        self.main = self.game.main

        self.matrix = Matrix(self, self.game.maze)
        self.matrix.init_grid()


    def init_matrix(self):
        if self.game.maze is None:
            return
        matrix = Matrix(self, self.game.maze)
        matrix.init_grid()
        self.matrix = matrix

    def draw_maze(self):
        
        # dessine la portes de la ghost house
        for door in self.game.ghost_doors:
            cell1 = door[0]
            cell2 = door[1]
            x1 = cell1[0] * self.cell_size + self.grilleRect.x
            y1 = cell1[1] * self.cell_size + self.grilleRect.y
            x2 = cell2[0] * self.cell_size + self.grilleRect.x
            y2 = cell2[1] * self.cell_size + self.grilleRect.y
            # on dessine une ligne sur le mur entre les deux cellules
            if cell1[0] == cell2[0]:  # même colonne -> mur horizontal
                if cell1[1] < cell2[1]:
                    door_x = x2 + 1
                    door_y = y2 
                else:
                    door_x = x1 + 1
                    door_y = y1
                pygame.draw.line(self.screen, DOOR_COLOR,
                                 (door_x, door_y),
                                 (door_x + self.cell_size - 2 , door_y), 3)
        
        
        if not self.is_initialized():
            self.init_matrix()
        self.matrix.draw(self.screen)


        # dessine le contour de la grille
        # haut
        # pygame.draw.line(self.screen, INNER_LINE_COLOR,
        #                  (self.grilleRect.x + CORNER_SPACING, self.grilleRect.y - SPACING + 1),
        #                     (self.grilleRect.x + self.grilleRect.width - CORNER_SPACING, self.grilleRect.y - SPACING + 1), 4)
        pygame.draw.line(self.screen, LINE_COLOR,
                         (self.grilleRect.x + CORNER_SPACING, self.grilleRect.y - SPACING),
                            (self.grilleRect.x + self.grilleRect.width - CORNER_SPACING, self.grilleRect.y - SPACING), 2)
        # droite
        # pygame.draw.line(self.screen, INNER_LINE_COLOR,
        #                  (self.grilleRect.x + self.grilleRect.width + SPACING, self.grilleRect.y + CORNER_SPACING),
        #                     (self.grilleRect.x + self.grilleRect.width + SPACING, self.grilleRect.y + self.grilleRect.height - CORNER_SPACING), 4)
        pygame.draw.line(self.screen, LINE_COLOR,
                         (self.grilleRect.x + self.grilleRect.width + SPACING, self.grilleRect.y + CORNER_SPACING),
                            (self.grilleRect.x + self.grilleRect.width + SPACING, self.grilleRect.y + self.grilleRect.height - CORNER_SPACING), 2)
        # bas
        # pygame.draw.line(self.screen, INNER_LINE_COLOR,
        #                  (self.grilleRect.x + CORNER_SPACING, self.grilleRect.y + self.grilleRect.height + SPACING),
        #                     (self.grilleRect.x + self.grilleRect.width - CORNER_SPACING, self.grilleRect.y + self.grilleRect.height + SPACING), 4)
        pygame.draw.line(self.screen, LINE_COLOR,   
                         (self.grilleRect.x + CORNER_SPACING, self.grilleRect.y + self.grilleRect.height + SPACING),
                            (self.grilleRect.x + self.grilleRect.width - CORNER_SPACING, self.grilleRect.y + self.grilleRect.height + SPACING), 2)
        # gauche
        # pygame.draw.line(self.screen, INNER_LINE_COLOR,
        #                  (self.grilleRect.x - SPACING, self.grilleRect.y + CORNER_SPACING),
        #                     (self.grilleRect.x - SPACING, self.grilleRect.y + self.grilleRect.height - CORNER_SPACING), 4)
        pygame.draw.line(self.screen, LINE_COLOR,
                         (self.grilleRect.x - SPACING, self.grilleRect.y + CORNER_SPACING),
                            (self.grilleRect.x - SPACING, self.grilleRect.y + self.grilleRect.height - CORNER_SPACING), 2)
        # coins extérieurs du contour
        draw_arc_between_points(self.screen, LINE_COLOR,
                                (self.grilleRect.x - SPACING + 1, self.grilleRect.y + CORNER_SPACING + 1),
                                (self.grilleRect.x + CORNER_SPACING + 1, self.grilleRect.y - SPACING + 1), 10, 2, clockwise=True)
        draw_arc_between_points(self.screen, LINE_COLOR,
                                (self.grilleRect.x + self.grilleRect.width - CORNER_SPACING + 1, self.grilleRect.y - SPACING + 1),
                                (self.grilleRect.x + self.grilleRect.width + SPACING + 1, self.grilleRect.y + CORNER_SPACING + 1), 10, 2, clockwise=True)
        draw_arc_between_points(self.screen, LINE_COLOR,
                                (self.grilleRect.x + self.grilleRect.width + SPACING + 1, self.grilleRect.y + self.grilleRect.height - CORNER_SPACING + 1),
                                (self.grilleRect.x + self.grilleRect.width - CORNER_SPACING - 1, self.grilleRect.y + self.grilleRect.height + SPACING ), 10, 2, clockwise=True)
        draw_arc_between_points(self.screen, LINE_COLOR,
                                (self.grilleRect.x + CORNER_SPACING + 1, self.grilleRect.y + self.grilleRect.height + SPACING + 1),
                                (self.grilleRect.x - SPACING + 1, self.grilleRect.y + self.grilleRect.height - CORNER_SPACING + 1), 10, 2, clockwise=True)
        
        if self.game.maze["wrapCell1"] is not None and self.game.maze["wrapCell2"] is not None:
            cell1 = self.game.maze["wrapCell1"]
            cell2 = self.game.maze["wrapCell2"]
            # dessine une ligne noire sur les bords gauche et droite
            # gauche
            x1 = cell1[0] * self.cell_size + self.grilleRect.x
            y1 = cell1[1] * self.cell_size + self.grilleRect.y
            pygame.draw.line(self.screen, BACKGROUND_COLOR,
                             (x1 - 3, y1 - 2),
                             (x1 - 3, y1 + self.cell_size), 2)
            # droite
            x2 = cell2[0] * self.cell_size + self.grilleRect.x
            y2 = cell2[1] * self.cell_size + self.grilleRect.y
            pygame.draw.line(self.screen, BACKGROUND_COLOR,
                             (x2 + self.cell_size + 3, y2 - 2),
                             (x2 + self.cell_size + 3, y2 + self.cell_size + 1), 2)

            # dessine les arrondis aux coins du couloir
            draw_arc_between_points(self.screen, LINE_COLOR,
                                    (x1 + 2, y1 + 4), 
                                    (x1 - 2, y1 - 2),10, 2, clockwise=True)
            
            draw_arc_between_points(self.screen, LINE_COLOR,
                                    (x1 + 2, y1 + self.cell_size - 3), 
                                    (x1 - 2, y1 + self.cell_size + 2),10, 2, clockwise=False)
            
            draw_arc_between_points(self.screen, LINE_COLOR,
                                    (x2 + self.cell_size + 4, y2 - 3), 
                                    (x2 + self.cell_size - 3, y2 +4),10, 2, clockwise=True)

            draw_arc_between_points(self.screen, LINE_COLOR,
                                    (x2 + self.cell_size + 4, y2 + self.cell_size + 3), 
                                    (x2 + self.cell_size -3, y2 + self.cell_size -3),10, 2, clockwise=False)
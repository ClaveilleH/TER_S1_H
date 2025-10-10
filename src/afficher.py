import pygame
import sys
from pygame.locals import QUIT


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MARGIN = 20
RESERVED_SPACE = 200

FONT = None

class Button:
    def __init__(self, x, y, w, h, text, callback):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.callback = callback
        self.base_color = (100, 100, 255)
        self.hover_color = (150, 150, 255)
        self.text_color = (255, 255, 255)

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.base_color
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=8)
        text_surf = FONT.render(self.text, True, self.text_color)
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()  # exécute la fonction liée

class ToggleButton:
    def __init__(self, x, y, w, h, text_on="ON", text_off="OFF", initial_state=False):
        self.rect = pygame.Rect(x, y, w, h)
        self.text_on = text_on
        self.text_off = text_off
        self.state = initial_state
        self.color_on = (0, 180, 0)
        self.color_off = (180, 0, 0)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.state = not self.state  # inverse l'état

    def draw(self, surface):
        color = self.color_on if self.state else self.color_off
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=10)

        text = self.text_on if self.state else self.text_off
        text_surf = FONT.render(text, True, (255,255,255))
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))


class InputBox:
    def __init__(self, x, y, w, h, func = None, text=''):
        self.rect = pygame.Rect(x, y, w, h)
        self.color_inactive = (150, 150, 150)
        self.color_active = (100, 100, 255)
        self.color = self.color_inactive
        self.func = func
        self.text = text
        self.txt_surface = FONT.render(text, True, (0, 0, 0))
        self.active = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Clique sur la zone ?
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False
            self.color = self.color_active if self.active else self.color_inactive

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                print("Texte saisi :", self.text)
                self.active = False
                self.color = self.color_inactive
                # Appeler une fonction de mise à jour si nécessaire
                if self.func:
                    self.func(self.text)
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                self.text += event.unicode
            self.txt_surface = FONT.render(self.text, True, (0, 0, 0))

    def update(self):
        # Ajuste largeur minimale selon le texte
        width = max(200, self.txt_surface.get_width() + 10)
        self.rect.w = width

    def draw(self, screen):
        # Texte
        screen.blit(self.txt_surface, (self.rect.x + 5, self.rect.y + 5))
        # Rectangle
        pygame.draw.rect(screen, self.color, self.rect, 2)



import pygame
import sys
from pygame.locals import QUIT


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MARGIN = 20
RESERVED_SPACE = 200

FONT = None

class Button:
    def __init__(self, x, y, w, h, text, callback):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.callback = callback
        self.base_color = (100, 100, 255)
        self.hover_color = (150, 150, 255)
        self.text_color = (255, 255, 255)

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.base_color
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=8)
        text_surf = FONT.render(self.text, True, self.text_color)
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()  # exécute la fonction liée

class ToggleButton:
    def __init__(self, x, y, w, h, text_on="ON", text_off="OFF", initial_state=False):
        self.rect = pygame.Rect(x, y, w, h)
        self.text_on = text_on
        self.text_off = text_off
        self.state = initial_state
        self.color_on = (0, 180, 0)
        self.color_off = (180, 0, 0)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.state = not self.state  # inverse l'état

    def draw(self, surface):
        color = self.color_on if self.state else self.color_off
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=10)

        text = self.text_on if self.state else self.text_off
        text_surf = FONT.render(text, True, (255,255,255))
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))


class InputBox:
    def __init__(self, x, y, w, h, func = None, text=''):
        self.rect = pygame.Rect(x, y, w, h)
        self.color_inactive = (150, 150, 150)
        self.color_active = (100, 100, 255)
        self.color = self.color_inactive
        self.func = func
        self.text = text
        self.txt_surface = FONT.render(text, True, (0, 0, 0))
        self.active = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Clique sur la zone ?
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False
            self.color = self.color_active if self.active else self.color_inactive

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                print("Texte saisi :", self.text)
                self.active = False
                self.color = self.color_inactive
                # Appeler une fonction de mise à jour si nécessaire
                if self.func:
                    self.func(self.text)
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                self.text += event.unicode
            self.txt_surface = FONT.render(self.text, True, (0, 0, 0))

    def update(self):
        # Ajuste largeur minimale selon le texte
        width = max(200, self.txt_surface.get_width() + 10)
        self.rect.w = width

    def draw(self, screen):
        # Texte
        screen.blit(self.txt_surface, (self.rect.x + 5, self.rect.y + 5))
        # Rectangle
        pygame.draw.rect(screen, self.color, self.rect, 2)



import pygame
import sys
from pygame.locals import QUIT


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MARGIN = 20
RESERVED_SPACE = 200

FONT = None

class Button:
    def __init__(self, x, y, w, h, text, callback):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.callback = callback
        self.base_color = (100, 100, 255)
        self.hover_color = (150, 150, 255)
        self.text_color = (255, 255, 255)

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.base_color
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=8)
        text_surf = FONT.render(self.text, True, self.text_color)
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()  # exécute la fonction liée

class ToggleButton:
    def __init__(self, x, y, w, h, text_on="ON", text_off="OFF", initial_state=False):
        self.rect = pygame.Rect(x, y, w, h)
        self.text_on = text_on
        self.text_off = text_off
        self.state = initial_state
        self.color_on = (0, 180, 0)
        self.color_off = (180, 0, 0)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.state = not self.state  # inverse l'état

    def draw(self, surface):
        color = self.color_on if self.state else self.color_off
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=10)

        text = self.text_on if self.state else self.text_off
        text_surf = FONT.render(text, True, (255,255,255))
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))


class InputBox:
    def __init__(self, x, y, w, h, func = None, text=''):
        self.rect = pygame.Rect(x, y, w, h)
        self.color_inactive = (150, 150, 150)
        self.color_active = (100, 100, 255)
        self.color = self.color_inactive
        self.func = func
        self.text = text
        self.txt_surface = FONT.render(text, True, (0, 0, 0))
        self.active = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Clique sur la zone ?
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False
            self.color = self.color_active if self.active else self.color_inactive

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                print("Texte saisi :", self.text)
                self.active = False
                self.color = self.color_inactive
                # Appeler une fonction de mise à jour si nécessaire
                if self.func:
                    self.func(self.text)
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                self.text += event.unicode
            self.txt_surface = FONT.render(self.text, True, (0, 0, 0))

    def update(self):
        # Ajuste largeur minimale selon le texte
        width = max(200, self.txt_surface.get_width() + 10)
        self.rect.w = width

    def draw(self, screen):
        # Texte
        screen.blit(self.txt_surface, (self.rect.x + 5, self.rect.y + 5))
        # Rectangle
        pygame.draw.rect(screen, self.color, self.rect, 2)




def get_sample_data():
    """Retourne des données d'exemple pour le labyrinthe."""
    return [
        ['1011', '1000', '1010', '1100', '1101'],
        ['1001', '0010', '1110', '0001', '0010'],
        ['0011', '1010', '1100', '0011', '1100'],
        ['1011', '1000', '0110', '1101', '0101'],
        ['1011', '0010', '1110', '0111', '0111']
    ]

def get_sample_maze_dict():
    """Retourne un dictionnaire de labyrinthe d'exemple."""
    return {
        
    }

def draw_maze(screen: pygame.Surface, maze: dict, tailleX: int, tailleY: int, margin:int=20, color:bool=False, text:bool=False):
def get_sample_maze_dict():
    """Retourne un dictionnaire de labyrinthe d'exemple."""
    return {
        
    }

def draw_maze(screen: pygame.Surface, maze: dict, tailleX: int, tailleY: int, margin:int=20, color:bool=False, text:bool=False):
    cell_width = (SCREEN_WIDTH - margin*2 - RESERVED_SPACE) // tailleX
    cell_height = (SCREEN_HEIGHT - margin*2) // tailleY
    cell_size = min(cell_width, cell_height)
    pygame.draw.rect(screen, (255, 0, 0), (margin, margin, cell_size * tailleX + 2, cell_size * tailleY + 2), 2)
    fontSize = cell_size // 4
    font = pygame.font.SysFont("Arial", fontSize)

    # print(f"tailleX: {tailleX}, tailleY: {tailleY}, cell_size: {cell_size}")
    for i in range(tailleX):
        for j in range(tailleY):
            # cell = maze[i][j]
    for i in range(tailleX):
        for j in range(tailleY):
            # cell = maze[i][j]
            x = margin + i * cell_size
            y = margin + j * cell_size
            if color:
                # colors = ["blue", "yellow", "green", "orange", "red"]
                count = len(maze.get((i, j), []))
                count = len(maze.get((i, j), []))
                pygame.draw.rect(screen, (200, 200, 255), (x, y, cell_size, cell_size))
                if count == 1:
                    pygame.draw.rect(screen, (100, 100, 255), (x, y, cell_size, cell_size))
                elif count == 2:
                    pygame.draw.rect(screen, (150, 150, 150), (x, y, cell_size, cell_size))
                elif count == 3:
                    pygame.draw.rect(screen, (255, 150, 150), (x, y, cell_size, cell_size))
                elif count == 4:
                    pygame.draw.rect(screen, (0, 255, 0), (x, y, cell_size, cell_size))
                else:
                    pass
            
            if text:
                txt = f"({i},{j})"
                txt = f"({i},{j})"
                text_surf = font.render(txt, True, (0, 0, 0))
                screen.blit(text_surf, (margin + i * cell_size + 5, margin + j * cell_size + 5))

            # if (i, j) == (1, 0):
            #     print(f"Case ({i}, {j}) connections: {maze.get((i, j), [])}")
            #     print((i, j+1) == maze.get((i, j))[0])
            #     print(not (i, j+1) in maze.get((i, j), []))
            if not (i+1, j) in maze.get((i, j), []): # pas de connexion à droite
            # if (i, j) == (1, 0):
            #     print(f"Case ({i}, {j}) connections: {maze.get((i, j), [])}")
            #     print((i, j+1) == maze.get((i, j))[0])
            #     print(not (i, j+1) in maze.get((i, j), []))
            if not (i+1, j) in maze.get((i, j), []): # pas de connexion à droite
                pygame.draw.line(screen, (0, 0, 0), (x + cell_size, y), (x + cell_size, y + cell_size), 2)
            if not (i-1, j) in maze.get((i, j), []): # pas de connexion à gauche
                pygame.draw.line(screen, (0, 0, 0), (x, y), (x, y + cell_size), 2)
            if not (i, j+1) in maze.get((i, j), []): # pas de connexion en bas
                pygame.draw.line(screen, (0, 0, 0), (x, y + cell_size), (x + cell_size, y + cell_size), 2)
            if not (i, j-1) in maze.get((i, j), []): # pas de connexion en haut
                pygame.draw.line(screen, (0, 0, 0), (x, y), (x + cell_size, y), 2)

def nul():
    pass


class Game():
    def __init__(self, gen_func=None):
        pygame.init()
        self.gen_func = gen_func
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Maze Display")
        global FONT
        FONT = pygame.font.SysFont("Arial", 20)

        self.tailleX, self.tailleY = 20, 20
        self.newSizeX = self.tailleX
        self.newSizeY = self.tailleY
        self.maze = {}
        # self.cells = convert_maze_to_cells(self.maze, self.tailleX, self.tailleY)
        # self.cells = convert_maze_to_cells(self.maze, self.tailleX, self.tailleY)
        # self.cells = get_sample_data()
        # self.tailleX, self.tailleY = len(self.cells[0]), len(self.cells)
        inputbox_width = 140

        self.textX = FONT.render("X:", True, (0, 0, 0))
        self.textY = FONT.render("Y:", True, (0, 0, 0))

        self.btn_generer = Button(SCREEN_WIDTH - RESERVED_SPACE - 10, MARGIN, RESERVED_SPACE, 50, "NEW", self.new_maze)
        self.input_box_X = InputBox(SCREEN_WIDTH - RESERVED_SPACE + 50, MARGIN + 50 + 10, inputbox_width, 40, self.set_newSize_x, str(self.tailleX))
        self.input_box_Y = InputBox(SCREEN_WIDTH - RESERVED_SPACE + 50, MARGIN + 50 + 10 + 50, inputbox_width, 40, self.set_newSize_y, str(self.tailleY))
        self.toggle_btn_color = ToggleButton(SCREEN_WIDTH - RESERVED_SPACE - 10, SCREEN_HEIGHT - MARGIN - 40, 100, 40, "COLOR", "COLOR", initial_state=False)
        self.toggle_btn_pos = ToggleButton(SCREEN_WIDTH - RESERVED_SPACE - 10, SCREEN_HEIGHT - MARGIN - 40 - 50, 100, 40, "POS", "POS", initial_state=False)
        
        self.btn_save = Button(SCREEN_WIDTH - RESERVED_SPACE + 95, SCREEN_HEIGHT - MARGIN - 40, 100, 40, "Save", self.save_maze)

        self.clock = pygame.time.Clock()
        self.run = True
        self.screen = screen

    def set_newSize(self, x, y):
        try:
            x, y = int(x), int(y)
            if x > 0 and y > 0:
                self.newSizeX, self.newSizeY = x, y
                print(f"New size set: {self.newSizeX}x{self.newSizeY}")
            else:
                print("Size must be positive integers.")
        except ValueError:
            print("Invalid size input. Please enter integers.")

    def set_newSize_x(self, x):

        self.set_newSize(x, self.tailleY)

    def set_newSize_y(self, y):
        self.set_newSize(self.tailleX, y)

    def new_maze(self):
        if self.gen_func:
            if (self.newSizeX, self.newSizeY) != (self.tailleX, self.tailleY):
                self.tailleX, self.tailleY = self.newSizeX, self.newSizeY
            # print(f"Generating new maze : size {self.tailleX}x{self.tailleY}...")
            self.maze = self.gen_func(self.tailleX, self.tailleY)
            # self.cells = convert_maze_to_cells(self.maze, self.tailleX, self.tailleY)
            # self.cells = convert_maze_to_cells(self.maze, self.tailleX, self.tailleY)
            # print("New maze generated.")
        else:
            print("No generation function provided.")

    def test_veracite(self):
        # dico = {(0, 0): [(1, 0)],
        #     (0, 1): [(1, 1)],
        #     (0, 2): [],
        #     (1, 0): [(0, 0), (2, 0)],
        #     (1, 1): [(0, 1), (1, 2), (2, 1)],
        #     (1, 2): [(1, 1), (2, 2)],
        #     (2, 0): [(1, 0), (2, 1)],
        #     (2, 1): [(2, 0), (1, 1)],
        #     (2, 2): [(1, 2)]
        # }
        # dico = {(0, 0): [(1, 0)],
        #     (0, 1): [(1, 1)],
        #     (0, 2): [],
        #     (1, 0): [(0, 0), (2, 0)],
        #     (1, 1): [(0, 1), (1, 2), (2, 1)],
        #     (1, 2): [(1, 1), (2, 2)],
        #     (2, 0): [(1, 0), (2, 1)],
        #     (2, 1): [(2, 0), (1, 1)],
        #     (2, 2): [(1, 2)]
        # }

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
        self.maze = dico
        # self.cells = convert_maze_to_cells(dico, 3, 3)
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
        self.maze = dico
        # self.cells = convert_maze_to_cells(dico, 3, 3)
        self.tailleX, self.tailleY = 3, 3

        # for row in self.cells:
        #     print(row)
        # for row in self.cells:
        #     print(row)

    def save_maze(self):
        if not self.maze:
            print("No maze to save.")
            return
        filename = f"out/maze_{self.tailleX}x{self.tailleY}.txt"
        try:
            with open(filename, 'w') as f:
                f.write(self.maze.__str__())
            print(f"Maze saved to {filename}")
        except Exception as e:
            print(f"Error saving maze: {e}")
    
    def main_loop(self):
        self.new_maze()
        # self.test_veracite()
        while self.run:
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.run = False
                self.btn_generer.handle_event(event)
                self.toggle_btn_color.handle_event(event)
                self.toggle_btn_pos.handle_event(event)
                self.input_box_X.handle_event(event)
                self.input_box_Y.handle_event(event)
                self.btn_save.handle_event(event)

            self.screen.fill((255, 255, 255))  # Fill the screen with white

            # if self.cells:
            if self.maze:
            # if self.cells:
            if self.maze:
                # print("Drawing maze...")
                draw_maze(self.screen, self.maze, self.tailleX, self.tailleY, color=self.toggle_btn_color.state, text=self.toggle_btn_pos.state)
                draw_maze(self.screen, self.maze, self.tailleX, self.tailleY, color=self.toggle_btn_color.state, text=self.toggle_btn_pos.state)
            self.btn_generer.draw(self.screen)
            self.toggle_btn_color.draw(self.screen)
            self.toggle_btn_pos.draw(self.screen)
            self.input_box_X.draw(self.screen)
            self.input_box_Y.draw(self.screen)
            self.btn_save.draw(self.screen)
            self.screen.blit(self.textX, (SCREEN_WIDTH - RESERVED_SPACE - 10, MARGIN + 50 + 10 + 5 ))
            self.screen.blit(self.textY, (SCREEN_WIDTH - RESERVED_SPACE - 10, MARGIN + 50 + 10 + 5 + 50 ))
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()




def main(func=None):
    game = Game(func)
    game.main_loop()




if __name__ == "__main__":
    import maze
    # maze = maze.create_maze(20, 20)

    main(maze.create_maze)




"""

def draw_maze(screen, maze, tailleX, tailleY, margin=20):
    cell_width = (SCREEN_WIDTH - margin*2) // tailleX
    cell_height = (SCREEN_HEIGHT - margin*2) // tailleY
    cell_size = min(cell_width, cell_height)

    pygame.draw.rect(screen, (0, 0, 0), (margin, margin, cell_size * tailleX, cell_size * tailleY), 2)
    print(f"tailleX: {tailleX}, tailleY: {tailleY}, cell_size: {cell_size}")
    for (x, y), neighbors in maze.items():
        for (nx, ny) in neighbors:
            print(f"Case ({x}, {y}) connected to ({nx}, {ny})")
            start_x = margin + x * cell_size + cell_size // 2
            start_y = margin + y * cell_size + cell_size // 2
            end_x = margin + nx * cell_size + cell_size // 2
            end_y = margin + ny * cell_size + cell_size // 2
            pygame.draw.line(screen, (0, 0, 0), (start_x, start_y), (end_x, end_y), 2)
            break


"""
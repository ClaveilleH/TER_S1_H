import pygame



class Button:
    """
    Classe pour créer un bouton cliquable dans Pygame.
    """
    def __init__(self, game, x, y, w, h, text, callback):
        """
        x, y, w, h : position et taille du bouton en pourcentage de l'écran
        """
        
        self.game = game
        self.rect = pygame.Rect(x, y, w, h)
        # self.rect = pygame.Rect(int(x / 100 * self.game.settings.SCREEN_WIDTH), int(y / 100 * self.game.settings.SCREEN_HEIGHT), 
        #                         int(w / 100 * self.game.settings.SCREEN_WIDTH), int(h / 100 * self.game.settings.SCREEN_HEIGHT))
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
        text_surf = self.game.settings.FONT.render(self.text, True, self.text_color)
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()  # exécute la fonction liée
        
        if event.type == pygame.VIDEORESIZE:
            # Ajuster la position et la taille du bouton si nécessaire
            pass  # Implémentation spécifique selon les besoins
            

class ToggleButton:
    """
    Classe pour créer un bouton à bascule dans Pygame.
    """
    def __init__(self, main, x, y, w, h, text_on="ON", text_off="OFF", initial_state=False):
        self.game = main
        self.rect = pygame.Rect(x, y, w, h)
        # self.rect = pygame.Rect(int(x / 100 * self.game.settings.SCREEN_WIDTH), int(y / 100 * self.game.settings.SCREEN_HEIGHT), 
                                # int(w / 100 * self.game.settings.SCREEN_WIDTH), int(h / 100 * self.game.settings.SCREEN_HEIGHT))
        self.text_on = text_on
        self.text_off = text_off
        self.state = initial_state
        self.color_on = (0, 180, 0)
        self.color_off = (180, 0, 0)
        print(self.rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.state = not self.state  # inverse l'état

    def draw(self, surface):
        # print("Drawing ToggleButton with state:", self.state)
        color = self.color_on if self.state else self.color_off
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=10)

        text = self.text_on if self.state else self.text_off
        text_surf = self.game.settings.FONT.render(text, True, (255,255,255))
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))

class SwitchButton:
    """
    Classe pour créer un switch glissant ON/OFF dans Pygame.
    """
    def __init__(self, main, x, y, w, h, text_on="ON", text_off="OFF", initial_state=False):
        self.game = main
        self.rect = pygame.Rect(x, y, w, h)
        self.state = initial_state
        self.color_on = (0, 180, 0)
        self.color_off = (200, 200, 200)
        self.knob_radius = h // 2 - 4  # rayon du bouton circulaire
        # Position initiale du knob
        self.knob_x = self.rect.right - self.knob_radius - 4 if self.state else self.rect.left + self.knob_radius + 4
        self.knob_y = self.rect.centery

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) :
                self.state = not self.state
                # mettre à jour la position du knob
                if self.state:
                    self.knob_x = self.rect.right - self.knob_radius - 4
                else:
                    self.knob_x = self.rect.left + self.knob_radius + 4
        if not self.state :
            self.knob_x = self.rect.left + self.knob_radius + 4

    def draw(self, surface):
        # Dessiner le fond du switch
        color = self.color_on if self.state else self.color_off
        pygame.draw.rect(surface, color, self.rect, border_radius=self.rect.height // 2)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=self.rect.height // 2)

        # Dessiner le knob
        pygame.draw.circle(surface, (255, 255, 255), (self.knob_x, self.knob_y), self.knob_radius)

        # Dessiner le texte
        text = "RECORD" if self.state else "RECORD"
        text_surf = self.game.settings.FONT.render(text, True, (255,255,255))
        surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))


# class InputBox:
#     """
#     Classe pour créer une zone de saisie de texte dans Pygame.
#     """
#     def __init__(self, game, x, y, w, h, func = None, text=''):
#         self.game = game
#         self.rect = pygame.Rect(x, y, w, h)
#         self.color_inactive = (150, 150, 150)
#         self.color_active = (100, 100, 255)
#         self.color = self.color_inactive
#         self.func = func
#         self.text = text
#         self.txt_surface = self.game.FONT.render(text, True, (0, 0, 0))
#         self.active = False

#     def handle_event(self, event):
#         if event.type == pygame.MOUSEBUTTONDOWN:
#             # Clique sur la zone ?
#             if self.rect.collidepoint(event.pos):
#                 self.active = not self.active
#             else:
#                 self.active = False
#             self.color = self.color_active if self.active else self.color_inactive

#         if event.type == pygame.KEYDOWN and self.active:
#             if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
#                 print("Texte saisi :", self.text)
#                 self.active = False
#                 self.color = self.color_inactive
#                 # Appeler une fonction de mise à jour si nécessaire
#                 if self.func:
#                     self.func(self.text)
#             elif event.key == pygame.K_BACKSPACE:
#                 self.text = self.text[:-1]
#             else:
#                 self.text += event.unicode
#             self.txt_surface = self.game.FONT.render(self.text, True, (0, 0, 0))

#     def update(self):
#         # Ajuste largeur minimale selon le texte
#         width = max(200, self.txt_surface.get_width() + 10)
#         self.rect.w = width

#     def draw(self, screen):
#         # Texte
#         screen.blit(self.txt_surface, (self.rect.x + 5, self.rect.y + 5))
#         # Rectangle
#         pygame.draw.rect(screen, self.color, self.rect, 2)


class Score:
    """
    Classe pour afficher le score dans Pygame.
    """
    def __init__(self, game, x, y):
        self.game = game
        self.x = x
        self.y = y
        self.score = 0
        self.color = (255, 255 , 0)
        self.update_surface()

    def update_surface(self):
        self.txt_surface = self.game.FONT.render(f"Score : {self.score}", True, self.color)

    def add(self, value):
        self.score += value
        self.update_surface()

    def draw(self, screen):
        screen.blit(self.txt_surface, (self.x, self.y))

class Text:
    """
    Classe pour afficher du texte dans Pygame.
    """
    def __init__(self, game, x, y, text, size=24, color=(255, 255, 255)):
        self.game = game
        self.x = x
        self.y = y
        self.text = text
        self.size = size
        self.color = color
        self.font = pygame.font.Font(None, self.size)
        self.txt_surface = self.font.render(self.text, True, self.color)

    def draw(self, screen):
        screen.blit(self.txt_surface, (self.x, self.y))

    
class LabButton:
    """
    Classe pour créer un bouton de labyrinthe dans Pygame.
    """
    def __init__(self, game, x, y, w, h, maze, callback):
        self.game = game
        self.rect = pygame.Rect(x, y, w, h)
        # self.maze_id = maze_id
        self.maze = maze
        self.callback = callback
        self.base_color = (100, 100, 255)
        self.hover_color = (150, 150, 255)
        self.text_color = (255, 255, 255)
        # self.text = f"Maze {maze_id}"
        self.textIdent = maze.get("ident", "CPT")
        self.textSize = str(maze.get("width", "?")) + "x" + str(maze.get("height", "?"))
        self.textName = maze.get("name", "Unnamed")
        self.grade = maze.get("rating", None)

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.base_color
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        pygame.draw.rect(surface, (0,0,0), self.rect, 2, border_radius=8)
        # Afficher le nom du labyrinthe en haut
        text_surf_name = self.game.settings.FONT.render(self.textName, True, self.text_color)
        surface.blit(text_surf_name, text_surf_name.get_rect(center=(self.rect.centerx, self.rect.top + 20)))
        # Afficher l'identifiant du labyrinthe en bas
        text_surf_ident = self.game.settings.FONT.render(self.textIdent, True, self.text_color)
        surface.blit(text_surf_ident, text_surf_ident.get_rect(center=(self.rect.centerx, self.rect.bottom - 20)))
        # Afficher la taille du labyrinthe au centre a gauche
        text_surf_size = self.game.settings.FONT.render(self.textSize, True, self.text_color)
        surface.blit(text_surf_size, text_surf_size.get_rect(center=(self.rect.x + 40, self.rect.centery)))
        # Afficher la note du labyrinthe au centre a droite
        if self.grade is not None:
            text_surf_grade = self.game.settings.FONT.render(f"Grade: {self.grade}", True, self.text_color)
            surface.blit(text_surf_grade, text_surf_grade.get_rect(center=(self.rect.right - 60, self.rect.centery)))
        # Afficher le texte centré (ancienne version)
        # text_surf = self.game.settings.FONT.render(self.text, True, self.text_color)
        # surface.blit(text_surf, text_surf.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback(self.maze)  # exécute la fonction liée avec l'identifiant du labyrinthe
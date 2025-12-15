import pygame
from concurrent.futures import ThreadPoolExecutor
import inspect
import _asyncio as _asyncio_internal
import os

from ..agents.gameState import GameState
from ..agents.baseGhost import BlinkyAgent, PinkyAgent, InkyAgent, ClydeAgent

try:
    import objects
    from mazeDrawer import MazeDrawer
    from mainMenu import MainMenu
except ImportError:
    from . import objects
    from .mazeDrawer import MazeDrawer
    from .mainMenu import MainMenu
DEBUG = False
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

MAZE_READY = pygame.USEREVENT + 1
MAZE_ERROR = pygame.USEREVENT + 2

SPRITE_SIZE = 28 #33?
<<<<<<< HEAD
ENTIY_SIZE = 25
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
SPRITE_MARGIN = 2
SPRITE_SPACING = 4
SPTRITE_SHEET_PATH = "src/client/assets/sprite.png"

try:
    from win32api import GetSystemMetrics
    SCREEN_WIDTH = GetSystemMetrics(0)
    SCREEN_HEIGHT = GetSystemMetrics(1)
except ImportError:
    pass  # Non-Windows system, use default values

try: # pour linux
    import tkinter as tk

    root = tk.Tk()

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    SCREEN_WIDTH = screen_width
    SCREEN_HEIGHT = screen_height
    root.destroy()
except ImportError:
    pass  # tkinter not available, use default values


WALL_WIDTH = 5

SCREEN_WIDTH = 1400
SCREEN_HEIGHT = 800

def slice_spritesheet(sheet, frame_w, frame_h, margin=0, spacing=0):
    """Retourne une liste de frames (surfaces) découpées dans la spritesheet."""
    frames = []
    sheet_w, sheet_h = sheet.get_size()
    for y in range(margin, sheet_h - margin, frame_h + spacing):
        for x in range(margin, sheet_w - margin, frame_w + spacing):
            rect = pygame.Rect(x, y, frame_w, frame_h)
            frames.append(sheet.subsurface(rect).copy())
    return frames

def load_image(path):
    print("Loading image:", path)
    print("Current working directory:", os.getcwd())
    # img = pygame.image.load(path).convert_alpha() # pour si transparence
    img = pygame.image.load(path).convert()
    img.set_colorkey((255, 255, 255))
    return img

# def can_go(maze, entity):
#     rect = entity.rect
#     posX, posY = entity.game.pos_in_maze(rect.x + rect.width // 2, rect.y + rect.height // 2)
#     # posX = (rect.x + (rect.width / 2)) // entity.game.cell_size
#     # posY = (rect.y + (rect.height / 2)) // entity.game.cell_size
#     directions = maze.get((posX, posY), [])
#     possible_dir = []
#     if (posX + 1, posY) in directions:
#         possible_dir.append("right")
#     if (posX - 1, posY) in directions:
#         possible_dir.append("left")
#     if (posX, posY + 1) in directions:
#         possible_dir.append("down")
#     if (posX, posY - 1) in directions:
#         possible_dir.append("up")
#     return possible_dir

def is_rect_fully_in_cell(rect, cell_x, cell_y, cell_size):
    cell_rect = pygame.Rect(cell_x * cell_size, cell_y * cell_size, cell_size, cell_size)
    return cell_rect.contains(rect)

class Settings:
    """
    Classe pour gérer les paramètres du jeu.
    """
    def __init__(self):
        self.sound_volume = 0.5
        self.music_volume = 0.5
        self.FONT = pygame.font.SysFont('arial', 24)
        self.SCREEN_WIDTH = SCREEN_WIDTH
        self.SCREEN_HEIGHT = SCREEN_HEIGHT
        self.RESERVED_SPACE = 25 # en pourcentage de l'écran réservé pour les UI


        self.BACKGROUND_COLOR = (50, 50, 50)
        # self.BACKGROUND_COLOR = (255, 255, 255)
        # facteur de taille du joueur par rapport à la cellule (0.0..1.0 => portion de la cellule)
        self.PLAYER_SCALE = 0.8

    def update_screen_size(self, width, height):
        self.SCREEN_WIDTH = width
        self.SCREEN_HEIGHT = height

class Animation:
    def __init__(self, frames, fps=10, loop=True):
        self.frames = frames
        self.fps = fps
        self.loop = loop
        self.current_time = 0.0
        self.current_frame = 0
        self.finished = False

    def reset(self):
        self.current_time = 0.0
        self.current_frame = 0
        self.finished = False

    def update(self, dt):
        if self.finished:
            return
        if len(self.frames) <= 1:
            return
        self.current_time += dt
        frame_duration = 1.0 / self.fps
        while self.current_time >= frame_duration:
            self.current_time -= frame_duration
            self.current_frame += 1
            # print("Advancing to frame", self.current_frame)
            if self.current_frame >= len(self.frames):
                if self.loop:
                    self.current_frame = 0
                else:
                    self.current_frame = len(self.frames) - 1
                    self.finished = True

    def get_frame(self):
        if not self.frames:
            return None
        return self.frames[self.current_frame]

class Entity:
    def __init__(self, game):
        self.game = game
        self.x = 0
        self.y = 0
        self.speed = 0
        self.spawned = False
        self.rect = None
<<<<<<< HEAD
=======
        self.status=None
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        
    def spawn(self):
        self.spawned = True

    def get_pos_in_maze(self):
        maze_x = int((self.x - self.game.grilleRect.x) // self.game.cell_size)
        maze_y = int((self.y - self.game.grilleRect.y) // self.game.cell_size)
        return (maze_x, maze_y)

class Phantom(Entity):
    def __init__(self, game, color="red", x=0, y=0):
        super().__init__(game)
        #self.agent = BlinkyAgent(self)  # IA
        self.activated = False
<<<<<<< HEAD
        self.spawnAnimation = False
        self.chosen_sortie = None
        self.speed = 100  # pixels per second
        self.direction = "up"
        self.x = x
        self.y = y
=======
        self.speed = 100  # pixels per second
        self.direction = "down"
        self.x = x
        self.y = y
        self.status="alive"
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        self.radius = self.game.cell_size //2
        self.current_action = None
        self.time_since_last_choice = 0.0
        self.action_interval = 0.5
<<<<<<< HEAD
        self.alive = True
=======

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        # pink orange red blue

        fps = 10
        if color == "red":
            self.agent = BlinkyAgent(self)
            anim = [game.frames[56:58], game.frames[58:60], game.frames[60:62], game.frames[62:64]]
        elif color == "pink":
            self.agent = PinkyAgent(self)
            anim = [game.frames[70:72], game.frames[72:74], game.frames[74:76], game.frames[76:78]]
        elif color == "blue":
            self.agent = InkyAgent(self)
            anim = [game.frames[84:86], game.frames[86:88], game.frames[88:90], game.frames[90:92]]
        else:  # orange
            self.agent = ClydeAgent(self)
            anim = [game.frames[98:100], game.frames[100:102], game.frames[102:104], game.frames[104:106]]
        
        self.animations = {
                "right": Animation(anim[0], fps=fps, loop=True),
                "left": Animation(anim[1], fps=fps, loop=True),
                "up": Animation(anim[2], fps=fps, loop=True),
                "down": Animation(anim[3], fps=fps, loop=True),
            }

        self.current_animation = self.animations[self.direction]
        self.current_animation.reset()
        self.rect = pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius*2, self.radius*2)

    def draw(self, screen):
        if not self.spawned:
            return
        dt = self.game.clock.get_time() / 1000.0  # convert to seconds
        self.current_animation.update(dt)
        frame = self.current_animation.get_frame()
        if frame:
            # frame a été redimensionnée à player_size lors de l'initialisation
            screen.blit(frame, (self.x - frame.get_width() // 2, self.y - frame.get_height() // 2))
        
        pygame.draw.rect(screen, (255,0,0), self.rect, 2)
    

    def step(self, dt):
        """
        Calcule la prochaine position du fantôme.
<<<<<<< HEAD
        Aligné sur la cellule, mouvement similaire au joueur.
=======
        Aligné sur la cellule, mouvement discret similaire au joueur.
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        """
        if not self.activated:
            return
        
        # avancer le timer
        self.time_since_last_choice += dt
<<<<<<< HEAD
        ghost_pos = self.get_pos_in_maze()
        neighbors = self.game.maze["adjList"].get(ghost_pos, [])
    
=======

        ghost_pos = self.get_pos_in_maze()
        neighbors = self.game.maze["adjList"].get(ghost_pos, [])

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        # Positions des cellules adjacentes
        right_pos = (ghost_pos[0] + 1, ghost_pos[1])
        left_pos  = (ghost_pos[0] - 1, ghost_pos[1])
        up_pos    = (ghost_pos[0], ghost_pos[1] - 1)
        down_pos  = (ghost_pos[0], ghost_pos[1] + 1)
 
        cell_rect = self.game.get_cell_rect(ghost_pos[0], ghost_pos[1])
        cell_center_x = cell_rect.x + self.game.cell_size // 2
        cell_center_y = cell_rect.y + self.game.cell_size // 2
        
<<<<<<< HEAD
        if self.spawnAnimation:
            # se diriger vers la sortie choisie
            # print("Ghost at", ghost_pos, "moving to sortie", self.chosen_sortie)
            if ghost_pos == self.chosen_sortie:
                # on verifie qu'il soit au centre de la cellule avec une marge pour éviter qu'il se bloque
                center_margin = 10  # marge de tolérance en pixels
                if abs(self.x - cell_center_x) < center_margin and abs(self.y - cell_center_y) < center_margin:
                    self.chosen_sortie = None
                    self.spawnAnimation = False
                    print("Ghost exited ghost house")
            else:
                # choisir la direction la plus courte vers la sortie parmis les cases accessibles
                # on rajoute les cells de la porte
                for door in self.game.ghost_doors:
                    if door[0] in self.game.maze.get("ghostHouse", []):
                        neighbors.append(door[1])
                    else:
                        neighbors.append(door[0])
                min_dist = float('inf')
                best_direction = None
                for cell in neighbors:
                    dist = abs(cell[0] - self.chosen_sortie[0]) + abs(cell[1] - self.chosen_sortie[1])
                    if dist < min_dist:
                        min_dist = dist
                        best_direction = cell
                # définir la direction
                if best_direction:
                    if best_direction[0] > ghost_pos[0]:
                        self.direction = "right"
                    elif best_direction[0] < ghost_pos[0]:
                        self.direction = "left"
                    elif best_direction[1] > ghost_pos[1]:
                        self.direction = "down"
                    elif best_direction[1] < ghost_pos[1]:
                        self.direction = "up"

        else:


            # Récupère l'action de l'agent
            # Quand on peut choisir une nouvelle action
            if self.time_since_last_choice >= self.action_interval :#and cell_rect.contains(self.rect):
                # Choisir l'action de l'agent
                
                state = self.game.get_game_state()
                if self.alive :
                    action = self.agent.getAction(state,False)
                else :
                    action = self.agent.getAction(state, True)
                #print("action:", action, "pos:", self.rect.x, self.rect.y)


                # if action == "UP":    self.direction = "up"
                # elif action == "DOWN":  self.direction = "down"
                # elif action == "LEFT":  self.direction = "left"
                # elif action == "RIGHT": self.direction = "right"
                self.direction = action.lower()
                self.time_since_last_choice = 0.0
=======
        # Récupère l'action de l'agent
        # Quand on peut choisir une nouvelle action
        if self.time_since_last_choice >= self.action_interval :#and cell_rect.contains(self.rect):
            # Choisir l'action de l'agent
            state = self.game.get_game_state()
            action = self.agent.getAction(state)
            print("action:", action, "pos:", self.rect.x, self.rect.y)
            if action == "UP":    self.direction = "up"
            elif action == "DOWN":  self.direction = "down"
            elif action == "LEFT":  self.direction = "left"
            elif action == "RIGHT": self.direction = "right"
          
            self.time_since_last_choice = 0.0
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7


        dx = dy = 0
        margin = WALL_WIDTH

        # Déplacement horizontal : forcer l'alignement vertical au centre
        if self.direction == "right":
            # Centrer le joueur verticalement
            self.y = cell_center_y
            if right_pos in neighbors:
                self.current_animation = self.animations["right"]
                dx += 1
            else:
                # Vérifier si on peut encore avancer dans la cellule actuelle
                if self.rect.right < cell_rect.right - margin:
                    self.current_animation = self.animations["right"]
                    dx += 1
        elif self.direction == "left":
            # Centrer le joueur verticalement
            self.y = cell_center_y
            if left_pos in neighbors:
                self.current_animation = self.animations["left"]
                dx -= 1
            else:
                if self.rect.left > cell_rect.left + margin:
                    self.current_animation = self.animations["left"]
                    dx -= 1
        
        # Déplacement vertical : forcer l'alignement horizontal au centre
        elif self.direction == "up":
            # Centrer le joueur horizontalement
            self.x = cell_center_x
            if up_pos in neighbors:
                self.current_animation = self.animations["up"]
                dy -= 1
            else:
                if self.rect.top > cell_rect.top + margin:
                    self.current_animation = self.animations["up"]
                    dy -= 1
        elif self.direction == "down":
            # Centrer le joueur horizontalement
            self.x = cell_center_x
            if down_pos in neighbors:
                self.current_animation = self.animations["down"]
                dy += 1
            else:
                if self.rect.bottom < cell_rect.bottom - margin:
                    self.current_animation = self.animations["down"]
                    dy += 1
        
        # aimant à centre (corrige complètement le problème)
        
        # Mise à jour de la position
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt
        # Mise à jour du rectangle
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius

        # Mettre à jour l'animation
<<<<<<< HEAD
        #dt_anim = self.game.clock.get_time() / 1000.0
        #self.current_animation.update(dt_anim)

        # Mettre à jour le rectangle
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius
        
        
        # on verifie si collision avec pacman
        pac_pos = self.game.player.get_pos_in_maze()
        ghost_pos = self.get_pos_in_maze()

        x,y = self.game.maze.get("ghostHouse", [])[0]
        ghost_house = (x,y-1)

        if ghost_house == ghost_pos and not self.alive :
            self.activated = False

        if pac_pos == ghost_pos :
            if  self.game.player.powerPellet:
                #self.activated = False
                self.alive = False
                
            else : 
                self.game.alive = False
                self.game.player.die()
                #pygame.quit() #un peu excessif?

 

    def activate(self):
        self.activated = True
        self.spawnAnimation = True
        # sortie = self.game.ghost_doors[0][0]
        pos = self.get_pos_in_maze()
        # on choisit la sortie la plus proche
        min_dist = float('inf')
        chosen_sortie = None
        for door in self.game.ghost_doors:
            if door[0] in self.game.maze.get("ghostHouse", []):
                sortie = door[1]
            else:
                sortie = door[0]
            dist = abs(sortie[0] - pos[0]) + abs(sortie[1] - pos[1])
            if dist < min_dist:
                min_dist = dist
                chosen_sortie = sortie
        self.chosen_sortie = chosen_sortie

        # self.x = self.game.grilleRect.x + sortie[0] * self.game.cell_size + self.game.cell_size // 2
        # self.y = self.game.grilleRect.y + sortie[1] * self.game.cell_size + self.game.cell_size // 2
        # self.rect.x = self.x - self.radius
        # self.rect.y = self.y - self.radius
        # dt_anim = self.game.clock.get_time() / 1000.0
        # self.current_animation.update(dt_anim)
=======
        dt_anim = self.game.clock.get_time() / 1000.0
        self.current_animation.update(dt_anim)


    def activate(self):
        self.activated = True
        sortie = self.game.ghost_doors[0][0]
        self.x = self.game.grilleRect.x + sortie[0] * self.game.cell_size + self.game.cell_size // 2
        self.y = self.game.grilleRect.y + sortie[1] * self.game.cell_size + self.game.cell_size // 2
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius
        dt_anim = self.game.clock.get_time() / 1000.0
        self.current_animation.update(dt_anim)
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7



class Player(Entity):
    def __init__(self, game):
        super().__init__(game)
        self.speed = 200  # pixels per second
        self.direction = "down"
<<<<<<< HEAD
        self.powerPellet = False
        self.time_power_pellet = 0.0
        self.duree_power_pellet = 3
        self.color = (0, 255, 255)
        # self.radius = game.cell_size //2
        self.radius = SPRITE_SIZE // 2 
        self.path=[]
=======
        self.status="alive"
        self.color = (0, 255, 255)
        # self.radius = game.cell_size //2
        self.radius = SPRITE_SIZE // 2 

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        # self.animation = Animation(game.frames, fps=10, loop=True)
        anim_right_frames = game.frames[0:3]
        anim_left_frames = [game.frames[2]] + game.frames[14:16]
        anim_up_frames = [game.frames[2]] + game.frames[28:30]
        anim_down_frames = [game.frames[2]] + game.frames[42:44]
        fps = 10
        self.animations = {
            "right": Animation(anim_right_frames, fps=fps, loop=True),
            "left": Animation(anim_left_frames, fps=fps, loop=True),
            "up": Animation(anim_up_frames, fps=fps, loop=True),
            "down": Animation(anim_down_frames, fps=fps, loop=True),
        }
<<<<<<< HEAD
        anim = game.frames[3:15] + [game.frames[15]]*2
        self.dying_animation = Animation(anim, fps=10, loop=False)
        self.in_death_animation = False
=======

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        
        self.current_animation = self.animations[self.direction]
        self.current_animation.reset()
        # print(game.frames)


    def spawn(self):
<<<<<<< HEAD
        # on verifie si l'animation de mort est terminée
        # if self.dying_animation:
        #     return
        self.path=[]
        if self.current_animation == self.dying_animation:
            if not self.current_animation.current_frame == len(self.dying_animation.frames) - 1:
                return
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        self.spawned = True
        spawn_pos = self.game.maze.get("playerSpawn", (1, 1))
        if spawn_pos == (1, 1):
            gh = self.game.maze.get("ghostHouse", [])
            if gh:
                spawn_pos = (gh[0][0], gh[0][1] + 1)
        self.x = self.game.grilleRect.x + spawn_pos[0] * self.game.cell_size + self.game.cell_size // 2
        self.y = self.game.grilleRect.y + spawn_pos[1] * self.game.cell_size + self.game.cell_size // 2
        # radius et rect doivent s'aligner sur la taille calculée par Game
        self.radius = max(2, self.game.player_size // 2)
        self.rect = pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius*2, self.radius*2)

<<<<<<< HEAD
    def die(self):
        print("Player died!")
        self.spawned = False
        self.current_animation = self.dying_animation
        self.current_animation.reset()
        


    def draw(self, screen):
        if not self.spawned and not self.current_animation == self.dying_animation:
=======
    def draw(self, screen):
        if not self.spawned:
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
            return
        dt = self.game.clock.get_time() / 1000.0  # convert to seconds
        # self.current_animation.update(dt)
        self.current_animation.update(dt)
        frame = self.current_animation.get_frame()
        if frame:
            # frame a été redimensionnée à player_size lors de l'initialisation
            screen.blit(frame, (self.x - frame.get_width() // 2, self.y - frame.get_height() // 2))
        else:
            pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)


    def can_go(self, cell_pos):
        player_pos = self.get_pos_in_maze()
        if not cell_pos in self.game.main.maze["adjList"].get(player_pos, []):
            return False
        # on verifie que le joueur est bien aligné avec la cellule
        # si il deborde, on ne peut pas aller dans cette direction
        cell_rect = self.game.get_cell_rect(cell_pos[0], cell_pos[1])
        return cell_rect.contains(self.rect)

    def step(self, dt):
        """
        Calcule la prochaine position du joueur
        ATTENTION: le joueur ne se deplace qu'au centre de la cell en lignes droites
        """
<<<<<<< HEAD
        if not self.spawned:
            return
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        dx = 0
        dy = 0
        player_pos = self.get_pos_in_maze()
        right_pos = (player_pos[0] + 1, player_pos[1])
        left_pos = (player_pos[0] - 1, player_pos[1])
        up_pos = (player_pos[0], player_pos[1] - 1)
        down_pos = (player_pos[0], player_pos[1] + 1)
        neighbors = self.game.maze["adjList"].get(player_pos, [])
        
        cell_rect = self.game.get_cell_rect(player_pos[0], player_pos[1])
        
        # Calculer le centre de la cellule actuelle
        cell_center_x = cell_rect.x + self.game.cell_size // 2
        cell_center_y = cell_rect.y + self.game.cell_size // 2
        
        if cell_rect.contains(self.rect):
            # Le joueur est entièrement dans la cellule, on peut changer de direction
            if self.game.last_direction_pressed == pygame.K_RIGHT and right_pos in neighbors:
                self.direction = "right"
            elif self.game.last_direction_pressed == pygame.K_LEFT and left_pos in neighbors:
                self.direction = "left"
            elif self.game.last_direction_pressed == pygame.K_UP and up_pos in neighbors:
                self.direction = "up"
            elif self.game.last_direction_pressed == pygame.K_DOWN and down_pos in neighbors:
                self.direction = "down"

        margin = WALL_WIDTH  # pixels of tolerance
        
        # Déplacement horizontal : forcer l'alignement vertical au centre
        if self.direction == "right":
            # Centrer le joueur verticalement
            self.y = cell_center_y
            if right_pos in neighbors:
                self.current_animation = self.animations["right"]
                dx += 1
            else:
                # Vérifier si on peut encore avancer dans la cellule actuelle
                if self.rect.right < cell_rect.right - margin:
                    self.current_animation = self.animations["right"]
                    dx += 1
        elif self.direction == "left":
            # Centrer le joueur verticalement
            self.y = cell_center_y
            if left_pos in neighbors:
                self.current_animation = self.animations["left"]
                dx -= 1
            else:
                if self.rect.left > cell_rect.left + margin:
                    self.current_animation = self.animations["left"]
                    dx -= 1
        
        # Déplacement vertical : forcer l'alignement horizontal au centre
        elif self.direction == "up":
            # Centrer le joueur horizontalement
            self.x = cell_center_x
            if up_pos in neighbors:
                self.current_animation = self.animations["up"]
                dy -= 1
            else:
                if self.rect.top > cell_rect.top + margin:
                    self.current_animation = self.animations["up"]
                    dy -= 1
        elif self.direction == "down":
            # Centrer le joueur horizontalement
            self.x = cell_center_x
            if down_pos in neighbors:
                self.current_animation = self.animations["down"]
                dy += 1
            else:
                if self.rect.bottom < cell_rect.bottom - margin:
                    self.current_animation = self.animations["down"]
                    dy += 1
<<<<<<< HEAD
                
        #gère temps super pacman mangeur de ghosts
        if self.time_power_pellet > self.duree_power_pellet :
            self.time_power_pellet = 0
            self.powerPellet = False

        elif self.powerPellet :
            self.time_power_pellet += dt
        

=======
        
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        # Mise à jour de la position
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt
        
        # Mettre à jour le rectangle
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius
        
<<<<<<< HEAD
        
        # on verifie si il peut manger des pellets
        # NOTE: Matrix.get_cell prend (row, col) soit (y, x). player_pos est (x, y).
        cell = self.game.maze_drawer.matrix.get_cell(player_pos[1], player_pos[0])
        if not self.path or player_pos!= self.path[-1]:
            self.path.append(player_pos)
=======
        # on verifie si il peut manger des pellets
        # NOTE: Matrix.get_cell prend (row, col) soit (y, x). player_pos est (x, y).
        cell = self.game.maze_drawer.matrix.get_cell(player_pos[1], player_pos[0])
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        if cell and cell.pellet:
            # pellet_rect peut être None après ramassage
            if cell.pellet_rect:
                # Utiliser une détection par distance centre-à-centre (plus fiable pour cercle vs petit point)
                pellet_cx, pellet_cy = cell.pellet_rect.center
                pellet_radius = 5 if cell.big_pellet else 2
                dx_p = self.x - pellet_cx
                dy_p = self.y - pellet_cy
                if dx_p * dx_p + dy_p * dy_p <= (self.radius + pellet_radius) ** 2:
<<<<<<< HEAD

                    if cell.big_pellet:
                        self.powerPellet = True
                        self.time_power_pellet = 0

                    cell.pellet = False
                    cell.big_pellet = False
                    cell.pellet_rect = None
                    #self.game.score+=10
                    self.game.score.add(10)
                    print(self.game.score)

=======
                    cell.pellet = False
                    cell.big_pellet = False
                    cell.pellet_rect = None
                    self.game.score+=10
        if cell and cell.big_pellet:
            if cell.big_pellet_rect:
                # Utiliser une détection par distance centre-à-centre (plus fiable pour cercle vs petit point)
                big_pellet_cx, big_pellet_cy = cell.big_pellet_rect.center
                big_pellet_radius = 5 if cell.big_pellet else 2
                dx_p = self.x - big_pellet_cx
                dy_p = self.y - big_pellet_cy
                if dx_p * dx_p + dy_p * dy_p <= (self.radius + big_pellet_radius) ** 2:
                    cell.big_pellet = False
                    cell.big_pellet = False
                    cell.big_pellet_rect = None
                    self.game.score+=20
                    self.status="powered"
                    print("powered")
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7


class Game:
    def  __init__(self, main):
<<<<<<< HEAD
        self.grade=None
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        self.main = main
        self.settings = main.settings
        self.screen = main.screen
        self.tailleX = main.tailleX
        self.tailleY = main.tailleY
        margin = 20
        self.reserved_space = 0
        self.grilleRect = None
        self.calculate_cell_size()
        self.text = False
        self.color = False
        self.color2 = True
        self.wall_color = (0, 0, 255)
<<<<<<< HEAD
        self.FONT = pygame.font.SysFont("freesansbold.ttf", 32)
        self.grade= None
        self.buttons = []
        self.create_buttons()


=======

        self.buttons = []
        self.create_buttons()

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        self.keys_pressed = set()
        self.last_direction_pressed = None
        self.dir_key_list = [pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP, pygame.K_DOWN]
        # use the single clock owned by Main to avoid multiple clocks
        self.clock = main.clock

        self.maze = None
        # self.pellets = []
<<<<<<< HEAD
        #self.score = 0
        self.score = objects.Score(self, 20, 20)

        self.alive = True

=======
        self.score = 0
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7

        try:
            sheet = load_image(SPTRITE_SHEET_PATH)
        except Exception as e:
            print("Erreur: impossible de charger", SPTRITE_SHEET_PATH, e)
            pygame.quit()
            exit(1)
            
        # découpe les frames puis les redimensionne pour correspondre à la taille du joueur
        raw_frames = slice_spritesheet(sheet, frame_w=SPRITE_SIZE, frame_h=SPRITE_SIZE, margin=SPRITE_MARGIN, spacing=SPRITE_SPACING)
        # player_size est défini dans calculate_cell_size
        self.frames = [pygame.transform.scale(f, (self.player_size, self.player_size)) for f in raw_frames]

        self.player = Player(self)
<<<<<<< HEAD
        self.entities = [self.player]
        self.maze_drawer = MazeDrawer(self)
        #IA
        self.ghost_agents = [] 
        # self.ghost_doors = [((7,8), (7,9)), ((8,8), (8,9))]
        self.ghost_doors = []

    def setgrade(self,x):
        self.grade=x
        print("grade:" ,self.grade)
        

    def setgrade(self,x):
        self.grade=x
        print("grade:" ,self.grade)
        
        
=======
        #self.entities = [self.player]
        self.maze_drawer = MazeDrawer(self)
        #IA
        self.ghost_agents = [] 
        self.ghost_doors = [((7,8), (7,9)), ((8,8), (8,9))]


>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
    def pos_in_maze(self, x, y):
        maze_x = (x - self.grilleRect.x) // self.cell_size
        maze_y = (y - self.grilleRect.y) // self.cell_size
        return (maze_x, maze_y)

    def get_game_state(self):
        """
<<<<<<< HEAD
        Construit un GameState utilisé par les ghost IA.
=======
        Construit un GameState discret utilisé par les IA.
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        Positions sont des cellules (x,y) = coordonnées dans la grille.
        """
        # pacman cell
        pacman_cell = self.player.get_pos_in_maze()

        # ghost cells (dans l'ordre des Phantom créés dans self.entities)
        ghost_cells = []
        phantoms = []
        for ent in self.entities:
            if isinstance(ent, Phantom):
                ghost_cells.append(ent.get_pos_in_maze())
                phantoms.append(ent)


        # maze adjlist attendu par GameState : dict {(x,y): [ (nx,ny), ...]}
        ghost_house = self.maze.get("ghostHouse", [])
        maze_adj = self.maze.get("adjList", {})

        return GameState(
            pacman_pos=pacman_cell,
            ghost_positions=ghost_cells,
            maze_adjlist=maze_adj,
            score=self.score,
            ghost_house= ghost_house
        )
    
<<<<<<< HEAD
    
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7

    def calculate_cell_size(self):
        available_width = self.settings.SCREEN_WIDTH - self.reserved_space - 2 * 20
        available_height = self.settings.SCREEN_HEIGHT - 2 * 20
        cell_width = available_width // self.tailleX
        cell_height = available_height // self.tailleY
        self.cell_size = min(cell_width, cell_height)
        
        rect_size_width = self.cell_size * self.tailleX
        rect_size_height = self.cell_size * self.tailleY
        
        rect_origin_x = self.screen.get_width() - rect_size_width - 20
        rect_origin_x = rect_origin_x // 2
        rect_origin_y = 20

        self.grilleRect = pygame.Rect(rect_origin_x, rect_origin_y, rect_size_width, rect_size_height)

        self.free_space_x = self.settings.SCREEN_WIDTH - rect_size_width #- 2 * 20
        # taille du joueur en pixels (arrondie)
        self.player_size = max(4, int(self.cell_size * self.settings.PLAYER_SCALE))
<<<<<<< HEAD
    
=======
        
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7

    def create_buttons(self):
        self.buttons = []
        button_width = self.free_space_x / 2 - 40
        button_height = 50
        x = 20
        y = 50
        spacing = 20

        def toggle_text():
            self.text = not self.text

        def toggle_color():
            self.color = not self.color

        def toggle_color2():
            self.color2 = not self.color2
        origine_partie_gauche = self.free_space_x / 2 + self.grilleRect.width
        og = origine_partie_gauche
        self.btn_color = objects.ToggleButton(self.main, og, self.screen.get_height() - 80, 100, 50, 'COLOR', "COLOR", initial_state=False)
        self.buttons.append(self.btn_color)
        self.btn_color2 = objects.ToggleButton(self.main, og + 120, self.screen.get_height() - 80, 100, 50, 'COLOR2', "COLOR2", initial_state=True)
        self.buttons.append(self.btn_color2)
<<<<<<< HEAD
        self.btn =objects.Button(self.main, og , self.screen.get_height() - 150, 50, 50, '1',lambda: self.setgrade(1))
        self.buttons.append(self.btn)
        self.btn =objects.Button(self.main, og+60 , self.screen.get_height() - 150, 50, 50, '2', lambda : self.setgrade(2))
        self.buttons.append(self.btn)
        self.btn =objects.Button(self.main, og+120 , self.screen.get_height() - 150, 50, 50, '3', lambda: self.setgrade(3))
        self.buttons.append(self.btn)
        self.btn =objects.Button(self.main, og+180    , self.screen.get_height() - 150, 50, 50, '4',lambda: self.setgrade(4 ))
        self.buttons.append(self.btn)
        self.btn =objects.Button(self.main, og+240    , self.screen.get_height() - 150, 50, 50, '5',lambda: self.setgrade(5))
        self.buttons.append(self.btn)
        btn_new_maze = objects.Button(self.main, og+ 20, 20, self.free_space_x / 2 - 40, 50, "New Maze", self.main.get_new_maze)
        self.buttons.append(btn_new_maze)
        self.btn =objects.Button(self.main, 20   , self.screen.get_height() - 500, 100, 50, 'home',lambda: print("gohome"))
        self.buttons.append(self.btn)
=======

        btn_new_maze = objects.Button(self.main, og+ 20, 20, self.free_space_x / 2 - 40, 50, "New Maze", self.main.get_new_maze)
        self.buttons.append(btn_new_maze)
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7

    def event_handler(self, event):
        for button in self.buttons:
            button.handle_event(event)
        if event.type == pygame.KEYDOWN:
            self.keys_pressed.add(event.key)
            if event.key in self.dir_key_list:
                self.last_direction_pressed = event.key
        if event.type == pygame.KEYUP:
            if event.key in self.keys_pressed:
                self.keys_pressed.remove(event.key)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            # vérifier si un fantôme a été cliqué
            print("mouse clicked at", mouse_x, mouse_y)
<<<<<<< HEAD
            if self.player.spawned and self.player.rect.collidepoint(mouse_x, mouse_y):
                print("Player clicked!")
                self.player.die()
                return
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
            for entity in self.entities:
                if isinstance(entity, Phantom):
                    if entity.rect.collidepoint(mouse_x, mouse_y):
                        entity.activate()

    def step(self):
        # print("game step")
        dt = self.clock.get_time() / 1000.0  # convert to seconds
        if not self.player.spawned and not self.maze is None:
<<<<<<< HEAD
            # print("spawning player")
            self.player.spawn()
            
=======
            print("spawning player")
            self.player.spawn()
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        state = GameState.from_game(self)
        # if self.player.spawned:
        #     self.player.step(dt)
        for entity in self.entities:
            #if isinstance(entity, Phantom):
                # agent IA → choisit une direction
                #action = entity.agent.getAction(state)
                # appliquer l’action au fantôme
                #entity.apply_action(action, dt)

            #else:
                # player
            entity.step(dt)

    def draw(self):
        # self.draw_maze()
        self.maze_drawer.draw_maze()
        for button in self.buttons:
            button.draw(self.screen)

        for entity in self.entities:
            entity.draw(self.screen)
        # self.player.draw(self.screen)

    def get_cell_coords(self, cellPosX, cellPosY):
        x = self.grilleRect.x + cellPosX * self.cell_size
        y = self.grilleRect.y + cellPosY * self.cell_size
        return (x, y)

    def get_cell_rect(self, cellPosX, cellPosY):
        x = self.grilleRect.x + cellPosX * self.cell_size
        y = self.grilleRect.y + cellPosY * self.cell_size
        return pygame.Rect(x, y, self.cell_size, self.cell_size)

    def update_maze(self):
        self.calculate_cell_size()
        self.maze_drawer.update_maze()
        ghostHouse = self.maze.get("ghostHouse", [])
<<<<<<< HEAD
        self.ghost_doors = self.maze.get("ghostDoors", [])
        ghost_colors = ["red", "pink", "blue", "orange"]
        # ghost_doors = self.maze.get("doors", [])
        i = 0
=======
        ghost_colors = ["red", "pink", "blue", "orange"]
        # ghost_doors = self.maze.get("doors", [])
        i = 0
        self.entities = [self.player]

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        if ghostHouse:
            for i, pos in enumerate(ghostHouse):
                if i >= len(ghost_colors):
                    break
<<<<<<< HEAD
                # print("Ghost house cell at", pos)
=======
                print("Ghost house cell at", pos)
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
                x = self.grilleRect.x + pos[0] * self.cell_size + self.cell_size // 2
                y = self.grilleRect.y + pos[1] * self.cell_size + self.cell_size // 2
                phantom = Phantom(self, color=ghost_colors[i], x=x, y=y)
                # IA create a corresponding ghost agent (index starts at 1)
                phantom.agent.index = i + 1
                self.entities.append(phantom)
                self.ghost_agents.append(phantom.agent)
                i += 1

        for entity in self.entities:
            entity.spawn()
<<<<<<< HEAD
        
        
=======
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7

class Main:    
    """
    Classe principale du jeu.
    """
    def __init__(self, request_maze_func, tailleX=20, tailleY=20):
        self.request_maze_func = request_maze_func
        self.tailleX = tailleX
        self.tailleY = tailleY
        pygame.init()
        self.settings = Settings()
<<<<<<< HEAD
        self.screen = pygame.display.set_mode((self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT))#, pygame.RESIZABLE)
=======
        self.screen = pygame.display.set_mode((self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT), pygame.RESIZABLE)
>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
        pygame.display.set_caption("TER_S1_H")
        self.clock = pygame.time.Clock()
        self.objects = []
        self.currentMenu = None

        self.game = Game(self)
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.request_in_progress = False

        self.loadingMessage = "Loading maze"
        self.loadingMessageStep = 0


    def event_handler(self, event):
        if event.type == pygame.QUIT:
            print("Quitting game...")
            self.run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                print("Escape pressed, quitting game...")
                self.run = False
            if event.key == pygame.K_SPACE:
                self.get_new_maze()
        
        for obj in self.objects:
            obj.handle_event(event)
        
        if self.currentMenu:
            self.currentMenu.handle_event(event)
        else:
            self.game.event_handler(event)

        if event.type == pygame.VIDEORESIZE:
            # debug: log l'événement et la taille avant/après
            print(f"VIDEORESIZE event: w={event.w}, h={event.h}")
            self.settings.update_screen_size(event.w, event.h)
            # recréer la surface en mode résizable (garder le flag)
            self.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            self.game.calculate_cell_size()
            # self.screen = pygame.display.set_mode((, pygame.RESIZABLE)
            print("Après set_mode, screen.get_size() =", self.screen.get_size())

        # gestion des événements retour de la requête
        if event.type == MAZE_READY:
            # self.maze = event.maze
            self.game.maze = event.maze
            self.game.update_maze()
            self.request_in_progress = False
            print("Maze reçu et assigné.")
        if event.type == MAZE_ERROR:
            print("Erreur lors de la génération du labyrinthe :", event.error)
            self.request_in_progress = False

        # self.btn_generer.handle_event(event)
        # self.toggle_btn_color.handle_event(event)
        # self.toggle_btn_pos.handle_event(event)
        # self.input_box_X.handle_event(event)
        # self.input_box_Y.handle_event(event)
        # self.btn_save.handle_event(event)
        # self.toggle_btn_color2.handle_event(event)

    def start_maze_request(self):
        """Démarrer la requête si aucune requête n'est en cours."""
        if self.request_in_progress:
            return
        self.request_in_progress = True
        # soumet la tâche au ThreadPoolExecutor (non bloquant)
        self.executor.submit(self._maze_request_worker, self.tailleX, self.tailleY)
    async def new_maze(self):
        print("Generating new maze...")
        self.maze = self.request_maze_func(self.tailleX, self.tailleY)
        if not self.maze:
            print("Error generating new maze.")

    def _maze_request_worker(self, width, height):
        """Travailleur exécuté dans un thread séparé : appelle la fonction de request puis poste un event."""
        try:
            result = self.request_maze_func(width, height)
            # si la fonction retourne un coroutine, l'exécuter ici (dans le thread)
            if inspect.iscoroutine(result):
                result = _asyncio_internal.run(result)
            # poster l'événement Pygame avec le labyrinthe
            pygame.event.post(pygame.event.Event(MAZE_READY, {"maze": result}))
        except Exception as e:
            pygame.event.post(pygame.event.Event(MAZE_ERROR, {"error": str(e)}))
        finally:
            # remettre le flag à False (sécurisé même depuis le thread)
            try:
                self.request_in_progress = False
            except Exception:
                pass

    def get_new_maze(self):
        # remplace l'ancien comportement bloquant : lance en background
        self.start_maze_request()


    def draw(self):
        if self.currentMenu:
            self.currentMenu.draw(self.screen)
        elif self.game.maze:
            self.game.draw()
        else:
            if self.request_in_progress:
                message = self.loadingMessage + '.' * self.loadingMessageStep
                txt = self.settings.FONT.render(message, True, (255,255,255))
                self.screen.blit(txt, (20, 20))

    def step(self):
        if self.currentMenu:
            return
        if self.game.maze:
            self.game.step()
        else:
            if self.request_in_progress and self.clock.tick() % 50 == 0:
                self.loadingMessageStep = (self.loadingMessageStep + 1) % 4
        

    def switch_to_game(self):
        self.currentMenu = None

    def main_loop(self):
        self.run = True
        self.get_new_maze()
        # self.currentMenu = MainMenu(self, self.switch_to_game)
        while self.run:
            # tick first so clock.get_time() returns a proper delta inside draw/step
            self.clock.tick(60)

            for event in pygame.event.get():
                if self.currentMenu:
                    self.currentMenu.handle_event(event)
                self.event_handler(event)
            
            self.screen.fill(self.settings.BACKGROUND_COLOR)
<<<<<<< HEAD
            self.game.score.draw(self.screen)
=======

>>>>>>> c4ac603b2204b58201373bd03a45261bdce40cf7
            self.draw()
            self.step()

            pygame.display.flip()
        
        pygame.quit()


if __name__ == "__main__":
    from src.api import maze_generator
    def temp_func(tailleX, tailleY):
        return maze_generator.create_pacman_maze(tailleX, tailleY)
    main = Main(temp_func, tailleX=16, tailleY=17).main_loop()
    # main = Main(temp_func, tailleX=5, tailleY=7).main_loop()
    # import main
    # main.main()
import pygame
<<<<<<< HEAD
import time 
import heapq


def pacman_move(maze,environment,dircetion):
        pacman=environment["Pacman"]
        if pacman["status"]=="dead":
                return
        if pacman["status"]=="powered":
            if  pacman["power_timer"] ==5:
                 pacman["status"]="alive"
            else:
                pacman["power_timer"]+=1
        if len(environment["Pac-dots"])==0 and len (environment["Powerpellets"])==0:
            return
        pac_man_pos= pacman["position"]
        x,y=pac_man_pos
        if dircetion=="UP":
            new_pos= (x,y-1)
        elif dircetion=="DOWN":
            new_pos= (x,y+1)   
        elif dircetion=="LEFT":
            new_pos= (x-1,y)
        elif dircetion=="RIGHT":
            new_pos= (x+1,y)
        if new_pos in maze["adjList"][pac_man_pos]and not( new_pos in maze["ghostHouse"]):
            environment["Pacman"]["position"]=new_pos  
        pacman_pos=environment["Pacman"]["position"]
        if pacman_pos in environment["Pac-dots"]:
                     environment["score"]+=10
                     environment["Pac-dots"].remove(pacman_pos)
        if pacman_pos in  environment["Powerpellets"]:
                      environment["score"]+=50
                      environment["Powerpellets"].remove(pacman_pos)
                      environment["Pacman"]["status"]="powered"
                      environment["Pacman"]["power_timer"]=0
        pos_ghosts=[ghost["position"] for ghost in   environment["Ghosts"] if ghost["status"]=="alive"]
        if pacman_pos in pos_ghosts:
                if   environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in   environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                          environment["Pacman"]["status"]="dead"
                          print("looser")
                          print("score: ",environment["score"])
        if len(environment["Pac-dots"])==0 and len (environment["Powerpellets"])==0:
                print("winner")
                print("score: ",environment["score"])



def dijkstra(graph, start, end):
    dist = {node: float('inf') for node in graph}
    prev = {node: None for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        current_dist, u = heapq.heappop(heap)
        if current_dist > dist[u]:
            continue  
        for v in graph[u]:
            new_dist = dist[u] + 1  
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))
    if dist[end] == float('inf'):
        return None  
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = prev[node]
    return list(reversed(path))


            
  


def ghost_move1(maze,environment,ghost):
    if environment["Pacman"]["status"]=="dead":
        return
    goal=environment["Pacman"]["position"]
    current_pos=ghost["position"]
    graph=maze["adjList"]
    path=dijkstra(maze["adjList"],current_pos,goal)
    next_step=path[1]
    ghost["position"]=next_step
    pacman_pos=   environment["Pacman"]["position"]
    pos_ghosts=[ghost["position"] for ghost in    environment["Ghosts"] if ghost["status"]=="alive"]
    if pacman_pos in pos_ghosts:
                if    environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in    environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                            print("looser")
                            print("score:", environment["score"])
                            environment["Pacman"]["status"]="dead"
  
def manathan(graph,start,end):
    xstart,ystart=start
    xend,yend=end
    if xend>xstart and( xstart+1, ystart) in graph:
        new_pos=( xstart+1, ystart)
    elif xend<xstart and( xstart-1, ystart) in graph:
        new_pos=( xstart-1, ystart)
    elif yend<ystart and( xstart, ystart-1) in graph:
        new_pos=(  xstart, ystart-1)
    elif yend>ystart and( xstart, ystart+1) in graph:
        new_pos=(  xstart, ystart+1)
    elif  (xstart+1, ystart )in graph:
        new_pos=( xstart+1, ystart)
    elif( xstart-1, ystart) in graph:
        new_pos=( xstart-1, ystart)
    elif( xstart, ystart-1) in graph:
        new_pos=(  xstart, ystart-1)
    elif ( xstart, ystart+1) in graph:
        new_pos=(  xstart, ystart+1)
    return new_pos
    
    
def ghost_move2(maze,environment,ghost):
    if environment["Pacman"]["status"]=="dead":
        return
    goal=environment["Pacman"]["position"]
    current_pos=ghost["position"]
    graph=maze["adjList"]
    next_step=manathan(graph,current_pos,goal)
    ghost["position"]=next_step
    pacman_pos=   environment["Pacman"]["position"]
    pos_ghosts=[ghost["position"] for ghost in    environment["Ghosts"] if ghost["status"]=="alive"]
    if pacman_pos in pos_ghosts:
                if    environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in    environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                            print("looser")
                            print("score:", environment["score"])
                            environment["Pacman"]["status"]="dead"
                            
                            
def free_ghost(ghost,maze,environment):
    house_height= maze["houseHeight"]
    height=maze["height"]
    width=maze["width"]
    goal=width//2,height//2-house_height//2-1
    current_pos=ghost["position"]
    graph=maze["adjList"]
    path=dijkstra(graph,current_pos,goal)
    next_step=path[1]
    ghost["position"]=next_step
    if next_step==goal:
        ghost["status"]="alive"
        pacman_pos=environment["Pacman"]["position"]
        if pacman_pos ==next_step:
                if    environment["Pacman"]["status"]=="powered":
                    environment["score"]+=200
                    for ghost in    environment["Ghosts"]:
                            if ghost["position"]==pacman_pos:
                                ghost["status"]="eaten"
                                print("miam")
                else:
                            print("looser")
                            print("score:", environment["score"])
                            environment["Pacman"]["status"]="dead"
        
    
def game(maze,environment,direction):
        pacman_move(maze,environment,direction)
        alive_ghosts=[ ghost for ghost  in  environment["Ghosts"] if ghost["status"]=="alive"]  
        home_ghosts=[ ghost for ghost  in  environment["Ghosts"] if ghost["status"]=="home"]  
        for ghost in alive_ghosts:
            if ghost["id"]%2==0:
                ghost_move1(maze,environment,ghost) 
            else:
                ghost_move2(maze,environment,ghost) 
        if len(home_ghosts)==0:
            close_door(maze)
        else:
            free_ghost(home_ghosts[0],maze,environment)
                
def open_door(maze):
    ghost_house=maze["ghostHouse"]
    if not ghost_house:
        return
    house_height= maze["houseHeight"]
    height=maze["height"]
    width=maze["width"]
    door= width//2,height//2-house_height//2
    exit= width//2,height//2-house_height//2-1
    listeAdj=maze["adjList"]
    listeAdj.setdefault(door, []).append(exit) #si cella deja dans le dico maze on ajoute a la liste qui lui est asociee cellb sinon on la cree 
    listeAdj.setdefault(exit, []).append(door) #si cellb deja dans le dico maze on ajoute a la liste qui lui est asociee cella sinon on la cree 
        
def close_door(maze):
    ghost_house=maze["ghostHouse"]
    if not ghost_house:
        return
    house_height= maze["houseHeight"]
    height=maze["height"]
    width=maze["width"]
    door= width//2,height//2-house_height//2
    exit= width//2,height//2-house_height//2-1
    listeAdj=maze["adjList"]
    if  door in listeAdj[exit]:
        listeAdj[door].remove(exit) #on supprime l arrete entre cella et cellb
        listeAdj[exit].remove(door) #on supprime l arrete entre cellb et cella

    



    
    
        
        
        

        
        
        
        
   
    
    
        

        
=======
from concurrent.futures import ThreadPoolExecutor
import inspect
import _asyncio as _asyncio_internal
import os
import json
from .agents.utils import manhattanDistance, a_star_next_move,a_star
from .agents.gameState import GameState
import random
from .request import request_recorded_session, request_replay_session, request_rate_maze
from .agents.baseAgent import BlinkyAgent, PinkyAgent, InkyAgent, ClydeAgent, PacmanAgent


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
MAZE_LIST_READY = pygame.USEREVENT + 3
MAZE_BY_RATING_READY = pygame.USEREVENT + 4
MAZE_RECORDING_DONE = pygame.USEREVENT + 5
MAZE_RECORDING_ERROR = pygame.USEREVENT + 6
MAZE_REPLAY_FETCH_DONE = pygame.USEREVENT + 7
MAZE_REPLAY_FETCH_ERROR = pygame.USEREVENT + 8
MAZE_RATING_DONE = pygame.USEREVENT + 9
MAZE_RATING_ERROR = pygame.USEREVENT + 10


SPRITE_SIZE = 28 #33?
ENTIY_SIZE = 25
ENTIY_SIZE = 25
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
        self.spawnAnimation = False
        self.chosen_sortie = None
        self.path=[]
        self.speed = 100  # pixels per second
        self.direction = "up"
        self.x = x
        self.y = y
        self.radius = self.game.cell_size //2
        self.current_action = None
        self.time_since_last_choice = 0.0
        self.action_interval = 0.3
        self.alive = True
        self.time_bf_start = 0.0
        # pink orange red blue

        fps = 10
        if color == "red":
            self.agent = BlinkyAgent(self)
            anim = [game.frames[56:58], game.frames[58:60], game.frames[60:62], game.frames[62:64]]
            self.waiting_time = 3.0
        elif color == "pink":
            self.agent = PinkyAgent(self)
            anim = [game.frames[70:72], game.frames[72:74], game.frames[74:76], game.frames[76:78]]
            self.waiting_time = 5.0
        elif color == "blue":
            self.agent = InkyAgent(self)
            anim = [game.frames[84:86], game.frames[86:88], game.frames[88:90], game.frames[90:92]]
            self.waiting_time = 10.0
        else:  # orange
            self.agent = ClydeAgent(self)
            anim = [game.frames[98:100], game.frames[100:102], game.frames[102:104], game.frames[104:106]]
            self.waiting_time = 1.0
        
        self.animationsPrincipales = {
                "right": Animation(anim[0], fps=fps, loop=True),
                "left": Animation(anim[1], fps=fps, loop=True),
                "up": Animation(anim[2], fps=fps, loop=True),
                "down": Animation(anim[3], fps=fps, loop=True),
            }

        anim = game.frames[64:66]
        self.danger =  {
                "right": Animation(anim, fps=fps, loop=True),
                "left": Animation(anim, fps=fps, loop=True),
                "up": Animation(anim, fps=fps, loop=True),
                "down": Animation(anim, fps=fps, loop=True),
            }
        

        anim = [game.frames[78:79], game.frames[79:80], game.frames[80:81], game.frames[81:82]]
        self.going_home = {
                "right": Animation(anim[0], fps=fps, loop=True),
                "left": Animation(anim[1], fps=fps, loop=True),
                "up": Animation(anim[2], fps=fps, loop=True),
                "down": Animation(anim[3], fps=fps, loop=True),
            }
        
        self.going_home_animation = False

        self.animations=self.animationsPrincipales
        self.current_animation = self.animations[self.direction]

        self.current_animation.reset()
        self.rect = pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius*2, self.radius*2)

    def draw(self, screen):
        if not self.spawned:
            return
        dt = self.game.clock.get_time() / 1000.0  # convert to seconds
        self.current_animation.update(dt)
        frame = self.current_animation.get_frame()
        if frame :
            # frame a été redimensionnée à player_size lors de l'initialisation
            screen.blit(frame, (self.x - frame.get_width() // 2, self.y - frame.get_height() // 2))
            
        #pygame.draw.rect(screen, (255,0,0), self.rect, 2)
    
  

    def step(self, dt):
      
        """
        Calcule la prochaine position du fantôme.
        Aligné sur la cellule, mouvement similaire au joueur.
        """
        #if self.activated:
        #    return
       
        if self.time_bf_start < self.waiting_time :
            self.time_bf_start += dt
            return
        
        if not self.activated :
            self.activate()
        

        # avancer le timer
        self.time_since_last_choice += dt

        ghost_pos = self.get_pos_in_maze()
        neighbors = self.game.maze["adjList"].get(ghost_pos, [])
        neighbors = list(neighbors)
        # Positions des cellules adjacentes
        right_pos = (ghost_pos[0] + 1, ghost_pos[1])
        left_pos  = (ghost_pos[0] - 1, ghost_pos[1])
        up_pos    = (ghost_pos[0], ghost_pos[1] - 1)
        down_pos  = (ghost_pos[0], ghost_pos[1] + 1)
 
        cell_rect = self.game.get_cell_rect(ghost_pos[0], ghost_pos[1])
        cell_center_x = cell_rect.x + self.game.cell_size // 2
        cell_center_y = cell_rect.y + self.game.cell_size // 2
        
        

        if self.spawnAnimation:
            # se diriger vers la sortie choisie
            # print("Ghost at", ghost_pos, "moving to sortie", self.chosen_sortie)
            if ghost_pos == self.chosen_sortie:
                # on verifie qu'il soit au centre de la cellule avec une marge pour éviter qu'il se bloque
                center_margin = 10  # marge de tolérance en pixels
                if abs(self.x - cell_center_x) < center_margin and abs(self.y - cell_center_y) < center_margin:
                    self.chosen_sortie = None
                    self.spawnAnimation = False
                    #print("Ghost exited ghost house")
            else:
                assert self.chosen_sortie is not None, "chosen_sortie should not be None during spawnAnimation"
                # choisir la direction la plus courte vers la sortie parmis les cases accessibles
                # on rajoute les cells de la porte
                assert self.chosen_sortie is not None, "chosen_sortie is None during spawnAnimation"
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

            if self.going_home_animation :
                self.animations = self.going_home

            # Récupère l'action de l'agent
            # Quand on peut choisir une nouvelle action
            if self.time_since_last_choice >= self.action_interval :#and cell_rect.contains(self.rect):
                # Choisir l'action de l'agent
                state = self.game.get_game_state()
                if self.going_home_animation and self.get_pos_in_maze() in self.game.maze.get("ghostHouse", []):
                    action=self.direction.upper()
                elif self.alive :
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


        dx = dy = 0
        margin = WALL_WIDTH
        
        # Déplacement horizontal : forcer l'alignement vertical au centre
        if self.direction == "right":
            # Centrer le joueur verticalement
            self.y = cell_center_y
            if right_pos in neighbors or self.going_home_animation:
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
            if left_pos in neighbors or self.going_home_animation:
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
            if up_pos in neighbors or self.going_home_animation:
                self.current_animation = self.animations["up"]
                dy -= 1
            else:
                if self.rect.top > cell_rect.top + margin:
                    self.current_animation = self.animations["up"]
                    dy -= 1
        elif self.direction == "down":
            # Centrer le joueur horizontalement
            self.x = cell_center_x
            if down_pos in neighbors or self.going_home_animation:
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
        #dt_anim = self.game.clock.get_time() / 1000.0
        #self.current_animation.update(dt_anim)

        # Mettre à jour le rectangle
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius
        
        
        # on verifie si collision avec pacman
       
        ghost_pos = self.get_pos_in_maze()

        ghost_house = self.game.maze.get("ghostHouse", [])

        if self.going_home_animation and not self.alive:
            for (cx, cy) in ghost_house:
                cell_rect = self.game.get_cell_rect(cx, cy)
                if cell_rect.contains(self.rect):
                    self.going_home_animation = False
                    self.animations = self.animationsPrincipales
                    self.current_animation = self.animations[self.direction]
                    self.activated = False
                    self.spawnAnimation = False
                    self.alive = True
                    self.time_bf_start = 0.0
                    break


                


        if  self.game.player.powerPellet and not(self.going_home_animation):
            self.animations = self.danger
        elif not(self.going_home_animation):
            self.animations = self.animationsPrincipales
        pac_pos = self.game.player.get_pos_in_maze()
        if pac_pos == ghost_pos :
            if  self.game.player.powerPellet and self.alive:
                #self.activated = False
                self.game.score.add(200)
                self.alive = False
                self.going_home_animation = True
                
                
            elif self.alive : 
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
        assert self.game.ghost_doors is not None, "ghost_doors is None during activate"
        assert self.game.ghost_doors != [], "ghost_doors is empty during activate"
        assert self.game.ghost_doors, "No ghost doors defined in the game."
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



class Player(Entity):
    def __init__(self, game):
        super().__init__(game)
        self.speed = 200  # pixels per second
        self.direction = "down"
        self.size=1
        self.powerPellet = False
        self.time_power_pellet = 0.0
        self.duree_power_pellet = 5
        self.color = (0, 255, 255)
        # self.radius = game.cell_size //2
        self.radius = SPRITE_SIZE // 2 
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
        anim = game.frames[3:14]
        self.dying_animation = Animation(anim, fps=10, loop=False)
        self.in_death_animation = False
        
        self.current_animation = self.animations[self.direction]
        self.current_animation.reset()
        self.list_move = []
        self.last_move = None
        self.elapsed_time = 0.0  # secondes depuis le début du jeu

  

        # print(game.frames)


    def spawn(self):
        # on verifie si l'animation de mort est terminée
        # if self.dying_animation:
        #     return
        
        if self.current_animation == self.dying_animation:
            if not self.current_animation.current_frame == len(self.dying_animation.frames) - 1:
                return
        self.direction="down"
        self.current_animation = self.animations[self.direction]
        self.current_animation.reset()
        
        self.powerPellet=0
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

    def die(self):
        #print("Player died!")
        if not self.spawned:
            return
        if self.current_animation == self.dying_animation:
            return
        self.spawned = False
        self.current_animation = self.dying_animation
        self.current_animation.reset()
        self.game.game_over=True
        


    def draw(self, screen):
        if not self.spawned and not self.current_animation == self.dying_animation:
            return
        if self.game.game_over and self.current_animation.finished:
            return
        dt = self.game.clock.get_time() / 1000.0  # convert to seconds
        # self.current_animation.update(dt)
        self.current_animation.update(dt)
        frame = self.current_animation.get_frame()
        if frame:
            if self.powerPellet :
                size = int(self.game.player_size *self.size)

                frame = pygame.transform.scale(frame, (size, size))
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
        if not self.spawned:
            return
        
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
            
            if self.game.maze.get("wrapCell1") and self.game.maze.get("wrapCell2"):
                wrap1 = self.game.maze["wrapCell1"]
                wrap2 = self.game.maze["wrapCell2"]
                if player_pos == wrap1 and self.direction == "left":
                    self.x = self.game.grilleRect.x + (wrap2[0] * self.game.cell_size) + self.game.cell_size // 2
                    self.rect.x = self.x - self.radius
                    player_pos = self.get_pos_in_maze()
                elif player_pos == wrap2 and self.direction == "right":
                    self.x = self.game.grilleRect.x + (wrap1[0] * self.game.cell_size) + self.game.cell_size // 2
                    self.rect.x = self.x - self.radius
                    player_pos = self.get_pos_in_maze()

            if self.game.record :
                print(self.list_move)
                if len(self.list_move) < 1 :
                    self.direction = "up"
                if self.list_move[0][1] < self.elapsed_time:
                    self.list_move.pop(0)
                self.direction = self.list_move[0][0] # acces au premier element aprés un pop --> peut poser pb
                self.elapsed_time += dt


            else : 
                if self.game.last_direction_pressed == pygame.K_RIGHT and right_pos in neighbors:
                    self.direction = "right"
                elif self.game.last_direction_pressed == pygame.K_LEFT and left_pos in neighbors:
                    self.direction = "left"
                elif self.game.last_direction_pressed == pygame.K_UP and up_pos in neighbors:
                    self.direction = "up"
                elif self.game.last_direction_pressed == pygame.K_DOWN and down_pos in neighbors:
                    self.direction = "down"

        margin = WALL_WIDTH  # pixels of tolerance
        
        if self.game.player_ai:
            
            state = self.game.get_game_state()
            self.agent = PacmanAgent(self)
            target=None
            """
            if self.powerPellet:

                min=float("inf")
                ghosts=[]
                for ent in self.game.entities:
                    if isinstance(ent, Phantom) and ent.spawned and ent.alive:
                        ghosts.append(ent)
            if self.powerPellet:
                min=float("inf")
                
                for ghost in ghosts:
                    ghost_pos = ghost.get_pos_in_maze()
                    dist = manhattanDistance(player_pos[0],player_pos[1], ghost_pos[0],ghost_pos[1])
                    if dist < min :
                        min = dist
                        target = ghost_pos
            else:
                powerpellets_cells=[]
                lefttop = self.game.maze_drawer.matrix.get_cell(0, 0)
                righttop= self.game.maze_drawer.matrix.get_cell(0, self.game.maze_drawer.matrix.cols -1)
                leftbottom = self.game.maze_drawer.matrix.get_cell(self.game.maze_drawer.matrix.rows -1, 0)
                rightbottom= self.game.maze_drawer.matrix.get_cell(self.game.maze_drawer.matrix.rows -1, self.game.maze_drawer.matrix.cols -1)
                corners = [lefttop, righttop, leftbottom, rightbottom]
                min=float("inf")
                for cell in corners:
                    if cell and cell.big_pellet:
                        powerpellets_cells.append(cell)
                   
                for powerpellet in powerpellets_cells:
                    pellet_pos = (powerpellet.posX, powerpellet.posY)
                    dist = manhattanDistance(player_pos[0],player_pos[1], pellet_pos[0],pellet_pos[1])
                    if dist < min :
                        min=dist
                        target = pellet_pos
            
            if target:
                    
                    move=a_star_next_move(self.game.maze["adjList"], player_pos, target, manhattanDistance)
                    if move:
                        self.direction = move.lower()
            
            else    :
                self.direction="right"
            """
            if self.powerPellet:
                action = self.agent.getAction(state,True)
            else :
                action = self.agent.getAction(state,False)
            if action is None :
                action = "right"
            self.direction = action.lower()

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

        

        #gère temps super pacman mangeur de ghosts
        if self.time_power_pellet > self.duree_power_pellet :
            self.time_power_pellet = 0
            self.powerPellet =0

        elif self.powerPellet :
            self.time_power_pellet += dt
        

        # Mise à jour de la position
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt
        
        # Mettre à jour le rectangle
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius
        
        if not self.game.record :
            self.enregistrer(dt)

        # on verifie si il peut manger des pellets
        # NOTE: Matrix.get_cell prend (row, col) soit (y, x). player_pos est (x, y).
        cell = self.game.maze_drawer.matrix.get_cell(player_pos[1], player_pos[0])
        if cell and cell.pellet:
            # pellet_rect peut être None après ramassage
            if cell.pellet_rect:
                # Utiliser une détection par distance centre-à-centre (plus fiable pour cercle vs petit point)
                pellet_cx, pellet_cy = cell.pellet_rect.center
                pellet_radius = 5 if cell.big_pellet else 2
                dx_p = self.x - pellet_cx
                dy_p = self.y - pellet_cy
                if dx_p * dx_p + dy_p * dy_p <= (self.radius + pellet_radius) ** 2:

                    if cell.big_pellet:
                        self.powerPellet +=1
                        self.time_power_pellet = 0
                        if self.powerPellet >= 2 :
                            self.size=1.6
                        elif self.powerPellet>=1:
                            self.size=1.3

                    cell.pellet = False
                    cell.matrix.nb_pellets -= 1
                    cell.big_pellet = False
                    cell.pellet_rect = None
                    #self.game.score+=10
                    self.game.score.add(10)
                    #self.game.score+=10
                    #self.game.score.add(10)
                    #print(self.game.score)

    def enregistrer(self, dt) :
        self.elapsed_time += dt
        if self.direction != self.last_move :
            self.list_move.append((self.direction,self.elapsed_time))
            self.last_move = self.direction
            # print(self.list_move)
   
    
        

class Game:
    def  __init__(self, main):
        self.game_over=False
        self.main = main
        self.timer=0
        self.settings = main.settings
        self.screen = main.screen
        self.tailleX = main.tailleX
        self.tailleY = main.tailleY
        margin = 20
        self.grade=None
        self.reserved_space = 0
        self.grilleRect = None
        self.calculate_cell_size()
        self.text = False
        self.color = False
        self.color2 = True
        self.player_ai = False
        self.wall_color = (0, 0, 255)
        self.FONT = pygame.font.SysFont("freesansbold.ttf", 32)
        self.FONT = pygame.font.SysFont("freesansbold.ttf", 32)
        
        self.buttons = []
        self.create_buttons()


        self.keys_pressed = set()
        self.last_direction_pressed = None
        self.dir_key_list = [pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP, pygame.K_DOWN]
        # use the single clock owned by Main to avoid multiple clocks
        self.clock = main.clock
        self.maze = None
        # self.pellets = []
        #self.score = 0
        #self.score = objects.Score(self, 20, 20)

        self.score = objects.Score(self, 20, 20)

        self.alive = True
        self.last_sortie = 0

        self.record = False
        self.request_in_progress = False

        try:
            sheet = load_image(SPTRITE_SHEET_PATH)
            gameover_image = pygame.image.load("src/client/assets/game_over.png").convert_alpha()
            width= gameover_image.get_width()*2
            height= gameover_image.get_height()*2
            
            self.gameover_image = pygame.transform.scale( gameover_image, (width, height))
        except Exception as e:
            #print("Erreur: impossible de charger", SPTRITE_SHEET_PATH, e)
            pygame.quit()
            exit(1)
            
        # découpe les frames puis les redimensionne pour correspondre à la taille du joueur
        raw_frames = slice_spritesheet(sheet, frame_w=SPRITE_SIZE, frame_h=SPRITE_SIZE, margin=SPRITE_MARGIN, spacing=SPRITE_SPACING)
        # player_size est défini dans calculate_cell_size
        self.frames = [pygame.transform.scale(f, (self.player_size, self.player_size)) for f in raw_frames]

        self.player = Player(self)
        self.entities = [self.player]
        self.player.powerPellet=False
        
        self.maze_drawer = MazeDrawer(self)
        #IA
        self.ghost_agents = [] 
        # # self.ghost_doors = [((7,8), (7,9)), ((8,8), (8,9))]
        self.ghost_doors = []
        self.ghost_doors = []


    def setgrade(self,x):
        if self.main.request_in_progress:
            return
        if self.grade==x:
            return
        self.grade=x
        self.main.start_rate_request(self.maze.get("ident"),x)

    def save_moves(self, filename="mouvements.json"):
        
        maze_id = self.maze.get("ident")
        print(maze_id)
        if maze_id is None:
            print("none")
            return
        # Sauvegarder la liste dans un fichier JSON
        # request_recorded_session(maze_id, self.player.list_move)
        self.main.start_recording_request(maze_id, self.player.list_move)
        

    def replay_partie(self, filename="mouvements.json"):
        # Charger la liste des mouvements depuis le fichier JSON
        # try:
        #     with open(filename, "r") as f:
        #         mouvements = json.load(f)
        #     print(f"Mouvements chargés depuis {filename} : {mouvements}")
        #     self.player.list_move = mouvements
        #     self.record = True
        # except FileNotFoundError:
        #     print(f"Le fichier {filename} n'existe pas.")
        # except json.JSONDecodeError:
        #     print(f"Erreur : le fichier {filename} n'est pas un JSON valide.")
        maze_id = self.maze.get("ident")
        if maze_id is None:
            return
        self.main.start_replay_request(maze_id)



    def pos_in_maze(self, x, y):
        maze_x = (x - self.grilleRect.x) // self.cell_size
        maze_y = (y - self.grilleRect.y) // self.cell_size
        return (maze_x, maze_y)

    def get_game_state(self):
        """
        Construit un GameState utilisé par les ghost IA.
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
        tailleX = self.tailleX 
        tailleY = self.tailleY 

        return GameState(
            pacman_pos=pacman_cell,
            ghost_positions=ghost_cells,
            maze_adjlist=maze_adj,
            score=self.score,
            ghost_house= ghost_house,
            tailleX = tailleX,
            tailleY = tailleY
        )
    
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
        self.btn_player_ai = objects.ToggleButton(self.main, og, self.screen.get_height() - 250, 100, 50, 'AI', "player", initial_state=False)
        self.buttons.append(self.btn_player_ai)
        self.btn_color2 = objects.ToggleButton(self.main, og + 150, self.screen.get_height() - 80, 100, 50, 'COLOR2', "COLOR2", initial_state=True)
        self.buttons.append(self.btn_color2)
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
        btn_new_game= objects.Button(self.main, og+ 20, 80, self.free_space_x / 2 - 40, 50, "New Game", self.update_maze)
        self.buttons.append(btn_new_game)
        # btn_record = objects.Button(self.main, og+ 20, 180, self.free_space_x / 2 - 40, 50, "Record play", self.save_moves)
        self.btn =objects.Button(self.main, 20   , self.screen.get_height() - 500, 100, 50, 'home',lambda: self.main.return_to_main_menu())
        self.buttons.append(self.btn)
        btn_record = objects.Button(self.main, og+ 20, 200, self.free_space_x / 2 - 40, 50, "Record play", self.save_moves)
        self.buttons.append(btn_record)
        btn_replay = objects.Button(self.main, og+ 20, 260, self.free_space_x / 2 - 40, 50, "Replay", self.replay_partie)
        self.buttons.append(btn_replay)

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
        if    self.btn_player_ai.state:
            self.player_ai = True
        else :
            self.player_ai = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            # vérifier si un fantôme a été cliqué
            print("mouse clicked at", mouse_x, mouse_y)
            if self.player.spawned and self.player.rect.collidepoint(mouse_x, mouse_y):
                print("Player clicked!")
                self.player.die()
                return
        
        if event.type == MAZE_REPLAY_FETCH_DONE:
            self.player.list_move = event.result
            self.record = True
            self.main.request_in_progress = False
            print(self.player.list_move)
            
            

    def step(self):
        # print("game step")
        dt = self.clock.get_time() / 1000.0  # convert to seconds
        if not self.player.spawned and not self.maze is None and not self.game_over:
            # print("spawning player")
            self.player.spawn()
            
        GameState.from_game(self)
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
        
        self.score.draw(self.screen)
        if self.game_over:
            # print("Game Over ")
            self.screen.blit(self.gameover_image,(250,0))
        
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
        self.ghost_doors = self.maze.get("ghostDoors", [])
        assert self.ghost_doors is not None, "ghost_doors is None in update_maze"
        assert self.ghost_doors != [], "ghost_doors is empty in update_maze"
        ghost_colors = ["red", "pink", "blue", "orange"]
        # ghost_doors = self.maze.get("doors", [])
        i = 0
        #self.player= Player(self)
        self.last_direction_pressed = None
        self.entities=[self.player]
        self.game_over=False
        self.player.powerPellet=0
        self.player_ai=False 
        self.score=objects.Score(self, 20, 20)
        if ghostHouse:
            for i, pos in enumerate(ghostHouse):
                if i >= len(ghost_colors):
                    break
                # print("Ghost house cell at", pos)
                x = self.grilleRect.x + pos[0] * self.cell_size + self.cell_size // 2
                y = self.grilleRect.y + pos[1] * self.cell_size + self.cell_size // 2
                phantom = Phantom(self, color=ghost_colors[i], x=x, y=y)
                # IA create a corresponding ghost agent (index starts at 1)
                phantom.agent.index = i + 1
                self.entities.append(phantom) # decommenter pour voir les fantomes
                self.ghost_agents.append(phantom.agent)
                i += 1

        for entity in self.entities:
            entity.spawn()
        
class Main:    
    """
    Classe principale du jeu.
    """
    def __init__(self, request_maze_func, tailleX=20, tailleY=20, house_width=4, house_height=1):
        self.request_maze_func = request_maze_func
        self.tailleX = tailleX
        self.tailleY = tailleY
        self.house_width = house_width
        self.house_height = house_height
        print("tailleX:", tailleX, "tailleY:", tailleY, "house_width:", house_width, "house_height:", house_height)
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT))#, pygame.RESIZABLE)
        pygame.display.set_caption("TER_S1_H")
        self.clock = pygame.time.Clock()
        self.objects = []
        self.currentMenu = None

        self.game = Game(self)
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.request_in_progress = False
        # self.request_manager = Request_Manager(self.request_maze_func)

        self.loadingMessage = "Loading maze"
        self.loadingMessageStep = 0
        
        
        def set_newGrade(self,G):
                try:
                    grade = int(G) 
                    if  0<int(G) and int(G) <=5:
                        print("Grade set to ",G)
                    else:
                        print("Erreur : la note doit être entre 0 et 5.")
                except ValueError:
                    print("Erreur : la note doit être un entier.")
                self.maze["Grade"] = G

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
            # print("Handling event in current menu:", event)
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
        self.executor.submit(self._maze_request_worker, self.tailleX, self.tailleY, self.house_width, self.house_height)
    
    def return_to_main_menu(self):
        self.currentMenu = MainMenu(self, self.switch_to_game)

    def start_game_with_maze(self, maze):
        self.game.maze = maze
        self.game.update_maze()
        self.switch_to_game()

    def _maze_request_worker(self, width, height, house_width=None, house_height=None):
        """Travailleur exécuté dans un thread séparé : appelle la fonction de request puis poste un event."""
        try:
            # result = self.request_maze_func(width, height)
            result = self.request_maze_func(width, height, house_width, house_height)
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
    
    def start_replay_request(self, maze_id):
        if self.request_in_progress:
            print("Une requête est déjà en cours.")
            return
        self.request_in_progress = True
        # self.main.executor.submit(request_recorded_session, maze_id, list_move)
        self.executor.submit(self._replay_request_worker, maze_id)

    def _replay_request_worker(self, maze_id):
        try:
            result = request_replay_session(maze_id)
            print("Session de replay reçue avec succès :", result)
            pygame.event.post(pygame.event.Event(MAZE_REPLAY_FETCH_DONE, {"result": result}))
        except Exception as e:
            print("Erreur lors de la récupération de la session de replay :", str(e))
            pygame.event.post(pygame.event.Event(MAZE_REPLAY_FETCH_ERROR, {"error": str(e)}))
        finally:
            try:
                self.request_in_progress = False
            except Exception:
                pass

    def start_recording_request(self, maze_id, list_move):
        if self.request_in_progress:
            print("Une requête est déjà en cours.")
            return
        self.request_in_progress = True
        # self.main.executor.submit(request_recorded_session, maze_id, list_move)
        self.executor.submit(self._recording_request_worker, maze_id, list_move)

    def _recording_request_worker(self, maze_id, list_move):
        try:
            result = request_recorded_session(maze_id, list_move)
            print("Session enregistrée avec succès :", result)
            pygame.event.post(pygame.event.Event(MAZE_RECORDING_DONE, {"result": result}))
        except Exception as e:
            print("Erreur lors de l'enregistrement de la session :", str(e))
            pygame.event.post(pygame.event.Event(MAZE_RECORDING_ERROR, {"error": str(e)}))
        finally:
            try:
                self.request_in_progress = False
            except Exception:
                pass

    def start_rate_request(self, ident, rating):
        if self.request_in_progress:
            print("Une requête est déjà en cours.")
            return
        self.request_in_progress = True
        self.executor.submit(self._rate_request_worker, ident, rating)

    def _rate_request_worker(self, ident, rating):
        try:
            result = request_rate_maze(ident, rating)
            print("Note envoyée avec succès :", result)
            pygame.event.post(pygame.event.Event(MAZE_RATING_DONE, {"result": result}))
        except Exception as e:
            print("Erreur lors de l'envoi de la note :", str(e))
            pygame.event.post(pygame.event.Event(MAZE_RATING_ERROR, {"error": str(e)}))
        finally:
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
        self.currentMenu = MainMenu(self, self.switch_to_game)
        while self.run:
            
            # tick first so clock.get_time() returns a proper delta inside draw/step
            self.clock.tick(60)

            for event in pygame.event.get():
                self.event_handler(event)
            
            self.screen.fill(self.settings.BACKGROUND_COLOR)

            self.draw()
            self.step()

            pygame.display.flip()
        
        pygame.quit()


if __name__ == "__main__":
    from src.api import maze_generator
    def temp_func(tailleX, tailleY, house_width=None, house_height=None):
        return maze_generator.create_pacman_maze(tailleX, tailleY, house_width, house_height)
    main = Main(temp_func, tailleX=22, tailleY=20).main_loop()
    # main = Main(temp_func, tailleX=5, tailleY=7).main_loop()
    # import main
    # main.main()
>>>>>>> origin/dev

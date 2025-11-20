import pygame
import objects
from concurrent.futures import ThreadPoolExecutor
import inspect
import _asyncio as _asyncio_internal
from mainMenu import MainMenu
import os


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

MAZE_READY = pygame.USEREVENT + 1
MAZE_ERROR = pygame.USEREVENT + 2

SPRITE_SIZE = 28 #33?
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
    def __init__(self):
        self.x = 0
        self.y = 0
        self.speed = 0
        self.spawned = False
        self.rect = None
        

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

class Player(Entity):
    def __init__(self, game):
        super().__init__()
        self.speed = 200  # pixels per second
        self.direction = "right"

        self.color = (0, 255, 255)
        self.game = game
        # self.radius = game.cell_size //2
        self.radius = SPRITE_SIZE // 2

        # self.animation = Animation(game.frames, fps=10, loop=True)
        anim_right_frames = game.frames[0:3]
        anim_left_frames = [game.frames[2]] + game.frames[14:16]
        anim_up_frames = [game.frames[2]] + game.frames[28:30]
        anim_down_frames = [game.frames[2]] + game.frames[42:44]
        fps = 5
        self.animations = {
            "right": Animation(anim_right_frames, fps=fps, loop=True),
            "left": Animation(anim_left_frames, fps=fps, loop=True),
            "up": Animation(anim_up_frames, fps=fps, loop=True),
            "down": Animation(anim_down_frames, fps=fps, loop=True),
        }
        self.current_animation = self.animations["right"]
        self.current_animation.reset()
        # print(game.frames)

    def spawn(self):
        self.spawned = True
        spawn_pos = self.game.main.maze.get("playerSpawn", (1, 1))
        if spawn_pos == (1, 1):
            gh = self.game.main.maze.get("ghostHouse", [])
            if gh:
                spawn_pos = (gh[0][0], gh[0][1] + 1)
        self.x = self.game.grilleRect.x + spawn_pos[0] * self.game.cell_size + self.game.cell_size // 2
        self.y = self.game.grilleRect.y + spawn_pos[1] * self.game.cell_size + self.game.cell_size // 2
        # radius et rect doivent s'aligner sur la taille calculée par Game
        self.radius = max(2, self.game.player_size // 2)
        self.rect = pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius*2, self.radius*2)

    def draw(self, screen):
        if not self.spawned:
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

    def get_pos_in_maze(self):
        maze_x = (self.x - self.game.grilleRect.x) // self.game.cell_size
        maze_y = (self.y - self.game.grilleRect.y) // self.game.cell_size
        return (maze_x, maze_y)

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
        dx = 0
        dy = 0
        player_pos = self.get_pos_in_maze()
        right_pos = (player_pos[0] + 1, player_pos[1])
        left_pos = (player_pos[0] - 1, player_pos[1])
        up_pos = (player_pos[0], player_pos[1] - 1)
        down_pos = (player_pos[0], player_pos[1] + 1)
        neighbors = self.game.main.maze["adjList"].get(player_pos, [])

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
        
        # Mise à jour de la position
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt
        
        # Mettre à jour le rectangle
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius

class Game:
    def  __init__(self, main):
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

        self.buttons = []
        self.create_buttons()

        self.keys_pressed = set()
        self.last_direction_pressed = None
        self.dir_key_list = [pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP, pygame.K_DOWN]
        # use the single clock owned by Main to avoid multiple clocks
        self.clock = main.clock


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

    def pos_in_maze(self, x, y):
        maze_x = (x - self.grilleRect.x) // self.cell_size
        maze_y = (y - self.grilleRect.y) // self.cell_size
        return (maze_x, maze_y)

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
        self.btn_color2 = objects.ToggleButton(self.main, og + 120, self.screen.get_height() - 80, 100, 50, 'COLOR2', "COLOR2", initial_state=True)
        self.buttons.append(self.btn_color2)

        btn_new_maze = objects.Button(self.main, og+ 20, 20, self.free_space_x / 2 - 40, 50, "New Maze", self.main.get_new_maze)
        self.buttons.append(btn_new_maze)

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

    def step(self):
        # print("game step")
        dt = self.clock.get_time() / 1000.0  # convert to seconds
        if not self.player.spawned and not self.main.maze is None:
            print("spawning player")
            self.player.spawn()
        if self.player.spawned:
            self.player.step(dt)
        pass

    def draw(self):
        self.draw_maze()
        for button in self.buttons:
            button.draw(self.screen)

        self.player.draw(self.screen)

    def get_cell_coords(self, cellPosX, cellPosY):
        x = self.grilleRect.x + cellPosX * self.cell_size
        y = self.grilleRect.y + cellPosY * self.cell_size
        return (x, y)

    def get_cell_rect(self, cellPosX, cellPosY):
        x = self.grilleRect.x + cellPosX * self.cell_size
        y = self.grilleRect.y + cellPosY * self.cell_size
        return pygame.Rect(x, y, self.cell_size, self.cell_size)

    def draw_maze(self):
        mazeDict = self.main.maze
        maze = self.main.maze["adjList"]
        # mazeDict = self.main.mazeDict
        self.screen.fill(self.settings.BACKGROUND_COLOR)
        # if self.grilleRect:
        #     pygame.draw.rect(self.screen, (255, 255, 255), self.grilleRect, 2)
        
        line_width = 3
        # circle_width = 0
        # color1 = (0, 0, 0)
        # # print(f"tailleX: {tailleX}, tailleY: {tailleY}, cell_size: {cell_size}")
        # player_pos = self.pos_in_maze(self.player.x, self.player.y)
        player_pos = self.player.get_pos_in_maze()
        for i in range(self.tailleX):
            for j in range(self.tailleY):
                # cell = maze[i][j]
                # x = margin + i * cell_size
                # y = margin + j * cell_size
                x = self.grilleRect.x + i * self.cell_size
                y = self.grilleRect.y + j * self.cell_size
                if self.btn_color.state:
                    # colors = ["blue", "yellow", "green", "orange", "red"]
                    count = len(maze.get((i, j), []))
                    pygame.draw.rect(self.screen, (200, 200, 255), (x, y, self.cell_size, self.cell_size))
                    if count == 1:
                        pygame.draw.rect(self.screen, (100, 100, 255), (x, y, self.cell_size, self.cell_size))
                    elif count == 2:
                        pygame.draw.rect(self.screen, (150, 150, 150), (x, y, self.cell_size, self.cell_size))
                    elif count == 3:
                        pygame.draw.rect(self.screen, (255, 150, 150), (x, y, self.cell_size, self.cell_size))
                    elif count == 4:
                        pygame.draw.rect(self.screen, (0, 255, 0), (x, y, self.cell_size, self.cell_size))
                    else:
                        pass
                if self.btn_color2.state:
                    closedSpaces = mazeDict.get("closedSpaces", [])
                    fusion = []
                    for sublist in closedSpaces:
                        fusion.extend(sublist)
                    closedSpaces = fusion
                    # print(closedSpaces)
                    if (i, j) in closedSpaces:
                        pygame.draw.rect(self.screen, (200, 200, 200), (x, y, self.cell_size, self.cell_size))
                    if (i, j) in mazeDict.get("ghostHouse", []):
                        pygame.draw.rect(self.screen, (200, 150, 200), (x, y, self.cell_size, self.cell_size))

                # if text:
                #     txt = f"({i},{j})"
                #     txt = f"({i},{j})"
                #     text_surf = font.render(txt, True, (0, 0, 0))
                #     screen.blit(text_surf, (margin + i * cell_size + 5, margin + j * cell_size + 5))

                # if (i, j) == (1, 0):
                #     print(f"Case ({i, j}) connections: {maze.get((i, j), [])}")
                #     print((i, j+1) == maze.get((i, j))[0])
                #     print(not (i, j+1) in maze.get((i, j), []))
                if not (i+1, j) in maze.get((i, j), []): # pas de connexion à droite
                    pygame.draw.line(self.screen, self.wall_color, (x + self.cell_size, y), (x + self.cell_size, y + self.cell_size), WALL_WIDTH)
                if not (i-1, j) in maze.get((i, j), []): # pas de connexion à gauche
                    pygame.draw.line(self.screen, self.wall_color, (x, y), (x, y + self.cell_size), WALL_WIDTH)
                if not (i, j+1) in maze.get((i, j), []): # pas de connexion en bas
                    pygame.draw.line(self.screen, self.wall_color, (x, y + self.cell_size), (x + self.cell_size, y + self.cell_size), WALL_WIDTH)
                if not (i, j-1) in maze.get((i, j), []): # pas de connexion en haut
                    pygame.draw.line(self.screen, self.wall_color, (x, y), (x + self.cell_size, y), WALL_WIDTH)
                
                # entoure la cellule du player en rouge
                if (i, j) == player_pos:
                    pygame.draw.rect(self.screen, (255, 0, 0), (x, y, self.cell_size, self.cell_size), 3)
                
                # dessine le rect du player pour debug
                if self.player.rect:
                    pygame.draw.rect(self.screen, (0, 255, 0), self.player.rect, 1)
                
                # dessine le rect de la cellule pour debug
                player_pos = self.player.get_pos_in_maze()
                cell_rect = self.get_cell_rect(player_pos[0], player_pos[1])
                pygame.draw.rect(self.screen, (255, 255, 0), cell_rect, 1)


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
        self.screen = pygame.display.set_mode((self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("TER_S1_H")
        self.clock = pygame.time.Clock()
        self.objects = []
        self.currentMenu = None
        self.maze = None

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
            self.maze = event.maze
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
        elif self.maze:
            self.game.draw()
        else:
            if self.request_in_progress:
                message = self.loadingMessage + '.' * self.loadingMessageStep
                txt = self.settings.FONT.render(message, True, (255,255,255))
                self.screen.blit(txt, (20, 20))

    def step(self):
        if self.currentMenu:
            return
        if self.maze:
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

            self.draw()
            self.step()

            pygame.display.flip()
        
        pygame.quit()


if __name__ == "__main__":
    import main
    main.main()
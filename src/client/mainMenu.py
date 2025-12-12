import pygame
from concurrent.futures import ThreadPoolExecutor


try:
    import objects
except ImportError:
    from . import objects
    from . import request
    # from .game import MAZE_BY_RATING_READY, MAZE_ERROR

MAZE_ERROR = pygame.USEREVENT + 2
MAZE_LIST_READY = pygame.USEREVENT + 3
MAZE_BY_RATING_READY = pygame.USEREVENT + 4


class Menu:
    def __init__(self, main):
        self.main = main
        self.settings = main.settings
        self.screen = main.screen
        self.buttons = []
        self.texts = []
    

    def handle_event(self, event):
        for button in self.buttons:
            button.handle_event(event)

    def draw(self, surface):
        surface.fill((50, 50, 50))  # Fond du menu
        for button in self.buttons:
            button.draw(surface)
        for text in self.texts:
            text.draw(surface)


class ChercherMenu(Menu):
    """
    Classe pour gérer le menu de recherche de labyrinthe.
    """
    def __init__(self, main):
        super().__init__(main)
        # Initialisation spécifique au menu de recherche
        self.note_buttons = {}
        self.selected_note = None
        self.mazes = []
        self.request_in_progress = False
        self.requested_from = 0
        self.request_limit = 9
        self.executor = ThreadPoolExecutor(max_workers=1)
        self.maze_buttons = []
        self.create_buttons()
        self.create_texts()
        # self.start_request_mazes_by_rating(4)
        self.start_request_mazes()

    def create_texts(self):
        # Exemple de création de textes pour le menu de recherche
        txt = objects.Text(self.main, 20, 30, "Note cherchée : ", 36, (255, 255, 255))
        self.texts.append(txt)

    def select_note(self, note):
        if note == self.selected_note:
            # on deselectionne la note et on remet les couleurs par defaut
            for n, button in self.note_buttons.items():
                button.base_color = (100, 100, 255)  # Couleur par défaut
                button.hover_color = (150, 150, 255)
            self.selected_note = None
            self.start_request_mazes()
            return
        for n, button in self.note_buttons.items():
            if n == note:
                button.base_color = (0, 200, 50)  # Vert pour la note sélectionnée
                button.hover_color = (0, 250, 40)
            else:
                button.base_color = (200, 200, 200)  # Couleur par défaut
                button.hover_color = (150, 150, 150)
        self.selected_note = note
        print(f"Selected note: {self.selected_note}")
        # self.load_search_results()
        self.start_request_mazes()

    def create_mazes_buttons(self, mazes):
        """Créer des boutons pour chaque labyrinthe reçu."""
        rangeI = 3
        rangeJ = 3
        button_width = self.screen.get_width() // rangeI - 20
        button_height = (self.screen.get_height() - 120) // rangeJ - 20
        self.maze_buttons = []
        cpt = 0
        print("nb de mazes reçus :", len(mazes))
        for i in range(rangeI):
            for j in range(rangeJ):
                if cpt >= len(mazes):
                    return
                x = 10 + i * (button_width + 10)
                y = 80 + j * (button_height + 10)
                maze = self.mazes[cpt]
                cpt += 1
                # print(maze)
                maze_button = objects.LabButton(self.main, x, y, button_width, button_height,
                    maze = maze, 
                    callback=lambda m=maze: self.main.start_game_with_maze(m))
                    # callback=lambda mid=maze.get("id", "CPT"): print(f"Selected maze {mid}"))
                self.maze_buttons.append(maze_button)

    def handle_event(self, event):
        super().handle_event(event)
        for maze_button in self.maze_buttons:
            maze_button.handle_event(event)
        if event.type == MAZE_BY_RATING_READY:
            self.request_in_progress = False
            self.mazes = event.mazes
            if not self.mazes:
                print("No mazes found with the selected rating.")
                self.maze_buttons = []
                return
            print(f"Received {len(self.mazes)} mazes with the selected rating.{self.request_in_progress}")
            # Logique pour afficher les labyrinthes reçus
            self.create_mazes_buttons(self.mazes)
            self.request_in_progress = False
        if event.type == MAZE_LIST_READY:
            self.request_in_progress = False
            self.mazes = event.mazes
            print(f"Received {len(self.mazes)} mazes from server.")
            # Logique pour afficher les labyrinthes reçus
            self.create_mazes_buttons(self.mazes)
            self.request_in_progress = False
            
        if event.type == MAZE_ERROR:
            print(f"Error occurred while requesting mazes: {event.error}")

    def start_request_mazes_by_rating(self, rating):
        print(self.request_in_progress)
        if self.request_in_progress:
            print("Request already in progress. Please wait.")
            return
        self.request_in_progress = True
        self.executor.submit(self._request_mazes_by_rating, rating)
        
    # def start_request_mazes(self):
    #     if self.request_in_progress:
    #         print("Request already in progress. Please wait.")
    #         return
    #     self.request_in_progress = True
    #     self.executor.submit(self._request_mazes)

    # def _request_mazes(self):
    #     # Fonction pour demander la liste des labyrinthes au serveur
    #     try:
    #         mazes = request.request_maze_list_from_server()
    #         pygame.event.post(pygame.event.Event(MAZE_LIST_READY, {'mazes': mazes}))
    #     except Exception as e:
    #         # print(f"Error requesting maze list: {e}")
    #         pygame.event.post(pygame.event.Event(MAZE_ERROR, {'error': str(e)}))
    #     finally:
    #         try:
    #             self.request_in_progress = False
    #         except AttributeError:
    #             pass

    def start_request_mazes(self):
        print("Starting request for mazes...")
        if self.request_in_progress:
            print("Request already in progress. Please wait.")
            return
        self.request_in_progress = True
        self.executor.submit(self._request_mazes_by_rating, self.selected_note if self.selected_note else 0)

    def _request_mazes_by_rating(self, rating):
        # Fonction pour demander les labyrinthes par note au serveur
        print("Requesting mazes by rating...")
        try:
            mazes = request.request_get_mazes_by_rating(rating, from_=self.requested_from, limit=self.request_limit)
            
            pygame.event.post(pygame.event.Event(MAZE_BY_RATING_READY, {'mazes': mazes}))
        except Exception as e:
            # print(f"Error requesting mazes by rating: {e}")
            pygame.event.post(pygame.event.Event(MAZE_ERROR, {'error': str(e)}))
        finally:
            try:
                self.request_in_progress = False
            except AttributeError:
                pass

    def load_search_results(self):
        print("Loading search results...")  # Logique pour charger les résultats de recherche
        self.start_request_mazes()
        # self.create_mazes_buttons(self.mazes)

    def next_page(self):
        print("Next page button clicked")  # Logique pour aller à la page suivante
        self.requested_from += self.request_limit
        self.load_search_results()
    
    def prev_page(self):
        print("Previous page button clicked")  # Logique pour aller à la page précédente
        self.requested_from = max(0, self.requested_from - self.request_limit)
        self.load_search_results()

    def create_buttons(self):
        # Exemple de création de boutons pour le menu de recherche
        spacing = 10
        note_1_button = objects.Button(self.main, 220, 20, 50, 50, "1", lambda: self.select_note(1))
        note_2_button = objects.Button(self.main, 280, 20, 50, 50, "2", lambda: self.select_note(2))
        note_3_button = objects.Button(self.main, 340, 20, 50, 50, "3", lambda: self.select_note(3))
        note_4_button = objects.Button(self.main, 400, 20, 50, 50, "4", lambda: self.select_note(4))
        note_5_button = objects.Button(self.main, 460, 20, 50, 50, "5", lambda: self.select_note(5))
        self.buttons.extend([note_1_button, note_2_button, note_3_button, note_4_button, note_5_button])
        self.note_buttons = {
            1: note_1_button,
            2: note_2_button,
            3: note_3_button,
            4: note_4_button,
            5: note_5_button
        }
        button_next = objects.Button(self.main, spacing, self.screen.get_height() - 60, 150, 50, "<<", self.prev_page)
        button_home = objects.Button(self.main, self.screen.get_width() // 2 - 75, self.screen.get_height() - 60, 150, 50, "Accueil", lambda: self.main.return_to_main_menu())
        button_prev = objects.Button(self.main, self.screen.get_width() - 150 - spacing, self.screen.get_height() - 60, 150, 50, ">>", self.next_page)
        self.buttons.extend([button_next, button_home, button_prev])

    def draw(self, surface):
        super().draw(surface)
        for maze_button in self.maze_buttons:
            maze_button.draw(surface)
    
    

class MainMenu(Menu):
    """
    Classe pour gérer le menu principal du jeu.
    """
    def __init__(self, game, switch_to_game_callback=None):
        super().__init__(game)
        self.settings = game.settings
        self.screen = game.screen
        self.buttons = []
        self.switch_to_game_callback = switch_to_game_callback
        
        self.create_buttons()

    def create_buttons(self):
        # start_button = objects.Button(self.main, 300, 200, 200, 50, "Start Game", self.start_game)
        # settings_button = objects.Button(self.main, 300, 300, 200, 50, "Settings", self.open_settings)
        
        # on split l'ecran en 4 boutons
        spacing = 10
        start_button = objects.Button(self.main, spacing, spacing, self.screen.get_width() // 2 - spacing, self.screen.get_height() // 2 - spacing, "Jouer Aléatoire", self.start_game)
        settings_button = objects.Button(self.main, self.screen.get_width() // 2 + spacing, spacing, self.screen.get_width() // 2 - spacing*2, self.screen.get_height() // 2 - spacing, "Chercher", self.open_search_menu)
        quit_button = objects.Button(self.main, spacing, self.screen.get_height() // 2 + spacing, self.screen.get_width() // 2 - spacing, self.screen.get_height() // 2 - spacing*2, "Quit", self.quit_game)
        self.buttons.extend([start_button, settings_button, quit_button])
        # start_button = objects.Button(self.main, 100, 100, 100, 50, "Start", self.switch_to_game_callback)
        # quit_button = objects.Button(self.main, 10, 10, 10, 10, "Quit", self.quit_game)

        # self.buttons.extend([start_button, settings_button, quit_button])
        # self.buttons.append(quit_button)
        self.buttons.append(start_button)

    def start_game(self):
        if self.switch_to_game_callback:
            self.switch_to_game_callback()


    def open_search_menu(self):
        self.main.chercher_menu = ChercherMenu(self.main)
        self.main.currentMenu = self.main.chercher_menu
        print("Opening search menu...")  # Logique pour ouvrir le menu de recherche

    def quit_game(self):
        pygame.quit()
        exit()

    
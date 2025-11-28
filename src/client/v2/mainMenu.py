import pygame


try:
    import objects
    import notationMenu
except ImportError:
    from . import objects
    from . import notationMenu


class Menu:
    def __init__(self, game):
        self.game = game
        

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
        # start_button = objects.Button(self.game, 300, 200, 200, 50, "Start Game", self.start_game)
        # settings_button = objects.Button(self.game, 300, 300, 200, 50, "Settings", self.open_settings)
        
        # on split l'ecran en 4 boutons
        spacing = 10
        start_button = objects.Button(self.game, spacing, spacing, self.screen.get_width() // 2 - spacing, self.screen.get_height() // 2 - spacing, "Jouer", self.start_game)
        settings_button = objects.Button(self.game, self.screen.get_width() // 2 + spacing, spacing, self.screen.get_width() // 2 - spacing*2, self.screen.get_height() // 2 - spacing, "Noter", self.open_notation_menu)
        quit_button = objects.Button(self.game, spacing, self.screen.get_height() // 2 + spacing, self.screen.get_width() // 2 - spacing, self.screen.get_height() // 2 - spacing*2, "Quit", self.quit_game)
        self.buttons.extend([start_button, settings_button, quit_button])
        # start_button = objects.Button(self.game, 100, 100, 100, 50, "Start", self.switch_to_game_callback)
        # quit_button = objects.Button(self.game, 10, 10, 10, 10, "Quit", self.quit_game)

        # self.buttons.extend([start_button, settings_button, quit_button])
        # self.buttons.append(quit_button)
        self.buttons.append(start_button)

    def start_game(self):
        print("Starting game...")  # Logique pour démarrer le jeu

    def open_notation_menu(self):
        self.game.notation_menu = notationMenu.NotationMenu(self.game)
        self.game.current_menu = self.game.notation_menu
        print("Opening notation menu...")  # Logique pour ouvrir le menu de notation


    def quit_game(self):
        pygame.quit()
        exit()

    def handle_event(self, event):
        for button in self.buttons:
            button.handle_event(event)

    def draw(self, surface):
        surface.fill((50, 50, 50))  # Fond du menu
        for button in self.buttons:
            button.draw(surface)
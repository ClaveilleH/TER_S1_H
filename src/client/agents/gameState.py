class GameState:
    def __init__(self, pacman_pos=None, ghost_positions=None, maze_adjlist=None, score=None, ghost_house = None, tailleX = None, tailleY = None, alive_phantoms = None, powered = None):
        
        self.pacman_pos = pacman_pos or (0,0)
        self.ghost_positions = ghost_positions or []
        self.maze_adjlist = maze_adjlist or {}
        self.ghost_house = ghost_house or []
        self.score = score or 0
        self.tailleX = tailleX or 0
        self.tailleY = tailleY or 0
        self.alive_phantoms = alive_phantoms
        self.powered = powered



    @classmethod
    def from_game(cls, game): # game -> self (l’objet Game)
        from ..game import Phantom
        state = cls() #classe GameState
        # recopier les infos utiles pour l'IA
        pacman_pos = game.player.get_pos_in_maze()
        ghost_positions = [ghost.get_pos_in_maze() for ghost in game.entities if isinstance(ghost, Phantom)]
        maze_adjlist = game.maze['adjList']
        score = game.score
        ghost_house= game.maze.get("ghostHouse", [])
        tailleX = game.tailleX
        tailleY = game.tailleY
        alive_phantoms = [ghost.alive for ghost in game.entities if isinstance(ghost, Phantom)]
        powered = game.player.powerPellet
        state = cls(pacman_pos, ghost_positions, maze_adjlist, score, ghost_house, tailleX, tailleY, alive_phantoms, powered)

        return state
    
    
    def getLegalActions(self, agent_index):
        ghost_house = self.ghost_house
        
        if not isinstance(agent_index, int):
            print("[ERREUR] agent_index n’est pas un int :", agent_index)
            return []

        if agent_index == 0:
            pac_pos =  self.pacman_pos
            possibility = {
            (pac_pos[0] + 1, pac_pos[1]): "RIGHT",
            (pac_pos[0] - 1, pac_pos[1]): "LEFT",
            (pac_pos[0], pac_pos[1] - 1): "UP",
            (pac_pos[0], pac_pos[1] + 1): "DOWN"
            }

            neighbors = self.maze_adjlist.get(pac_pos, [])
            #print(f"neighbors = {neighbors}")

            poss = [possibility[x] for x in neighbors  if x in possibility]

        else :  

            ghost_idx = agent_index - 1
            if ghost_idx >= len(self.ghost_positions):
                print(f"Fantôme {ghost_idx} pas encore créé")
                return []

            ghost_pos = self.ghost_positions[ghost_idx]
            #print(f"ghost_pos = {ghost_pos}")
            
            possibility = {
                (ghost_pos[0] + 1, ghost_pos[1]): "RIGHT",
                (ghost_pos[0] - 1, ghost_pos[1]): "LEFT",
                (ghost_pos[0], ghost_pos[1] - 1): "UP",
                (ghost_pos[0], ghost_pos[1] + 1): "DOWN"
            }

            neighbors = self.maze_adjlist.get(ghost_pos, [])
            #print(f"neighbors = {neighbors}")

            poss = [possibility[x] for x in neighbors  if x in possibility]
                    #and ( ghost_pos in ghost_house or x not in ghost_house)]
            #print(f"poss = {poss}")

        return poss

    

    def sauvegardePartie(self, agent_index, action):
        # clone la partie - à modifier/continuer
        new_state = GameState(
            pacman_pos=self.pacman_pos,
            ghost_positions=self.ghost_positions[:],
            maze_adjlist=self.maze_adjlist,
            score=self.score,
            gameOver=self.is_over,
        )
        
        x, y = new_state.ghost_positions[agent_index - 1]
        if action == "UP": y -= 1
        elif action == "DOWN": y += 1
        elif action == "LEFT": x -= 1
        elif action == "RIGHT": x += 1
        new_state.ghost_positions[agent_index - 1] = (x, y)

        return new_state



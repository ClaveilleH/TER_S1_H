class GameState:
    def __init__(self, pacman_pos=None, ghosts=None, maze_adjlist=None, pellets=None, score=None, ghost_house = None,door=None):
        self.pacman_pos = pacman_pos or (0,0)
        self.ghosts = ghosts or []
        self.maze_adjlist = maze_adjlist or {}
        self.ghost_house = ghost_house or []
        self.score = score or 0
        self.door= door or (0,0)


    @classmethod
    def from_game(cls, game): # game -> self (l’objet Game)
        from ..v2.game import Phantom
        state = cls() #classe GameState
        # recopier les infos utiles pour l'IA
        pacman_pos = game.player.get_pos_in_maze()
        ghosts = [(ghost.get_pos_in_maze() ,ghost.status)for ghost in game.entities if isinstance(ghost, Phantom)]
        maze_adjlist = game.maze['adjList']
        score = game.score
        ghost_house= game.maze.get("ghostHouse", [])
        door= game.door
        state = cls(pacman_pos, ghosts, maze_adjlist, score, ghost_house,door)

        return state
    
    
    def getLegalActions(self, agent_index):
        ghost_house = self.ghost_house
        print(f"getLegalActions called with agent_index={agent_index}")
        
        if not isinstance(agent_index, int):
            print("[ERREUR] agent_index n’est pas un int :", agent_index)
            return []

        if agent_index == 0:
            print("Pacman → pas d'actions gérées")
            return []

        ghost_idx = agent_index - 1
        if ghost_idx >= len(self.ghosts):
            print(f"Fantôme {ghost_idx} pas encore créé")
            return []

        ghost= self.ghosts[ghost_idx]
        ghost_pos=ghost[0]
        print(f"ghost_pos = {ghost_pos}")
        
        possibility = {
            (ghost_pos[0] + 1, ghost_pos[1]): "RIGHT",
            (ghost_pos[0] - 1, ghost_pos[1]): "LEFT",
            (ghost_pos[0], ghost_pos[1] - 1): "UP",
            (ghost_pos[0], ghost_pos[1] + 1): "DOWN"
        }

        neighbors = self.maze_adjlist.get(ghost_pos, [])
        print(f"neighbors = {neighbors}")

        poss = [possibility[x] for x in neighbors  if x in possibility
                 and ( ghost_pos in ghost_house or x not in ghost_house)]
        print(f"poss = {poss}")

        return poss

    

    def generateSuccessor(self, agent_index, action):
        # clone
        new_state = GameState(
            pacman_pos=self.pacman_pos,
            ghosts=self.ghosts[:],
            maze_adjlist=self.maze_adjlist,
            score=self.score,
            gameOver=self.is_over,
        )
        
        ((x, y ),status)= new_state.ghosts[agent_index - 1]
        if action == "UP": y -= 1
        elif action == "DOWN": y += 1
        elif action == "LEFT": x -= 1
        elif action == "RIGHT": x += 1
        new_state.ghosts[agent_index - 1][0] = ((x, y),status)

        return new_state

    def getNumAgents(self):
        return 1 + len(self.ghosts)


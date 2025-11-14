
def move(maze,environment,action):
        pacman=environment["Pacman"]
        pac_man_pos= pacman["position"]
        x,y=pac_man_pos
        if action=="UP":
            new_pos= (x,y-1)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                pass

        elif action=="DOWN":
            new_pos= (x,y+1)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                pass
        elif action=="LEFT":
            new_pos= (x-1,y)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                pass
        elif action=="RIGHT":
            new_pos= (x+1,y)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                pass
        else:
            pass
        if new_pos in environment["Pac-dots"]:
            environment["score"]+=10
            environment["Pac-dots"].remove(new_pos)
        if new_pos in environment["Powerpellets"]:
            environment["score"]+=50
            environment["Powerpellets"].remove(new_pos)
            pacman["status"]="powered"
        pos_ghosts=[ghost["position"] for ghost in environment["Ghosts"] if ghost["status"]=="alive"]
        if new_pos in pos_ghosts:
            if pacman["status"]=="powered":
                environment["score"]+=200
                for ghost in environment["Ghosts"]:
                    if ghost["position"]==new_pos:
                        ghost["status"]="eaten"
            else:
                pacman["status"]="dead"
        
        
   
    
    
        

        
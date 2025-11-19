import pygame
import time 

def move(maze,environment,dircetion):
        pacman=environment["Pacman"]
        pac_man_pos= pacman["position"]
        x,y=pac_man_pos
        if dircetion=="UP":
            new_pos= (x,y-1)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                                new_pos=x,y


        elif dircetion=="DOWN":
            new_pos= (x,y+1)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                                new_pos=x,y

        elif dircetion=="LEFT":
            new_pos= (x-1,y)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                                new_pos=x,y

        elif dircetion=="RIGHT":
            new_pos= (x+1,y)
            if new_pos in maze["adjList"][pac_man_pos]:
                environment["Pacman"]["position"]=new_pos
            else:
                new_pos=x,y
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
                

def pacman(maze,environment):
    direction="DOWN"
    while  True:
        if environment["Pacman"]["status"]=="dead":
            break
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    direction = "UP"
                elif event.key == pygame.K_DOWN:
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT:
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT:
                    direction = "RIGHT"
        time.sleep(0.4)
        move(maze,environment,direction)
        
        

        
        
        
        
   
    
    
        

        
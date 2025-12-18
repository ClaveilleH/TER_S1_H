@startuml

class main 
class mainMenu 
class chercherMenu 
class setting 
class game 
class menu
class player
class mazeDrawer
class phantoms
class gameState
class animation
class entity
class matrix
class cell
class pacmanAgent
class blinkyAgent
class pinkyAgent
class inkyAgent
class clydeAgent
class baseAgent



player --|> entity
phantoms --|> entity
chercherMenu --|> menu
blinkyAgent --|> baseAgent
clydeAgent --|> baseAgent
inkyAgent --|> baseAgent
pinkyAgent --|> baseAgent
pacmanAgent --|> baseAgent



main *-- mainMenu
main *-- game 
main *-- setting
game *-- player
game *-- mazeDrawer
game *-- phantoms
game *-- gameState
player *-- pacmanAgent
player *--animation
mazeDrawer *-- matrix
matrix *-- cell
 gameState *--phantoms
 phantoms *--animation 
 phantoms *-- blinkyAgent
 phantoms *-- inkyAgent
 phantoms *-- pinkyAgent
 phantoms *-- clydeAgent



@enduml

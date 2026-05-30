"""
X = wall
. = pellet
O = power pellet

"""

from Constant import (CELL_SIZE, MAZE_GRID_ROWS, MAZE_GRID_COLUMNS, MAZE_LEVEL_START_X, MAZE_LEVEL_START_Y)

maze_level_1 = [
    "XXXXXXXXXXXXXXXX.XXXXXXXXXXXXXXXX",
    "X..............................OX",
    "X.XXX.XXX.XXXXXX.XXXXXX.XXX.XXX.X",
    "X.X X.X X.X    X.X    X.X X.X X.X",
    "X.XXX.X X.XXXXXX.XXXXXX.X X.XXX.X",
    "X.....XXX.X....X.X....X.XXX.....X",
    "XXXXX.......XX.X.X.XX.......XXXXX",
    "X.....XXXXX...........XXXXX.....X",
    "X.XXX.......XXXXXXXXX.......XXX.X",
    "X.....XXXXX...........XXXXX.....X",
    "X.XXX...O...XXXX.XXXX.......XXX.X",
    "X.X X.XXXXX.X  X.X  X.XXXXX.X X.X",
    "X.X X.X   X.X  X.X  X.X   X.X X.X",
    "X.X X.X   X.X  X.X  X.X   X.X X.X",
    "X.X X.XXXXX.X  X.X  X.XXXXX.X X.X",
    "X.XXX.......XXXX.XXXX...O...XXX.X",
    "X.....XXXXX...........XXXXX.....X",
    "X.XXX.......XXXXXXXXX.......XXX.X",
    "X.....XXXXX...........XXXXX.....X",
    "XXXXX.......XX.X.X.XX.......XXXXX",
    "X.....XXX.X....X.X....X.XXX.....X",
    "X.XXX.X X.XXXXXX.XXXXXX.X X.XXX.X",
    "X.X X.X X.X    X.X    X.X X.X X.X",
    "X.XXX.XXX.XXXXXX.XXXXXX.XXX.XXX.X",
    "XO..............................X",
    "XXXXXXXXXXXXXXXX.XXXXXXXXXXXXXXXX"

]

"""
# Classic maze
maze_level_1 = [
"XXXXXXXXXXXXXXXXXXXXXXXXXXXX",
"X............XX............X",
"X.XXXX.XXXXX.XX.XXXXX.XXXX.X",
"XOXXXX.XXXXX.XX.XXXXX.XXXXOX",
"X.XXXX.XXXXX.XX.XXXXX.XXXX.X",
"X..........................X",
"X.XXXX.XX.XXXXXXXX.XX.XXXX.X",
"X.XXXX.XX.XXXXXXXX.XX.XXXX.X",
"X......XX....XX....XX......X",
"XXXXXX.XXXXX XX XXXXX.XXXXXX",
"     X.XXXXX XX XXXXX.X     ",
"     X.XX          XX.X     ",
"     X.XX XXX  XXX XX.X     ",
"XXXXXX.XX X      X XX.XXXXXX",
"      .   X      X   .      ",
"XXXXXX.XX X      X XX.XXXXXX",
"     X.XX XXXXXXXX XX.X     ",
"     X.XX          XX.X     ",
"     X.XX XXXXXXXX XX.X     ",
"XXXXXX.XX XXXXXXXX XX.XXXXXX",
"X............XX............X",
"X.XXXX.XXXXX.XX.XXXXX.XXXX.X",
"XO..XX................XX..OX",
"XXX.XX.XX.XXXXXXXX.XX.XX.XXX",
"X......XX....XX....XX......X",
"X.XXXXXXXXXX.XX.XXXXXXXXXX.X",
"X..........................X",
"XXXXXXXXXXXXXXXXXXXXXXXXXXXX",
]
"""
def calculate_maze_data(maze_level):
    
    walls = []
    pellets = []
    power_pellets = []
    

    #for row in range(MAZE_GRID_ROWS):
        #for column in range(MAZE_GRID_COLUMNS):


    for row in range(len(maze_level)):
        for column in range(len(maze_level[row])):

            character = maze_level[row][column]

            character_x = MAZE_LEVEL_START_X + CELL_SIZE * column
            character_y = MAZE_LEVEL_START_Y - CELL_SIZE * row

            if character == "X":
                walls.append((character_x, character_y))
            
            elif character == ".":
                pellets.append((character_x, character_y))
            
            elif character == "O":
                power_pellets.append((character_x, character_y))
    
    return walls, pellets, power_pellets



            

          

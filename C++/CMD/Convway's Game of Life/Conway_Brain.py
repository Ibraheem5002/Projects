import random
from copy import deepcopy

class Conway:
    def __init__(self,rows:int, cols:int, gens:int=100):
        self.rows = rows
        self.cols = cols
        self.gens = gens
        self.curr_gen = 0

        self.maze = [[0 for j in range(self.cols)] for i in range(self.rows)]

        for i in range(self.rows):
            for j in range(self.cols):
                self.maze[i][j] = random.randint(0,1)

    def get_info(self):
        return self.rows, self.cols, self.gens

    def get_neighbors_cells(self,x,y):
        self.neighbors = []

        if x+1 < self.rows: 
            self.neighbors.append([x+1,y])
            if y+1 < self.cols: self.neighbors.append([x+1,y+1])
            if y-1 > -1: self.neighbors.append([x+1,y-1])

        if x-1 > -1: 
            self.neighbors.append([x-1,y])
            if y+1 < self.cols: self.neighbors.append([x-1,y+1])
            if y-1 > -1: self.neighbors.append([x-1,y-1])

        if y+1 < self.cols: self.neighbors.append([x,y+1])
        if y-1 > -1: self.neighbors.append([x,y-1])

    def get_alive_neighbors(self,x,y):
        self.get_neighbors_cells(x,y)
        self.alive = 0

        for [x1,y1] in self.neighbors:
            if self.maze[x1][y1] == 1: self.alive += 1

    def get_new_cell_state(self,x,y):
        state = self.maze[x][y]
        self.get_alive_neighbors(x,y)

        if state == 1:
            if self.alive >= 2 and self.alive <= 3: new_state = 1
            else: new_state = 0
        else:
            if self.alive == 3: new_state = 1
            else: new_state = 0
        
        return new_state

    def run_loop_once(self):
        maze1 = deepcopy(self.maze)
        
        for i in range(self.rows):
            for j in range(self.cols):
                maze1[i][j] = self.get_new_cell_state(i,j)
        self.maze = deepcopy(maze1)

    def get_maze(self):
        return self.maze


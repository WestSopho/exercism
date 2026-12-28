# Globals for the directions
# Change the values as you see fit
EAST = 0
NORTH = 1
WEST = 2
SOUTH = 3


class Robot:
    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction = direction
        self.coordinates = (x_pos, y_pos)
        
    def move(self, instructions):
        #Edge cases: No instructions; turn right from south.
        for instruction in instructions:
            if instruction == 'R':
                self.direction = (self.direction - 1) % 4
            if instruction == 'L':
                self.direction = (self.direction  + 1) % 4
            if instruction == 'A':
                STEPS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
                x, y = self.coordinates
                dx, dy = STEPS[self.direction]
                self.coordinates = (x + dx, y + dy)
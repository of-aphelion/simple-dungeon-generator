# Author: of_aphelion 
# Created: 23 December 2025
# Dungeon floor generator algorithm

# Notes: The usage of doors is not entirely necessary. Further improvements for efficiency could be to simply choose
#           a random cell in each room and use it to connect if we are to use the same connecting doors function
#           and it would work, and also be less complex. The reason the door function was kept was because there is
#           another possible algorithm that needs the doors that might accomplish different looking results. It is 
#           always an option.

import random

'''
Generates a random dungeon.
Args:
    maze_height      height of maze, minimum 2
    maze_width       width of maze, minimum 2
'''
class Maze:
    def __init__(self, maze_height, maze_width): # initiates array size height x width
        self.height = maze_height
        self.width = maze_width
        # create empty 2D list of size maze_height x maze_width
        self.maze = [[" " for _ in range(maze_height)] for _ in range(maze_width)]
        self.room_list = []
    
   
    def generate_random_maze(self, num_tries, frequency):
        self.place_rooms(num_tries, frequency)
        all_doors = self.select_room_doors()
        self.connect_doors(all_doors)
    
    def place_rooms(self, num_tries, frequency):
        """
        Defines coordinates of a room and modifies the respective tiles on the maze, with a minimum room width of 2
        Args:
            int num_tries       how many attempts to place a unique room
            int frequency       factor defining maximum length & width of rooms
        """
        for i in range(num_tries):
            # randomly generate the top left coordinates of the room
            room_starty = random.randint(0, self.height-2)
            room_startx = random.randint(0, self.width-2)

            # set the maximum width and length equal to how much space is left between the starting coordinate and the edge
            max_width = self.width - room_startx 
            max_height = self.height - room_starty 

            # if the max_width or max_height is more than the max dictated by frequency, redefine the variable
            if (self.width//frequency < max_width and self.width//frequency > 0):
                max_width = self.width//frequency

            if (self.height//frequency < max_height and self.height//frequency > 0):
                max_height = self.height//frequency

            # generate a random room width and height from 2 to max_width / max_height
            room_width = random.randint(2, max_width)
            room_height = random.randint(2, max_height)

            room = self.generate_room_coords(room_startx, room_starty, room_height, room_width)

            # continues without modifying the maze array if room is invalid
            if (room == []):
                pass

            # fill in room coordinates with O's in maze array if room is valid
            for coordinates in room:
                self.maze[coordinates[0]][coordinates[1]] = "O"

            self.room_list.append(room)

    def generate_room_coords(self, startx, starty, roomheight, roomwidth):
        """
        Generates the room coordinates based on the starting x and y and a given width and height
        Args:
            int startx      top left x coordinate of room
            int starty      top left y coordinate of room
            int roomheight      height of room in cells
            int roomwidth       width of room in cells
        Returns:
            int[][]         list of coordinates of room if valid, empty list if not
        """
        room_coords = []
        for y in range(roomheight):
            for x in range(roomwidth):
                new_coords = [starty+y, startx+x]
                if (self.maze[new_coords[0]][new_coords[1]] == "O"):
                    return []
                room_coords.append(new_coords)
        return room_coords

    def connect_doors(self, door_list):
        """
        Creates passageways connecting the given openings to rooms.
        Args:
            int[][] door_list       list of all door xy coordinates to connect
        """
        random.shuffle(door_list) # make a random circle to connect the doors by

        for i in range(0, len(door_list) - 2):
            door1 = door_list[i]
            door2 = door_list[i+1]

            meetingy = 0
            
            # first go up/down to the same y
            if (door1[0] <= door2[0]):
                meetingy = door2[0]
                for unit in range (door1[0], door2[0]+1):
                    self.maze[unit][door1[1]] = "O"
            else:
                meetingy = door1[0]
                for unit in range (door2[0], door1[0]+1):
                    self.maze[unit][door2[1]] = "O"

            if (door1[1] <= door2[1]):
                
                for unit in range (door1[1], door2[1]+1):
                    self.maze[meetingy][unit] = "O"
            else:
                
                for unit in range (door2[1], door1[1]+1):
                    self.maze[meetingy][unit] = "O"

        # for last door just to make sure everything is connected
        door1 = door_list[0]
        door2 = door_list[len(door_list)-1]
        meetingy = 0
            
        # first go up/down to the same y
        if (door1[0] <= door2[0]):
            meetingy = door2[0]
            for unit in range (door1[0], door2[0]+1):
                self.maze[unit][door1[1]] = "O"
        else:
            meetingy = door1[0]
            for unit in range (door2[0], door1[0]+1):
                self.maze[unit][door2[1]] = "O"

        if (door1[1] <= door2[1]):
            for unit in range (door1[1], door2[1]+1):
                self.maze[meetingy][unit] = "O"
        else:
            for unit in range (door2[1], door1[1]+1):
                self.maze[meetingy][unit] = "O"

    def select_room_doors(self):
        """
        Generates the room coordinates based on the starting x and y and a given width and height
        Returns:
            int[][]     coordinates of doors as a 2D list
        """
        door_coords = []

        for room in self.room_list:
            # room is now a list of coordinates in a room
            possible_doors = []
            for coordinates in room:
                if (self.is_possible_door(coordinates[1], coordinates[0])):
                    possible_doors.append(coordinates)

            if (len(possible_doors) > 0):
                random_door = random.randint(0, len(possible_doors)-1)
                door_coords.append(possible_doors[random_door])

        return door_coords


    def is_possible_door(self, x, y):
        """
        Checks for if a given xy coordinate on the maze could be an opening to a passageway
        Args:
            int x   x coordinate of point to check
            int y   y coordinate of point to check
        Returns:
            True if it could be a door, False otherwise
        """
        # check for surrounding squares; if all four are not empty spaces, return false; else, return true
        filled_spaces = 0

        # checking square above
        if (y-1 < 0 or y-1 >= self.height or (self.maze[y-1][x] == "O")): filled_spaces += 1
        # checking square below
        if (y+1 < 0 or y+1 >= self.height or (self.maze[y+1][x] == "O")): filled_spaces += 1
        # checking square left
        if (x-1 < 0 or x-1 >= self.width or (self.maze[y][x-1] == "O")): filled_spaces += 1
        #checking square right
        if (x+1 < 0 or x+1 >= self.width or (self.maze[y][x+1] == "O")): filled_spaces += 1

        # returning if it could be a door
        if (filled_spaces >= 4): return False
        return True

    def print_maze(self):
        """
        Prints the maze array with a border and spacing
        """
        print("--" * (self.width + 2))
        for row in self.maze:
            print("| ", end="")
            for unit in row:
                print(unit, end=" ")
            print("|")
        print("--" * (self.width + 2))

def main():
    m = Maze(30, 30)
    m.generate_random_maze(50, 10)
    m.print_maze()

main()


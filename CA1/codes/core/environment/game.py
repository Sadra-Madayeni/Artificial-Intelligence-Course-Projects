from copy import deepcopy
from .ghost import Ghost
from .snack import Snack

class PacmanGame:
    def __init__(self, player : tuple[int, int], ghosts : list[Ghost], snacks : list[Snack], is_wall, move_direction = None):
        self.player = player
        self.ghosts = deepcopy(ghosts)
        self.snacks = deepcopy(snacks)
        self.is_wall = is_wall
        self.height = len(is_wall)
        self.width = len(is_wall[0])
        self.move_direction = move_direction # Store the move that led to this state

    """
        It returns a pair of move_direction and information for dynamic objects of the game.
        Store this information and return it in solvers. It's used on the GUI feature.
    """    
    def get_info(self):
        return (self.move_direction, [self.player] + [ghost.get_info() for ghost in self.ghosts] + [snack.get_info() for snack in self.snacks])

    """
        It returns the snack which is supposed to get eaten to on current state of the game.
    """
    def determine_goal(self):
        # Check if any 'A' snacks remain
        if any(s.exists for s in self.snacks if s.type == 'A'):
            return 'A'
        # If no 'A' snacks remain, check for 'B' snacks
        if any(s.exists for s in self.snacks if s.type == 'B'):
            return 'B'
        # If no snacks remain
        return None

    """
        Determines if (x, y) is in bounds of map or not.
    """
    def in_bounds(self, x, y):
        return 0 <= x < self.height and 0 <= y < self.width

    """
        Determines if player/ghost can go to (x, y) without hitting a wall or getting out of bounds
    """
    def is_valid(self, x, y):
        # Note: x is row (height), y is col (width)
        return self.in_bounds(x, y) and not self.is_wall[x][y]

    """
        It determines if the game is finished or not.
    """
    def is_goal(self):
        return all(not s.exists for s in self.snacks)
    
    """
        It returns a string form of the map at current state.
    """    
    def get_map(self) -> str:
        height = len(self.is_wall)
        width = len(self.is_wall[0])
        display_grid = [[' ' for _ in range(width)] for _ in range(height)]

        for x in range(height):
            for y in range(width):
                if self.is_wall[x][y]:
                    display_grid[x][y] = 'W'

        for snack in self.snacks:
            if snack.exists:
                display_grid[snack.x][snack.y] = f'{snack.type}'

        for g in self.ghosts:
            gx, gy = g.x, g.y
            display_grid[gx][gy] = f'{g.axis}'

        px, py = self.player
        display_grid[px][py] = 'P'

        map_string = "╔" + "═" * width + "╗" + "\n"
        for row in display_grid:
            map_string += "║" + "".join(row) + "║" + "\n"
        return map_string + "╚" + "═" * width + "╝" + "\n"
    

    """
        Use this method (or any defined method by yourself) to explore next possible states of the game.
    """
    # TODO: 
    def get_next_states(self):
        next_states = []
        moves = {
            "U": (-1, 0),
            "D": (1, 0),
            "L": (0, -1),
            "R": (0, 1)
        }

        for move, (dr, dc) in moves.items():
            new_player_pos = (self.player[0] + dr, self.player[1] + dc)

            # 1. Check for wall collision for Pacman
            if not self.is_valid(new_player_pos[0], new_player_pos[1]):
                continue
            new_ghosts = []
            for g in self.ghosts:
                new_g = deepcopy(g)
                next_g_pos = new_g.get_next_position() 
                
                is_in_radius = True
                if new_g.is_horizontal():
                    is_in_radius = abs(next_g_pos[1] - new_g.center[1]) <= new_g.radius
                else: 
                    is_in_radius = abs(next_g_pos[0] - new_g.center[0]) <= new_g.radius

                if self.is_valid(next_g_pos[0], next_g_pos[1]) and is_in_radius:
                    new_g.set_state(next_g_pos[0], next_g_pos[1], new_g.direction)
                else:
                    new_g.direction *= -1
                    next_g_pos = new_g.get_next_position()
                    if self.is_valid(next_g_pos[0], next_g_pos[1]):
                         new_g.set_state(next_g_pos[0], next_g_pos[1], new_g.direction)
                    else:
                         new_g.set_state(g.x, g.y, new_g.direction)

                new_ghosts.append(new_g)

            collision = False
            for i, new_g in enumerate(new_ghosts):
                old_g_pos = (self.ghosts[i].x, self.ghosts[i].y)
                
                if new_player_pos == (new_g.x, new_g.y):
                    collision = True
                    break
                
                if new_player_pos == old_g_pos and self.player == (new_g.x, new_g.y):
                    collision = True
                    break
            
            if collision:
                continue
            new_snacks = deepcopy(self.snacks)
            current_goal_type = self.determine_goal()
            
            for snack in new_snacks:
                if snack.exists and (snack.x, snack.y) == new_player_pos:
                    # Only eat if it's the correct type
                    if snack.type == current_goal_type:
                        snack.exists = False
                    break

            new_game_state = PacmanGame(
                player=new_player_pos,
                ghosts=new_ghosts,
                snacks=new_snacks,
                is_wall=self.is_wall,
                move_direction=move
            )
            next_states.append(new_game_state)

        return next_states
    
    """
        Use this method (or any defined method by yourself) to represent current state of the game.
    """
    # TODO: 
    def get_state(self):
        """
        Returns a unique, hashable representation of the current game state.
        This includes:
        1. Pacman's position (tuple)
        2. Snacks' existence (tuple of booleans)
        3. Ghosts' positions and directions (tuple of (x, y, dir) tuples)
        """
        player_state = self.player
        snacks_state = tuple(s.exists for s in self.snacks)
        ghosts_state = tuple((g.x, g.y, g.direction) for g in self.ghosts)
        
        return (player_state, snacks_state, ghosts_state)
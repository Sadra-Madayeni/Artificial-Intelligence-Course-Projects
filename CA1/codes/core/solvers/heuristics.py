# Create this file at: core/solvers/heuristics.py

from ..environment.game import PacmanGame
import math

def h_manhattan_nearest(game: PacmanGame):
    """
    Heuristic: Manhattan distance from Pacman to the NEAREST goal snack.
    This is admissible and consistent.
    """
    player_pos = game.player
    goal_type = game.determine_goal()

    if goal_type is None:
        return 0  

    min_dist = math.inf
    found_snack = False

    for snack in game.snacks:
        if snack.exists and snack.type == goal_type:
            found_snack = True
            dist = abs(player_pos[0] - snack.x) + abs(player_pos[1] - snack.y)
            if dist < min_dist:
                min_dist = dist

    return min_dist if found_snack else 0

def h_manhattan_farthest(game: PacmanGame):
    """
    Heuristic: Manhattan distance from Pacman to the FARTHEST goal snack.
    This is admissible and consistent, and generally more informed than h_manhattan_nearest.
    """
    player_pos = game.player
    goal_type = game.determine_goal()

    if goal_type is None:
        return 0  

    max_dist = 0
    found_snack = False

    for snack in game.snacks:
        if snack.exists and snack.type == goal_type:
            found_snack = True
            dist = abs(player_pos[0] - snack.x) + abs(player_pos[1] - snack.y)
            if dist > max_dist:
                max_dist = dist

    return max_dist if found_snack else 0
from ..environment.game import PacmanGame
from copy import deepcopy
import time

"""
    Use this method (or any defined method by yourself) to run DFS algorithm on a given 'game'.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
"""
def dfs_solver(game: PacmanGame, timeout=10):
    start_time = time.time()
    
    stack = [(game, [game.get_info()])]
    
    visited = set()

    while stack:
        if time.time() - start_time > timeout:
            return [game.get_info()]

        current_game, info_path = stack.pop()
        current_state_tuple = current_game.get_state()
        
        if current_state_tuple in visited:
            continue
        visited.add(current_state_tuple)

        if current_game.is_goal():
            return info_path

        for next_game_state in reversed(current_game.get_next_states()):
            new_info_path = info_path + [next_game_state.get_info()]
            stack.append((next_game_state, new_info_path))

    return None
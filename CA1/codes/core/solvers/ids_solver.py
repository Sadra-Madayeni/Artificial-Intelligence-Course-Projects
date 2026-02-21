from ..environment.game import PacmanGame
from copy import deepcopy
import time

"""
    Helper function for IDS: Depth-Limited Search (DLS)
"""
def dls_solver(game: PacmanGame, limit: int, start_time: time, timeout: int):

    stack = [(game, [game.get_info()], 0)]
    
    visited = {}
    visited[game.get_state()] = 0
    
    cutoff_occurred = False

    while stack:
        if time.time() - start_time > timeout:
            return "timeout", None 

        current_game, info_path, depth = stack.pop()

        if current_game.is_goal():
            return "solution", info_path 

        if depth >= limit:
            cutoff_occurred = True
            continue

        for next_game_state in reversed(current_game.get_next_states()):
            next_state_tuple = next_game_state.get_state()
            
            if next_state_tuple not in visited or visited[next_state_tuple] > depth + 1:
                visited[next_state_tuple] = depth + 1
                new_info_path = info_path + [next_game_state.get_info()]
                stack.append((next_game_state, new_info_path, depth + 1))

    if cutoff_occurred:
        return "cutoff", None 
    else:
        return "failure", None 


"""
    Use this method (or any defined method by yourself) to run IDS algorithm on a given 'game' with a given 'max_limit'.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
    It's recommended to use the earlier defined DFS function here.
"""
def ids_solver(game: PacmanGame, max_limit: int = 1000, timeout=10):
    start_time = time.time()

    for depth in range(max_limit):
        if time.time() - start_time > timeout:
            return [game.get_info()] 

        status, result = dls_solver(game, depth, start_time, timeout)
        
        if status == "solution":
            return result
        if status == "timeout":
            return [game.get_info()]
        if status == "failure":
            return None

    return None 
from collections import deque
from ..environment.game import PacmanGame
import time

"""
    Use this method (or any defined method by yourself) to run BFS algorithm on a given 'game'.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
"""
def bfs_solver(game: PacmanGame, timeout=10):
    start_time = time.time()

    q = deque([(game, [game.get_info()])])
    
    visited = set()
    visited.add(game.get_state())

    while q:
        if time.time() - start_time > timeout:
            return [game.get_info()] 

        current_game, info_path = q.popleft()

        # Goal check
        if current_game.is_goal():
            return info_path

        # Explore neighbors
        for next_game_state in current_game.get_next_states():
            next_state_tuple = next_game_state.get_state()
            
            if next_state_tuple not in visited:
                visited.add(next_state_tuple)
                new_info_path = info_path + [next_game_state.get_info()]
                q.append((next_game_state, new_info_path))

    return None 
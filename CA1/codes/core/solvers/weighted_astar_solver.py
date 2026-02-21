import heapq
from ..environment.game import PacmanGame
from .heuristics import *
import time

"""
    This is the core A* implementation that both astar_solver and 
    weighted_astar_solver will use.
"""
def weighted_astar_implementation(game: PacmanGame, heuristic_func, weight: float, timeout=10):
    start_time = time.time()

    start_state = game
    h_start = heuristic_func(start_state)
    f_start = 0 + weight * h_start # 
    
    fringe = [(f_start, h_start, [start_state.get_info()], start_state)]
 
    g_costs = {}
    g_costs[start_state.get_state()] = 0

    while fringe:
        if time.time() - start_time > timeout:
            return [game.get_info()]

        f_cost, h_cost, info_path, current_game = heapq.heappop(fringe)
        
        current_state_tuple = current_game.get_state()
        g_cost = len(info_path) - 1 

        if g_cost > g_costs[current_state_tuple]:
            continue

        if current_game.is_goal():
            return info_path

        for next_game_state in current_game.get_next_states():
            next_state_tuple = next_game_state.get_state()
            new_g_cost = g_cost + 1

            if next_state_tuple not in g_costs or new_g_cost < g_costs[next_state_tuple]:
                g_costs[next_state_tuple] = new_g_cost
                h_new = heuristic_func(next_game_state)
                f_new = new_g_cost + weight * h_new
                
                new_info_path = info_path + [next_game_state.get_info()]
                heapq.heappush(fringe, (f_new, h_new, new_info_path, next_game_state))

    return None 

"""
    Use this method (or any defined method by yourself) to run Weighted A* algorithm on a given 'game' with a given 'heuristic and an weight.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
"""
def weighted_astar_solver(game: PacmanGame, timeout=10):
    WEIGHT = 2.0
    HEURISTIC = h_manhattan_farthest #
    
    return weighted_astar_implementation(game, HEURISTIC, WEIGHT, timeout)
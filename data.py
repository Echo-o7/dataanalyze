import numpy as np
import random as ran

bike_prices = [ 1200, 1100, 1200, 1300, 4500 ]

def game_play_times():
    game_hours = np.random.randint(5, 30, 100)
    game_hours = np.append(game_hours, [np.random.randint(60, 80, 5)])
    return game_hours
def get_waiting_time(mean, std, size):
    wait_times = np.random.normal(mean, std, size)
    return wait_times
def speedrun_times():
    None
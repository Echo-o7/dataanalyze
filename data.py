import numpy as np
import random as ran

bike_prices = [ 1200, 1100, 1200, 1300, 4500 ]

def game_play_time():
    game_hours = np.random.randint(5, 30, 100)
    return game_hours
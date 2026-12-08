import numpy as np
import random as ran
from scipy import stats

def analyze_prices(prices):
    average = np.mean(prices)
    middle = np.median(prices)
    return average, middle

def analyze_game_hours(game_time):
    game_hours_avrage = np.mean(game_time)
    game_hours_middle = np.median(game_time)
    game_hours_common = stats.mode(game_time)
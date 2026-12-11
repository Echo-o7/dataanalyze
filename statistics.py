import numpy as np
import random as ran
from scipy import stats
import data

def analyze_prices(prices):
    average = np.mean(prices)
    middle = np.median(prices)
    common = stats.mode(prices)
    standard = np.std(prices)
    return average, middle, common, standard

def analyze_game_hours():
    game_hours = data.game_play_times()
    game_hours_avrage = np.mean(game_hours)
    game_hours_middle = np.median(game_hours)
    game_hours_common = stats.mode(game_hours)
    return game_hours, game_hours_avrage, game_hours_middle, game_hours_common
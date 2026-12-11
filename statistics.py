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
def analyze_speedrun_times():
    speedrun_times = data.get_speedrun_times()
    speedrun_times_01per = np.percentile(speedrun_times, 0.1)
    speedrun_times_1per = np.percentile(speedrun_times, 1)
    speedrun_times_5per = np.percentile(speedrun_times, 5)
    speedrun_times_10per = np.percentile(speedrun_times, 10)
    speedrun_times_25per = np.percentile(speedrun_times, 25)
    speedrun_times_50per = np.percentile(speedrun_times, 50)
    speedrun_times_75per = np.percentile(speedrun_times, 75)
    speedrun_times_90per = np.percentile(speedrun_times, 90)
    speedrun_times_95per = np.percentile(speedrun_times, 95)
    speedrun_times_99per = np.percentile(speedrun_times, 99)
    speedrun_times_100per = np.percentile(speedrun_times, 100)
    return speedrun_times_01per, speedrun_times_1per, speedrun_times_5per, speedrun_times_10per, speedrun_times_25per, speedrun_times_50per, speedrun_times_75per, speedrun_times_90per, speedrun_times_95per, speedrun_times_99per, speedrun_times_100per
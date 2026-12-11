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
def get_speedrun_times():
    speedrun_times = np.random.normal(110, 2, 125)
    speedrun_times = np.append(speedrun_times, [np.random.normal(130, 4, 75)])
    return speedrun_times
def get_grades():
    low_grades = np.random.randint(15, 30, 10)
    medium_grades = np.random.randint(30, 70, 60)
    high_grades = np.random.randint(70, 95, 30)
    grades = np.append(low_grades, medium_grades, high_grades)
    return grades
def get_pizza():
    low_pizza_slices = np.random.randint(0, 2, 30)
    pizza_slices = np.random.randint(2, 4, 60)
    high_pizza_slices = np.random.randint(4, 7, 10)
    pizza_slices = np.append(pizza_slices, low_pizza_slices); pizza_slices = np.append(pizza_slices, high_pizza_slices)
    return pizza_slices
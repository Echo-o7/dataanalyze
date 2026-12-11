import diagram
from diagram import show_histogram
import data
from data import bike_prices
from data import game_play_times
from data import get_waiting_time
from data import get_speedrun_times
import statistics
from statistics import analyze_prices
from statistics import analyze_game_hours
from statistics import analyze_speedrun_times
import random as ran
import matplotlib.pyplot as plt
import numpy as np
import time

print("Look at the code and choose your path")
part_path = input("Path : ")
print("")

if part_path == "1":
    mean_price, median_price, common_price, standardDeviation = analyze_prices(bike_prices)
    print("Cyklarnas medelpris :", mean_price)
    print("\nCyklarnas medianpris:", median_price)
    print("\nCyklarnas typvärde :", common_price)
    print("\nCyklarnas standard deviation :", standardDeviation)
elif part_path == "2":
    game_hours, game_hours_avrage, game_hours_middle, game_hours_common = statistics.analyze_game_hours()
    print("Alla speltid :", game_hours)
    time.sleep(3)
    show_histogram(game_hours)
    time.sleep(1)
    print("\nMedel speltiden :", game_hours_avrage)
    time.sleep(2)
    show_histogram(game_hours_avrage)
    time.sleep(1)
    print("\nSpeltids median :", game_hours_middle)
    time.sleep(2)
    show_histogram(game_hours_middle)
    time.sleep(1)
    print("\nVanligaste speltid :", game_hours_common)
    time.sleep(2)
    show_histogram(game_hours_common)
elif part_path == "3":
    wait_list_1 = data.get_waiting_time(17, np.random.randint(1, 5, 1), 200)
    print(wait_list_1)
    time.sleep(2)
    show_histogram(wait_list_1)
    time.sleep(0.5)
    wait_list_2 = data.get_waiting_time(17, np.random.randint(7, 13, 1), 200)
    print(wait_list_2)
    time.sleep(2)
    show_histogram(wait_list_2)
elif part_path == "4":
    analyze_speedrun_times()
    print("1:e percentilen :", )
print("")
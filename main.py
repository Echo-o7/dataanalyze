import diagram
from diagram import show_histogram
from diagram import show_pizza_scatter
import data
from data import bike_prices
from data import game_play_times
from data import get_waiting_time
from data import get_speedrun_times
from data import get_grades
from data import get_pizza
import statistiCS
from statistiCS import analyze_prices
from statistiCS import analyze_game_hours
from statistiCS import analyze_speedrun_times
import random as ran
import matplotlib.pyplot as plt
import numpy as np
import time

print("Look at the code and choose your path")
part_path = input("Path : ")
print("")

if part_path == "1": #analyze_prices
    mean_price, median_price, common_price, standardDeviation = analyze_prices(bike_prices)
    print("Cyklarnas medelpris :", mean_price)
    print("\nCyklarnas medianpris:", median_price)
    print("\nCyklarnas typvärde :", common_price)
    print("\nCyklarnas standard deviation :", standardDeviation)
elif part_path == "2": # game_play_times & analyze_game_hours
    game_hours, game_hours_avrage, game_hours_middle, game_hours_common = statistiCS.analyze_game_hours()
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
elif part_path == "3": #get_waiting_time
    wait_list_1 = data.get_waiting_time(17, np.random.randint(1, 5, 1), 200)
    wait_list_1 = np.clip(wait_list_1, 0, None)
    print(wait_list_1)
    time.sleep(2)
    show_histogram(wait_list_1)
    time.sleep(0.5)
    print()
    wait_list_2 = data.get_waiting_time(17, np.random.randint(7, 13, 1), 200)
    wait_list_2 = np.clip(wait_list_2, 0, None)
    print(wait_list_2)
    time.sleep(2)
    show_histogram(wait_list_2)
elif part_path == "4": #get_speedrun_times & analyze_speedrun_times
    speedrun_times_01per, speedrun_times_1per, speedrun_times_5per, speedrun_times_10per, speedrun_times_25per, speedrun_times_50per, speedrun_times_75per, speedrun_times_90per, speedrun_times_95per, speedrun_times_99per, speedrun_times_100per = statistiCS.analyze_speedrun_times()
    print("0.1:e percentilen :", speedrun_times_01per)
    time.sleep(0.7)
    print("1:e percentilen :", speedrun_times_1per)
    time.sleep(0.7)
    print("5:e percentilen :", speedrun_times_5per)
    time.sleep(0.7)
    print("10:e percentilen :", speedrun_times_10per)
    time.sleep(0.7)
    print("25:e percentilen :", speedrun_times_25per)
    time.sleep(0.7)
    print("50:e percentilen :", speedrun_times_50per)
    time.sleep(0.7)
    print("75:e percentilen :", speedrun_times_75per)
    time.sleep(0.7)
    print("90:e percentilen :", speedrun_times_90per)
    time.sleep(0.7)
    print("95:e percentilen :", speedrun_times_95per)
    time.sleep(0.7)
    print("99:e percentilen :", speedrun_times_99per)
    time.sleep(0.7)
    print("100:e percentilen :", speedrun_times_100per)
elif part_path == "5": #get_grades & get_pizza 
    x = data.get_grades()
    y = data.get_pizza()
    time.sleep(0.5)
    print("Antal poäng :", x)
    time.sleep(2)
    print("Antal pizzor :", y)
    time.sleep(2)
    show_pizza_scatter(x, y)
print() 
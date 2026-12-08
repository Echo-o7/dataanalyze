import diagram
from diagram import show_histogram
import data
from data import bike_prices
from data import game_play_times
import statistics
from statistics import analyze_prices
from statistics import analyze_game_hours
import random as ran
import matplotlib.pyplot as plt
import numpy as np

print("Look at the code and choose your path")
part_path = input("Path : ")
print("")

if part_path == "1":
    mean_price, median_price, common_price = analyze_prices(bike_prices)
    print("Cyklarnas medelpris :", mean_price)
    print("\nCyklarnas medianpris:", median_price)
    print("\nCyklarnas typvärde :", common_price)
elif part_path == "2":
    game_hours, game_hours_avrage, game_hours_middle_, game_hours_common = statistics.analyze_game_hours()
    print("Alla speltid :", game_hours)
    print("\nMedel speltiden :", game_hours_avrage)
    print("\nSpeltids median :", game_hours_middle_)
    print("\nVanligaste speltid :", game_hours_common)
elif part_path == "3":
    None
print("")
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

part_path = input("Look at the code and choose your path")

if part_path == "1":
    mean_price, median_price, common_price = analyze_prices(bike_prices)
    print("Medelpris:", mean_price)
    print("\nMedianpris:", median_price)
    print("\nTypvärde:", common_price)
elif part_path == "2":
    None
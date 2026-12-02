import diagram
import data
import statistics
import random as ran
import matplotlib.pyplot as plt
from diagram import show_histogram
from data import price_bike
from statistics import analyze_prices

bike_prices = [ 1200, 1100, 1200, 1300, 4500 ]
price_bike()

mean_price, median_price = analyze_prices(bike_prices)
print("Medelpris:", mean_price)
print("Medianpris:", median_price)

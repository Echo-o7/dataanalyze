import diagram
from diagram import show_histogram
import data
from data import bike_prices
import statistics
from statistics import analyze_prices
import random as ran
import matplotlib.pyplot as plt
import numpy as np

mean_price, median_price = analyze_prices(bike_prices)
print("Medelpris:", mean_price)
print("Medianpris:", median_price)
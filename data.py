import numpy as np
import random as ran
bike_prices = [ 1200, 1100, 1200, 1300, 4500 ]

def price_bike():
    bike_prices = np.round(np.random.normal(1000.0, 500.0, 10))
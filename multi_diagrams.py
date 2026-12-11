import matplotlib.pyplot as plt
import numpy
import data

print("You know the deal, give me a path")
path = input("Path : ") 
if path == "1":
    queue1 = data.get_waiting_time(15, 3, 200)
    queue2 = data.get_waiting_time(15, 20, 200)

    queue1 = numpy.clip(queue1, 0, None)
    queue2 = numpy.clip(queue2, 0, None)

    fig, ax = plt.subplots(1, 2)

    ax[0].hist(queue1, bins=10)
    ax[0].set_title("Standardavvikelse 3")

    ax[1].hist(queue2, bins=50)
    ax[1].set_title("Standardavvikelse 20")

    plt.show()
elif path == "2":
    None
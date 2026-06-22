import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi)
y = np.sin(x)

plot_colors = ['hotpink','darkviolet','mediumblue']
A = 1.
for c in plot_colors:
    plt.plot(x,A*y, c=c)
    A *= 0.6

plt.show()
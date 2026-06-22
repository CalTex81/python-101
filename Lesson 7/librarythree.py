import matplotlib.pyplot as plt

a = [1, 2]
b = [3, 4]
c = [5, 6]

plt.plot(a, b, label='Line 1')
plt.plot(a, c, label='Line 2')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Line Plot')
plt.show() # Important line that displays the plot
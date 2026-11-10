import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 40, 100)

y = np.sin(x)

plt.plot(x, y, color='blue', label='y = sin(x)')

plt.title("Sine Wave Function")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.legend()
plt.grid(True)

plt.show()
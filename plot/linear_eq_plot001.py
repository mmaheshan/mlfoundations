import numpy as np
import matplotlib.pyplot as plt

# Define the linear equation y = mx + c
m = 2
c = 3

# Generate x values
x = np.linspace(-10, 10, 400)   # 400 points between -10 and 10

# Compute y values
y = m * x + c

# Plot the line
plt.plot(x, y, label="y = 2x + 3")

# Add labels and title
plt.xlabel("x")
plt.ylabel("y")
plt.title("Plot of the Linear Equation y = 2x + 3")
plt.grid(True)
plt.legend()

# Show the plot
plt.show()
import numpy as np
import matplotlib.pyplot as plt

# Line 1: y = 10 - x
m1, c1 = -1, 10

# Line 2: y = x - 2
m2, c2 = 1, -2

# Generate x values
x = np.linspace(-10, 10, 400)

# Compute y values
y1 = m1 * x + c1
y2 = m2 * x + c2

# Compute intersection point
x_intersect = (c2 - c1) / (m1 - m2)
y_intersect = m1 * x_intersect + c1

# Plot the lines
plt.plot(x, y1, label="y = 10 - x")
plt.plot(x, y2, label="y = x - 2")

# Plot the intersection point
plt.scatter(x_intersect, y_intersect, color='red', s=80, zorder=5)
plt.annotate(f"({x_intersect:.2f}, {y_intersect:.2f})",
             (x_intersect, y_intersect),
             textcoords="offset points",
             xytext=(10, 10),
             fontsize=10,
             color='red')

# Labels and grid
plt.xlabel("x")
plt.ylabel("y")
plt.title("Intersection of Two Lines")
plt.grid(True)
plt.legend()
plt.show()
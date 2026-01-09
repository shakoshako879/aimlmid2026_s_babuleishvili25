import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import pearsonr

# Data
x = np.array([-10.00, -8.00, -6.00, -4.00, -2.00, -0.80, 2.00, 4.00, 6.00, 8.00])
y = np.array([-3.00, -4.00, -2.00, -1.00, 0.70, -1.00, 3.00, 2.00, 4.00, 0.0])

# Pearson Correlation Calculat
r, p_value = pearsonr(x, y)
print(f"Pearson correlation coefficient r = {r:.4f}")

# Regression line
slope, intercept = np.polyfit(x, y, 1)
y_fit = slope * x + intercept

# Create Graph
fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(x, y, color='blue', label='Data Points')  # Scatter plot
ax.plot(x, y_fit, color='red', linestyle='--', label=f'Regression Line (r={r:.4f})')  # Regression line

# Axis Name
ax.set_xlabel("X Coordinate")
ax.set_ylabel("Y Coordinate")
ax.set_title(f"Correlation Analysis (Pearson r={r:.4f})")

# Design Graph
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend()


plt.savefig("correlation_plot.png")


plt.show()

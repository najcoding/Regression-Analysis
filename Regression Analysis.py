import numpy as np
import matplotlib.pyplot as plt
x = np.array([1, 2, 3, 4, 5])
y = np.array([2.2, 2.8, 3.6, 4.5, 5.1])
coefficients = np.polyfit(x, y, deg=1)
slope, intercept = coefficients
def plot_data_with_regression(x, y, slope, intercept):
   regression_line = slope * x + intercept
   plt.scatter(x, y, color='blue', label='Data Points')
   plt.plot(x, regression_line, color='red', label=f'Regression Line: y={slope:.2f}x+{intercept:.2f}')
   plt.xlabel('X-axis')
   plt.ylabel('Y-axis')
   plt.legend()
   plt.title('Regression Curve')
   plt.show()
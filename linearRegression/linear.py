import numpy as np
import matplotlib.pyplot as plt
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 3, 4, 4, 5])
print(f" x : {x}")
print(f" y : {y}")
mean_x = np.mean(x)
print(f"mean of x {mean_x}")
mean_y = np.mean(y)
print(f"mean of y {mean_y}")
numerator = np.sum((x - mean_x) * (y - mean_y))
print(f"numerator : {numerator}")
denominator = np.sum((x - mean_x)**2)
print(f"denominator {denominator}")
beta1 = numerator / denominator  #slope
print(f"beta1 {beta1}")
beta0 = mean_y - beta1 * mean_x  #C
print(f"beta0 {beta0}")
y_pred = beta0 + beta1 * x   # y = mx+c
print(f"prediction of y {y_pred}")
plt.scatter(x, y, color='blue', label='Data points shivangi')
plt.plot(x, y_pred, color='red', label='Regression Line')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Simple Linear Regression without function - kr.amit singh')
plt.legend()
plt.show()
print(f'y-intercept (beta0): {beta0}')
print(f'slope (beta1): {beta1}')
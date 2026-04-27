import numpy as np
import matplotlib.pyplot as plt
def simple_linear_regression(x, y):
    mean_y = np.mean(y)
    mean_x = np.mean(x)
    numerator = np.sum((x - mean_x) * (y - mean_y))
    denominator = np.sum((x - mean_x)**2)
    beta1 = numerator / denominator
    beta0 = mean_y - beta1 * mean_x 
    return beta0, beta1
def plot_regression_line(x, y, beta0, beta1):
    plt.scatter(x, y, color='blue', label='Data points chirkut')
    y_pred = beta0 + beta1 * x
    plt.plot(x, y_pred, color='red', label='Regression Line boki')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Simple Linear Regression with function - shivangi chaturvedi')
    plt.legend()
    plt.show()


x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 3, 4, 4, 5])
beta0, beta1 = simple_linear_regression(x, y)  # beta0 = intercept  beta1 = num/den
print(f'y-intercept (beta0): {beta0}')
print(f'slope (beta1): {beta1}')
plot_regression_line(x, y, beta0, beta1)
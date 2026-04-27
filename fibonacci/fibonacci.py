def fibonacci(n):
    fib_series = [0, 1]
    for i in range(2, n):
        fib_series.append(fib_series[-1] + fib_series[-2])
    return fib_series

# Example usage
n = int(input("Enter element "))
ans = fibonacci(n)
for i in ans:
    print(f'{i} ')

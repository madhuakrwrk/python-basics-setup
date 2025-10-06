"""
Compare a normal Python loop vs NumPy vectorized computation.
"""
import numpy as np
from time import perf_counter

def sum_squares_loop(n):
    total = 0
    for i in range(n):
        total += i * i
    return total

def sum_squares_numpy(n):
    arr = np.arange(n)
    return int(np.dot(arr, arr))

if __name__ == "__main__":
    n = 2_000_000

    t0 = perf_counter()
    result1 = sum_squares_loop(n)
    print(f"Loop result: {result1}")
    print(f"Time: {perf_counter() - t0:.3f}s\n")

    t0 = perf_counter()
    result2 = sum_squares_numpy(n)
    print(f"NumPy result: {result2}")
    print(f"Time: {perf_counter() - t0:.3f}s\n")

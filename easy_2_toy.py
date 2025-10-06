"""
Toy example: compute simple statistics using NumPy.
"""
import numpy as np

def describe(nums):
    arr = np.array(nums, dtype=float)
    return {
        "count": arr.size,
        "mean": float(arr.mean()),
        "min": float(arr.min()),
        "max": float(arr.max()),
        "std": float(arr.std(ddof=1)),
    }

if __name__ == "__main__":
    data = [3, 1, 4, 1, 5, 9]
    stats = describe(data)
    for k, v in stats.items():
        print(f"{k}: {v:.3f}" if isinstance(v, float) else f"{k}: {v}")
    print("Average is high!" if stats["mean"] > 4 else "Average is low.")

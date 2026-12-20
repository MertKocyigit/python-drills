"""Time the same transformation on the same array, excluding setup."""
from statistics import median
from timeit import repeat
import numpy as np


def by_loop(x):
    result = np.empty_like(x)
    for i, value in enumerate(x):
        result[i] = max(0., value - 12.) * 1.5
    return result


def vectorized(x):
    return np.maximum(0., x - 12.) * 1.5


def main():
    rng = np.random.default_rng(42)
    print("| Values | Loop (ms) | NumPy (ms) | Ratio |")
    print("| ---: | ---: | ---: | ---: |")
    for n in (1_000, 10_000, 100_000):
        x = rng.uniform(0, 40, n)
        np.testing.assert_allclose(by_loop(x), vectorized(x))
        a, b = [median(repeat(lambda: func(x), repeat=7, number=10))*100
                for func in (by_loop, vectorized)]
        print(f"| {n:,} | {a:.4f} | {b:.4f} | {a/b:.1f}× |")


if __name__ == "__main__":
    main()

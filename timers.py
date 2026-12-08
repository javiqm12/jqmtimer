# Timers as decorator and context manager
# 2026-12-08

import time
from contextlib import contextmanager
from functools import wraps


def timethis(func):
    """A decorator that prints the execution time of a function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()

        # Execute the actual function
        result = func(*args, **kwargs)

        end_time = time.perf_counter()
        elapsed_time = end_time - start_time

        print(f"[{func.__name__}] Executed in {elapsed_time:.6f} seconds")
        return result

    return wrapper


@contextmanager
def timer(label: str = "Block"):
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"[{label}] Elapsed: {elapsed:.6f} s")


# --- Example Usage ---

# @timethis
# def heavy_calculation(n):
#     """Simulates a heavy computation."""
#     total = 0
#     for i in range(n):
#         total += i
#     return total
#
# # Test the decorated function
# result = heavy_calculation(10_000_000)
# print(f"Result: {result}")
#
# # Example usage
# with timer("Loop sum"):
#     total = sum(range(10_000_000))

from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    counts = Counter(x)
    max_count = max(counts.values())
    mode = min(k for k, v in counts.items() if v == max_count)
    return {
        "mean": np.mean(x),
        "median" : np.median(x),
        "mode": mode
    }
    
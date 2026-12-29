from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    arr = np.array(x)
    vals, counts = np.unique(arr, return_counts=True)
    ids = np.argmax(counts)
    
    return {
        "mean": arr.mean(),
        "median": np.median(arr),
        "mode": vals[ids] 
    }
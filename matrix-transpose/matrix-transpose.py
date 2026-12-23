import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.array(A)

    old_shape = A.shape
    new_shape = old_shape[::-1]

    result = np.empty(new_shape, dtype=A.dtype)

    for index in np.ndindex(old_shape):
        new_index = index[::-1]
        result[new_index] = A[index]

    return result
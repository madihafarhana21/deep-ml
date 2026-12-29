import numpy as np

def vstack(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Stack 1-D arrays a and b as rows of a (2, n) matrix."""
    # Your code here
    row = np.arange(2)[:, None]
    return (row == 0) * a + (row == 1) * b
    pass

import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    i = np.arange(len(a))
    L = (i[:, None] >= i[None, :]).astype(float)
    return L @ a
    pass

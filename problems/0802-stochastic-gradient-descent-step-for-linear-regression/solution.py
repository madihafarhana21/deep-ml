import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    """
    Perform n_iter steps of stochastic gradient descent on a linear regression
    model with MSE loss, cycling through samples in order.

    Returns the final weight vector as a Python list.
    """

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.array(weights, dtype=float)
    n = X.shape[0]

    for i in range(n_iter):
        x = X[i%n]
        t = y[i%n]
        error = x @ w - t 
        g = 2 * error * x 
        w = w - learning_rate * g 
    return w.tolist()
    pass

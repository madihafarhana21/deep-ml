import numpy as np

def mini_batch_gd_step(X: np.ndarray, y: np.ndarray, weights: np.ndarray, bias: float, batch_indices: list, lr: float) -> np.ndarray:
    """
    Perform one mini-batch gradient descent update step for linear regression with MSE loss.
    Returns a 1D array of length D+1: updated weights followed by updated bias.
    """

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.array(weights, dtype=float)

    Xb = X[batch_indices]
    yb = y[batch_indices]
    m = len(batch_indices) # m is the batch size

    error = Xb @ w + bias - yb
    grad_w = (2/m) * Xb.T @ error # weight gradient 
    grad_b = (2/m) * np.sum(error) # bias gradient 

    new_w = w - lr * grad_w
    new_b = bias - lr * grad_b 
    
    return np.append(new_w, new_b)


    pass

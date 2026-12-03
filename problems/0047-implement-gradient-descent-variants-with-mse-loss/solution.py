import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.array(weights, dtype=float)
    m = X.shape[0]

    if method == 'batch':
        bs = m 
    elif method == 'stochastic':
        bs = 1
    else:
        bs = batch_size

    for _ in range(n_epochs):
        for i in range(0, m, bs):
            Xb = X[i:i+bs]
            yb = y[i:i+bs]
            k = len(yb)
            g = (2/k) * Xb.T @ (Xb @ w - yb)
            w = w- learning_rate * g 
    return w
    pass

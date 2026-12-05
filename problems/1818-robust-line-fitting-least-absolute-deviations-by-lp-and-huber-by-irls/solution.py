import numpy as np
from scipy.optimize import linprog

def lad_fit(X, y):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    N, D = X.shape

    c = np.concatenate([np.zeros(D), np.ones(N)])
    I = np.eye(N)
    A_ub = np.block([[X, -I],
                    [-X, -I]])
    b_ub = np.concatenate([y, -y])

    bounds = [(None, None)] * D + [(0, None)] * N 
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    return res.x[:D]
    pass

def huber_fit(X, y, delta, n_iter):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)

    w = np.linalg.solve(X.T @ X, X.T @ y)

    for _ in range(n_iter):
        r = y - X @ w 
        absr = np.abs(r)
        s = np.where(absr > delta, delta / np.maximum(absr, 1e-12), 1.0)
        Xw = X * s[:, None]
        w = np.linalg.solve(X.T @ Xw, X.T @ (s*y))
    return w
    pass

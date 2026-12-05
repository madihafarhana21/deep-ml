import numpy as np

def posterior(X, y, m0, S0, sigma2):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    m0 = np.asarray(m0, dtype=float)
    S0 = np.asarray(S0, dtype=float)

    S0_inv = np.linalg.inv(S0)
    SN = np.linalg.inv(S0_inv + X.T @ X / sigma2)

    mN = SN @ (S0_inv @ m0 + X.T @ y / sigma2)

    return mN, SN
    pass

def sequential_posterior(X, y, m0, S0, sigma2):
    # return (mN, SN, means)
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    m = np.asarray(m0, dtype=float)
    S = np.asarray(S0, dtype=float)
    means = []

    for n in range(len(y)):
        m, S = posterior(X[n:n+1], y[n:n+1], m, S, sigma2)
        means.append(m)

    return m, S, np.array(means)
    pass

def predictive(X_test, mN, SN, sigma2):
    # return (mean, var)
    X_test = np.asarray(X_test, dtype=float)
    mean = X_test @ mN 
    var = sigma2 + np.sum((X_test @ SN) * X_test, axis=1)

    return mean, var
    pass

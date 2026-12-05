import numpy as np

def ard_fit(X, y, sigma2, n_iter, alpha_cap=1e8):
    # return (m, alpha, log_ev)
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    N, D = X.shape

    alpha = np.ones(D)
    log_ev = []

    def posterior_for(alpha):
        Sigma = np.linalg.inv(np.diag(alpha) + X.T @ X / sigma2)
        m = Sigma @ X.T @ y / sigma2
        return m, Sigma

    for _ in range(n_iter):
        # log evidence with the current alpha
        C = sigma2 * np.eye(N) + (X / alpha) @ X.T 
        sign, logdet = np.linalg.slogdet(C)
        quad = y @ np.linalg.solve(C, y)
        log_ev.append(float(-0.5 * (N * np.log(2 * np.pi) + logdet + quad)))

        # postrior, then update alpha
        m, Sigma = posterior_for(alpha)
        gamma = 1 - alpha * np.diag(Sigma)
        alpha = np.minimum(gamma / np.maximum(m**2, 1e-300), alpha_cap)

    m, _ = posterior_for(alpha)
    return m, alpha, log_ev
    pass

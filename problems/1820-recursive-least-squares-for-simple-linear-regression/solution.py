import numpy as np

def online_simple_regression(xs, ys):
    # return (N, 2) array of (w0, w1) after each point
    
    n = 0
    mx = my = 0.0
    Cxx = Cxy = 0.0 
    out = []

    for x, y in zip(xs, ys):
        n_new = n + 1
        dx = x - mx 
        dy = y - my 
        mx_new = mx + dx / n_new
        my_new = my + dy / n_new
        Cxx = (n * Cxx + dx * (x - mx_new)) / n_new
        Cxy = (n * Cxy + dx * ( y - my_new)) / n_new
        mx, my, n = mx_new, my_new, n_new

        if Cxx == 0:
            w1 = 0.0
        else:
            w1 = Cxy / Cxx 
        w0 = my - w1 * mx 
        out.append([w0, w1])

    return np.array(out)
    pass

import math

def _check(dx, method):
    if dx <= 0:
        raise ValueError("dx should not be 0")
    if method not in ("centered", "forward"):
        raise ValueError("method error")


def first_derivative(f, x, dx, method="centered"):
    """Forward or centered difference estimate of f'(x), as an unrounded float."""
    _check(dx, method)

    if method == "forward":
        return float((f(x+dx) - f(x))/dx)
    return float((f(x+dx) - f(x-dx))/(2*dx))

    pass



def second_derivative(f, x, dx, method="centered"):
    """Forward (two steps right) or centered estimate of f''(x), as an unrounded float."""

    _check(dx, method)

    if method == "forward":
        return float((f(x+2*dx) - 2*f(x+dx) + f(x)) / dx**2)
    return float((f(x+dx) - 2*f(x) + f(x-dx)) / dx**2)
    pass



def observed_order(f, x, exact, dx, method="centered", derivative=1):
    """log2 of the error ratio between steps dx and dx/2, rounded to 2 decimals; None if the method is exact."""

    if derivative == 1:
        est = first_derivative
    elif derivative == 2:
        est = second_derivative
    else:
        raise ValueError("none")

    e1 = abs(est(f, x, dx, method) - exact)
    e2 = abs(est(f, x, dx/2, method) - exact)

    if e1 < 1e-9 or e2 < 1e-9:
        return None
    return round(math.log2(e1/e2), 2)
    pass

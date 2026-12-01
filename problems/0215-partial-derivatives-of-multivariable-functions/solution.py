import numpy as np

def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> tuple[float, ...]:
    """
    Compute partial derivatives of multivariable functions.
    
    Args:
        func_name: Function identifier
            'poly2d': f(x,y) = x²y + xy²
            'exp_sum': f(x,y) = e^(x+y)
            'product_sin': f(x,y) = x·sin(y)
            'poly3d': f(x,y,z) = x²y + yz²
            'squared_error': f(x,y) = (x-y)²
        point: Point (x, y) or (x, y, z) at which to evaluate
    
    Returns:
        Tuple of partial derivatives (∂f/∂x, ∂f/∂y, ...) at point
    """
    # Your code here
    if func_name == 'poly2d':
        x, y = point
        return (float(2*x*y + y**2), float(x**2 + 2*x*y))

    if func_name == 'exp_sum':
        x, y = point 
        e = np.exp(x+y)
        return (float(e), float(e))
    
    if func_name == 'product_sin':
        x, y = point 
        return (float(np.sin(y)), x*np.cos(y))
    
    if func_name == 'poly3d':
        x, y, z = point 
        return (float(2*x*y), float(x**2 + z**2), float(2*y*z))
    
    if func_name == 'squared_error':
        x, y = point 
        return (float(2*(x-y)), float(-2*(x-y)))

    raise ValueError(f"unknown func: {func_name}")



    pass
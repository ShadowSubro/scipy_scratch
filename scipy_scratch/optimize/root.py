def newton(f, x0, tol=1e-7, max_iter=100):
    '''Finds the roots of a scaler function using Newton-Raphson'''
    x = float(x0)
    h = 1e-5 # Step size for the derivative (Also taken as lim h -> 0)

    for _ in range(max_iter):
        # Value of f(x) at x
        fx = f(x)
        if abs(fx) < tol:
            return x

        # Approximation of the derivative
        df = (f(x+h) - f(x-h)) / (2*h)
        if df == 0:
            raise ZeroDivisionError("Derivative of the function became zero and cannot be calculated.")

        # Newton-Raphson equation
        x = x - (fx/df)
    
    raise RuntimeError("Failed to converge with max iterations")
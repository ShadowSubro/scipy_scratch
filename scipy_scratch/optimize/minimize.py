import numpy as np

def gradient(f, x, h=1e-5):
    x = np.asarray(x, dtype=float)
    grad = np.zeros_like(x)
    for i in range(len(x)):
        x_plus, x_minus = x.copy(), x.copy()
        x_plus[i] += h
        x_minus[i] -= h
        grad[i] = (f(x_plus) - f(x_minus)) / (2 * h)
    return grad

def line_search_wolfe(f, x, d, g0, h=1e-5, alpha=1.0, beta1=1e-4, beta2=0.9, max_iter=100):
    phi0 = f(x)
    phi_prime0 = np.dot(g0, d)
    
    if phi_prime0 >= 0:
        return 0.0

    alpha_lo, alpha_hi = 0.0, None
    alpha0 = alpha
    phi_prev = phi0

    for i in range(max_iter):
        x_curr = x + alpha0 * d
        phi_a = f(x_curr)
        
        # Armijo condition check
        if np.isnan(phi_a) or phi_a > phi0 + beta1 * alpha0 * phi_prime0 or (phi_a >= phi_prev and i > 0):
            alpha_hi = alpha0
        else:
            g_curr = gradient(f, x_curr, h)
            phi_prime_a = np.dot(g_curr, d)
            
            # Curvature condition check
            if abs(phi_prime_a) <= -beta2 * phi_prime0:
                return alpha0
            
            if phi_prime_a >= 0:
                alpha_hi = alpha0
            else:
                alpha_lo = alpha0

        if alpha_hi is None:
            alpha0 *= 2.0
        else:
            alpha0 = (alpha_lo + alpha_hi) / 2.0
            
        if abs(alpha_lo - (alpha_hi if alpha_hi is not None else alpha0)) < 1e-10:
            break

        phi_prev = phi_a

    return alpha0

def minimize(f, x0, max_iter=2000, h=1e-5, alpha=1.0, beta1=1e-4, beta2=0.9, tol=1e-5):
    x = np.array(x0, dtype=float)
    n = len(x)
    B = np.eye(n)
    
    g = gradient(f, x, h)
    
    for _ in range(max_iter):
        if np.linalg.norm(g) < tol:
            break

        d = -B @ g

        step = line_search_wolfe(f, x, d, g, h=h, alpha=alpha, beta1=beta1, beta2=beta2)
        
        # Fallback reset to steepest descent if line search fails
        if step == 0.0:
            B = np.eye(n)
            d = -g
            step = line_search_wolfe(f, x, d, g, h=h, alpha=1e-3, beta1=beta1, beta2=beta2)
            if step == 0.0:
                break

        s = step * d
        x_new = x + s
        
        g_new = gradient(f, x_new, h)
        y = g_new - g
        
        ys = np.dot(y, s)
        if ys > 1e-10:
            I = np.eye(n)
            rho = 1.0 / ys
            B = (I - rho * np.outer(s, y)) @ B @ (I - rho * np.outer(y, s)) + rho * np.outer(s, s)

        x = x_new
        g = g_new

    return {'x': x, 'fun': f(x)}
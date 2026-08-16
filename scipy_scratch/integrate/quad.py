def S(f, a, b):
    """Applying Simpson's Rule"""
    h = (b-a)/2
    return (h/3)*(f(a) + 4*f(a+h) + f(b))

def quad(f, a, b, tol=1e-7):
    """Adaptive Simpson's Quadrature for numeric integrals"""
    def rec_quad(f, a, b, tol, whole):
        c = (a+b)/2
        S1 = S(f, a, c)
        S2 = S(f, c, b)
        E2 = (S2 + S1 - whole)/15
        if abs(E2) < tol:
            answer = S2 + S1 + E2
            return answer
        else:
            answer = rec_quad(f, a, c, tol/2, S1) + rec_quad(f, c, b, tol/2, S2)
            return answer

    init_estimate = S(f, a, b)
    return rec_quad(f, a, b, tol, init_estimate)
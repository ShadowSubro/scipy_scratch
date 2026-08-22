def det(A):
    """Solves for determinant of a matrix using Gaussian Elimination with Partial Pivoting."""
    n = len(A)
    U = [row[:] for row in A]

    P = 1
    for i in range(n):
        # Pivot Selection
        max_row = i
        max_val = abs(U[i][i])
        for r in range(i,n):
            val = abs(U[r][i])
            if val > max_val:
                max_val = val
                max_row = r
        U[i], U[max_row] = U[max_row], U[i]
        P *= -1
        pivot = U[i][i]

        if abs(pivot) < 1e-12:
            raise ValueError("Matrix is singular or near-singular.")

        # Selecting rows under the pivot points
        for j in range(i+1, n):
            factor = U[j][i] / pivot
            # Simplifying the rows by making the values under pivot point 0
            for k in range(i, n):
                U[j][k] -= factor * U[i][k]

    det_U = 1
    for i in range(n):
        det_U *= U[i][i]
    
    return det_U * P
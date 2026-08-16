def solve(A,b):
    '''Solves the linear equation Ax=b using Gaussian Elimination'''
    n = len(A)

    # Creating an augmented matrix
    M = [A[i][:] + [b[i]] for i in range(n)]

    # Forward Elimination
    for i in range(n):
        # Pivot selection
        max_row = i
        max_val = abs(M[i][i])
        for r in range(i,n):
            val = abs(M[r][i])
            if val > max_val:
                max_val = val
                max_row = r
        M[i], M[max_row] = M[max_row], M[i]
        pivot = M[i][i]

        if abs(pivot) < 1e-12:
            raise ValueError("Matrix is singular or near-singular.")

        # Selecting rows unger the pivot points
        for j in range(i+1, n):
            factor = M[j][i] / pivot
            # Simplifying the rows by making the values under pivot point 0
            for k in range(i, n+1):
                M[j][k] -= factor * M[i][k]

    # Bacward Substitution
    x = [0] * n
    for i in range(n-1, -1, -1):
        total = M[i][n]
        for j in range(i+1, n):
            x_j = x[j]
            co_ef = -M[i][j]
            total += co_ef * x_j
        x[i] = total/M[i][i]

    return x
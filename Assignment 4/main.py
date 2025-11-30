def sparse_pack(A):
    """
    Convert a dense matrix A into CSR/CRS format.
    
    Returns:
        Ax: list of nonzero values
        Aj: list of column indices of each entry in Ax
        Ap: row pointer array of length m+1
    """
    m = len(A)
    n = len(A[0]) if m > 0 else 0
    
    Ax = []        # nonzero values
    Aj = []        # column indices
    Ap = [0] * (m + 1)  # row pointers
    
    count = 0
    for i in range(m):
        Ap[i] = count    # row i starts at index count
        for j in range(n):
            if A[i][j] != 0:
                Ax.append(A[i][j])
                Aj.append(j)       # zero-based column index
                count += 1
    Ap[m] = count  # end pointer = total number of nonzeros
    
    return Ax, Aj, Ap

def sparse_unpack(Ax, Aj, Ap):
    """
    Reconstruct the dense matrix A from CRS arrays.
    
    Args:
        Ax: nonzero values
        Aj: column indices
        Ap: row pointer array
    
    Returns:
        A: reconstructed dense matrix
    """
    m = len(Ap) - 1
    n = max(Aj) + 1 if len(Aj) > 0 else 0
    
    # initialize dense matrix
    A = [[0 for _ in range(n)] for _ in range(m)]
    
    for i in range(m):
        start = Ap[i]
        end = Ap[i + 1]
        for k in range(start, end):
            col = Aj[k]
            A[i][col] = Ax[k]
    
    return A

A = [
    [1, 0, 0, 2, 0],
    [3, 4, 0, 5, 0],
    [6, 0, 7, 8, 9],
    [0, 0, 10, 11, 0],
    [0, 0, 0, 0, 12]
]

Ax, Aj, Ap = sparse_pack(A)
print("Ax =", Ax)
print("Aj =", Aj)
print("Ap =", Ap)

A_reconstructed = sparse_unpack(Ax, Aj, Ap)
print("A Initial Matrix=", A)
print("A reconstructed =", A_reconstructed)

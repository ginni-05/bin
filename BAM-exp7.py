def get_vector(name, size):
    print(f"\nEnter {size} bipolar values (+1 or -1) for {name}:")
    while True:
        values = input().strip().split()
        if len(values) != size:
            print(f"Enter exactly {size} values.")
            continue
        try:
            vec = [int(v) for v in values]
            if all(v in [-1, 1] for v in vec):
                return vec
            else:
                print("Only +1 or -1 allowed.")
        except ValueError:
            print("Invalid input, try again.")


def outer_product(X, Y):
    result = []
    for i in range(len(X)):
        row = []
        for j in range(len(Y)):
            row.append(X[i] * Y[j])
        result.append(row)
    return result


def add_matrix(A, B):
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)
    return result


def mat_vec_mul(M, V):
    result = []
    for i in range(len(M)):
        total = 0
        for j in range(len(V)):
            total += M[i][j] * V[j]
        result.append(total)
    return result


def transpose(M):
    t = []
    for j in range(len(M[0])):
        row = []
        for i in range(len(M)):
            row.append(M[i][j])
        t.append(row)
    return t


def sign(x):
    if x > 0:
        return 1
    elif x < 0:
        return -1
    else:
        return 1


def apply_activation(vec):
    return [sign(v) for v in vec]


def print_matrix(name, M):
    print(f"\n{name}:")
    for r in M:
        print(r)


# MAIN PROGRAM
print("=== BAM Network Construction and Recall (E & F Example) ===")

n = int(input("Enter size of input vector X: "))
m = int(input("Enter size of output vector Y: "))

# Input two pattern pairs
print("\n--- Pattern 1 (E) ---")
X1 = get_vector("Input pattern X1", n)
Y1 = get_vector("Target pattern Y1", m)

print("\n--- Pattern 2 (F) ---")
X2 = get_vector("Input pattern X2", n)
Y2 = get_vector("Target pattern Y2", m)

# Compute W1, W2, and total W
W1 = outer_product(X1, Y1)
W2 = outer_product(X2, Y2)
W_total = add_matrix(W1, W2)

# Display
print_matrix("Weight Matrix W1 (X1→Y1)", W1)
print_matrix("Weight Matrix W2 (X2→Y2)", W2)
print_matrix("Total Weight Matrix W = W1 + W2", W_total)

# FORWARD TEST (X → Y)
print("\n=== Testing X → Y Direction (Forward Direction) ===")

print("\nTest with X1 pattern (E):")
Y_in = mat_vec_mul(transpose(W_total), X1)  # Y_in = W^T * X
print("Y_in (net input):", Y_in)
Y_out = apply_activation(Y_in)
print("Y_out (after activation):", Y_out)

print("\nTest with X2 pattern (F):")
Y_in = mat_vec_mul(transpose(W_total), X2)  # Y_in = W^T * X
print("Y_in (net input):", Y_in)
Y_out = apply_activation(Y_in)
print("Y_out (after activation):", Y_out)

# BACKWARD TEST (Y → X)
print("\n=== Testing Y → X Direction (Recall) ===")

print("\nRecall X from Y1:")
X_in = mat_vec_mul(W_total, Y1)  # X_in = W * Y
print("X_in (net input):", X_in)
X_out = apply_activation(X_in)
print("X_out (after activation):", X_out)

print("\nRecall X from Y2:")
X_in = mat_vec_mul(W_total, Y2)  # X_in = W * Y
print("X_in (net input):", X_in)
X_out = apply_activation(X_in)
print("X_out (after activation):", X_out)
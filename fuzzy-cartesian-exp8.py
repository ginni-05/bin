
def fuzzy_cartesian_product(A, B):
    R = {}
    print("\nFuzzy Cartesian Product R = A × B (min operator):")
    for x in A:
        for y in B:
            R[(x, y)] = min(A[x], B[y])
            print(f"μR({x}, {y}) = min({A[x]}, {B[y]}) = {R[(x, y)]}")
    return R


def display_relation_matrix(A, B, R):
    A_list = list(A.keys())
    B_list = list(B.keys())

    print("\nFuzzy Relation Matrix (R = A × B):\n")
    print("        ", end="")
    for y in B_list:
        print(f"{y:>8}", end="")
    print()
    print("-" * (10 + 8 * len(B_list)))

    for x in A_list:
        print(f"{x:>5} |", end="")
        for y in B_list:
            print(f"{R[(x, y)]:8.3f}", end="")
        print()


# ---------------------------
# Main Program (YOUR STYLE)
# ---------------------------

A = {}
B = {}

# Input for fuzzy set A
n = int(input("Enter number of elements in fuzzy set A: "))
for i in range(n):
    x = float(input(f"Enter x{i+1} value: "))
    a = float(input(f"Enter membership value for {x}: "))
    A[x] = a

# Input for fuzzy set B
m = int(input("Enter number of elements in fuzzy set B: "))
for i in range(m):
    y = float(input(f"Enter y{i+1} value: "))
    b = float(input(f"Enter membership value for {y}: "))
    B[y] = b

# Cartesian Product
R = fuzzy_cartesian_product(A, B)

# Display Matrix
display_relation_matrix(A, B, R)

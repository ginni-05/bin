def max_product_composition(A, R, B_elements, C_elements):
    result = {}

    print("\n--- Max-Product Composition (A ○ R) ---\n")

    for a in A:  # for each x in A
        for c in C_elements:  # for each z in C domain
            values = []
            print(f"\nFor pair ({a}, {c}):")

            for b in B_elements:  # intermediate variable y
                product_val = A[a] * R[(b, c)]
                values.append(product_val)
                print(f"A[{a}] * R[{b},{c}] = {A[a]} * {R[(b,c)]} = {product_val}")

            max_val = max(values)
            result[(a, c)] = max_val
            print(f"max{values} = {max_val}")

    return result


def display_composition_matrix(A, C_elements, result):
    print("\nMax-Product Composition Matrix (A ○ R):\n")

    print("        ", end="")
    for z in C_elements:
        print(f"{z:>8}", end="")
    print()
    print("-" * (10 + 8 * len(C_elements)))

    for a in A:
        print(f"{a:>5} |", end="")
        for z in C_elements:
            print(f"{result[(a, z)]:8.3f}", end="")
        print()


# ----------------------------
#   MAIN PROGRAM (YOUR STYLE)
# ----------------------------

# Input fuzzy set A
A = {}
n = int(input("Enter number of elements in fuzzy set A: "))
for i in range(n):
    x = float(input(f"Enter x{i+1}: "))
    a = float(input(f"Enter membership A({x}): "))
    A[x] = a

# Input fuzzy set B (intermediate)
B = {}
m = int(input("\nEnter number of elements in fuzzy set B: "))
for i in range(m):
    y = float(input(f"Enter y{i+1}: "))
    b = float(input(f"Enter membership B({y}): "))
    B[y] = b

# Input fuzzy set C
C = {}
p = int(input("\nEnter number of elements in fuzzy set C: "))
for i in range(p):
    z = float(input(f"Enter z{i+1}: "))
    c = float(input(f"Enter membership C({z}): "))
    C[z] = c

# Input fuzzy relation R (B × C)
print("\nEnter relation matrix R (using B as rows and C as columns):")
R = {}
for b in B:
    for c in C:
        r = float(input(f"Enter R({b}, {c}): "))
        R[(b, c)] = r

# Perform max-product composition
result = max_product_composition(A, R, list(B.keys()), list(C.keys()))

# Display matrix
display_composition_matrix(A, list(C.keys()), result)

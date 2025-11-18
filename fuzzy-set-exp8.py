import math

# union function
def union(A, B):
    result = {}
    for x in A:
        result[x] = max(A[x], B[x])
    return result

# intersection function
def intersection(A, B):
    result = {}
    for x in A:
        result[x] = min(A[x], B[x])
    return result

# complement
def complement(A):
    result = {}
    for x in A:
        result[x] = 1 - A[x]
    return result

# display function
def displayResult(name, fuzzyset):
    print(f"\n{name} = {{", end=" ")
    for x, val in fuzzyset.items():
        print(f"{val:.3f}@{x}", end=" ")
    print("}")

# main program
A = {}
B = {}
x_values = []

n = int(input("Enter number of items in fuzzy set: "))

for i in range(n):
    x = float(input(f"Enter x{i+1} value: "))
    A[x] = float(input("Enter membership value of A: "))
    x_values.append(x)
    B[x] = float(input("Enter membership value of B: "))

# display results
displayResult("A", A)
displayResult("B", B)
displayResult("A U B", union(A, B))
displayResult("A ∩ B", intersection(A, B))
displayResult("A'", complement(A))
displayResult("B'", complement(B))

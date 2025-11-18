import math

# Function to calculate Euclidean distance (no sqrt needed)
def euclidean_distance(v1, v2):
    return sum((a - b) ** 2 for a, b in zip(v1, v2))

# ---- INPUT SECTION ----

alpha = float(input("Enter learning rate: "))
epochs = int(input("Enter number of epochs: "))
n = int(input("Enter number of input vectors: "))
dim = int(input("Enter dimension of each vector: "))

# Input vectors and classes
vectors = []
targets = []

print("\n--- Enter Input Vectors and Their Classes ---")
for i in range(n):
    vec = []
    print(f"\nVector {i+1}:")
    for d in range(dim):
        val = float(input(f"  x{d+1}: "))
        vec.append(val)
    cls = int(input(f"  Enter class for Vector {i+1}: "))
    vectors.append(vec)
    targets.append(cls)

# Codebook vectors
k = int(input("\nEnter number of codebook vectors: "))

codebooks = []
labels = []

print("\n--- Enter Initial Codebook Vectors and Their Classes ---")
for i in range(k):
    cb = []
    print(f"\nCodebook {i+1}:")
    for d in range(dim):
        val = float(input(f"  w{d+1}: "))
        cb.append(val)
    lab = int(input(f"  Enter class for Codebook {i+1}: "))
    codebooks.append(cb)
    labels.append(lab)

# ---- LVQ TRAINING ----

for epoch in range(epochs):
    print(f"\n===== Epoch {epoch+1} =====")

    for x, t in zip(vectors, targets):
        # Find nearest codebook
        dists = [euclidean_distance(x, cb) for cb in codebooks]
        idx = dists.index(min(dists))  # BMU

        # Update selected codebook
        updated = []
        if labels[idx] == t:
            # Move closer
            for cb, xi in zip(codebooks[idx], x):
                updated.append(round(cb + alpha * (xi - cb), 3))
        else:
            # Move away
            for cb, xi in zip(codebooks[idx], x):
                updated.append(round(cb - alpha * (xi - cb), 3))

        codebooks[idx] = updated

    # Print after each epoch
    for j, cb in enumerate(codebooks):
        print(f" Codebook {j+1}: {cb}, Class = {labels[j]}")

# ---- FINAL OUTPUT ----

print("\n===== Final Codebook Vectors =====")
for j, cb in enumerate(codebooks):
    print(f" Codebook {j+1}: {cb}, Class = {labels[j]}")

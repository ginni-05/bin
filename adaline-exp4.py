# Dot product function
def dot_product(w, x):
    return sum(w[i] * x[i] for i in range(len(w)))

# Training data (bias included)
X = [
    [1,  1, 1],   # x1, x2, bias
    [1, -1, 1],
    [-1, 1, 1],
    [-1, -1, 1]
]

T = [1, 1, 1, -1]       # Target output
weights = [0.1, 0.1, 0.1]   # w1, w2, b
eta = 0.1
epochs = 5

print("Training Adaline (Bipolar OR) using Dot Product (No NumPy)\n")

for epoch in range(1, epochs + 1):
    print(f"\nEPOCH {epoch}")
    print(f"{'x1':^5}{'x2':^5}{'t':^5}{'yin':^10}{'error':^10}"
          f"{'Δw1':^10}{'Δw2':^10}{'Δb':^10}{'w1':^10}{'w2':^10}{'b':^10}")

    mse = 0

    for i in range(len(X)):
        x = X[i]
        t = T[i]

        yin = dot_product(weights, x)
        error = t - yin

        # weight update rule
        delta_w = [eta * error * x[j] for j in range(3)]

        # update weights
        weights = [weights[j] + delta_w[j] for j in range(3)]
        mse += error ** 2

        print(f"{x[0]:^5}{x[1]:^5}{t:^5}{yin:^10.3f}{error:^10.3f}"
              f"{delta_w[0]:^10.3f}{delta_w[1]:^10.3f}{delta_w[2]:^10.3f}"
              f"{weights[0]:^10.3f}{weights[1]:^10.3f}{weights[2]:^10.3f}")

    mse /= len(X)
    print(f"\nMean Squared Error after Epoch {epoch}: {mse:.4f}")

print("\nFinal Truth Table (After Training)")
print(f"{'x1':^5}{'x2':^5}{'Target':^10}{'Output':^10}")
print("-" * 32)

for i in range(len(X)):
    yin = dot_product(weights, X[i])
    y = 1 if yin >= 0 else -1
    print(f"{X[i][0]:^5}{X[i][1]:^5}{T[i]:^10}{y:^10}")

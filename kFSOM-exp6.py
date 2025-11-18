import random

# Function to calculate Euclidean distance
def distance(vec1, vec2):
    dist = 0
    for i in range(len(vec1)):
        diff = vec1[i] - vec2[i]
        dist += diff * diff
    return dist

# Kohonen SOM implementation
def kohonen(input_matrix, weight_matrix, n_inputs, n_clusters, epochs, learning_rate):
    for epoch in range(1, epochs + 1):

        for i in range(n_inputs):
            x = input_matrix[i]

            # Find BMU (winner neuron)
            min_dist = float('inf')
            winner_index = 0

            for j in range(n_clusters):
                d = distance(x, weight_matrix[j])
                if d < min_dist:
                    min_dist = d
                    winner_index = j

            # Update winner neuron's weights
            for k in range(len(x)):
                w_old = weight_matrix[winner_index][k]
                w_new = w_old + learning_rate * (x[k] - w_old)
                weight_matrix[winner_index][k] = round(w_new, 3)

        # Print weight matrix after each epoch
        print(f"\nEpoch {epoch} Weight Matrix:")
        for row in weight_matrix:
            print(row)

# -------- Main Program --------

n_inputs = int(input("Enter number of input vectors: "))
dim = int(input("Enter dimension of each input vector: "))
n_clusters = int(input("Enter number of clusters (neurons): "))

# Initialize weight matrix randomly
weight_matrix = []
for i in range(n_clusters):
    row = []
    for j in range(dim):
        row.append(round(random.uniform(0.1, 0.9), 2))
    weight_matrix.append(row)

# Take input vectors cleanly (like your fuzzy code)
input_matrix = []
for i in range(n_inputs):
    vector = []
    print(f"\nEnter values for Input Vector {i+1}:")
    for j in range(dim):
        val = float(input(f"  x{j+1}: "))
        vector.append(val)
    input_matrix.append(vector)

epochs = int(input("\nEnter number of epochs: "))
learning_rate = float(input("Enter learning rate (0 < lr < 1): "))

kohonen(input_matrix, weight_matrix, n_inputs, n_clusters, epochs, learning_rate)
1
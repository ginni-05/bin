import math

def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))

def derivative_sigmoid(s):
    return s * (1 - s)

# common information
eta = float(input("Enter learning rate: "))
bias = 1.0
t = float(input("Enter target output: "))
epochs = int(input("Enter number of epochs: "))

# input layer information
x1 = int(input("Enter x1 (0 or 1): "))
x2 = int(input("Enter x2 (0 or 1): "))
X = [float(x1), float(x2), bias]

print("\n--- Enter weights for input → hidden layer ---")

# z1
w_x1z1 = float(input("Enter w_x1z1: "))
w_x2z1 = float(input("Enter w_x2z1: "))
w_biasz1 = float(input("Enter w_biasz1: "))

# z2
w_x1z2 = float(input("Enter w_x1z2: "))
w_x2z2 = float(input("Enter w_x2z2: "))
w_biasz2 = float(input("Enter w_biasz2: "))

W_input_hidden = [
    [w_x1z1, w_x2z1, w_biasz1],  # weights to z1
    [w_x1z2, w_x2z2, w_biasz2]   # weights to z2
]

print("\n--- Enter weights for hidden → output layer ---")
w_z1y = float(input("Enter w_z1y: "))
w_z2y = float(input("Enter w_z2y: "))
w_biasy = float(input("Enter w_biasy: "))

W_hidden_output = [w_z1y, w_z2y, w_biasy]

# training loop
for epoch in range(1, epochs + 1):

    # forward pass
    net_z1 = W_input_hidden[0][0]*X[0] + W_input_hidden[0][1]*X[1] + W_input_hidden[0][2]*X[2]
    net_z2 = W_input_hidden[1][0]*X[0] + W_input_hidden[1][1]*X[1] + W_input_hidden[1][2]*X[2]

    z1 = sigmoid(net_z1)
    z2 = sigmoid(net_z2)

    net_y = W_hidden_output[0]*z1 + W_hidden_output[1]*z2 + W_hidden_output[2]*bias
    y = sigmoid(net_y)

    error = t - y

    # backprop deltas
    delta_y = error * derivative_sigmoid(y)
    delta_z1 = derivative_sigmoid(z1) * delta_y * W_hidden_output[0]
    delta_z2 = derivative_sigmoid(z2) * delta_y * W_hidden_output[1]

    # update output weights
    W_hidden_output[0] += eta * delta_y * z1
    W_hidden_output[1] += eta * delta_y * z2
    W_hidden_output[2] += eta * delta_y

    # update hidden weights (z1 row)
    W_input_hidden[0][0] += eta * delta_z1 * X[0]
    W_input_hidden[0][1] += eta * delta_z1 * X[1]
    W_input_hidden[0][2] += eta * delta_z1

    # update hidden weights (z2 row)
    W_input_hidden[1][0] += eta * delta_z2 * X[0]
    W_input_hidden[1][1] += eta * delta_z2 * X[1]
    W_input_hidden[1][2] += eta * delta_z2

# final results
print("\n--- Training finished ---")
print(f"Final z1 = {z1:.6f}, z2 = {z2:.6f}, y = {y:.6f}, Error = {error:.6f}")

print("\nUpdated Weights:")
print(f"w_x1z1 = {W_input_hidden[0][0]:.6f}, w_x2z1 = {W_input_hidden[0][1]:.6f}, b_z1 = {W_input_hidden[0][2]:.6f}")
print(f"w_x1z2 = {W_input_hidden[1][0]:.6f}, w_x2z2 = {W_input_hidden[1][1]:.6f}, b_z2 = {W_input_hidden[1][2]:.6f}")
print(f"w_z1y = {W_hidden_output[0]:.6f}, w_z2y = {W_hidden_output[1]:.6f}, b_y = {W_hidden_output[2]:.6f}")

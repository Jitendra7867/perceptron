# And gate implementation using perceptron
def step(x):
    if x >= 0:
        return 1
    else:
        return 0
    

def perceptron(x1, x2, w1, w2, b):
    linear_output = w1 * x1 + w2 * x2 + b
    y_pred = step(linear_output)
    return y_pred

print(perceptron(0, 0, 1, 1, -1.5))  #  0
print(perceptron(0, 1, 1, 1, -1.5))  #  0
print(perceptron(1, 0, 1, 1, -1.5))  #  0
print(perceptron(1, 1, 1, 1, -1.5))  #  1
import numpy as np
from sklearn.metrics import accuracy_score

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

class MultiLayerNeuralNetwork:
    def __init__(self, input_dim, hidden_dim, output_dim, lr=0.1):
        self.lr = lr
        np.random.seed(42)
        self.w_input_hidden = np.random.uniform(size=(input_dim, hidden_dim))
        self.b_hidden = np.zeros((1, hidden_dim))
        self.w_hidden_output = np.random.uniform(size=(hidden_dim, output_dim))
        self.b_output = np.zeros((1, output_dim))

    def forward(self, X):
        self.hidden_linear = np.dot(X, self.w_input_hidden) + self.b_hidden
        self.hidden_act = sigmoid(self.hidden_linear)
        self.output_linear = np.dot(self.hidden_act, self.w_hidden_output) + self.b_output
        self.output_act = sigmoid(self.output_linear)
        return self.output_act

    def train(self, X, y, epochs=1000):
        for _ in range(epochs):
            # Forward
            output = self.forward(X)

            # Backward Propagation
            error_output = y - output
            d_output = error_output * sigmoid_derivative(output)

            error_hidden = d_output.dot(self.w_hidden_output.T)
            d_hidden = error_hidden * sigmoid_derivative(self.hidden_act)

            # Update weights and biases
            self.w_hidden_output += self.hidden_act.T.dot(d_output) * self.lr
            self.b_output += np.sum(d_output, axis=0, keepdims=True) * self.lr
            self.w_input_hidden += X.T.dot(d_hidden) * self.lr
            self.b_hidden += np.sum(d_hidden, axis=0, keepdims=True) * self.lr

    def predict(self, X):
        prob = self.forward(X)
        return np.where(prob >= 0.5, 1, 0)

def main():
    print("--- 11. Multi-Layer Neural Network (Solving XOR Problem) ---")
    # XOR truth table
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([[0], [1], [1], [0]])

    mlp = MultiLayerNeuralNetwork(input_dim=2, hidden_dim=4, output_dim=1, lr=0.5)
    print("Training MLP model for 1000 epochs...")
    mlp.train(X, y, epochs=1000)

    predictions = mlp.predict(X)
    print("\nActual Targets:\n", y.ravel())
    print("MLP Predictions:\n", predictions.ravel())
    print(f"Accuracy: {accuracy_score(y, predictions) * 100:.2f}%")

if __name__ == "__main__":
    main()

import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix

class Perceptron:
    def __init__(self, learning_rate=0.1, epochs=20):
        self.lr = learning_rate
        self.epochs = epochs
        self.weights = None
        self.bias = None

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0

        for _ in range(self.epochs):
            for idx, x_i in enumerate(X):
                linear_output = np.dot(x_i, self.weights) + self.bias
                y_predicted = 1 if linear_output >= 0 else 0

                error = y[idx] - y_predicted
                update = self.lr * error
                self.weights += update * x_i
                self.bias += update

    def predict(self, X):
        linear_output = np.dot(X, self.weights) + self.bias
        return np.where(linear_output >= 0, 1, 0)


def main():
    print("--- 10.1 Feature Selection (Relevant Information) ---")
    data = np.array([
        [1, 25, 0, 1],
        [2, 30, 1, 1],
        [3, 45, 0, 0],
        [4, 50, 1, 0]
    ])
    print("Raw Features: [ID, Age, IncomeLevel]")
    relevant_features = data[:, 1:3]
    print("Filtered Out Irrelevant ID column. Relevant Features:\n", relevant_features)

    print("\n--- 10.2 & 10.3 Perceptron Learning for Binary Classification (AND Gate) ---")
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([0, 0, 0, 1])

    p = Perceptron(learning_rate=0.1, epochs=10)
    p.fit(X, y)
    preds = p.predict(X)

    print(f"Learned Weights: {p.weights}, Bias: {p.bias}")
    print(f"Predictions: {preds}")
    print("Accuracy:", accuracy_score(y, preds))
    print("Confusion Matrix:\n", confusion_matrix(y, preds))


if __name__ == "__main__":
    main()

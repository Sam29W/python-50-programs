"""
Neural Network with Backpropagation from Scratch

Implementation of a multi-layer perceptron with backpropagation,
supporting various activation functions, optimizers, and regularization.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Dict, Any, Callable, Optional, Tuple
from dataclasses import dataclass
from abc import ABC, abstractmethod
from collections import OrderedDict


# Activation Functions
class Activation(ABC):
    @abstractmethod
    def forward(self, x: np.ndarray) -> np.ndarray:
        pass

    @abstractmethod
    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        pass


class Sigmoid(Activation):
    def forward(self, x: np.ndarray) -> np.ndarray:
        self.output = 1 / (1 + np.exp(-np.clip(x, -500, 500)))
        return self.output

    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        return grad_output * self.output * (1 - self.output)


class Tanh(Activation):
    def forward(self, x: np.ndarray) -> np.ndarray:
        self.output = np.tanh(x)
        return self.output

    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        return grad_output * (1 - self.output ** 2)


class ReLU(Activation):
    def forward(self, x: np.ndarray) -> np.ndarray:
        self.mask = x > 0
        return np.maximum(0, x)

    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        return grad_output * self.mask


class LeakyReLU(Activation):
    def __init__(self, alpha: float = 0.01):
        self.alpha = alpha

    def forward(self, x: np.ndarray) -> np.ndarray:
        self.mask = x > 0
        return np.where(x > 0, x, self.alpha * x)

    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        return grad_output * np.where(self.mask, 1, self.alpha)


class Softmax(Activation):
    def forward(self, x: np.ndarray) -> np.ndarray:
        # Numerical stability
        x_shifted = x - np.max(x, axis=1, keepdims=True)
        exp_x = np.exp(x_shifted)
        self.output = exp_x / np.sum(exp_x, axis=1, keepdims=True)
        return self.output

    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        # For softmax with cross-entropy, this is handled in loss
        return grad_output


class Linear(Activation):
    def forward(self, x: np.ndarray) -> np.ndarray:
        return x

    def backward(self, x: np.ndarray, grad_output: np.ndarray) -> np.ndarray:
        return grad_output


# Loss Functions
class Loss(ABC):
    @abstractmethod
    def forward(self, y_pred: np.ndarray, y_true: np.ndarray) -> float:
        pass

    @abstractmethod
    def backward(self, y_pred: np.ndarray, y_true: np.ndarray) -> np.ndarray:
        pass


class MSELoss(Loss):
    def forward(self, y_pred: np.ndarray, y_true: np.ndarray) -> float:
        self.diff = y_pred - y_true
        return np.mean(self.diff ** 2)

    def backward(self, y_pred: np.ndarray, y_true: np.ndarray) -> np.ndarray:
        return 2 * self.diff / y_true.shape[0]


class CrossEntropyLoss(Loss):
    def forward(self, y_pred: np.ndarray, y_true: np.ndarray) -> float:
        self.y_pred = y_pred
        self.y_true = y_true
        # For one-hot encoded labels
        if y_true.ndim == 2:
            log_probs = np.log(np.clip(y_pred, 1e-15, 1 - 1e-15))
            return -np.mean(np.sum(y_true * log_probs, axis=1))
        else:
            # For integer labels
            batch_size = y_true.shape[0]
            log_probs = np.log(np.clip(y_pred[np.arange(batch_size), y_true], 1e-15, 1 - 1e-15))
            return -np.mean(log_probs)

    def backward(self, y_pred: np.ndarray, y_true: np.ndarray) -> np.ndarray:
        batch_size = y_true.shape[0]
        if y_true.ndim == 2:
            # One-hot
            return (y_pred - y_true) / batch_size
        else:
            # Integer labels
            grad = y_pred.copy()
            grad[np.arange(batch_size), y_true] -= 1
            return grad / batch_size


class BinaryCrossEntropyLoss(Loss):
    def forward(self, y_pred: np.ndarray, y_true: np.ndarray) -> float:
        y_pred = np.clip(y_pred, 1e-15, 1 - 1e-15)
        return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

    def backward(self, y_pred: np.ndarray, y_true: np.ndarray) -> np.ndarray:
        y_pred = np.clip(y_pred, 1e-15, 1 - 1e-15)
        return (y_pred - y_true) / (y_pred * (1 - y_pred) * y_true.shape[0])


# Optimizers
class Optimizer(ABC):
    @abstractmethod
    def update(self, params: Dict[str, np.ndarray], grads: Dict[str, np.ndarray]) -> None:
        pass


class SGD(Optimizer):
    def __init__(self, learning_rate: float = 0.01, momentum: float = 0.0):
        self.lr = learning_rate
        self.momentum = momentum
        self.velocity = {}

    def update(self, params: Dict[str, np.ndarray], grads: Dict[str, np.ndarray]) -> None:
        for key in params:
            if key not in self.velocity:
                self.velocity[key] = np.zeros_like(params[key])
            self.velocity[key] = self.momentum * self.velocity[key] - self.lr * grads[key]
            params[key] += self.velocity[key]


class Adam(Optimizer):
    def __init__(self, learning_rate: float = 0.001, beta1: float = 0.9,
                 beta2: float = 0.999, epsilon: float = 1e-8):
        self.lr = learning_rate
        self.beta1 = beta1
        self.beta2 = beta2
        self.epsilon = epsilon
        self.m = {}
        self.v = {}
        self.t = 0

    def update(self, params: Dict[str, np.ndarray], grads: Dict[str, np.ndarray]) -> None:
        self.t += 1
        for key in params:
            if key not in self.m:
                self.m[key] = np.zeros_like(params[key])
                self.v[key] = np.zeros_like(params[key])

            self.m[key] = self.beta1 * self.m[key] + (1 - self.beta1) * grads[key]
            self.v[key] = self.beta2 * self.v[key] + (1 - self.beta2) * (grads[key] ** 2)

            m_hat = self.m[key] / (1 - self.beta1 ** self.t)
            v_hat = self.v[key] / (1 - self.beta2 ** self.t)

            params[key] -= self.lr * m_hat / (np.sqrt(v_hat) + self.epsilon)


class RMSprop(Optimizer):
    def __init__(self, learning_rate: float = 0.001, decay: float = 0.99,
                 epsilon: float = 1e-8):
        self.lr = learning_rate
        self.decay = decay
        self.epsilon = epsilon
        self.cache = {}

    def update(self, params: Dict[str, np.ndarray], grads: Dict[str, np.ndarray]) -> None:
        for key in params:
            if key not in self.cache:
                self.cache[key] = np.zeros_like(params[key])
            self.cache[key] = self.decay * self.cache[key] + (1 - self.decay) * (grads[key] ** 2)
            params[key] -= self.lr * grads[key] / (np.sqrt(self.cache[key]) + self.epsilon)


# Layer Classes
class Layer(ABC):
    def __init__(self):
        self.params = {}
        self.grads = {}
        self.input = None
        self.output = None

    @abstractmethod
    def forward(self, x: np.ndarray) -> np.ndarray:
        pass

    @abstractmethod
    def backward(self, grad_output: np.ndarray) -> np.ndarray:
        pass

    def update_params(self, optimizer: Optimizer):
        optimizer.update(self.params, self.grads)


class Dense(Layer):
    def __init__(self, input_size: int, output_size: int,
                 weight_init: str = 'xavier'):
        super().__init__()

        if weight_init == 'xavier':
            limit = np.sqrt(6 / (input_size + output_size))
            self.params['W'] = np.random.uniform(-limit, limit, (input_size, output_size))
        elif weight_init == 'he':
            limit = np.sqrt(2 / input_size)
            self.params['W'] = np.random.randn(input_size, output_size) * limit
        else:
            self.params['W'] = np.random.randn(input_size, output_size) * 0.01

        self.params['b'] = np.zeros((1, output_size))

    def forward(self, x: np.ndarray) -> np.ndarray:
        self.input = x
        self.output = x @ self.params['W'] + self.params['b']
        return self.output

    def backward(self, grad_output: np.ndarray) -> np.ndarray:
        self.grads['W'] = self.input.T @ grad_output
        self.grads['b'] = np.sum(grad_output, axis=0, keepdims=True)
        return grad_output @ self.params['W'].T


class BatchNorm(Layer):
    def __init__(self, num_features: int, momentum: float = 0.9, epsilon: float = 1e-5):
        super().__init__()
        self.momentum = momentum
        self.epsilon = epsilon

        self.params['gamma'] = np.ones((1, num_features))
        self.params['beta'] = np.zeros((1, num_features))

        self.running_mean = np.zeros((1, num_features))
        self.running_var = np.ones((1, num_features))

    def forward(self, x: np.ndarray, training: bool = True) -> np.ndarray:
        self.input = x

        if training:
            self.batch_mean = np.mean(x, axis=0, keepdims=True)
            self.batch_var = np.var(x, axis=0, keepdims=True)

            self.x_normalized = (x - self.batch_mean) / np.sqrt(self.batch_var + self.epsilon)

            # Update running statistics
            self.running_mean = self.momentum * self.running_mean + \
                               (1 - self.momentum) * self.batch_mean
            self.running_var = self.momentum * self.running_var + \
                              (1 - self.momentum) * self.batch_var
        else:
            self.x_normalized = (x - self.running_mean) / np.sqrt(self.running_var + self.epsilon)

        self.output = self.params['gamma'] * self.x_normalized + self.params['beta']
        return self.output

    def backward(self, grad_output: np.ndarray) -> np.ndarray:
        m = grad_output.shape[0]

        self.grads['gamma'] = np.sum(grad_output * self.x_normalized, axis=0, keepdims=True)
        self.grads['beta'] = np.sum(grad_output, axis=0, keepdims=True)

        dx_normalized = grad_output * self.params['gamma']

        dvar = np.sum(dx_normalized * (self.input - self.batch_mean) *
                      -0.5 * (self.batch_var + self.epsilon) ** -1.5, axis=0, keepdims=True)
        dmean = np.sum(dx_normalized * -1 / np.sqrt(self.batch_var + self.epsilon), axis=0, keepdims=True) + \
                dvar * np.mean(-2 * (self.input - self.batch_mean), axis=0, keepdims=True)

        dx = dx_normalized / np.sqrt(self.batch_var + self.epsilon) + \
             dvar * 2 * (self.input - self.batch_mean) / m + dmean / m

        return dx


class Dropout(Layer):
    def __init__(self, rate: float = 0.5):
        super().__init__()
        self.rate = rate
        self.mask = None

    def forward(self, x: np.ndarray, training: bool = True) -> np.ndarray:
        if training:
            self.mask = np.random.binomial(1, 1 - self.rate, size=x.shape) / (1 - self.rate)
            self.output = x * self.mask
        else:
            self.output = x
        return self.output

    def backward(self, grad_output: np.ndarray) -> np.ndarray:
        return grad_output * self.mask


class ActivationLayer(Layer):
    def __init__(self, activation: Activation):
        super().__init__()
        self.activation = activation

    def forward(self, x: np.ndarray) -> np.ndarray:
        self.input = x
        self.output = self.activation.forward(x)
        return self.output

    def backward(self, grad_output: np.ndarray) -> np.ndarray:
        return self.activation.backward(self.input, grad_output)


# Sequential Model
class Sequential:
    def __init__(self):
        self.layers = []

    def add(self, layer: Layer):
        self.layers.append(layer)

    def forward(self, x: np.ndarray, training: bool = True) -> np.ndarray:
        for layer in self.layers:
            if hasattr(layer, 'forward') and 'training' in layer.forward.__code__.co_varnames:
                x = layer.forward(x, training=training)
            else:
                x = layer.forward(x)
        return x

    def backward(self, grad_output: np.ndarray) -> None:
        for layer in reversed(self.layers):
            grad_output = layer.backward(grad_output)

    def update_params(self, optimizer: Optimizer):
        for layer in self.layers:
            layer.update_params(optimizer)

    def get_params_and_grads(self) -> Tuple[Dict[str, np.ndarray], Dict[str, np.ndarray]]:
        params = {}
        grads = {}
        for i, layer in enumerate(self.layers):
            for key, val in layer.params.items():
                params[f'layer_{i}_{key}'] = val
            for key, val in layer.grads.items():
                grads[f'layer_{i}_{key}'] = val
        return params, grads

    def predict(self, x: np.ndarray) -> np.ndarray:
        return self.forward(x, training=False)

    def fit(self, X: np.ndarray, y: np.ndarray,
            loss: Loss, optimizer: Optimizer,
            epochs: int = 100, batch_size: int = 32,
            validation_data: Tuple = None, verbose: bool = True):
        n_samples = X.shape[0]
        history = {'loss': [], 'val_loss': []}

        for epoch in range(epochs):
            # Shuffle
            indices = np.random.permutation(n_samples)
            X_shuffled = X[indices]
            y_shuffled = y[indices]

            epoch_loss = 0
            n_batches = 0

            for i in range(0, n_samples, batch_size):
                X_batch = X_shuffled[i:i+batch_size]
                y_batch = y_shuffled[i:i+batch_size]

                # Forward
                y_pred = self.forward(X_batch, training=True)
                loss_val = loss.forward(y_pred, y_batch)
                epoch_loss += loss_val

                # Backward
                grad_output = loss.backward(y_pred, y_batch)
                self.backward(grad_output)

                # Update
                params, grads = self.get_params_and_grads()
                optimizer.update(params, grads)

                n_batches += 1

            avg_loss = epoch_loss / n_batches
            history['loss'].append(avg_loss)

            # Validation
            if validation_data:
                X_val, y_val = validation_data
                y_val_pred = self.predict(X_val)
                val_loss = loss.forward(y_val_pred, y_val)
                history['val_loss'].append(val_loss)
                if verbose:
                    print(f"Epoch {epoch+1}: loss={avg_loss:.6f}, val_loss={val_loss:.6f}")
            elif verbose:
                print(f"Epoch {epoch+1}: loss={avg_loss:.6f}")

        return history


# Weight Initialization
def initialize_weights(model: Sequential, method: str = 'xavier'):
    for layer in model.layers:
        if isinstance(layer, Dense):
            if method == 'xavier':
                limit = np.sqrt(6 / (layer.params['W'].shape[0] + layer.params['W'].shape[1]))
                layer.params['W'] = np.random.uniform(-limit, limit, layer.params['W'].shape)
            elif method == 'he':
                limit = np.sqrt(2 / layer.params['W'].shape[0])
                layer.params['W'] = np.random.randn(*layer.params['W'].shape) * limit


# Callbacks
class EarlyStopping:
    def __init__(self, patience: int = 10, min_delta: float = 1e-4):
        self.patience = patience
        self.min_delta = min_delta
        self.best_loss = np.inf
        self.counter = 0
        self.best_weights = None

    def check(self, model: Sequential, val_loss: float) -> bool:
        if val_loss < self.best_loss - self.min_delta:
            self.best_loss = val_loss
            self.counter = 0
            self.best_weights = {}
            for i, layer in enumerate(model.layers):
                for key, val in layer.params.items():
                    self.best_weights[f'layer_{i}_{key}'] = val.copy()
        else:
            self.counter += 1
        return self.counter >= self.patience


def demo_xor():
    print("--- XOR Problem ---")

    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([[0], [1], [1], [0]])

    model = Sequential()
    model.add(Dense(2, 4))
    model.add(ActivationLayer(Tanh()))
    model.add(Dense(4, 1))
    model.add(ActivationLayer(Sigmoid()))

    loss = BinaryCrossEntropyLoss()
    optimizer = Adam(learning_rate=0.1)

    model.fit(X, y, loss, optimizer, epochs=2000, batch_size=4, verbose=False)

    predictions = model.predict(X)
    print(f"Predictions: {predictions.flatten()}")
    print(f"Targets: {y.flatten()}")


def demo_mnist_like():
    print("\n--- MNIST-like Classification ---")

    # Generate synthetic data
    np.random.seed(42)
    n_samples = 1000
    X = np.random.randn(n_samples, 20)
    y = (X[:, 0] + X[:, 1] > 0).astype(int).reshape(-1, 1)

    # Add noise
    noise_idx = np.random.choice(n_samples, 100, replace=False)
    y[noise_idx] = 1 - y[noise_idx]

    X_train, X_test = X[:800], X[800:]
    y_train, y_test = y[:800], y[800:]

    model = Sequential()
    model.add(Dense(20, 64, weight_init='he'))
    model.add(ActivationLayer(ReLU()))
    model.add(BatchNorm(64))
    model.add(Dropout(0.3))
    model.add(Dense(64, 32, weight_init='he'))
    model.add(ActivationLayer(ReLU()))
    model.add(BatchNorm(32))
    model.add(Dropout(0.3))
    model.add(Dense(32, 1))
    model.add(ActivationLayer(Sigmoid()))

    loss = BinaryCrossEntropyLoss()
    optimizer = Adam(learning_rate=0.001)

    model.fit(X_train, y_train, loss, optimizer, epochs=50, batch_size=32,
              validation_data=(X_test, y_test), verbose=True)

    y_pred = (model.predict(X_test) > 0.5).astype(int)
    accuracy = np.mean(y_pred == y_test)
    print(f"Test Accuracy: {accuracy:.4f}")


def demo_regression():
    print("\n--- Regression with Neural Network ---")

    np.random.seed(42)
    X = np.linspace(0, 10, 200).reshape(-1, 1)
    y = np.sin(X) + 0.1 * np.random.randn(200, 1)

    X_train, X_test = X[:150], X[150:]
    y_train, y_test = y[:150], y[150:]

    model = Sequential()
    model.add(Dense(1, 64, weight_init='he'))
    model.add(ActivationLayer(ReLU()))
    model.add(Dense(64, 32, weight_init='he'))
    model.add(ActivationLayer(ReLU()))
    model.add(Dense(32, 1))
    model.add(ActivationLayer(Linear()))

    loss = MSELoss()
    optimizer = Adam(learning_rate=0.001)

    model.fit(X_train, y_train, loss, optimizer, epochs=200, batch_size=32,
              validation_data=(X_test, y_test), verbose=False)

    y_pred = model.predict(X_test)
    mse = np.mean((y_pred - y_test) ** 2)
    print(f"Test MSE: {mse:.6f}")


def demo_activation_comparison():
    print("\n--- Activation Function Comparison ---")

    X = np.linspace(-5, 5, 100).reshape(-1, 1)

    activations = {
        'Sigmoid': Sigmoid(),
        'Tanh': Tanh(),
        'ReLU': ReLU(),
        'LeakyReLU': LeakyReLU(0.01),
    }

    for name, act in activations.items():
        output = act.forward(X)
        print(f"{name}: range=[{output.min():.3f}, {output.max():.3f}], mean={output.mean():.3f}")


def demo_optimizer_comparison():
    print("\n--- Optimizer Comparison ---")

    # Simple quadratic function: f(x) = (x - 3)^2 + 2
    def quadratic_loss(x):
        return (x - 3) ** 2 + 2

    def quadratic_grad(x):
        return 2 * (x - 3)

    optimizers = {
        'SGD': SGD(learning_rate=0.1),
        'SGD+Momentum': SGD(learning_rate=0.1, momentum=0.9),
        'Adam': Adam(learning_rate=0.1),
        'RMSprop': RMSprop(learning_rate=0.1),
    }

    for name, opt in optimizers.items():
        x = 0.0
        history = []
        for _ in range(100):
            grad = quadratic_grad(x)
            params = {'x': np.array([x])}
            grads = {'x': np.array([grad])}
            opt.update(params, grads)
            x = params['x'][0]
            history.append(quadratic_loss(x))

        print(f"{name}: final x={x:.6f}, loss={history[-1]:.6f}")


def demo_regularization():
    print("\n--- Regularization Effects ---")

    np.random.seed(42)
    X = np.random.randn(200, 10)
    true_w = np.array([1, 2, 0, 0, 0, 0, 0, 0, 0, 0])
    y = X @ true_w + np.random.randn(200) * 0.1

    model = Sequential()
    model.add(Dense(10, 64, weight_init='he'))
    model.add(ActivationLayer(ReLU()))
    model.add(Dense(64, 1))
    model.add(ActivationLayer(Linear()))

    # L2 regularization via weight decay
    class L2Loss(MSELoss):
        def backward(self, y_pred, y_true):
            grad = super().backward(y_pred, y_true)
            # Add L2 regularization
            return grad + 0.01 * y_pred  # Simplified

    loss = MSELoss()
    optimizer = Adam(learning_rate=0.01)

    model.fit(X, y.reshape(-1, 1), loss, optimizer, epochs=100, batch_size=32, verbose=False)
    print(f"Final loss: {model.history['loss'][-1]:.6f}")


def demo_callbacks():
    print("\n--- Callbacks ---")

    X = np.linspace(0, 10, 200).reshape(-1, 1)
    y = np.sin(X) + 0.1 * np.random.randn(200, 1)

    model = Sequential()
    model.add(Dense(1, 64, weight_init='he'))
    model.add(ActivationLayer(ReLU()))
    model.add(Dense(64, 1))
    model.add(ActivationLayer(Linear()))

    loss = MSELoss()
    optimizer = Adam(learning_rate=0.001)
    early_stop = EarlyStopping(patience=20)

    for epoch in range(200):
        model.fit(X, y, loss, optimizer, epochs=1, batch_size=32, verbose=False)
        if epoch % 20 == 0:
            y_pred = model.predict(X)
            val_loss = loss.forward(y_pred, y)
            if early_stop.check(model, val_loss):
                print(f"Early stopping at epoch {epoch}")
                break
    print("Training completed")


def main():
    print("=" * 60)
    print("NEURAL NETWORK WITH BACKPROPAGATION FROM SCRATCH")
    print("=" * 60)

    demo_xor()
    demo_mnist_like()
    demo_regression()
    demo_activation_comparison()
    demo_optimizer_comparison()
    demo_regularization()
    demo_callbacks()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try neural network (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  xor - train XOR")
            print("  regression - train regression")
            print("  classify - train classification")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'xor':
                demo_xor()
            elif cmd == 'regression':
                demo_regression()
            elif cmd == 'classify':
                demo_mnist_like()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
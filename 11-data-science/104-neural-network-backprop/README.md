# Program 104: Neural Network with Backpropagation from Scratch

## Problem
Implement a multi-layer perceptron with backpropagation from scratch.

## Approach
**Neural Network**: Multi-layer perceptron with forward/backward propagation.
- Multiple activation functions (Sigmoid, Tanh, ReLU, LeakyReLU, Softmax)
- Multiple loss functions (MSE, CrossEntropy, BinaryCrossEntropy)
- Multiple optimizers (SGD, Adam, RMSprop)
- Layers: Dense, BatchNorm, Dropout, Activation
- Callbacks: EarlyStopping

## How to Run
```bash
python 11-data-science/104-neural-network-backprop/main.py
```

## Sample Output
```
=== NEURAL NETWORK WITH BACKPROPAGATION FROM SCRATCH ===

--- XOR Problem ---
Predictions: [[0.02] [0.98] [0.97] [0.03]]
Targets: [0. 1. 1. 0.]
```

## Try It Yourself
1. Implement convolutional layers
2. Add LSTM/GRU layers
3. Implement attention mechanism
4. Add mixed precision training
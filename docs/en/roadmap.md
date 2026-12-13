# Roadmap

**English** · [Português](../pt-br/roadmap.md)

The sequence goes from a single neuron to modern architectures. Each step builds on the
previous one. The order is a guide, not a contract — topics may be added, merged or reordered.

Legend: ✅ done · 🚧 in progress · 🔜 planned

## Part I — Foundations: single neurons

| #  | Notebook | Key ideas | Status |
|----|----------|-----------|--------|
| 01 | Perceptron | Threshold unit, perceptron rule, linear separability, convergence theorem, XOR | ✅ |
| 02 | Adaline & gradient descent | Continuous loss (MSE), batch / stochastic / mini-batch GD, feature scaling | 🔜 |
| 03 | Logistic regression as a neuron | Sigmoid, cross-entropy, probabilistic outputs | 🔜 |

## Part II — Multilayer networks

| #  | Notebook | Key ideas | Status |
|----|----------|-----------|--------|
| 04 | Multilayer perceptron & backpropagation | Hidden layers, chain rule, computational graphs, solving XOR | 🔜 |
| 05 | Activation functions & initialization | ReLU family, vanishing/exploding gradients, Xavier / He init | 🔜 |
| 06 | Optimizers | Momentum, RMSProp, Adam, learning-rate schedules | 🔜 |
| 07 | Regularization | L2, dropout, early stopping, batch normalization | 🔜 |
| 08 | From scratch to PyTorch | Autograd, `nn.Module`, reproducing notebook 04 in PyTorch | 🔜 |

## Part III — Architectures

| #  | Notebook | Key ideas | Status |
|----|----------|-----------|--------|
| 09 | Convolutional networks | Convolution, pooling, feature maps, a small CNN on MNIST | 🔜 |
| 10 | Recurrent networks | RNN, BPTT, LSTM / GRU | 🔜 |
| 11 | Autoencoders | Bottleneck representations, denoising, intro to VAEs | 🔜 |
| 12 | Attention & Transformers | Self-attention, positional encoding, a minimal Transformer | 🔜 |

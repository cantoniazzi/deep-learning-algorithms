# Roadmap

[English](../en/roadmap.md) · **Português**

A sequência vai de um único neurônio até arquiteturas modernas. Cada etapa se apoia na
anterior. A ordem é um guia, não um contrato — temas podem ser adicionados, unidos ou reordenados.

Legenda: ✅ concluído · 🚧 em andamento · 🔜 planejado

## Parte I — Fundamentos: neurônios individuais

| #  | Notebook | Ideias-chave | Status |
|----|----------|--------------|--------|
| 01 | Perceptron | Unidade de limiar, regra do perceptron, separabilidade linear, teorema de convergência, XOR | ✅ |
| 02 | Adaline & gradiente descendente | Função de custo contínua (MSE), GD em lote / estocástico / mini-batch, padronização | 🔜 |
| 03 | Regressão logística como neurônio | Sigmoide, entropia cruzada, saídas probabilísticas | 🔜 |

## Parte II — Redes multicamadas

| #  | Notebook | Ideias-chave | Status |
|----|----------|--------------|--------|
| 04 | Perceptron multicamadas & backpropagation | Camadas ocultas, regra da cadeia, grafos computacionais, resolvendo o XOR | 🔜 |
| 05 | Funções de ativação & inicialização | Família ReLU, gradientes que somem/explodem, inicialização Xavier / He | 🔜 |
| 06 | Otimizadores | Momentum, RMSProp, Adam, agendamento da taxa de aprendizado | 🔜 |
| 07 | Regularização | L2, dropout, early stopping, batch normalization | 🔜 |
| 08 | Do zero ao PyTorch | Autograd, `nn.Module`, reproduzindo o notebook 04 em PyTorch | 🔜 |

## Parte III — Arquiteturas

| #  | Notebook | Ideias-chave | Status |
|----|----------|--------------|--------|
| 09 | Redes convolucionais | Convolução, pooling, mapas de características, uma CNN pequena no MNIST | 🔜 |
| 10 | Redes recorrentes | RNN, BPTT, LSTM / GRU | 🔜 |
| 11 | Autoencoders | Representações comprimidas, denoising, introdução a VAEs | 🔜 |
| 12 | Atenção & Transformers | Self-attention, codificação posicional, um Transformer mínimo | 🔜 |

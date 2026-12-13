# Notação

[English](../en/notation.md) · **Português**

Símbolos usados de forma consistente em todos os notebooks. Cada notebook introduz símbolos
extras localmente quando necessário.

## Dados

| Símbolo | Significado |
|---------|-------------|
| $n$ | número de amostras |
| $d$ | número de atributos (features) de entrada |
| $\mathbf{x} \in \mathbb{R}^d$ | uma amostra de entrada (vetor coluna) |
| $\mathbf{x}^{(i)}$ | a $i$-ésima amostra do dataset |
| $X \in \mathbb{R}^{n \times d}$ | matriz de dados, uma amostra por linha (`X` no código) |
| $y,\ y^{(i)}$ | alvo / rótulo verdadeiro |
| $\hat{y}$ | predição do modelo |

## Modelo

| Símbolo | Significado |
|---------|-------------|
| $\mathbf{w} \in \mathbb{R}^d$ | vetor de pesos (`weights_`) |
| $b$ | viés / bias (`bias_`) |
| $z = \mathbf{w}^\top \mathbf{x} + b$ | entrada líquida / pré-ativação |
| $\phi(\cdot)$ | função de ativação |
| $W^{[l]},\ \mathbf{b}^{[l]}$ | pesos e vieses da camada $l$ (redes multicamadas) |
| $\mathbf{a}^{[l]}$ | ativações da camada $l$ |

## Treinamento

| Símbolo | Significado |
|---------|-------------|
| $\eta$ | taxa de aprendizado (`learning_rate`) |
| $\mathcal{L}$ | perda (loss) de uma amostra |
| $J$ | custo: perda média sobre o dataset |
| $\nabla_{\mathbf{w}} J$ | gradiente do custo em relação aos pesos |
| época (epoch) | uma passagem completa pelo conjunto de treino |

## Convenções

- Vetores em negrito minúsculo ($\mathbf{x}$), matrizes em maiúsculo ($X$, $W$), escalares em itálico ($b$, $\eta$).
- Rótulos binários são $\{0, 1\}$, salvo indicação contrária no notebook.
- O sufixo `_` no código (`weights_`, `errors_`) indica atributos aprendidos durante o `fit`,
  seguindo a convenção do scikit-learn.

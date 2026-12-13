# Deep Learning Algorithms

[English](README.md) · **Português**

[![CI](https://github.com/cantoniazzi/deep-learning-algorithms/actions/workflows/ci.yml/badge.svg)](https://github.com/cantoniazzi/deep-learning-algorithms/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Algoritmos clássicos de deep learning implementados **do zero** com NumPy e explorados em
notebooks Jupyter — do perceptron simples às arquiteturas modernas.

Cada notebook combina a intuição e a matemática por trás de um algoritmo com uma implementação
limpa e testada, além de experimentos práticos. Quando faz sentido, os resultados são comparados
com uma biblioteca de referência (scikit-learn, PyTorch).

## Notebooks

| #  | Tema | Ideias-chave | Status |
|----|------|--------------|--------|
| 01 | [Perceptron](notebooks/01_perceptron.ipynb) | Unidade de limiar linear, regra de aprendizado do perceptron, separabilidade linear, o problema do XOR | ✅ |
| 02 | Adaline & gradiente descendente | Função de custo contínua, MSE, gradiente descendente em lote vs. estocástico | 🔜 |

Veja o [roadmap](docs/pt-br/roadmap.md) completo.

> Os notebooks e o código são escritos em inglês para alcançar um público maior; a documentação
> está disponível nos dois idiomas.

## Estrutura do repositório

```
.
├── notebooks/        # Um notebook por algoritmo (teoria → implementação → experimentos)
├── src/dlab/         # Implementações do zero reutilizáveis, importadas pelos notebooks
│   ├── models/       #   Algoritmos (ex.: Perceptron)
│   ├── datasets.py   #   Datasets didáticos (portas lógicas, dados separáveis…)
│   └── plotting.py   #   Fronteiras de decisão, curvas de treino
├── tests/            # Testes unitários de tudo que está em src/
└── docs/             # Roadmap, guia de notebooks e notação matemática (en / pt-br)
```

**Princípio de design:** os notebooks contam a história; `src/dlab` guarda o código. Toda
implementação usada por um notebook vive no pacote e é coberta por testes — assim os notebooks
continuam legíveis e o código continua correto.

## Como começar

Você pode rodar o projeto localmente com Python ou em um container com Docker.

### Opção A — Python local

Requisitos: Python 3.10+.

```bash
git clone https://github.com/cantoniazzi/deep-learning-algorithms.git && cd deep-learning-algorithms
make install   # cria o .venv e instala o projeto + ferramentas de dev
make lab       # abre o JupyterLab
```

Sem `make`:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
jupyter lab
```

### Opção B — Docker

Requisitos: Docker com Compose v2. Não é preciso ter Python instalado.

```bash
make docker-lab     # constrói a imagem e sobe o JupyterLab em http://localhost:8888
make docker-check   # roda lint, testes e notebooks dentro do container
make docker-shell   # abre um shell dentro do container
```

Sem `make`: `docker compose up lab`.

O repositório é montado dentro do container, então alterações nos notebooks e em `src/` aparecem
na hora — só é preciso reconstruir (`make docker-build`) quando as dependências do
`pyproject.toml` mudarem. O JupyterLab escuta apenas em `localhost` e, por padrão, não pede token.
Variáveis de ambiente opcionais:

| Variável | Padrão | Função |
|----------|--------|--------|
| `JUPYTER_PORT` | `8888` | Porta do host para o JupyterLab |
| `JUPYTER_TOKEN` | *(vazio)* | Exige este token para entrar |

## Desenvolvimento

```bash
make test            # testes unitários
make test-notebooks  # executa todos os notebooks do início ao fim
make lint            # ruff (código + notebooks)
make format          # formatação automática
make check           # tudo o que o CI roda
```

As convenções para escrever novos notebooks estão no [guia de notebooks](docs/pt-br/notebook-guide.md),
e a notação matemática compartilhada está em [notação](docs/pt-br/notation.md).

## Documentação

| | English | Português |
|---|---|---|
| Roadmap | [docs/en/roadmap.md](docs/en/roadmap.md) | [docs/pt-br/roadmap.md](docs/pt-br/roadmap.md) |
| Guia de notebooks | [docs/en/notebook-guide.md](docs/en/notebook-guide.md) | [docs/pt-br/notebook-guide.md](docs/pt-br/notebook-guide.md) |
| Notação | [docs/en/notation.md](docs/en/notation.md) | [docs/pt-br/notation.md](docs/pt-br/notation.md) |

## Contribuindo

Este é principalmente um repositório de estudo pessoal, mas issues apontando erros ou sugerindo
melhorias são muito bem-vindas.

## Licença

[MIT](LICENSE)

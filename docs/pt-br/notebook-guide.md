# Guia de notebooks

[English](../en/notebook-guide.md) · **Português**

Convenções que mantêm todos os notebooks consistentes e fáceis de acompanhar.

## Nomes de arquivo

`notebooks/NN_tema_em_snake_case.ipynb` — prefixo de dois dígitos seguindo a ordem do
[roadmap](roadmap.md), ex.: `01_perceptron.ipynb`, `04_mlp_backpropagation.ipynb`.

## Estrutura padrão

Todo notebook segue o mesmo roteiro, para que o leitor sempre saiba onde procurar:

1. **Título & visão geral** — o que é o algoritmo, objetivos de aprendizado, pré-requisitos
   (links para notebooks anteriores).
2. **Intuição** — a ideia em linguagem simples, com um pouco de contexto histórico.
3. **Formulação matemática** — modelo, função de custo / regra de aprendizado, resultados
   principais. Use a [notação](notation.md) compartilhada.
4. **Implementação** — o núcleo do algoritmo, explicado passo a passo. A implementação completa
   e testada fica em `src/dlab/` e é importada no notebook.
5. **Experimentos** — comece com dados didáticos, onde o comportamento é fácil de ver, e depois
   passe para um dataset real. Cada experimento responde a uma pergunta enunciada numa célula
   markdown antes dele.
6. **Comparação com uma biblioteca de referência** — scikit-learn ou PyTorch, quando existir.
7. **Conclusões & limitações** — o que funcionou, o que não funcionou e o que motiva o próximo
   notebook.
8. **Referências** — artigos e livros.

## Código vs. narrativa

- Lógica reutilizada, ou que merece testes, vai para `src/dlab/` — não para células do notebook.
- Células devem ser curtas: preparação, uma chamada, um gráfico, uma observação.
- Pequenos trechos ilustrativos (ex.: um passo de atualização feito à mão) podem ficar no notebook.

## Reprodutibilidade

- Defina um único `SEED` no topo e passe `random_state=SEED` em todos os lugares.
- Notebooks devem rodar do início ao fim num kernel limpo (`make test-notebooks` verifica isso
  no CI).
- Mantenha o tempo de execução curto (≲ 1 min em CPU). Use subconjuntos de datasets grandes.
- Não versione datasets. Use datasets embutidos (scikit-learn), gere os dados ou baixe para a
  pasta `data/`, que é ignorada pelo git.

## Saídas

Os notebooks são versionados **com as saídas**, para que os gráficos apareçam no GitHub. Antes
de commitar, reinicie o kernel e execute todas as células para que a numeração fique sequencial.

## Idioma

Notebooks, código e docstrings são escritos em inglês. A documentação do projeto fica em
`docs/en/` e `docs/pt-br/` e deve ser mantida sincronizada.

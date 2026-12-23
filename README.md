# 🧭 Busca de Menor Caminho | BFS & A*

<div align="center">

![Python 3.10 ou superior](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JupyterLab 4](https://img.shields.io/badge/JupyterLab-4.x-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![ipywidgets 8](https://img.shields.io/badge/ipywidgets-8.x-7B2CBF?style=for-the-badge)
![Algoritmos BFS e A estrela](https://img.shields.io/badge/Algoritmos-BFS_%26_A%2A-15803D?style=for-the-badge)

### 🗺️ Explore algoritmos de busca em uma grade interativa com Python e Jupyter.

**Defina o início, escolha o destino, adicione obstáculos e descubra o caminho.**

[Sobre](#sobre) · [Demonstração](#demonstracao) · [Como executar](#executar) · [Algoritmos](#algoritmos) · [Testes](#testes)

</div>

---

<a name="sobre"></a>

## 📖 Sobre o projeto

O **Busca de Menor Caminho** é um projeto educacional em Python para visualizar e comparar a **busca em largura (BFS)** e o **A\*** em uma grade com obstáculos.

A interface utiliza **ipywidgets** no **Jupyter** para transformar conceitos de grafos e estruturas de dados em uma experiência interativa. Os algoritmos também podem ser importados e executados em scripts, sem depender da interface gráfica.

### 🎯 Objetivos

- Compreender como BFS e A* exploram um espaço de busca.
- Trabalhar com filas, filas de prioridade, conjuntos e predecessores.
- Observar a influência de obstáculos, heurísticas e movimentos diagonais.
- Comparar caminhos, custos e quantidade de posições expandidas.
- Praticar organização de código, validação de entradas e testes automatizados.

---

<a name="demonstracao"></a>

## 🖥️ Demonstração

<div align="center">

<img width="1100" src="docs/images/comparacao-buscas.png" alt="BFS e A* sem diagonais na mesma grade: ambos encontram um caminho de 14 passos, com 77 e 36 posições expandidas, respectivamente.">

</div>

A figura é uma **visualização estática de resultados calculados pelo código do projeto**. Neste mapa, os dois algoritmos usam quatro direções, com o mesmo início, destino e obstáculos.

| Algoritmo | Passos | Custo | Posições expandidas |
| --- | ---: | ---: | ---: |
| BFS | 14 | 14 | 77 |
| A* sem diagonais | 14 | 14 | 36 |

Esses valores descrevem somente o mapa apresentado. A quantidade de expansões varia conforme o cenário e não representa, sozinha, uma medida de tempo de execução.

**Experimente a interface:** abra o [notebook de demonstração](examples/demo.ipynb) seguindo as instruções de instalação. Os cliques e as novas buscas funcionam em uma sessão Jupyter; a visualização do notebook no GitHub é estática.

---

## ✨ Funcionalidades

| Recurso | Descrição |
| --- | --- |
| 🗺️ **Grade configurável** | Escolha a quantidade de linhas e colunas ao criar a interface. |
| 📍 **Seleção dos extremos** | Defina início e destino por cliques em células distintas. |
| 🧱 **Obstáculos editáveis** | Adicione ou remova obstáculos clicando na grade. |
| 🔎 **Busca em largura** | Encontre o menor número de passos com movimentos em quatro direções. |
| ⭐ **Busca A\*** | Explore caminhos usando o custo acumulado e uma heurística. |
| ↗️ **Diagonais opcionais** | Habilite ou desabilite movimentos diagonais somente no A*. |
| 🎨 **Resultado visual** | Identifique início, destino, obstáculos, caminho e posições visitadas por cores. |
| 📊 **Métricas da busca** | Consulte passos, custo total e quantidade de posições expandidas. |
| 🧹 **Limpeza e reinício** | Limpe apenas o resultado ou apague todas as seleções. |
| 🧪 **Testes automatizados** | Verifique algoritmos, entradas inválidas e comportamento dos controles. |

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Utilização |
| --- | --- |
| 🐍 **Python 3.10+** | Implementação dos algoritmos e organização do pacote. |
| 📓 **JupyterLab** | Ambiente para executar o notebook interativo. |
| 🎛️ **ipywidgets** | Grade, botões, opção de diagonais e mensagens. |
| 🖥️ **IPython** | Exibição dos widgets na saída do notebook. |
| 📦 **collections.deque** | Fila utilizada pela BFS. |
| ⚙️ **heapq** | Fila de prioridade utilizada pelo A*. |
| ✅ **unittest** | Testes dos algoritmos e da interface. |

O núcleo de busca utiliza somente a **biblioteca padrão do Python**. As dependências de notebook são opcionais; NumPy não é necessário para executar o projeto.

---

<a name="executar"></a>

## 🚀 Como executar

### 1. Obtenha o projeto

Extraia o ZIP e abra um terminal na pasta do projeto. Se ele já estiver no GitHub, você também pode clonar um repositório ao qual tenha acesso:

```bash
git clone https://github.com/SEU_USUARIO/busca-menor-caminho.git
cd busca-menor-caminho
```

Substitua `SEU_USUARIO` pelo usuário ou organização que hospeda o repositório.

### 2. Crie um ambiente virtual

Com **Python 3.10 ou superior**, execute:

```bash
python -m venv .venv
```

Ative o ambiente no **Windows PowerShell**:

```powershell
.\.venv\Scripts\Activate.ps1
```

No **Linux ou macOS**:

```bash
source .venv/bin/activate
```

### 3. Instale as dependências

Na pasta que contém `pyproject.toml`, execute:

```bash
python -m pip install -r requirements.txt
```

Esse comando instala o pacote em modo editável e as dependências da interface. A alternativa equivalente é `python -m pip install -e ".[notebook]"`; escolha apenas uma das duas formas.

### 4. Abra o notebook

```bash
jupyter lab examples/demo.ipynb
```

Selecione o kernel do ambiente em que o projeto foi instalado e execute as células. Para criar outra grade em um notebook:

```python
from busca_menor_caminho.path_finder import PathFinder

path_finder = PathFinder(shape=(10, 10))
path_finder.start()
```

`shape` recebe uma tupla `(linhas, colunas)`. Por exemplo, `shape=(8, 12)` cria uma grade com 8 linhas e 12 colunas.

### 💻 Executar somente pelo terminal

Para usar apenas os algoritmos, instale o pacote com `python -m pip install -e .`. Depois, a partir da raiz do projeto:

```bash
python -m examples.terminal
```

Esse exemplo executa BFS, A* sem diagonais e A* com diagonais, exibindo os resultados no terminal.

---

## 🎮 Como utilizar a interface

1. Clique em uma célula para definir o **início**, marcado com `I`.
2. Clique em outra célula para definir o **destino**, marcado com `F`.
3. Clique nas demais células para adicionar obstáculos; clique novamente para removê-los.
4. Escolha a opção de diagonais e execute **Buscar com BFS** ou **Buscar com A\***.
5. Observe o caminho, as posições expandidas e as métricas abaixo da grade.

| Controle | Ação |
| --- | --- |
| **Buscar com A\*** | Executa A* com a configuração atual de diagonais. |
| **Buscar com BFS** | Executa BFS com movimentos em quatro direções. |
| **Permitir diagonais no A\*** | Habilita ou desabilita diagonais no A*; vem ativado por padrão. |
| **Limpar resultado** | Remove os destaques da busca e preserva o mapa. |
| **Reiniciar mapa** | Apaga início, destino e obstáculos para começar novamente. |

A grade permanece editável após cada busca. Alterar o mapa ou a opção de diagonais limpa o resultado anterior. Cliques nos extremos preservam essas posições; use **Reiniciar mapa** para escolher novos extremos.

### 🎨 Legenda das cores

| Cor | Significado |
| --- | --- |
| 🟩 **Verde** | Início do caminho, identificado por `I`. |
| 🟦 **Azul** | Destino, identificado por `F`. |
| ⬛ **Preto** | Obstáculo, identificado por `#`. |
| 🟥 **Vermelho** | Caminho encontrado, preservando as cores dos extremos. |
| 🟨 **Amarelo** | Posição expandida fora do caminho destacado e dos extremos. |

---

<a name="algoritmos"></a>

## 🧠 Como os algoritmos funcionam

| Característica | BFS | A* sem diagonais | A* com diagonais |
| --- | --- | --- | --- |
| Movimentos | 4 direções | 4 direções | 8 direções |
| Custo ortogonal | `1` | `1` | `1` |
| Custo diagonal | Não utiliza | Não utiliza | `1.4` |
| Estrutura principal | Fila FIFO com `deque` | Fila de prioridade com `heapq` | Fila de prioridade com `heapq` |
| Heurística | Não utiliza | Manhattan | Octil |
| Objetivo | Menor número de passos | Menor custo acumulado | Menor custo acumulado |

A **BFS** explora a grade por camadas. Como todos os seus movimentos têm o mesmo custo, o menor número de passos também corresponde ao menor custo.

O **A\*** prioriza posições usando `f(n) = g(n) + h(n)`: `g(n)` é o custo já percorrido e `h(n)` estima o custo restante até o destino.

Sendo `dy` e `dx` as diferenças absolutas de linha e coluna até o destino:

- **Sem diagonais:** `h = dy + dx` — distância de Manhattan.
- **Com diagonais:** `h = max(dy, dx) + 0.4 * min(dy, dx)` — distância octil, ajustada ao custo diagonal de `1.4`.

**Para comparar os algoritmos com os mesmos movimentos, desabilite as diagonais do A\*.** Com diagonais habilitadas, o conjunto de caminhos possíveis muda, e a quantidade de passos pode ser diferente do custo total.

### ↗️ Regra das diagonais

Uma diagonal é permitida quando a célula de destino está livre e dentro da grade. As duas células ortogonais adjacentes não são verificadas, portanto o caminho pode passar entre os cantos de obstáculos. Essa regra preserva o comportamento do código original e descreve uma grade abstrata, sem considerar a largura de um objeto físico.

---

## 🧩 Organização da busca

```mermaid
flowchart TD
    A["Grade e controles no Jupyter"] --> B["PathFinder"]
    B --> C{"Início e destino definidos?"}
    C -->|Não| D["Orientar a seleção"]
    C -->|Sim| E{"Algoritmo escolhido"}
    E -->|BFS| F["Busca por camadas"]
    E -->|A*| G["Busca com heurística"]
    F --> H{"Caminho encontrado?"}
    G --> H
    H -->|Sim| I["Exibir caminho, custo e expansões"]
    H -->|Não| J["Exibir ausência de solução"]
    I --> K["Editar ou reiniciar a grade"]
    J --> K
    D --> A
    K --> A
```

Os algoritmos compartilham validações, movimentos e reconstrução do caminho. A interface cuida da seleção e da apresentação; o núcleo de busca pode ser reutilizado em outros programas.

---

## 🐍 Usando os algoritmos em Python

```python
from busca_menor_caminho import a_star, bfs

inicio = (0, 0)
destino = (4, 4)
obstaculos = {(1, 1), (1, 2), (2, 1)}

caminho_bfs, visitados_bfs = bfs(inicio, destino, obstaculos, 5, 5)
caminho_a_star, visitados_a_star = a_star(
    inicio, destino, obstaculos, 5, 5, allow_diagonal=False
)

print("Caminho BFS:", caminho_bfs)
print("Caminho A*:", caminho_a_star)
print("Posições expandidas pelo A*:", len(visitados_a_star))
```

### 📥 Entradas

| Parâmetro | Descrição |
| --- | --- |
| `start_pos` | Tupla `(linha, coluna)` da posição inicial. |
| `goal_pos` | Tupla `(linha, coluna)` do destino. |
| `obstacles` | Iterável de posições bloqueadas: lista, conjunto ou gerador. |
| `max_y` | Quantidade de linhas da grade. |
| `max_x` | Quantidade de colunas da grade. |
| `allow_diagonal` | Opção exclusiva do A*, passada pelo nome; o padrão é `True`. |

As coordenadas começam em **zero**. Dimensões devem ser inteiros positivos, posições devem estar dentro da grade e os extremos precisam estar livres. Entradas inválidas geram `ValueError`.

### 📤 Retorno

As duas funções retornam `(path, visited_positions)`:

- `path` é a lista ordenada do caminho, **incluindo início e destino**.
- Se não existir caminho, `path` será `[]`.
- Se início e destino forem iguais, `path` será `[inicio]` e o conjunto de visitados será vazio.
- `visited_positions` contém as posições **expandidas**, cujos vizinhos foram examinados; o destino não é expandido.

`BFS` continua disponível como alias de `bfs`. A inclusão do destino no caminho é uma mudança em relação ao código inicial.

---

## 📂 Estrutura do projeto

| Caminho | Responsabilidade |
| --- | --- |
| [`busca_menor_caminho/__init__.py`](busca_menor_caminho/__init__.py) | API pública: `bfs`, `BFS` e `a_star`. |
| [`algorithms/bfs.py`](busca_menor_caminho/algorithms/bfs.py) | Busca em largura. |
| [`algorithms/a_star.py`](busca_menor_caminho/algorithms/a_star.py) | Busca A*. |
| [`algorithms/common.py`](busca_menor_caminho/algorithms/common.py) | Tipos, movimentos, validações e reconstrução do caminho. |
| [`algorithms/__init__.py`](busca_menor_caminho/algorithms/__init__.py) | Exportação dos algoritmos. |
| [`colors.py`](busca_menor_caminho/colors.py) | Cores da interface. |
| [`interface.py`](busca_menor_caminho/interface.py) | Grade e seleção de posições. |
| [`path_finder.py`](busca_menor_caminho/path_finder.py) | Controles e apresentação dos resultados. |
| [`examples/`](examples/) | Notebook interativo e exemplo de terminal. |
| [`tests/`](tests/) | Testes dos algoritmos e dos controles. |
| [`docs/images/`](docs/images/) | Imagem de demonstração utilizada nesta documentação. |
| [`pyproject.toml`](pyproject.toml) | Configuração do pacote e dependências opcionais. |
| [`requirements.txt`](requirements.txt) | Instalação do pacote com o ambiente Jupyter. |
| [`.gitignore`](.gitignore) | Exclusão de ambientes locais e arquivos temporários do Git. |

---

<a name="testes"></a>

## 🧪 Testes

Execute a partir da raiz do projeto:

```bash
python -m unittest discover -s tests -v
```

| Grupo | Quantidade | O que verifica |
| --- | ---: | --- |
| Algoritmos | 17 testes | Caminhos, obstáculos, custos, casos sem solução, validação e comparação com Dijkstra. |
| Interface | 9 testes | Seleção, botões de busca, edição, limpeza, reinício e opção de diagonais. |

A referência independente de Dijkstra compara os custos em todas as **128 configurações de obstáculos de uma grade 3 × 3** com extremos fixos, além de **40 mapas 5 × 5** com semente fixa.

Os testes da interface são ignorados quando `ipywidgets` não está instalado. Instale a opção `.[notebook]` para executar os dois grupos.

---

## 💡 Solução de problemas

| Situação | Como verificar |
| --- | --- |
| `ModuleNotFoundError: busca_menor_caminho` | Instale o projeto a partir da raiz e use o mesmo ambiente no terminal e no kernel. |
| Aparece texto como `VBox(...)` em vez da grade | Confira a instalação de `ipywidgets`, reinicie o kernel e execute novamente a célula. |
| Os botões não respondem na página do GitHub | Abra o notebook em uma sessão Jupyter para executar a interface. |
| A busca pede início e destino | Selecione duas células distintas antes de executar o algoritmo. |
| BFS e A* apresentam caminhos diferentes | Desabilite diagonais para comparar as mesmas regras. Empates podem produzir caminhos diferentes com o mesmo custo. |

Veja também a [documentação de instalação do ipywidgets](https://ipywidgets.readthedocs.io/en/stable/user_install.html).

---

## 📈 Status e próximos passos

**Status:** funcional, com algoritmos, interface interativa, exemplos e testes implementados.

Possibilidades para versões futuras:

- [ ] Animar a expansão das posições passo a passo.
- [ ] Salvar e carregar mapas.
- [ ] Adicionar Dijkstra como opção na interface.
- [ ] Permitir escolher se diagonais podem atravessar cantos de obstáculos.
- [ ] Acrescentar terrenos com custos diferentes aos algoritmos compatíveis.
- [ ] Medir o tempo de execução em cenários de comparação definidos.

### 📚 Conceitos praticados

Representação de grafos em grades, busca em largura, busca heurística, filas FIFO, filas de prioridade, reconstrução por predecessores, separação de responsabilidades e testes de comportamento.

---

## 🐙 Guardando o projeto no GitHub

<details>
<summary><strong>Comandos para um repositório novo e vazio</strong></summary>

Crie um repositório chamado `busca-menor-caminho`, escolha a visibilidade desejada e deixe a inicialização com README desmarcada. Para uma pasta que ainda não possui configuração Git:

```bash
git init -b main
git add .
git commit -m "Organiza projeto de busca de menor caminho"
git remote add origin https://github.com/SEU_USUARIO/busca-menor-caminho.git
git push -u origin main
```

Substitua `SEU_USUARIO` pela identificação correta e confirme a URL do repositório. Envie também a pasta `docs/images/` para que a demonstração apareça nesta página.

</details>

---

## 🤝 Colaboração

Se você tem acesso ao repositório, pode propor melhorias descrevendo o problema, criando uma branch e abrindo um pull request. Ao alterar o comportamento de uma busca, verifique os testes e atualize os exemplos e a documentação relacionados.

---

## 📚 Referências

- [Python — `collections.deque`](https://docs.python.org/3/library/collections.html#collections.deque).
- [Python — `heapq`](https://docs.python.org/3/library/heapq.html).
- [Jupyter — instalação do ipywidgets](https://ipywidgets.readthedocs.io/en/stable/user_install.html).
- [Python Packaging — configuração do `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).

---

## 👨‍💻 Autor

**Arthur Cavalcante**

Projeto de estudo de algoritmos de busca e visualização interativa com Python.

---

<div align="center">

### 🧭 Cada caminho encontrado começa com uma boa busca.

**🐍 Python · 📓 Jupyter · 🔎 BFS · ⭐ A\***

</div>

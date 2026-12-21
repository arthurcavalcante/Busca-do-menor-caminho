# Busca de menor caminho

Projeto em Python para visualizar e comparar a **busca em largura (BFS)** e o **A\*** em uma grade com obstáculos. A interface interativa usa `ipywidgets` no Jupyter, e os algoritmos também podem ser utilizados diretamente em scripts Python.

## Funcionalidades

- Seleção do início, do destino e dos obstáculos por cliques na grade.
- Busca com BFS em quatro direções e com A* com ou sem diagonais.
- Destaque das posições visitadas e do caminho encontrado.
- Exibição do número de passos, do custo do caminho e das posições expandidas.
- Edição do mapa após uma busca, limpeza do resultado e reinício da grade.
- Algoritmos independentes da interface, exemplos de uso e testes automatizados.

## Organização do projeto

| Caminho | Responsabilidade |
| --- | --- |
| `busca_menor_caminho/__init__.py` | Exporta `bfs`, `BFS` e `a_star`. |
| `busca_menor_caminho/algorithms/bfs.py` | Implementa a busca em largura. |
| `busca_menor_caminho/algorithms/a_star.py` | Implementa a busca A*. |
| `busca_menor_caminho/algorithms/common.py` | Reúne movimentos, validações e reconstrução do caminho. |
| `busca_menor_caminho/algorithms/__init__.py` | Organiza os imports dos algoritmos. |
| `busca_menor_caminho/colors.py` | Define as cores utilizadas na interface. |
| `busca_menor_caminho/interface.py` | Monta a grade e gerencia a seleção das células. |
| `busca_menor_caminho/path_finder.py` | Conecta os botões, os algoritmos e a visualização dos resultados. |
| `examples/demo.ipynb` | Demonstração interativa para o Jupyter. |
| `examples/terminal.py` | Exemplo de execução sem interface gráfica. |
| `examples/__init__.py` | Permite executar os exemplos como módulos Python. |
| `tests/test_algorithms.py` | Verifica os caminhos, os custos e a validação das entradas. |
| `tests/test_interface.py` | Verifica as interações e o estado da grade. |
| `pyproject.toml` | Define o pacote, a versão mínima do Python e as dependências opcionais. |
| `requirements.txt` | Atalho para instalar o projeto com o ambiente de notebook. |
| `.gitignore` | Evita versionar ambientes virtuais, caches e arquivos temporários. |

## Requisitos

- Python **3.10 ou superior**.
- `pip` para instalar o projeto.
- JupyterLab e `ipywidgets` para utilizar a interface; a instalação abaixo inclui esses pacotes.
- Git e uma conta no GitHub, caso queira enviar o projeto para um repositório.

O núcleo dos algoritmos utiliza apenas a biblioteca padrão do Python. O NumPy não é necessário.

## Instalação

Extraia ou clone o projeto e abra um terminal na pasta que contém este README.

### 1. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente no **Windows PowerShell**:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ou no **Linux/macOS**:

```bash
source .venv/bin/activate
```

### 2. Instale o projeto

Para utilizar os algoritmos e a interface:

```bash
python -m pip install -e ".[notebook]"
```

O arquivo de requisitos oferece o mesmo conjunto de dependências:

```bash
python -m pip install -r requirements.txt
```

Execute **uma** dessas opções. Se precisar somente dos algoritmos, utilize `python -m pip install -e .`.

## Executando a interface

Na raiz do projeto, com o ambiente virtual ativo, execute:

```bash
jupyter lab examples/demo.ipynb
```

Execute as células do notebook para exibir a grade. Também é possível criar um notebook e usar:

```python
from busca_menor_caminho.path_finder import PathFinder

path_finder = PathFinder(shape=(10, 10))
path_finder.start()
```

O argumento `shape` corresponde a `(número_de_linhas, número_de_colunas)`.

### Como montar e pesquisar o mapa

1. Clique em uma célula para definir o **início**, identificado por `I`.
2. Clique em outra célula para definir o **destino**, identificado por `F`.
3. Clique nas demais células para adicionar obstáculos. Clique novamente para removê-los.
4. Escolha se o A* poderá utilizar diagonais e execute uma das buscas.
5. Observe o caminho, as posições visitadas e as informações do resultado.

Cliques no início e no destino preservam essas posições. Para escolher outros extremos, reinicie o mapa. A grade permanece editável após a busca; uma alteração remove o resultado anterior antes de atualizar o mapa.

| Controle | Ação |
| --- | --- |
| **Buscar com A*** | Executa o A* com a opção de diagonais selecionada. |
| **Buscar com BFS** | Executa a busca em largura em quatro direções. |
| **Permitir diagonais no A*** | Habilita ou desabilita diagonais somente para o A*. |
| **Limpar resultado** | Remove o caminho e os destaques de visita, preservando início, destino e obstáculos. |
| **Reiniciar mapa** | Apaga todas as seleções e permite definir um novo início. |

### Legenda

| Cor | Significado |
| --- | --- |
| Verde | Início. |
| Azul | Destino. |
| Preto | Obstáculo. |
| Vermelho | Caminho encontrado, exceto os extremos. |
| Amarelo | Posição expandida pela busca que não pertence ao caminho destacado. |

A visualização do notebook no GitHub é estática. Para clicar nos botões e executar novas buscas, abra o notebook em uma sessão do Jupyter. Se aparecer apenas uma representação textual dos widgets, confira a [documentação de instalação do ipywidgets](https://ipywidgets.readthedocs.io/en/stable/user_install.html) e o ambiente do kernel selecionado.

## Como os algoritmos funcionam

| Algoritmo | Movimentos | Custo de cada movimento | Critério do menor caminho |
| --- | --- | --- | --- |
| BFS | Cima, baixo, esquerda e direita. | `1` | Menor número de passos. |
| A* sem diagonais | As mesmas quatro direções. | `1` | Menor custo acumulado. |
| A* com diagonais | Quatro direções e quatro diagonais. | `1` nas direções ortogonais e `1.4` nas diagonais. | Menor custo acumulado. |

A BFS utiliza uma fila `deque`. O A* utiliza uma fila de prioridade `heapq` e seleciona posições pelo custo já percorrido somado à estimativa até o destino.

Sem diagonais, o A* usa a distância de Manhattan: `dy + dx`. Com diagonais, usa a distância octil: `max(dy, dx) + 0.4 * min(dy, dx)`, em que `dy` e `dx` são as diferenças absolutas entre a posição atual e o destino. Essa estimativa acompanha o custo diagonal de `1.4`; a distância de Manhattan poderia superestimar o custo nesse caso.

Para comparar BFS e A* sobre os mesmos movimentos, **desabilite as diagonais do A***. Com diagonais habilitadas, os algoritmos pesquisam possibilidades diferentes. O número de passos também pode ser diferente do custo total do caminho.

### Regra das diagonais

Como no código original, uma diagonal é permitida quando sua célula de destino está livre e dentro da grade. As duas células ortogonais adjacentes não são verificadas. Portanto, o caminho pode passar entre os cantos de dois obstáculos. Essa é uma regra da grade deste projeto; não representa a movimentação de um objeto físico com largura.

## Usando os algoritmos em Python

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

As posições são tuplas `(linha, coluna)`, com índices iniciando em zero. Os dois últimos argumentos obrigatórios, `max_y` e `max_x`, representam a quantidade de linhas e colunas. `obstacles` aceita um iterável de posições, como lista, conjunto ou gerador. No A*, `allow_diagonal=True` é o padrão; passe `allow_diagonal=False` para restringir os movimentos às quatro direções.

Ambas as funções retornam `(path, visited_positions)`:

- `path` é uma lista ordenada que **inclui o início e o destino**. Sem caminho, retorna `[]`. Se início e destino forem iguais, retorna `[inicio]`.
- `visited_positions` é um conjunto das posições **expandidas**, cujos vizinhos foram examinados. O destino não é expandido; quando início e destino são iguais, o conjunto é vazio.
- Dimensões inválidas, coordenadas inválidas ou extremos sobre obstáculos geram `ValueError`.

O nome `BFS` continua disponível como alias de `bfs`. A inclusão do destino em `path` é uma mudança em relação ao código original; a interface já considera esse formato ao preservar as cores dos extremos.

### Exemplo no terminal

Execute a partir da raiz do projeto:

```bash
python -m examples.terminal
```

Esse exemplo utiliza os algoritmos sem abrir o Jupyter.

## Testes

```bash
python -m unittest discover -s tests -v
```

A suíte verifica resultados, obstáculos, casos sem caminho, entradas inválidas e custos ótimos do A* com uma referência independente de Dijkstra. Os testes da interface verificam o comportamento dos controles e são ignorados se `ipywidgets` não estiver instalado. Instale a opção `.[notebook]` para executar também esses testes.

## Enviando para o GitHub

Crie no GitHub um repositório vazio chamado `busca-menor-caminho`, sem inicializá-lo com README ou outros arquivos. Depois, na pasta deste projeto, execute:

```bash
git init -b main
git add .
git commit -m "Organiza projeto de busca de menor caminho"
git remote add origin https://github.com/SEU_USUARIO/busca-menor-caminho.git
git push -u origin main
```

Substitua `SEU_USUARIO` pelo seu usuário do GitHub e utilize a URL do repositório criado. Esses comandos pressupõem uma pasta ainda sem repositório Git configurado. O arquivo `.gitignore` mantém o ambiente virtual e os caches fora do versionamento.

## Melhorias em relação ao código inicial

- Separação entre algoritmos, interface, configuração e exemplos.
- Remoção de imports não utilizados, incluindo NumPy.
- Uso de `deque` na BFS e de `heapq` no A*.
- Reconstrução do caminho a partir dos predecessores, sem copiar todo o percurso a cada expansão.
- Correção da heurística do A* para movimentos diagonais.
- Validação das entradas, mensagens na interface e possibilidade de continuar editando o mapa.
- Retorno consistente do caminho, incluindo os dois extremos.

## Referências

- [Instalação e funcionamento dos widgets no Jupyter](https://ipywidgets.readthedocs.io/en/stable/user_install.html).
- [Filas com `collections.deque`](https://docs.python.org/3/library/collections.html#collections.deque).
- [Filas de prioridade com `heapq`](https://docs.python.org/3/library/heapq.html).
- [Configuração de projetos com `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).

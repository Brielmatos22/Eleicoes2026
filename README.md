# Análises do eleitorado — Eleições 2026

Projeto em Python para explorar dados do eleitorado por unidade federativa (UF),
gerar tabelas de frequência e visualizar os resultados em gráficos.

## Funcionalidades

Ao executar o programa principal, são feitas as seguintes análises:

- **Escolaridade:** frequência absoluta e percentual por UF, com gráficos gerais
  e comparativos entre UFs.
- **Demografia por gênero:** frequência absoluta e percentual por UF, com
  gráficos gerais e comparativos entre UFs.

Também existem módulos de análise e visualização para ocupação, renda,
associação entre colunas e resultados eleitorais. Eles são funções auxiliares
e não são executados pelo fluxo principal.

## Estrutura do projeto

```text
.
├── analises/
│   ├── analise_escolaridade.py
│   ├── analise_renda.py
│   ├── associacao.py
│   ├── demografia.py
│   ├── eleicoes.py
│   └── ocupacao.py
├── dados/
│   └── perfil_eleitorado_transferencia_2026.csv
├── visualizacao/
│   ├── viewAssociacao.py
│   ├── viewDemograia.py
│   ├── viewEleicoes.py
│   ├── viewEscolardade.py
│   ├── viewOcupacao.py
│   └── viewRenda.py
├── main.py
└── README.md
```

Os módulos em `analises/` preparam e resumem os dados. Os módulos em
`visualizacao/` geram os gráficos correspondentes.

## Requisitos

- Python 3
- pandas
- matplotlib
- requests (usado pela consulta de resultados eleitorais)

Instale as dependências com:

```bash
python -m pip install pandas matplotlib requests
```

## Dados

O fluxo principal procura o arquivo:

```text
dados/perfil_eleitorado_transferencia_2026.csv
```

Coloque o CSV nessa pasta. O arquivo não é incluído no Git: arquivos `.csv` são
ignorados pelo `.gitignore`, inclusive por poderem ser muito grandes. A pasta
`dados/` é mantida no repositório pelo arquivo `.gitkeep`.

O leitor está configurado para CSV separado por ponto e vírgula e codificado em
Latin-1, conforme o arquivo utilizado no projeto.

## Como executar

Na raiz do repositório:

```bash
python main.py
```

O programa carrega o CSV, imprime as tabelas de escolaridade e demografia e
abre os gráficos. Para executar os gráficos, use um ambiente com suporte a
interface gráfica. Em servidores sem interface gráfica, configure um backend
não interativo do Matplotlib para testes.

Também é possível carregar o arquivo e chamar o fluxo a partir de outro código:

```python
from main import carregar_dados, main

dados = carregar_dados()
main(dados)
```

`carregar_dados(caminho)` aceita um caminho alternativo para o CSV.

## Análises auxiliares

- `analisa_ocupacao(df)` e `analisa_renda(df)` retornam duas tabelas:
  frequências absolutas e frequências percentuais por UF.
- `analisar_associacao(df, coluna1, coluna2)` retorna uma tabela cruzada.
- `resultados_presidente_municipios(municipios, turno=1)` consulta resultados
  do TSE para os municípios informados; requer conexão com a internet e um
  DataFrame com `sigla_uf` e `id_municipio_tse`.
- As visualizações correspondentes ficam nos módulos `view*.py`.

Essas funções auxiliares não fazem parte do fluxo padrão. O CSV de transferência
usado pelo `main.py` não contém atualmente colunas de renda ou ocupação; portanto,
as análises dessas dimensões exigem outra fonte de dados que forneça as colunas
esperadas. A disponibilidade e o caminho dos arquivos de resultados eleitorais
do TSE podem variar; verifique a URL e os códigos da eleição antes de executar a
consulta.

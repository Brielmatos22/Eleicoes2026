import matplotlib.pyplot as plt
import pandas as pd

from analises.associacao import analisar_associacao


def plotar_associacao(df, coluna1, coluna2):
    if not isinstance(df, pd.DataFrame):
        raise TypeError("O argumento 'df' deve ser um DataFrame do pandas")
    if coluna1 not in df.columns or coluna2 not in df.columns:
        raise ValueError("As duas colunas devem existir no DataFrame")

    tabela = analisar_associacao(df, coluna1, coluna2)
    tabela.plot(kind="bar", stacked=True, figsize=(12, 6))
    plt.title(f"Associação entre {coluna1} e {coluna2}")
    plt.xlabel(coluna1)
    plt.ylabel("Quantidade")
    plt.tight_layout()
    plt.show()

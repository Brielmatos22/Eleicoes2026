import matplotlib.pyplot as plt

from analises.analise_escolaridade import analisa_escolaridade


def plotar_escolaridade(df):
    tabela, _ = analisa_escolaridade(df)
    tabela.sum(axis=0).plot(kind="bar", figsize=(12, 6))
    plt.title("Distribuição de escolaridade dos eleitores")
    plt.xlabel("Grau de instrução")
    plt.ylabel("Quantidade")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def plotar_escolaridade_uf(percentual):
    if percentual is None or percentual.empty:
        raise ValueError("Não há dados para plotar")

    percentual.plot(
        kind="bar",
        stacked=True,
        figsize=(15, 7),
    )
    plt.title("Escolaridade dos eleitores por UF")
    plt.xlabel("Unidade federativa")
    plt.ylabel("Percentual (%)")
    plt.legend(
        title="Grau de instrução",
        bbox_to_anchor=(1.02, 1),
    )
    plt.tight_layout()
    plt.show()


def main(df):
    tabela, percentual = analisa_escolaridade(df)
    print(tabela)
    print(percentual)
    plotar_escolaridade(df)
    plotar_escolaridade_uf(percentual)
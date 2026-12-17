import matplotlib.pyplot as plt

from analises.analise_renda import analisa_renda


def plotar_renda(df):
    tabela, _ = analisa_renda(df)
    tabela.sum(axis=0).plot(kind="bar", figsize=(12, 6))
    plt.title("Transferências por faixa de renda")
    plt.xlabel("Faixa de renda")
    plt.ylabel("Quantidade de transferências")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def plotar_renda_uf(percentual):
    if percentual is None or percentual.empty:
        raise ValueError("Não há dados para plotar")

    percentual.plot(
        kind="bar",
        stacked=True,
        figsize=(15, 7),
    )
    plt.title("Transferências por faixa de renda e UF")
    plt.xlabel("Unidade federativa")
    plt.ylabel("Percentual (%)")
    plt.legend(
        title="Faixa de renda",
        bbox_to_anchor=(1.02, 1),
    )
    plt.tight_layout()
    plt.show()


def main(df):
    tabela, percentual = analisa_renda(df)
    print(tabela)
    print(percentual)
    plotar_renda(df)
    plotar_renda_uf(percentual)
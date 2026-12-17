import matplotlib.pyplot as plt

from analises.demografia import analisa_demografia


def plotar_demografia(df):
    tabela, _ = analisa_demografia(df)
    tabela.sum(axis=0).plot(kind="bar", figsize=(12, 6))
    plt.title("Distribuição demográfica dos eleitores")
    plt.xlabel("Sexo")
    plt.ylabel("Quantidade")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def plotar_demografia_uf(percentual):
    if percentual is None or percentual.empty:
        raise ValueError("Não há dados para plotar")

    percentual.plot(
        kind="bar",
        stacked=True,
        figsize=(15, 7),
    )
    plt.title("Distribuição demográfica dos eleitores por UF")
    plt.xlabel("Unidade federativa")
    plt.ylabel("Percentual (%)")
    plt.legend(
        title="Sexo",
        bbox_to_anchor=(1.02, 1),
    )
    plt.tight_layout()
    plt.show()


def main(df):
    tabela, percentual = analisa_demografia(df)
    print(tabela)
    print(percentual)
    plotar_demografia(df)
    plotar_demografia_uf(percentual)

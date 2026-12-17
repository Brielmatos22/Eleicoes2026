import matplotlib.pyplot as plt

from analises.ocupacao import analisa_ocupacao


def plotar_ocupacao(df):
    """Plota a distribuição geral de ocupação."""
    tabela, _ = analisa_ocupacao(df)

    tabela.sum(axis=0).plot(kind="bar", figsize=(12, 6))
    plt.title("Distribuição de ocupação dos eleitores")
    plt.xlabel("Ocupação")
    plt.ylabel("Quantidade")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def plotar_ocupacao_uf(percentual):
    """Plota a distribuição percentual de ocupação por UF."""
    if percentual is None or percentual.empty:
        raise ValueError("Não há dados para plotar")

    percentual.plot(
        kind="bar",
        stacked=True,
        figsize=(15, 7),
    )
    plt.title("Distribuição de ocupação dos eleitores por UF")
    plt.xlabel("Unidade federativa")
    plt.ylabel("Percentual (%)")
    plt.legend(
        title="Ocupação",
        bbox_to_anchor=(1.02, 1),
    )
    plt.tight_layout()
    plt.show()


def main(df):
    """Executa a análise e a visualização de ocupação."""
    tabela, percentual = analisa_ocupacao(df)
    print(tabela)
    print(percentual)
    plotar_ocupacao(df)
    plotar_ocupacao_uf(percentual)
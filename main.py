from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from analises.analise_escolaridade import analisa_escolaridade
from analises.demografia import analisa_demografia
from visualizacao.viewEscolardade import (
    plotar_escolaridade,
    plotar_escolaridade_uf,
)
from visualizacao.viewDemograia import (
    plotar_demografia,
    plotar_demografia_uf,
)


CAMINHO_DADOS_PADRAO = (
    Path(__file__).resolve().parent
    / "dados"
    / "perfil_eleitorado_transferencia_2026.csv"
)


def carregar_dados(caminho=None):
    """Carrega o CSV principal, com o separador e codificação do TSE."""
    caminho = Path(caminho) if caminho else CAMINHO_DADOS_PADRAO
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo de dados não encontrado: {caminho}")

    return pd.read_csv(
        caminho,
        sep=";",
        encoding="latin1",
        low_memory=False,
    )


def main(df=None):
    """Executa as análises disponíveis e suas visualizações."""
    dados = carregar_dados() if df is None else df
    if not isinstance(dados, pd.DataFrame):
        raise TypeError("Os dados devem ser um DataFrame do pandas")

    tabela_escolaridade, percentual_escolaridade = analisa_escolaridade(dados)
    print("\nEscolaridade - frequência absoluta")
    print(tabela_escolaridade)
    print("\nEscolaridade - frequência relativa (%)")
    print(percentual_escolaridade)
    plotar_escolaridade(dados)
    plotar_escolaridade_uf(percentual_escolaridade)

    tabela_demografia, percentual_demografia = analisa_demografia(dados)
    print("\nDemografia - frequência absoluta")
    print(tabela_demografia)
    print("\nDemografia - frequência relativa (%)")
    print(percentual_demografia)
    plotar_demografia(dados)
    plotar_demografia_uf(percentual_demografia)

    plt.show()


if __name__ == "__main__":
    main()
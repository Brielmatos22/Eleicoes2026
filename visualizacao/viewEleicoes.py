import matplotlib.pyplot as plt

from analises.eleicoes import resultados_presidente_municipios


def plotar_resultados_por_candidato(resultados):
    if resultados is None or resultados.empty:
        raise ValueError("Não há resultados eleitorais para plotar")

    nome_candidato = "nm" if "nm" in resultados.columns else "n"
    if nome_candidato not in resultados.columns or "vap" not in resultados.columns:
        raise ValueError(
            "Os resultados devem conter nome do candidato e votos válidos"
        )

    votos = (
        resultados.groupby(nome_candidato)["vap"]
        .sum()
        .sort_values(ascending=False)
    )
    votos.plot(kind="bar", figsize=(12, 6))
    plt.title("Votos válidos por candidato")
    plt.xlabel("Candidato")
    plt.ylabel("Votos")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()


def plotar_resultados_por_uf(resultados):
    if resultados is None or resultados.empty:
        raise ValueError("Não há resultados eleitorais para plotar")

    nome_candidato = "nm" if "nm" in resultados.columns else "n"
    if not {"sigla_uf", "vap", nome_candidato}.issubset(resultados.columns):
        raise ValueError(
            "Os resultados devem conter UF, candidato e votos válidos"
        )

    tabela = resultados.pivot_table(
        index="sigla_uf",
        columns=nome_candidato,
        values="vap",
        aggfunc="sum",
        fill_value=0,
    )
    percentual = tabela.div(tabela.sum(axis=1), axis=0) * 100
    percentual.plot(kind="bar", stacked=True, figsize=(15, 7))
    plt.title("Distribuição dos votos por UF")
    plt.xlabel("Unidade federativa")
    plt.ylabel("Percentual (%)")
    plt.legend(title="Candidato", bbox_to_anchor=(1.02, 1))
    plt.tight_layout()
    plt.show()


def main(municipios, turno=1, sessao=None):
    resultados = resultados_presidente_municipios(
        municipios,
        turno=turno,
        sessao=sessao,
    )
    print(resultados.head())
    print(resultados.shape)
    plotar_resultados_por_candidato(resultados)
    plotar_resultados_por_uf(resultados)
    return resultados
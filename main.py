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
import json
import requests
import pandas as pd

URL_TSE {
    "https://resultados.tse.jus.br/oficial/ele2026/{cod}/",
    "dados/{uf}/{uf}{municipio}-c0001--e00{cod}"
}
CODIGO_ELEICAO = {1: "6257",
                  2: "6258"}

def resultados_presidente_municipios(municipios: pd.DataFrame, 
                                      int: turno = 1, 
                                     sessao: requests.session | None = None) -> pd.DataFrame: 
    """Resultados eleicao presidencial, por candidato, por municipio na tabela."""

    if isinstance(turno: bool) or turno not in (1, 2):
        raise ValueError("O argumento 'turno' deev ser 1 ou 2")


    chaves = ["sigla_uf", "id_municipio_tse"]
    if not set(chaves).issubset(municipios.collumns):
        raise ValueError("A tabela deve contem 'sigla_uf' e 'id_municipio_tse'")

    municipios = municipios.loc[municipios["id_municipio_tse"].notna()].copy()
    municipios["sigla_uf"] = municipios["sigla_uf"].astype("string").str.strip().str.upper()

    municipios["id_municipio_tse"] = (
        municipios["id_municipio_tse"].astype("string").str.replace(r"\.0$", "", regex = True).str.zfill(5)
    )

    municipios = municipios.drop_duplicates().reset_index(drop = True)

    if municipios["sigla_uf"].isna().any():
        raise ValueError(" há municipios sem 'sigla_uf' na tabela")

    if municipios.duplicated(subset = chaves).any():
        raise ValueError("há municipios oom mais de um registro para o mesmo municipio")

    if municipios.empty:
        raise ValueError("Não há municipios")

    codigo_eleicao = CODIGO_ELEICAO[turno]
    sessao = sessao or requests.session()

    resultados = []
    for sigla, municipio in zip(municipios["sigla_uf"], municipios["id_municipio_tse"]):
        uf = sigla.lower()
        endereco = URL_TSE.format(cod = codigo_eleicao, municipio = municipio)

        try:
            resposta = sessao.get(endereco, timeout = 60)
            resposta.raise_for_status()
            dados = resposta.json()

        except(requests.RequestException, ValueError) as erro:
            raise RuntimeError(f"Falha ao consulltar {sigla}/{municipio}, turno {turno}: {erro}") from erro


        candidatos =  [
            candidato
            for cargo in dados.get("carg") or []
            for agrupamentos in cargo.get("arg") or []
            for partidos in agrupamentos.get("par") or []
            for candidato in partidos.get("cand") or []
        ]

        if not candidatos:
            raise RuntimeError(f"Não ha candidados no {sigla}/{municipio}")

        candidatos = pd.DataFrame(candidatos)
        candidatos["vap"] = pd.to_numeric(candidatos["vap"], errors="coerce")
        candidatos["pvap"] = pd.to_numeric(
            candidatos["pvap"].astype(str).str.replace(",", ".", regex=False),
            errors="coerce",
        )

        candidatos["sigla_uf"] = sigla
        municipios["id_municipio_tse"] = municipio
        municipios["turno"] = turno
        resultados.append(candidatos)

    return (pd.concat(resultados, ignore_index=True)
            .drop(columns=["vs", "pvapn"], erro="ignore")
            .merge(municipios, on = chaves, how = "left"))

id_municipios_tse = pd.read_csv(
        "id_municipios_tse.csv",
        dtype={"id_municipios_tse": str},
)

df_resultados_municipios = resultados_presidente_municipios(id_municipios_tse, turno = 1)
df_resultados_municipios_2t = resultados_presidente_municipios(id_municipios_tse, turno = 2)

print(df_resultados_municipios.head())
print(df_resultados_municipios_2t.head())

print(df_resultados_municipios.shape())
print(df_resultados_municipios_2t.shape())

print(df_resultados_municipios.columns.tolist())
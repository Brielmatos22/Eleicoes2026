import pandas as pd


ESCOLARIDADE = {
    1: "Analfabeto",
    2: "Ler e escrever",
    3: "Ensino fundamental incompleto",
    4: "Ensino fundamental completo",
    5: "Ensino médio incompleto",
    6: "Ensino médio completo",
    7: "Ensino superior incompleto",
    8: "Ensino superior completo",
}


def analisa_escolaridade(df):
    """Calcula frequências absolutas e relativas de escolaridade por UF."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("O argumento 'df' deve ser um DataFrame do pandas")

    coluna_escolaridade = None
    for nome in ("CD_GRAU_INSTRUCAO", "DS_GRAU_INSTRUCAO"):
        if nome in df.columns:
            coluna_escolaridade = nome
            break

    if "SG_UF_ORIGEM" not in df.columns:
        raise ValueError("O DataFrame deve conter a coluna 'SG_UF_ORIGEM'")
    if coluna_escolaridade is None:
        raise ValueError(
            "O DataFrame deve conter 'CD_GRAU_INSTRUCAO' ou 'DS_GRAU_INSTRUCAO'"
        )

    dados = df[["SG_UF_ORIGEM", coluna_escolaridade]].copy()
    dados["SG_UF_ORIGEM"] = (
        dados["SG_UF_ORIGEM"].astype("string").str.strip().str.upper()
    )

    if coluna_escolaridade == "CD_GRAU_INSTRUCAO":
        dados[coluna_escolaridade] = pd.to_numeric(
            dados[coluna_escolaridade],
            errors="coerce",
        )
        dados = dados.rename(columns={coluna_escolaridade: "Escolaridade"})
        descricoes = dados["Escolaridade"].map(ESCOLARIDADE)
        dados["Escolaridade"] = descricoes.fillna(
            "Código " + dados["Escolaridade"].astype("string")
        )
    else:
        dados = dados.rename(columns={coluna_escolaridade: "Escolaridade"})
        dados["Escolaridade"] = dados["Escolaridade"].astype("string").str.strip()

    dados = dados.dropna(subset=["SG_UF_ORIGEM", "Escolaridade"])
    if dados.empty:
        raise ValueError("Não há dados válidos para análise de escolaridade")

    tabela = pd.crosstab(
        dados["SG_UF_ORIGEM"],
        dados["Escolaridade"],
    )
    percentual = pd.crosstab(
        dados["SG_UF_ORIGEM"],
        dados["Escolaridade"],
        normalize="index",
    ) * 100

    return tabela, percentual


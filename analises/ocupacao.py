import pandas as pd


OCUPACOES = {
    1: "Empregado",
    2: "Desempregado",
    3: "Autônomo",
    4: "Estudante",
    5: "Aposentado",
    6: "Doméstico",
    7: "Outro",
}


def analisa_ocupacao(df):
    """Calcula frequências absolutas e relativas de ocupação por UF."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("O argumento 'df' deve ser um DataFrame do pandas")

    colunas_obrigatorias = ["SG_UF_ORIGEM"]
    coluna_ocupacao = None

    for nome in ("CD_OCUPACAO", "DS_OCUPACAO"):
        if nome in df.columns:
            coluna_ocupacao = nome
            break

    if not set(colunas_obrigatorias).issubset(df.columns):
        raise ValueError("O DataFrame deve conter a coluna 'SG_UF_ORIGEM'")
    if coluna_ocupacao is None:
        raise ValueError(
            "O DataFrame deve conter 'CD_OCUPACAO' ou 'DS_OCUPACAO'"
        )

    dados = df[["SG_UF_ORIGEM", coluna_ocupacao]].copy()
    dados["SG_UF_ORIGEM"] = (
        dados["SG_UF_ORIGEM"].astype("string").str.strip().str.upper()
    )

    if coluna_ocupacao == "CD_OCUPACAO":
        dados[coluna_ocupacao] = pd.to_numeric(
            dados[coluna_ocupacao],
            errors="coerce",
        )
        dados = dados.rename(columns={coluna_ocupacao: "Ocupação"})
        ocupacoes = dados["Ocupação"].map(OCUPACOES)
        dados["Ocupação"] = ocupacoes.fillna(
            "Código " + dados["Ocupação"].astype("string")
        )
    else:
        dados = dados.rename(columns={coluna_ocupacao: "Ocupação"})

    dados = dados.dropna(subset=["SG_UF_ORIGEM", "Ocupação"])
    if dados.empty:
        raise ValueError("Não há dados válidos para análise de ocupação")

    tabela = pd.crosstab(
        dados["SG_UF_ORIGEM"],
        dados["Ocupação"],
    )
    percentual = pd.crosstab(
        dados["SG_UF_ORIGEM"],
        dados["Ocupação"],
        normalize="index",
    ) * 100

    return tabela, percentual
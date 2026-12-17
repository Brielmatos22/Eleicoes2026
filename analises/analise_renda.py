import pandas as pd


COLUNAS_RENDA = (
    "QT_RENDA",
    "VL_RENDA",
    "CD_RENDA",
    "DS_RENDA",
    "FAIXA_RENDA",
)


def analisa_renda(df):
    """Calcula transferências absolutas e relativas por faixa de renda e UF."""
    if not isinstance(df, pd.DataFrame):
        raise TypeError("O argumento 'df' deve ser um DataFrame do pandas")

    if "SG_UF_ORIGEM" not in df.columns:
        raise ValueError("O DataFrame deve conter a coluna 'SG_UF_ORIGEM'")

    coluna_renda = next(
        (nome for nome in COLUNAS_RENDA if nome in df.columns),
        None,
    )
    if coluna_renda is None:
        raise ValueError(
            "O DataFrame deve conter uma coluna de renda: "
            + ", ".join(COLUNAS_RENDA)
        )

    dados = df[["SG_UF_ORIGEM", coluna_renda]].copy()
    dados["SG_UF_ORIGEM"] = (
        dados["SG_UF_ORIGEM"].astype("string").str.strip().str.upper()
    )
    dados[coluna_renda] = dados[coluna_renda].astype("string").str.strip()
    dados = dados.rename(columns={coluna_renda: "Faixa de renda"})

    pesos = None
    if "QT_TRANSFERENCIA" in df.columns:
        pesos = pd.to_numeric(
            df["QT_TRANSFERENCIA"],
            errors="coerce",
        ).fillna(0)

    dados = dados.assign(_peso=pesos if pesos is not None else 1)
    dados = dados.dropna(subset=["SG_UF_ORIGEM", "Faixa de renda"])
    dados = dados[dados["_peso"] > 0]
    if dados.empty:
        raise ValueError("Não há dados válidos para análise de renda")

    tabela = pd.crosstab(
        dados["SG_UF_ORIGEM"],
        dados["Faixa de renda"],
        values=dados["_peso"],
        aggfunc="sum",
    ).fillna(0)

    percentual = tabela.div(tabela.sum(axis=1), axis=0) * 100
    return tabela, percentual
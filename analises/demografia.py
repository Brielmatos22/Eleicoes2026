import pandas as pd


def analisa_demografia(df):
    if not isinstance(df, pd.DataFrame):
        raise TypeError("O argumento 'df' deve ser um DataFrame do pandas")

    coluna_sexo = None
    for nome in ("DS_GENERO", "DS_SEXO", "CD_GENERO", "CD_SEXO"):
        if nome in df.columns:
            coluna_sexo = nome
            break

    if "SG_UF_ORIGEM" not in df.columns:
        raise ValueError("O DataFrame deve conter a coluna 'SG_UF_ORIGEM'")
    if coluna_sexo is None:
        raise ValueError(
            "O DataFrame deve conter uma coluna de gênero ou sexo"
        )

    dados = df[["SG_UF_ORIGEM", coluna_sexo]].copy()
    dados["SG_UF_ORIGEM"] = (
        dados["SG_UF_ORIGEM"].astype("string").str.strip().str.upper()
    )

    if coluna_sexo.startswith("CD_"):
        dados[coluna_sexo] = pd.to_numeric(
            dados[coluna_sexo],
            errors="coerce",
        )
        dados = dados.rename(columns={coluna_sexo: "Sexo"})
        dados["Sexo"] = dados["Sexo"].map(
            {2: "Masculino", 4: "Feminino"}
        ).fillna("Outro")
    else:
        dados = dados.rename(columns={coluna_sexo: "Sexo"})
        dados["Sexo"] = dados["Sexo"].astype("string").str.strip()

    dados = dados.dropna(subset=["SG_UF_ORIGEM", "Sexo"])
    if dados.empty:
        raise ValueError("Não há dados válidos para análise demográfica")

    tabela = pd.crosstab(dados["SG_UF_ORIGEM"], dados["Sexo"])
    percentual = pd.crosstab(
        dados["SG_UF_ORIGEM"],
        dados["Sexo"],
        normalize="index",
    ) * 100

    return tabela, percentual


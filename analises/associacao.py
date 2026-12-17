import pandas as pd

def analisar_associacao(df, coluna1, coluna2):
    if not isinstance(df, pd.DataFrame):
        raise TypeError("O argumento 'df' deve ser um DataFrame do pandas")
    if coluna1 not in df.columns or coluna2 not in df.columns:
        raise ValueError(
            "As duas colunas devem existir no DataFrame"
        )

    return pd.crosstab(df[coluna1], df[coluna2])
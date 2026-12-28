"""Grupos de cada variable y su peso de evidencia (WoE)."""

import numpy as np
import pandas as pd

CUTS = {
    "TiempoClienteMeses": [-np.inf, 0, 7, np.inf],
    "Tiempo_SistemaFro": [-np.inf, 0, 14, np.inf],
    "PORCEND": [-np.inf, 0.556, 0.974, np.inf],
    "Ingresos": [-np.inf, 9200, 12900, np.inf],
    "GastosFamiliares": [-np.inf, 6160, np.inf],
    "Edad": [-np.inf, 26, 33, 41, np.inf],
    "TiempoActividadAnios": [-np.inf, 2, np.inf],
    "ExperienciaSectorFinanciero": [-np.inf, 0, np.inf],
    "Obligaciones_SistemaFro": [-np.inf, 0, np.inf],
}

CATEGORY_GROUPS = {
    "Nivel_Academico": {
        "BACHILLER": "BACHILLER",
        "OTROS": "OTROS",
        "TECNÓLOGO": "TECNÓLOGO",
        "UNIVERSITARIO": "UNIVERSITARIO O MÁS",
        "ESPECIALIZACIÓN": "UNIVERSITARIO O MÁS",
    },
    "Estado_Civil": {
        "SOLTERO": "SOLTERO",
        "CASADO": "CASADO",
        "OTROS": "OTROS",
        "DIVORCIADO": "DIVORCIADO O VIUDO",
        "VIUDO": "DIVORCIADO O VIUDO",
    },
    "Genero": {"FEMENINO": "FEMENINO", "MASCULINO": "MASCULINO"},
    "Tipo_Vivienda": {"FAMILIAR": "FAMILIAR"},
}

MODEL_VARIABLES = [
    "Tiempo_SistemaFro",
    "TiempoClienteMeses",
    "PORCEND",
    "Nivel_Academico",
    "Ingresos",
    "ExperienciaSectorFinanciero",
    "Obligaciones_SistemaFro",
    "TiempoActividadAnios",
    "Tipo_Vivienda",
]

AUDIT_VARIABLES = ["Genero", "Estado_Civil", "Edad"]


def bad_rate_table(groups, target):
    """Clientes, malos, tasa de malos y peso de evidencia (WoE) de cada grupo."""
    table = (
        pd.DataFrame({"group": groups, "bad": target})
        .groupby("group", observed=True)["bad"]
        .agg(clients="size", bads="sum")
    )
    table["goods"] = table["clients"] - table["bads"]
    table["pct_clients"] = table["clients"] / table["clients"].sum()
    table["bad_rate"] = table["bads"] / table["clients"]
    pct_goods = (table["goods"] + 0.5) / table["goods"].sum()
    pct_bads = (table["bads"] + 0.5) / table["bads"].sum()
    table["woe"] = np.log(pct_goods / pct_bads)
    return table


def group_variables(df):
    """Reemplaza cada variable por el grupo al que pertenece."""
    grouped = pd.DataFrame(index=df.index)
    for col, edges in CUTS.items():
        grouped[col] = pd.cut(df[col], edges).astype(str)
    for col, mapping in CATEGORY_GROUPS.items():
        grouped[col] = df[col].map(mapping).fillna("RESTO")
    return grouped

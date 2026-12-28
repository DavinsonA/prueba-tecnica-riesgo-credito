"""Modelo final: regresión logística sobre el peso de evidencia de cada grupo."""

import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from credit_risk.binning import bad_rate_table

FINAL_VARIABLES = [
    "Tiempo_SistemaFro",
    "TiempoClienteMeses",
    "Nivel_Academico",
    "Ingresos",
]


class WoeEncoder(BaseEstimator, TransformerMixin):
    """Aprende el WoE de cada grupo con los datos de ajuste y lo aplica."""

    def fit(self, X, y):
        self.woe_ = {col: bad_rate_table(X[col], y)["woe"] for col in X.columns}
        return self

    def transform(self, X):
        encoded = {col: X[col].map(self.woe_[col]) for col in X.columns}
        return pd.DataFrame(encoded, index=X.index).fillna(0)


def build_model():
    """Devuelve el modelo sin ajustar."""
    return make_pipeline(WoeEncoder(), LogisticRegression())

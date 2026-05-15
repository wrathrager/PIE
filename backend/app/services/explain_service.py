from __future__ import annotations

import numpy as np
import shap

from app.schemas.pie import CompanyFeatures
from app.services.ml_service import FEATURE_COLUMNS, bundle


def explain_score(payload: CompanyFeatures) -> list[dict[str, float | str]]:
    row = bundle._row(payload)
    scaled = bundle.scaler.transform(row)
    explainer = shap.TreeExplainer(bundle.classifier)
    shap_values = explainer.shap_values(scaled)
    values = shap_values[0] if isinstance(shap_values, list) else shap_values[0]

    impacts = []
    for idx, feature in enumerate(FEATURE_COLUMNS):
        impacts.append({"feature": feature, "impact": round(float(values[idx]), 4)})

    ranked = sorted(impacts, key=lambda x: abs(float(x["impact"])), reverse=True)[:10]
    return ranked

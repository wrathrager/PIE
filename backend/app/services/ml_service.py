from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd

from app.core.config import settings
from app.schemas.pie import CompanyFeatures

FEATURE_COLUMNS = [
    "employee_count",
    "estimated_revenue",
    "company_age",
    "linkedin_hiring_trend",
    "website_traffic_trend",
    "funding_rounds",
    "growth_rate",
    "social_media_engagement",
    "product_launch_frequency",
    "hiring_activity",
    "previous_sponsorship_history",
    "prior_partnership_count",
    "past_event_participation",
    "outreach_attempts",
    "response_history",
    "industry_overlap_score",
    "target_audience_overlap",
    "brand_alignment_score",
    "geographic_overlap",
    "quarter_of_year",
    "month",
    "festival_season",
    "college_fest_season",
    "hiring_season",
    "budget_cycle_period",
    "financial_quarter_end",
    "marketing_spend_season",
    "previous_response_delay",
    "preferred_contact_month",
    "average_response_rate",
    "industry_code",
    "channel_code",
]

INDUSTRY_MAP = {
    "Fintech": 1,
    "Edtech": 2,
    "AI": 3,
    "SaaS": 4,
    "Automotive": 5,
    "Healthcare": 6,
    "Ecommerce": 7,
    "Gaming": 8,
    "Consumer tech": 9,
}

CHANNEL_MAP = {"Email": 1, "LinkedIn": 2, "Call": 3, "In-Person": 4}


class ModelBundle:
    def __init__(self) -> None:
        model_root = Path(__file__).resolve().parents[3] / "ml" / "artifacts"
        if settings.model_dir:
            candidate = Path(settings.model_dir)
            model_root = candidate if candidate.exists() else model_root

        self.classifier = joblib.load(model_root / "conversion_classifier.pkl")
        self.regressor = joblib.load(model_root / "sponsorship_regressor.pkl")
        self.scaler = joblib.load(model_root / "feature_scaler.pkl")

    def _row(self, features: CompanyFeatures) -> pd.DataFrame:
        payload: dict[str, Any] = features.model_dump()
        payload["industry_code"] = INDUSTRY_MAP.get(features.industry, 0)
        payload["channel_code"] = CHANNEL_MAP.get(features.preferred_outreach_channel, 0)
        return pd.DataFrame([payload])[FEATURE_COLUMNS]

    def predict(self, features: CompanyFeatures) -> dict[str, float]:
        row = self._row(features)
        scaled = self.scaler.transform(row)
        conv_prob = float(self.classifier.predict_proba(scaled)[0, 1])
        expected_value = float(self.regressor.predict(scaled)[0])
        timing_score = self._timing_score(features)
        score = np.clip((conv_prob * 55) + (timing_score * 0.35) + (features.brand_alignment_score * 10), 0, 100)
        return {
            "conversion_probability": round(conv_prob * 100, 2),
            "expected_sponsorship_value": round(max(expected_value, 0), 2),
            "outreach_timing_score": round(timing_score, 2),
            "partnership_score": round(float(score), 2),
        }

    @staticmethod
    def _timing_score(features: CompanyFeatures) -> float:
        seasonal_boost = (
            features.festival_season * 16
            + features.college_fest_season * 14
            + features.hiring_season * 18
            + features.budget_cycle_period * 20
            + features.marketing_spend_season * 18
            + features.financial_quarter_end * 14
        )
        month_proximity = max(0, 12 - abs(features.month - features.preferred_contact_month))
        base = (seasonal_boost * 0.75) + (month_proximity * 2.4) + (features.average_response_rate * 18)
        return float(np.clip(base, 0, 100))


bundle = ModelBundle()

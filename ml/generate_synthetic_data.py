from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N = 20000
RNG = np.random.default_rng(SEED)

INDUSTRIES = [
    "Fintech", "Edtech", "AI", "SaaS", "Automotive", "Healthcare", "Ecommerce", "Gaming", "Consumer tech"
]
CHANNELS = ["Email", "LinkedIn", "Call", "In-Person"]
CITIES = ["Bengaluru", "Mumbai", "Delhi", "Pune", "Hyderabad", "Chennai"]


def bounded_normal(mean: float, std: float, low: float, high: float, n: int) -> np.ndarray:
    return np.clip(RNG.normal(mean, std, n), low, high)


def main() -> None:
    industries = RNG.choice(INDUSTRIES, size=N)
    maturity = RNG.choice(["startup", "growth", "mature"], p=[0.35, 0.4, 0.25], size=N)
    months = RNG.integers(1, 13, size=N)

    employee_count = np.where(
        maturity == "startup", RNG.integers(20, 300, N),
        np.where(maturity == "growth", RNG.integers(200, 3000, N), RNG.integers(3000, 50000, N))
    )
    company_age = np.where(
        maturity == "startup", RNG.integers(1, 6, N),
        np.where(maturity == "growth", RNG.integers(4, 16, N), RNG.integers(10, 60, N))
    )
    estimated_revenue = employee_count * bounded_normal(0.35, 0.12, 0.1, 0.8, N) * 1e6
    funding_rounds = np.where(maturity == "startup", RNG.integers(0, 4, N), np.where(maturity == "growth", RNG.integers(1, 6, N), RNG.integers(0, 3, N)))

    linkedin_hiring_trend = bounded_normal(0.52, 0.23, 0, 1, N)
    website_traffic_trend = bounded_normal(0.48, 0.2, 0, 1, N)
    growth_rate = bounded_normal(0.38, 0.24, -0.2, 1.2, N)
    social_media_engagement = bounded_normal(0.45, 0.2, 0, 1, N)
    product_launch_frequency = bounded_normal(0.4, 0.22, 0, 1, N)
    hiring_activity = bounded_normal(0.5, 0.21, 0, 1, N)

    previous_sponsorship_history = RNG.poisson(1.8, N)
    prior_partnership_count = RNG.poisson(3.1, N)
    past_event_participation = RNG.poisson(2.7, N)
    outreach_attempts = RNG.poisson(4.3, N)
    response_history = bounded_normal(0.5, 0.22, 0, 1, N)

    industry_overlap_score = bounded_normal(0.56, 0.22, 0, 1, N)
    target_audience_overlap = bounded_normal(0.58, 0.21, 0, 1, N)
    brand_alignment_score = bounded_normal(0.6, 0.2, 0, 1, N)
    geographic_overlap = bounded_normal(0.54, 0.22, 0, 1, N)

    quarter_of_year = ((months - 1) // 3) + 1
    festival_season = np.isin(months, [8, 9, 10, 11]).astype(int)
    college_fest_season = np.isin(months, [1, 2, 3, 8, 9]).astype(int)
    hiring_season = np.isin(months, [1, 2, 7, 8]).astype(int)
    budget_cycle_period = np.isin(months, [3, 4, 12]).astype(int)
    financial_quarter_end = np.isin(months, [3, 6, 9, 12]).astype(int)
    marketing_spend_season = np.isin(months, [4, 5, 9, 10]).astype(int)

    previous_response_delay = bounded_normal(5.5, 3.0, 0.5, 20, N)
    preferred_contact_month = np.clip(months + RNG.integers(-2, 3, N), 1, 12)
    preferred_outreach_channel = RNG.choice(CHANNELS, size=N, p=[0.45, 0.35, 0.15, 0.05])
    average_response_rate = bounded_normal(0.51, 0.2, 0, 1, N)

    base_conversion = (
        0.17
        + 0.16 * industry_overlap_score
        + 0.14 * target_audience_overlap
        + 0.12 * brand_alignment_score
        + 0.08 * response_history
        + 0.09 * hiring_activity
        + 0.06 * marketing_spend_season
        + 0.06 * budget_cycle_period
        + 0.03 * funding_rounds
        - 0.02 * (previous_response_delay / 10)
    )
    conversion_probability = np.clip(base_conversion + RNG.normal(0, 0.07, N), 0.03, 0.96)
    conversion_label = (RNG.random(N) < conversion_probability).astype(int)

    expected_sponsorship_value = (
        150000
        + estimated_revenue * (0.0008 + 0.0012 * brand_alignment_score)
        + funding_rounds * 60000
        + hiring_activity * 110000
        + target_audience_overlap * 250000
        + previous_sponsorship_history * 70000
        + marketing_spend_season * 90000
        + RNG.normal(0, 80000, N)
    )
    expected_sponsorship_value = np.clip(expected_sponsorship_value, 50000, 4_500_000)

    outreach_timing_score = np.clip(
        25
        + festival_season * 14
        + college_fest_season * 10
        + hiring_season * 15
        + budget_cycle_period * 18
        + marketing_spend_season * 16
        + average_response_rate * 17
        + RNG.normal(0, 8, N),
        0,
        100,
    )
    partnership_score = np.clip(
        conversion_probability * 58 + outreach_timing_score * 0.32 + brand_alignment_score * 10 + RNG.normal(0, 3, N),
        0,
        100,
    )

    df = pd.DataFrame(
        {
            "company_name": [f"Company_{i:05d}" for i in range(N)],
            "industry": industries,
            "employee_count": employee_count,
            "headquarters": RNG.choice(CITIES, size=N),
            "estimated_revenue": estimated_revenue,
            "company_age": company_age,
            "linkedin_hiring_trend": linkedin_hiring_trend,
            "website_traffic_trend": website_traffic_trend,
            "funding_rounds": funding_rounds,
            "growth_rate": growth_rate,
            "social_media_engagement": social_media_engagement,
            "product_launch_frequency": product_launch_frequency,
            "hiring_activity": hiring_activity,
            "previous_sponsorship_history": previous_sponsorship_history,
            "prior_partnership_count": prior_partnership_count,
            "past_event_participation": past_event_participation,
            "outreach_attempts": outreach_attempts,
            "response_history": response_history,
            "industry_overlap_score": industry_overlap_score,
            "target_audience_overlap": target_audience_overlap,
            "brand_alignment_score": brand_alignment_score,
            "geographic_overlap": geographic_overlap,
            "quarter_of_year": quarter_of_year,
            "month": months,
            "festival_season": festival_season,
            "college_fest_season": college_fest_season,
            "hiring_season": hiring_season,
            "budget_cycle_period": budget_cycle_period,
            "financial_quarter_end": financial_quarter_end,
            "marketing_spend_season": marketing_spend_season,
            "previous_response_delay": previous_response_delay,
            "preferred_contact_month": preferred_contact_month,
            "preferred_outreach_channel": preferred_outreach_channel,
            "average_response_rate": average_response_rate,
            "conversion_label": conversion_label,
            "conversion_probability": conversion_probability * 100,
            "expected_sponsorship_value": expected_sponsorship_value,
            "outreach_timing_score": outreach_timing_score,
            "partnership_score": partnership_score,
            "best_contact_window": pd.to_datetime(months, format="%m").strftime("%B"),
        }
    )

    out = Path(__file__).resolve().parent / "data" / "synthetic_companies.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"saved {len(df)} rows to {out}")


if __name__ == "__main__":
    main()

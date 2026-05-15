from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from lightgbm import LGBMRegressor
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, f1_score, mean_squared_error, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from xgboost import XGBClassifier


def main() -> None:
    root = Path(__file__).resolve().parent
    df = pd.read_csv(root / "data" / "synthetic_companies.csv")

    drop_cols = [
        "company_name", "headquarters", "best_contact_window",
        "conversion_probability", "partnership_score", "outreach_timing_score", "expected_sponsorship_value"
    ]
    X = df.drop(columns=drop_cols + ["conversion_label"])
    y_cls = df["conversion_label"]
    y_reg = df["expected_sponsorship_value"]

    categorical = ["industry", "preferred_outreach_channel"]
    numeric = [c for c in X.columns if c not in categorical]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "num",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler()),
                ]),
                numeric,
            ),
            (
                "cat",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("enc", OneHotEncoder(handle_unknown="ignore")),
                ]),
                categorical,
            ),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(X, y_cls, test_size=0.2, random_state=42, stratify=y_cls)

    xgb_pipe = Pipeline([
        ("prep", preprocessor),
        ("clf", XGBClassifier(n_estimators=200, max_depth=6, learning_rate=0.06, subsample=0.9, colsample_bytree=0.9, eval_metric="logloss", random_state=42)),
    ])
    rf_pipe = Pipeline([
        ("prep", preprocessor),
        ("clf", RandomForestClassifier(n_estimators=250, max_depth=14, random_state=42, n_jobs=-1)),
    ])

    xgb_pipe.fit(X_train, y_train)
    rf_pipe.fit(X_train, y_train)

    for name, model in [("xgboost", xgb_pipe), ("random_forest", rf_pipe)]:
        preds = model.predict(X_test)
        probs = model.predict_proba(X_test)[:, 1]
        print(f"[{name}] Accuracy={accuracy_score(y_test, preds):.4f} F1={f1_score(y_test, preds):.4f} ROC_AUC={roc_auc_score(y_test, probs):.4f}")

    best_classifier = xgb_pipe

    Xr_train, Xr_test, yr_train, yr_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)
    reg_pipe = Pipeline([
        ("prep", preprocessor),
        ("reg", LGBMRegressor(n_estimators=260, learning_rate=0.05, max_depth=8, random_state=42)),
    ])
    reg_pipe.fit(Xr_train, yr_train)
    reg_preds = reg_pipe.predict(Xr_test)
    rmse = np.sqrt(mean_squared_error(yr_test, reg_preds))
    print(f"[lightgbm] RMSE={rmse:.2f}")

    artifacts = root / "artifacts"
    artifacts.mkdir(exist_ok=True)

    # lightweight inference models expected by FastAPI service
    X_encoded = pd.get_dummies(
        X.assign(
            industry_code=df["industry"].map({
                "Fintech": 1, "Edtech": 2, "AI": 3, "SaaS": 4, "Automotive": 5,
                "Healthcare": 6, "Ecommerce": 7, "Gaming": 8, "Consumer tech": 9,
            }),
            channel_code=df["preferred_outreach_channel"].map({"Email": 1, "LinkedIn": 2, "Call": 3, "In-Person": 4}),
        ).drop(columns=["industry", "preferred_outreach_channel"]),
        drop_first=False,
    )

    cols = [
        "employee_count","estimated_revenue","company_age","linkedin_hiring_trend","website_traffic_trend","funding_rounds",
        "growth_rate","social_media_engagement","product_launch_frequency","hiring_activity","previous_sponsorship_history",
        "prior_partnership_count","past_event_participation","outreach_attempts","response_history","industry_overlap_score",
        "target_audience_overlap","brand_alignment_score","geographic_overlap","quarter_of_year","month","festival_season",
        "college_fest_season","hiring_season","budget_cycle_period","financial_quarter_end","marketing_spend_season",
        "previous_response_delay","preferred_contact_month","average_response_rate","industry_code","channel_code"
    ]
    X_small = X.assign(
        industry_code=df["industry"].map({
            "Fintech": 1, "Edtech": 2, "AI": 3, "SaaS": 4, "Automotive": 5,
            "Healthcare": 6, "Ecommerce": 7, "Gaming": 8, "Consumer tech": 9,
        }),
        channel_code=df["preferred_outreach_channel"].map({"Email": 1, "LinkedIn": 2, "Call": 3, "In-Person": 4}),
    )[cols]

    scaler = StandardScaler().fit(X_small)
    Xs = scaler.transform(X_small)
    clf_small = XGBClassifier(n_estimators=180, max_depth=6, learning_rate=0.06, subsample=0.9, colsample_bytree=0.9, eval_metric="logloss", random_state=42)
    reg_small = LGBMRegressor(n_estimators=220, learning_rate=0.05, max_depth=8, random_state=42)
    clf_small.fit(Xs, y_cls)
    reg_small.fit(Xs, y_reg)

    joblib.dump(clf_small, artifacts / "conversion_classifier.pkl")
    joblib.dump(reg_small, artifacts / "sponsorship_regressor.pkl")
    joblib.dump(scaler, artifacts / "feature_scaler.pkl")


if __name__ == "__main__":
    main()

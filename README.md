# PIE - Partnership Intelligence Engine

## Problem Statement
PIE helps volunteer business-development teams prioritize sponsorship outreach using AI instead of random/manual targeting. It predicts conversion probability, expected sponsorship value, partnership priority score, and best outreach timing using growth + seasonality signals.

## Architecture
```text
Frontend (Next.js + TS + CSS Modules + Recharts)
   |
   v
FastAPI Backend (Scoring, Recommendations, Heatmaps, Volunteers, SHAP)
   |
   +--> PostgreSQL (volunteers, assignments)
   |
   +--> ML Artifacts (XGBoost classifier, LightGBM regressor, scaler)
   |
   +--> Synthetic Dataset (20,000 realistic companies)
```

## Project Structure
- `frontend/` Next.js dashboard
- `backend/` FastAPI API + services
- `ml/` synthetic data generation + model training + artifacts
- `database/` PostgreSQL init scripts
- `docker/` Dockerfiles

## ML Pipeline
1. Generate synthetic company dataset with seasonality, growth, outreach behavior.
2. Preprocess with imputation, encoding, scaling.
3. Train classification models (`XGBoost`, `RandomForest`) for conversion outcome.
4. Train regression model (`LightGBM`) for sponsorship value.
5. Evaluate with Accuracy, F1, ROC AUC, RMSE.
6. Persist inference artifacts for API scoring.

## Key Features Implemented
- Company scoring endpoint (`/score`) with:
  - Partnership Score (0-100)
  - Conversion Probability (%)
  - Expected Sponsorship Value (INR)
  - Outreach Timing Score (0-100)
  - Best month/quarter/week recommendation
- Top target recommendation endpoint (`/recommendations`)
- Executive metrics + heatmap data endpoints
- Company detail endpoint
- SHAP explanation endpoint
- Volunteer assignment and analytics endpoints
- Responsive dashboard pages:
  - Executive Overview
  - Target Ranking
  - Outreach Heatmaps
  - Company Detail
  - Volunteer Management

## Local Run
1. Generate synthetic data
```bash
python ml/generate_synthetic_data.py
```
2. Train models
```bash
python ml/train_models.py
```
3. Run with Docker
```bash
docker compose up --build
```
4. Open
- Frontend: `http://localhost:3000`
- Backend docs: `http://localhost:8000/docs`

## Future Improvements
- Real CRM/email/calendar integrations
- Sequence modeling for outreach cadence
- Multi-armed bandit outreach scheduling
- Role-based auth and activity audit logs
- Batch SHAP caching and model monitoring

## Resume Bullets
- Built AI-powered Partnership Intelligence Engine predicting sponsorship conversion probability and optimal outreach timing through business-growth signals and seasonality analytics.
- Developed recommendation dashboard used for volunteer outreach allocation and sponsor targeting.

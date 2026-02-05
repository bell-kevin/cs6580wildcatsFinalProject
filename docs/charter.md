# Project Charter

## Business Question
How accurately can we predict a rainy day in Seattle using a blend of daily meteorological signals and day-of-year climatology normals?

## Stakeholder
Seattle event operations managers and logistics planners.

## Success Metrics
- **Model metrics:** F1 score >= 0.75 and ROC-AUC >= 0.80.
- **Operational metric:** Convert model probabilities into a simple risk band (`Low`, `Moderate`, `High`) for daily staffing recommendations.

## Team Roles
- **Project Manager / Git Lead:** Kevin Bell
- **Data Engineer:** Kevin Bell
- **Modeling Lead:** Kevin Bell
- **Research & Documentation:** Kevin Bell

## Data Sources
- **Dataset A:** Seattle Weather (Vega datasets, CSV).
- **Dataset B:** Seattle Weather Hourly Normals (Vega datasets, CSV).

## Join Strategy
- Join key: `month_day` derived from `date` in both datasets.
- Granularity alignment: hourly normals are aggregated to day-of-year averages.
- Join method: left join weather table onto aggregated normals by `month_day`.

## Risks and Mitigations
- **Risk:** Timestamp parsing mismatch.
  - **Mitigation:** strict datetime parsing and normalized derived join key.
- **Risk:** Class imbalance in rainy/non-rainy labels.
  - **Mitigation:** stratified train/test split and threshold-aware reporting.

# Dashboard screenshots for the presentation

Taken from the full database (six states, 2024–2025), filtered to dataset #3 (the daily CAMPD data), with the what-if slider at +10%.
Open the same view with `http://127.0.0.1:5000/dashboard?dataset_id=3&change=10`.

| File | What it shows | Talking points |
|---|---|---|
| `1_filters_and_descriptive_statistics.png` | Filters, KPI tiles, full statistics table | Sample variance and std dev (n − 1). Missing values are counted, not treated as zero. |
| `2_emissions_charts.png` | Emissions over time, top emitters, heat input vs. CO₂, TRACI summary | Daily CO₂ rises in summer and winter. CO₂ follows heat input almost exactly (CAMPD calculates CO₂ from it). TRACI converts tons to kg and multiplies by the factor. |
| `3_derived_indicators_and_distributions.png` | Intensity and heat rate by year and state, CO₂ histogram, correlation heat map | About 0.86 t CO₂ per MWh and a heat rate near 9.3 mmBtu/MWh. The histogram is log-scaled because a few big units dominate. CO₂ and heat input correlate near 1. |
| `4_co2_forecast_models.png` | Model table, error chart, actual vs. forecast | Yesterday's value is the baseline. Random Forest beats it by about 15% RMSE (888 vs. 1,047 in KY). The same-day-heat row shows why that input is leakage (R² 0.998). Split is by date. |
| `5_what_if_sensitivity.png` | Slider, curve, input comparison | +10% on yesterday's operating level raises the forecast about 11%. Sensitivity ≈ 1.17% per 1%. The curve marks the baseline; red shading means outside the training range. |
| `6_scenario_comparison.png` | Named scenarios vs. baseline | Heat input −5% and fuel switch show 0 change with Random Forest: tree models only move when an input crosses a split they learned. Pick Ridge in the Model box to see a smooth, linear response. |

Limitations to mention: one test period; gross load, unit type and control technology are limited or missing; what-if shows model behavior, not real-world cause and effect. See `CHANGES.md`.

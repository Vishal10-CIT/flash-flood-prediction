# Flash Flood Prediction (Nilgiris)

Nilgiris district (Tamil Nadu) ku flash flood risk predict panra ML project. Small, honest prototype.

## Data
- **Rainfall:** Open-Meteo archive API, daily precipitation (2015–2025, 4018 rows), Ooty point (11.41, 76.70)
- **Elevation:** Open-Meteo elevation API, single point (2231 m). Same value for all rows, so not yet a useful feature
- **Flood labels:** News reports la irundhu manual ah (date windows)
  - 2019-10-18 to 2019-10-22 (heavy rain, landslides, dam releases)
  - 2021-11-08 to 2021-11-14 (Kotagiri–Mettupalayam landslides, school holidays)
  - 2023-11-23 to 2023-11-24 (Coonoor–Mettupalayam landslides)
- **Proxy label (comparison only):** precipitation > 50 mm

## Features
- `precipitation_sum` (daily rainfall)
- `rain_3day` (3-day rolling rainfall sum)
- `elevation_m`

## Model
- Logistic Regression, `class_weight="balanced"`
- Stratified 80/20 split, `random_state=42`

## Results
| Version | Flood events | Test flood days | Recall |
|---|---|---|---|
| Rainfall + elevation | 2 | 2 | 0.50 |
| + rain_3day | 2 | 2 | 0.50 |
| + 2023 event | 3 | 3 | 0.33 |
| + Aug 2020 event | 4 | 4 | 1.00 (precision 0.03) |

Precision very low (~0.01) because of `class_weight="balanced"` and few positive samples.

## Limitations
- Only 3 flood events (14 flood days), so the positive class is tiny
- Test set has only 3 flood days; results are not statistically reliable
- Labels are approximate date windows from news, not exact flood timing
- Open-Meteo is a grid estimate: Nov 2023 news said 241 mm in Kotagiri, Open-Meteo shows ~9 mm on Nov 23
- Elevation is a single point, soil and land use not added yet

## Status
- [x] Data load and cleaning
- [x] Flood labels from news (3 events)
- [x] Rolling rainfall feature
- [x] Baseline Logistic Regression
- [ ] More flood events (target 5+)
- [ ] Spatial elevation / slope data
- [ ] Soil and land use features
- [ ] Streamlit dashboard
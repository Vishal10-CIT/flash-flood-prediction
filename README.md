# Flash Flood Prediction (Nilgiris)

Nilgiris district (Tamil Nadu) ku flash flood risk predict panra ML project.

## Data
- **Rainfall:** Open-Meteo archive API, daily precipitation (2015–2025, ~4018 rows)
- **Flood labels:** News reports la irundhu manual ah
  - 2019-10-18 to 2019-10-22 (Nilgiris heavy rain, landslides, dam releases)
  - 2021-11-08 to 2021-11-14 (Kotagiri–Mettupalayam landslides, school holidays)
- **Proxy label (comparison):** precipitation > 50mm

## Limitations
- Only 2 flood events, so very small positive class (12 days)
- Labels are rough date windows, not exact flood timing
- Soil, slope, land use data not added yet

## Status
- [x] Data load and cleaning
- [x] Flood labels from news
- [ ] Elevation / slope data
- [ ] Model training (Logistic Regression)
- [ ] Recall-focused evaluation
- [ ] Streamlit dashboard
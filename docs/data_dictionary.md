# Data Dictionary (Processed Dataset)

| Column | Type | Description |
|---|---|---|
| date | datetime64[ns] | Calendar date for the weather observation. |
| precipitation | float | Daily precipitation in inches. |
| temp_max | float | Daily maximum temperature (°F). |
| temp_min | float | Daily minimum temperature (°F). |
| wind | float | Average daily wind speed. |
| weather | string | Original weather category from source data. |
| month_day | string | Month-day key (`MM-DD`) used for dataset join. |
| normal_pressure | float | Hourly-normal climatology pressure aggregated to day-of-year. |
| normal_temperature | float | Hourly-normal climatology temperature aggregated to day-of-year. |
| normal_wind | float | Hourly-normal climatology wind aggregated to day-of-year. |
| day_of_week | int | Day of week where Monday=0 and Sunday=6. |
| month | int | Month of year (1-12). |
| rainy_day | int | Target variable. 1 when `weather == rain`, else 0. |
| rain_risk_band | string | Derived rule-based risk label from precipitation (`Low`, `Moderate`, `High`). |

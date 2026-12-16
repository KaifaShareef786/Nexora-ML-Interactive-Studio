# Data dictionary and provenance

## Bundled browser demo
The website creates 500 synthetic SKU records in the browser using a fixed seed. The Python training script can generate 1,200 synthetic records. Neither dataset is from PND or any real distributor. The labels are generated from a transparent teaching rule using demand exposure, stock, lead time, supplier reliability and random noise. They are useful for demonstrating code and controls, not for estimating real company performance.

## Required schema for authorized operational data

| Field | Meaning | Unit / type | Prediction-time availability |
|---|---|---|---|
| `avg_daily_demand` | Mean daily units sold over a past lookback window | units/day | Yes, from historical sales |
| `demand_std` | Standard deviation of daily demand in the same lookback | units/day | Yes, from historical sales |
| `on_hand` | Available on-hand quantity at snapshot time | units | Yes, inventory snapshot |
| `lead_time_days` | Expected supplier replenishment lead time | days | Yes, approved supplier records |
| `supplier_reliability` | Historical on-time delivery percentage | 0–100 | Yes, past deliveries only |
| `promotion_pct` | Planned promotion uplift or intensity | percent | Only if known at snapshot time |
| `seasonality_index` | Seasonal demand multiplier computed from past data | ratio | Yes, if computed without future leakage |
| `demand_trend_pct` | Recent trend relative to baseline | percent | Yes, from past data |
| `stockout_within_horizon` | Verified stockout event in a future horizon | 0/1 label | Target only; never a feature |

Do not use future sales, future inventory, realized stockout labels or post-snapshot supplier outcomes as model inputs.

## Public real-world datasets to investigate

1. UCI Online Retail II: https://archive.ics.uci.edu/dataset/502/online+retail+ii — transaction data. It does not provide stock-on-hand or verified stockout labels.
2. UCI Online Retail: https://archive.ics.uci.edu/dataset/352/online+retail — invoice transactions. It does not provide stock-on-hand or verified stockout labels.
3. Kaggle Store Item Demand Forecasting Challenge: https://www.kaggle.com/competitions/demand-forecasting-kernels-only — daily store-item sales; Kaggle access/terms apply. Sales are not direct stockout labels.
4. Kaggle M5 Forecasting Accuracy: https://www.kaggle.com/competitions/m5-forecasting-accuracy — retail item-store sales, calendar and price data; competition rules apply. It does not directly provide every operational inventory field needed here.

Use at least three datasets for documented academic comparison, but do not imply any one of these is PND data or contains stockout ground truth unless verified from its schema.

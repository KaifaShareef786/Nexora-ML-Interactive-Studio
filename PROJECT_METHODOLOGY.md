# Project methodology: FMCG Stockout Risk Prediction

## Research question
Can a Random Forest classifier use SKU-level demand and supply signals available at a decision snapshot to identify products that may stock out within a defined future horizon?

## Unit of analysis
One SKU (and, where available, one warehouse / branch) at a dated inventory snapshot. The unit must be fixed before constructing labels.

## Target construction
`stockout_within_horizon = 1` if verified available inventory reaches zero or a business-approved stockout condition occurs within the next H days; otherwise 0. The organization must define treatment of backorders, reserved stock, substitutions, closed days and data outages.

## Candidate features
Past average daily demand, past demand standard deviation, on-hand quantity at snapshot, supplier lead time estimate known at snapshot, historical supplier reliability, known promotion plan, seasonal index computed from past periods and recent demand trend. Product IDs are identifiers, not numeric magnitude features. Future outcomes must never enter X.

## Model choice
Random Forest is selected because it can model nonlinear interactions, handle mixed ranges after appropriate encoding and aggregate many decision trees. It is a supervised binary classifier. The project should still compare it to simple baselines and verify that it beats a useful business rule.

## Validation
For real operational data, use a time-ordered split or rolling-origin validation. Ensure no SKU snapshot from the future enters training for an earlier test period. Consider SKU/store grouping when the same entity appears repeatedly. Report class prevalence, confusion matrix, precision, recall, F1, PR-AUC / ROC-AUC as appropriate, calibration and business-weighted costs.

## Decision layer
Risk scores prioritize review. Reorder point and safety stock are calculated separately from the classifier. The final order quantity must also consider minimum order quantity, case pack, shelf life, warehouse capacity, cash constraints and supplier constraints.

## Failure modes to investigate
- Stockout labels inferred from sales zeros rather than inventory records.
- Sales censored by stockouts, creating misleading demand estimates.
- Data leakage from future purchase receipts or realized promotions.
- Supplier lead-time estimates that ignore delays or variability.
- Class imbalance and poorly calibrated probability outputs.
- Distribution drift, new products, promotions and exceptional events.
- Overreliance on feature importance as if it were causal.

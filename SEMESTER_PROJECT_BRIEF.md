# Semester Project Brief — FMCG Stockout Risk Prediction

## Academic identity
- **Student:** Kaifa Shareef
- **Roll number:** BSM-23-26
- **Program:** BS Mathematics
- **Semester:** VII
- **Course:** Machine Learning
- **Instructor:** Prof. Dr. Imran Javaid
- **Department:** CASPAM
- **University:** Bahauddin Zakariya University (BZU), Multan

## Project identity
- **Title:** FMCG Stockout Risk Prediction
- **Industry context:** PND — Pak National Distributors, Multan
- **Domain:** Machine Learning, predictive analytics and inventory decision support
- **Selected algorithm:** Random Forest classification

## Problem statement
FMCG distributors manage many products with different demand levels, stock quantities and supplier lead times. When demand during replenishment lead time is greater than the available inventory, a product may become unavailable. Manual review across many stock-keeping units (SKUs) can make it difficult to prioritize products that need attention.

## Proposed solution
The project demonstrates a Random Forest classifier that estimates whether a product may experience a stockout within a defined future horizon. Candidate inputs include average daily demand, demand variability, on-hand stock, supplier lead time, supplier reliability, promotion information, seasonality and demand trend. A risk score is intended to help an inventory planner prioritize human review; it is not an automatic purchase order.

## Mathematical foundation
- **Inventory position:** `IP = on_hand + on_order - backorders`
- **Lead-time demand (simple expectation):** `μ_d × L`
- **Safety stock (simplified assumptions):** `SS = z × σ_d × √L`
- **Reorder point:** `ROP = μ_d × L + z × σ_d × √L`
- **Gini impurity:** `G = 1 − Σ p_k²`
- **Forest vote fraction:** `p̂ = (1/T) Σ I(h_t(x) = 1)`

The reorder-point calculation is a separate inventory-policy tool. It is not the Random Forest algorithm. These simplified formulas assume stable daily demand variation and fixed lead time.

## Random Forest workflow
1. Define one dated observation per SKU (and warehouse, if applicable).
2. Prepare authorized historical features that were known at the prediction snapshot.
3. Define a verified stockout target over an agreed future horizon.
4. Split data by time for realistic evaluation.
5. Train multiple decision trees using bootstrap samples and random feature subsets.
6. Aggregate tree votes to produce a class estimate / risk score.
7. Evaluate with confusion matrix, precision, recall, F1 and suitable ranking metrics.
8. Present risk flags to a human planner for review and monitor model performance over time.

## Current implementation status and limitations
The website includes an educational browser-based forest and a Python scikit-learn training pathway. Its currently bundled demonstration records are seeded synthetic data. **No authorized PND operational dataset was supplied for this build.** Therefore, demo metrics, predictions, risk flags and charts are illustrative only; they are not PND measurements, validated business outcomes or evidence of deployment at PND.

A real implementation requires written data authorization, a business-approved stockout definition, a prediction horizon, timestamped inventory and demand history, careful time-based validation, leakage checks, calibration and operational review.

## Intended users and potential value
Inventory planners, replenishment staff, supply-chain analysts and supervisors may use a validated system to prioritize SKU review, identify changing demand/supply patterns and support more structured replenishment discussions. These are expected benefits, not measured results.

## Student learning outcomes
- Connect mathematical statistics and probability with a practical classification task.
- Explain how decision trees split observations and how a Random Forest aggregates them.
- Prepare data, evaluate a classifier and interpret common metrics.
- Distinguish predictive risk estimation from inventory-policy calculations.
- Communicate limitations and data requirements responsibly.

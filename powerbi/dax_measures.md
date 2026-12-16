# DAX Measures (with expected values at 1 Dec 2026 cutoff)

Every percentage is weighted: numerator and denominator are totals, never an
average of percentages. Expected values reconcile to `data/metrics.json`.

| Measure | DAX | Numerator / Denominator | Expected |
|---|---|---|---|
| Suppliers Assessed | `DISTINCTCOUNT(supplier_scorecard[supplier_id])` | — | 50 |
| Average Sustainability Score | `AVERAGE(supplier_scorecard[overall_sustainability_score])` | Σ scores / 50 | 69.1 |
| High Critical Suppliers | `CALCULATE(COUNTROWS(supplier_scorecard), KEEPFILTERS(supplier_scorecard[risk_priority] IN {"High","Critical"}))` | — | 20 |
| Spend Exposed High Critical | `CALCULATE(SUM(supplier_scorecard[annual_procurement_spend_usd]), KEEPFILTERS(supplier_scorecard[risk_priority] IN {"High","Critical"}))` | — | 299,010,000 |
| Spend Exposed % | `DIVIDE([Spend Exposed High Critical], SUM(supplier_scorecard[annual_procurement_spend_usd]))` | exposed spend / total spend | 43.5% |
| Certificates Expired or Missing | `CALCULATE(COUNTROWS(certification_tracker), KEEPFILTERS(certification_tracker[certification_status] IN {"Expired","Missing"}))` | — | 16 |
| Certificates Expiring 90d | `CALCULATE(COUNTROWS(certification_tracker), certification_tracker[certification_status]="Valid - Expiring Within 90 Days")` | — | 5 |
| Renewable Electricity % | `DIVIDE(SUM(environmental_performance[renewable_electricity_kwh]), SUM(environmental_performance[electricity_kwh]))` | Σ renewable kWh / Σ kWh | 45.1% |
| Waste Recycling Rate % | `DIVIDE(SUM(environmental_performance[waste_recycled_kg]), SUM(environmental_performance[waste_generated_kg]))` | Σ recycled kg / Σ waste kg | 64.3% |
| Environmental Incidents | `SUM(environmental_performance[environmental_incidents])` | — | 69 |
| Open Major Critical Findings | `CALCULATE(COUNTROWS(audit_findings), audit_findings[finding_status]="Open", audit_findings[finding_severity] IN {"Major","Critical"})` | — | 18 |
| Overdue Actions | `CALCULATE(COUNTROWS(corrective_actions), KEEPFILTERS(corrective_actions[corrective_action_status]="Overdue"))` | — | 32 |
| CAPA Closure Rate % | `DIVIDE(CALCULATE(COUNTROWS(corrective_actions), KEEPFILTERS(corrective_actions[corrective_action_status]="Closed")), COUNTROWS(corrective_actions))` | closed / all actions | 22.2% |
| Findings Without Action | `COUNTROWS(audit_findings) - COUNTROWS(corrective_actions)` | one action max per finding in this model | 8 |

| Pending Verification | `CALCULATE(COUNTROWS(corrective_actions), KEEPFILTERS(corrective_actions[corrective_action_status]="Verification Pending"))` | Completed task awaiting verification | 8 |
| Effectiveness Review | `CALCULATE(COUNTROWS(corrective_actions), KEEPFILTERS(corrective_actions[corrective_action_status]="Effectiveness Review"))` | Verified task not effective | 2 |

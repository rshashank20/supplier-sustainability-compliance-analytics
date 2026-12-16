# Power BI Desktop — implementation guide

**No native PBIX is included.** Open the offline HTML for the working dashboard; use Power BI Desktop to construct and validate this report.

## Model
Import supplier_scorecard, certification_tracker, environmental_performance, environmental_assessment, audit_findings and corrective_actions from data_model. Use supplier_scorecard as the sole supplier dimension (unique supplier_id). Create five single-direction 1:* relationships from supplier_scorecard[supplier_id] to each other table's supplier_id. Do not add active audit_findings-to-corrective_actions or supplier_master relationships. The source supplier_master and monthly_performance_summary are reference tables only; do not add them to the active model. In Power Query set ID and text fields as text, dates as Date, quantities and scores as numeric, incidents as whole numbers, and use Power_Query_Import.m for the month date. Keep the scorecard a fixed snapshot; never imply a month slicer changes snapshot risk or spend. 

## Build
1. Import the theme and measures, comparing with expected values.
2. Use country, category, risk and certificate slicers ONLY from supplier_scorecard; sync across pages. Use month_date on the performance page only. 
3. Overview: supplier count, average score, high-critical count/spend, risk and certificate bars, ranked supplier table.
4. Performance: weighted renewable and recycling lines by month_date, energy/water/waste totals, incident counts; compare intensity only within category.
5. Assurance: certificates by status, expiry table, open findings by severity, CAPA by status, verified closure rate. Use supplier drillthrough (supplier_scorecard[supplier_id]) for detail.
6. Test India/high-risk selections against the HTML dashboard. Test empty selections and no-action suppliers. DAX percentages use ratio formatting; scorecard percentages stored as percentage points.

After saving and testing the native report, you may honestly describe Power BI as a tool used. Until then list Excel and the interactive dashboard.

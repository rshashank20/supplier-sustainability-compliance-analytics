# Supplier Sustainability & Environmental Compliance Analytics

**Supplier environmental assessment, ISO 14001 certification monitoring, performance analytics and CAPA tracking | Excel + Power BI build package + interactive dashboard**

R. Shashank · Industrial Engineering & Management · B.M.S. College of Engineering

All suppliers, certificates, findings and performance data are **simulated**. This project is not affiliated with IBM, and certification status must not be read as a legal-compliance determination. Reporting cutoff: **1 December 2026**.

## Business problem
A global hardware manufacturer's sustainability and compliance teams must monitor supplier environmental management systems, ISO 14001 certification validity, environmental performance, audit findings and corrective actions — information fragmented across spreadsheets, audit reports and certification records. This project centralises that evidence into a transparent supplier scorecard and review queue so engagement, reassessment and escalation can be prioritised by risk and spend exposure. Detailed RoHS material screening is covered by the companion project, Hardware Product Regulatory Compliance Analytics, and is deliberately not repeated here.

## Results at a glance
| Metric | Result | Interpretation |
|---|---:|---|
| Suppliers / countries | 50 / 10 | 600 supplier-month performance records |
| Average sustainability score | 69.1/100 | Illustrative scorecard, see methodology |
| Risk distribution | Low 13 · Medium 17 · High 9 · Critical 11 | 20 suppliers need priority review |
| Spend exposed to High/Critical | $299.0M (43.5%) | Of $687.7M simulated annual spend |
| Certification | Valid 24 · Expiring ≤90d 5 · Pending verification 5 · Expired 8 · Missing 8 | Evidence gaps lower scores; they do not prove legal violations |
| Open findings | 64 of 80 (18 Major/Critical) | Review the open severity and area breakdown |
| Corrective actions | 16 verified-effective closed (22.2%) · 32 overdue · 8 findings without action | CAPA discipline is the main operational risk |
| Renewable electricity | 45.1% weighted | Σ renewable kWh ÷ Σ electricity kWh |
| Waste recycling rate | 64.3% weighted | Σ recycled kg ÷ Σ waste kg |
| Environmental incidents | 69 in 12 months | Concentrated in low-scoring suppliers |

Lowest-scoring suppliers: SUP-035 (33.4), SUP-011 (36.1), SUP-006 (38.9), SUP-050 (41.9), SUP-049 (42.8).

## Framework
ISO 14001:2026 (4th edition, April 2026) is the current EMS standard; ISO 14001:2015 and its 2024 climate amendment are withdrawn, with certified organisations following transition arrangements confirmed by the certification body. The project applies EMS concepts — policy, environmental aspects/impacts, compliance obligations, objectives/KPIs, operational control, monitoring, internal audit, nonconformity/CAPA and PDCA continual improvement — to supplier assessment. Four concepts are kept distinct throughout: **certification status ≠ environmental performance ≠ audit findings ≠ legal compliance**. An uncertified supplier is not automatically violating environmental law. Sources: `references/Regulatory_Sources.md`.

## Methodology
1. **Datasets (seeded, reproducible):** supplier master, certification tracker (explicit missing/expired/pending/expiring records), 12 months of performance per supplier, environmental assessment, audit findings, corrective actions. Every requested record exists explicitly; missing evidence is recorded as missing and scores down — never as a pass. No closure dates after the cutoff.
2. **Scorecard (illustrative business weights, not ISO criteria):** EMS/documentation 30% (assessment items In Place/Partial/Not Evidenced + documentation completeness + certification evidence), environmental performance 25% (weighted renewable %, weighted recycling %, category-benchmarked energy/water intensity, incidents), audit findings 25% (severity/status penalties), CAPA effectiveness 20% (closure, overdue, effectiveness verification, unactioned findings).
3. **Risk priority:** ≥80 Low, 65–79 Medium, 50–64 High, <50 Critical, plus **escalation overrides** (34 suppliers) so open Critical/Major findings or missing critical evidence cannot be hidden by a good average.
4. **KPIs:** weighted percentages from totals; intensity compared within category because production-output units differ. No carbon-emissions calculation — emission factors and boundaries were not defined.

## Deliverables
- `excel/Supplier_Sustainability_Compliance_Analytics.xlsx` — 11 sheets, live formulas (INDEX/MATCH, IF, COUNTIFS/SUMIFS/AVERAGEIF, date logic), conditional formatting, charts. Formula-driven summaries substitute for native PivotTables (generator limitation, disclosed in-workbook).
- `assets/Supplier_Sustainability_Dashboard.html` — self-contained offline interactive dashboard: KPI cards, risk/certification charts, monthly weighted trends, filters, supplier drill-down, CSV export. Open locally in a browser.
- `powerbi/` — implementation package (ready CSVs, relationships, Power Query M, DAX with expected values, JSON theme, 3-page layout guide). **No native PBIX** — authoring unavailable in the build environment; no fake file.
- `documentation/` — assessment SOP, ISO 14001-aligned checklist, CAPA procedure with PDCA diagram, management report (PDFs).
- `data/` — raw + processed CSVs, data dictionary (CSV), `metrics.json`.
- `interview-preparation/` — study guide, Q&A, pitches, cheat sheet.
- `scripts/` — data/dashboard build and QA scripts.

## Dashboard previews (design previews, simulated data)
![Page 1](assets/dashboard_previews/page1_supplier_overview_preview.png)
![Page 2](assets/dashboard_previews/page2_environmental_performance_preview.png)
![Page 3](assets/dashboard_previews/page3_certification_audits_capa_preview.png)

## Recommendations
Certificate recovery sprint for expired/missing/pending evidence and renewal plans for expiring certificates (including ISO 14001:2026 transition); assign actions to unactioned findings and escalate overdue CAPA weekly; reassess Critical suppliers within 90 days with improvement plans; target renewable/recycling gains at high-spend low-score suppliers; make the evidence checklist contractual for new suppliers.

## Reproduction
```bash
python scripts/build_data.py       # seeded datasets + scorecard + metrics
python scripts/build_dashboard.py  # HTML dashboard + previews + PDCA diagram
python scripts/qa.py               # automated QA checks
```
Python is a build/QA utility only; Excel and the dashboard are the analytical tools. The editable workbook is included as a fixed-size template, not regenerated by these scripts. After generating data, copy raw and processed CSVs to powerbi/data_model and run the reports script. To test dashboard scripting: node scripts/test_dashboard.cjs assets/Supplier_Sustainability_Dashboard.html.

## Assumptions & limitations
Simulated data throughout; illustrative scorecard weights and category benchmarks; single assessment snapshot at 1 Dec 2026; certification edition mix reflects the 2015→2026 transition; cross-category intensity ranking is not meaningful; legal compliance is not determined by this project; Power BI is an implementation package, not a built report.

## Resume bullets (use after hands-on review)
- Assessed 50 simulated suppliers across 10 countries for ISO 14001-aligned environmental compliance, building a weighted scorecard (EMS/documentation, performance, audit findings, CAPA) that flagged 20 High/Critical-priority suppliers covering 43.5% of procurement spend.
- Analysed 600 supplier-month environmental performance records in Excel, computing weighted renewable electricity (45.1%) and waste recycling (64.3%) rates with category-benchmarked energy/water intensity KPIs.
- Tracked 80 audit findings and 72 corrective actions, identifying 32 overdue actions and 8 findings without actions; produced an assessment SOP, ISO 14001-aligned checklist and management report with prioritised recommendations.

Be honest about tools used and AI-assisted development; only claim a Power BI report after building and verifying it in Desktop.

## V2 evidence and CAPA controls
26 actions have implementation completion recorded; only 16 are verified and effective. Eight await verification; two await effectiveness review. Keep their findings open. Thirty-two implementations remain overdue. Partially verified assessments have at least Medium priority; not verified have at least High. These are internal review policies, not ISO requirements. Certificate edition must be consistent with issue date.

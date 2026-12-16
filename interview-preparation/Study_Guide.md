# Study Guide — Supplier Sustainability & Environmental Compliance Analytics
*3–4 focused hours. Plain English. Numbers are the simulated snapshot at 1 Dec 2026.*

## 1. The story in one paragraph
A hardware manufacturer buys from 50 suppliers in 10 countries. Sustainability and compliance teams need to know: whose environmental management system (EMS) is real, whose ISO 14001 certificate evidence is current, who performs well on energy/water/waste, who has serious audit findings, and whether corrective actions actually close. I built a scorecard that turns that fragmented evidence into a risk-prioritised review queue — 20 of 50 suppliers are High/Critical priority, covering 43.5% of spend.

## 2. ISO 14001 fundamentals
- ISO 14001 is the international standard for an **environmental management system**: the system an organisation uses to manage environmental responsibilities systematically and improve continually.
- Current edition: **ISO 14001:2026** (4th edition, April 2026). ISO 14001:2015 and its 2024 climate amendment are withdrawn; certified organisations transition according to their certification body’s transition arrangements.
- The 2026 edition strengthens alignment with climate change, biodiversity and resource efficiency, leadership/governance, and value-chain impacts.
- **Certification ≠ legal compliance.** Certification says the EMS meets the standard; it does not certify legal compliance or performance level. **Uncertified ≠ illegal** — certification is voluntary unless a contract/regulation requires it.
- Four separate things: certification status, environmental performance, audit findings, legal compliance. My project measures the first three and never claims the fourth.

## 3. EMS building blocks
- **Environmental policy** — leadership commitment, framework for objectives.
- **Aspects & impacts** — aspect = element that interacts with the environment (hazardous waste generation); impact = resulting change (contamination risk). Significant aspects get controls.
- **Compliance obligations** — legal + other requirements (permits, regulations, customer requirements), tracked in a register with owners.
- **Objectives & KPIs** — measurable targets (renewable %, recycling %, intensity, incidents).
- **Operational control** — procedures for significant aspects: chemical storage, waste segregation, effluent, emergency response.
- **Monitoring & measurement** — calibrated equipment, complete records.
- **Internal audit** — planned self-audit of the EMS; produces findings.
- **Nonconformity & CAPA** — nonconformity = requirement not fulfilled; corrective action removes root cause; effectiveness is reviewed.
- **Management review & continual improvement** — leadership reviews performance and improves the system.
- **PDCA** — Plan (aspects, obligations, objectives) → Do (controls, evidence, CAPA) → Check (KPIs, audits) → Act (escalate, improve, reassess).

## 4. Dataset
50 suppliers · 10 countries · 8 categories · certification tracker (Valid 24, Expiring ≤90d 5, Pending verification 5, Expired 8, Missing 8) · 600 monthly performance records · 50 assessments · 80 findings · 72 corrective actions (8 findings deliberately have no action — a coverage gap the scorecard penalises). Seeded and reproducible; every record explicit; no dates after cutoff.

## 5. KPIs (know the formulas)
- Renewable electricity % = Σ renewable kWh ÷ Σ electricity kWh = **45.1%** (weighted — never average supplier percentages, because a small supplier at 90% must not outweigh a large one at 20%).
- Waste recycling rate = Σ recycled kg ÷ Σ waste kg = **64.3%**.
- Energy intensity = kWh ÷ production output; water intensity = m³ ÷ output. Output units differ by category (panels vs units vs tonnes), so intensity is benchmarked **within category** only.
- Incidents: 69 in 12 months.
- No CO₂e: emission factors and boundaries weren't defined, so inventing carbon numbers would be misleading. Saying this unprompted signals maturity.

## 6. Scorecard math (illustrative weights — not ISO criteria)
- **EMS/documentation 30%:** 8 assessment items (In Place 100 / Partial 50 / Not Evidenced 0) and documentation completeness form 70% of the component; certification evidence 30% (Valid 100, Expiring 85, Pending verification 55, Expired 25, Missing 20). Missing evidence scores down, never neutral.
- **Performance 25%:** renewable % vs 60% benchmark, recycling % vs 85%, energy/water intensity vs category good–poor bands, incidents penalty.
- **Audit findings 25%:** start 100, subtract by severity × open/closed (open Critical −26, Major −16, Minor −7, Observation −3; closed roughly one-third). No findings in sample = 90, not 100 — absence of findings is not proof of perfection.
- **CAPA 20%:** closure rate, effectiveness-verified share, overdue penalty, unactioned-finding penalty. Findings but no actions = 25.
- **Risk bands:** ≥80 Low, 65–79 Medium, 50–64 High, <50 Critical.
- **Overrides (34 suppliers):** open Critical → Critical; ≥2 open Major, open Major at High-criticality supplier, missing certificate + documentation <60%, or expired certificate + open Major/Critical → at least High. Purpose: a good average must not hide a severe unresolved issue.

## 7. Findings to quote
Average score 69.1; Low 13 / Medium 17 / High 9 / Critical 11; spend exposed $299.0M (43.5%); open findings 64 (18 Major/Critical); CAPA closure 22.2%, 32 overdue; documentation completeness averages 68.8%. Lowest: SUP-035 (35.6). Highest: SUP-019 (92.2).

## 8. Excel & Power BI
Excel: 11 sheets, live formulas — INDEX/MATCH lookups, COUNTIFS/SUMIFS/AVERAGEIF aggregations, date-derived certification status, weighted KPI formulas, conditional formatting, validation, charts. The scorecard sheet recomputes every score from raw sheets (verified cell-for-cell against the data pipeline). Power BI: implementation package — star model around supplier_master, DAX measures with expected values, theme, 3-page layout. No native PBIX was authored in the build environment; the HTML dashboard is the working interactive demo. Say this honestly.

## 9. Recommendations
Certificate recovery sprint + ISO 14001:2026 transition plans; assign the 8 unactioned findings and escalate 32 overdue CAPA; reassess Critical suppliers within 90 days with improvement plans; target renewable/recycling gains at high-spend low-score suppliers; make evidence requirements contractual for new suppliers.

## 10. Limitations (say them before they ask)
Simulated data; illustrative weights/benchmarks; single snapshot; legal compliance not determined; cross-category intensity not comparable; Power BI package not a built report; assessment is buyer-side review, not accredited certification audit.

## V2 evidence and CAPA controls
26 actions have implementation completion recorded; only 16 are verified and effective. Eight await verification; two await effectiveness review. Keep their findings open. Thirty-two implementations remain overdue. Partially verified assessments have at least Medium priority; not verified have at least High. These are internal review policies, not ISO requirements. Certificate edition must be consistent with issue date.

# Interview Preparation — Pitches, Q&A, Scenarios, Cheat Sheet

## 30-second introduction
"I built a supplier sustainability analytics project: 50 simulated suppliers across 10 countries, assessed on ISO 14001 certification evidence, EMS documentation, 12 months of environmental performance, audit findings and corrective actions. A weighted scorecard with escalation overrides flags 20 High/Critical-priority suppliers covering 43.5% of spend, delivered as a formula-driven Excel workbook and an interactive dashboard."

## 90-second explanation
"The problem: supplier environmental evidence is fragmented — certificates in email, performance in spreadsheets, findings in audit reports. I modelled the full chain: certification tracker with formula-derived status at a cutoff date, monthly performance with weighted KPIs — renewable electricity 45.1%, recycling 64.3% — assessment checklist scoring, and CAPA tracking. The scorecard weights EMS/documentation 30%, performance 25%, audit findings 25% and CAPA 20% — illustrative business weights, not ISO criteria — with overrides so an open Critical finding can't hide behind a good average. Key findings: average score 69.1, 16 suppliers with expired or missing certificate evidence, CAPA closure only 22.2% with 32 overdue. Throughout, certification status, performance, findings and legal compliance are kept distinct — an uncertified supplier isn't automatically breaking the law."

## 3-minute dashboard walkthrough
1. **KPI header** — suppliers, average score, High/Critical count, spend exposed, certificate gaps, overdue CAPA. State the cutoff and simulated label.
2. **Risk + certification charts** — distribution story: where the review queue concentrates; expired/missing evidence as the clearest gap.
3. **Monthly trend** — weighted renewable % vs recycling %; explain weighting and why averaging percentages would mislead.
4. **Scorecard table** — filter to Critical; open SUP-035 drill-down: component scores, override reason, gaps, findings, CAPA, monthly performance.
5. **Close with recommendations** — certificate recovery, CAPA escalation, 90-day reassessment, improvement plans; then limitations honestly.

## 25 interview Q&A
**Q1. What is ISO 14001?**
The international standard for environmental management systems — requirements with guidance for use. It gives a framework to design, implement and continually improve an EMS. Current edition is ISO 14001:2026 (April 2026); the 2015 edition and 2024 climate amendment are withdrawn, with transition arrangements confirmed by the certification body.

**Q2. Does ISO 14001 certification mean a supplier is legally compliant?**
No. Certification attests the EMS meets the standard. Legal compliance is about permits and regulations — tracked through compliance obligations. I keep certification status, performance, findings and legal compliance as four separate concepts.

**Q3. Is an uncertified supplier violating the law?**
Not automatically. Certification is voluntary unless contractually or legally required. In my scorecard missing certificate evidence lowers the EMS score because evidence is missing — not because I assume a legal violation.

**Q4. What is an environmental aspect vs impact?**
Aspect: element of activities/products/services interacting with the environment, e.g. hazardous waste generation. Impact: the resulting environmental change, e.g. soil/water contamination risk. Significant aspects drive operational controls.

**Q5. Explain PDCA in this project.**
Plan: aspects, obligations, objectives, scoring rules. Do: collect evidence, verify certificates, assess, assign CAPA. Check: monitor KPIs, audit, review effectiveness. Act: escalate, improve plans, reassess suppliers.

**Q6. Why weighted percentages?**
Averaging supplier percentages gives a tiny supplier the same weight as a huge one. Weighted renewable % = total renewable kWh ÷ total kWh, so it reflects actual energy mix. Same for recycling.

**Q7. Why benchmark intensity within category?**
Production output units differ — panels, units, k-units, tonnes — and processes differ. Comparing a PCB plant's kWh/panel to a packaging supplier's kWh/tonne is meaningless, so each category has its own good–poor band.

**Q8. Why no carbon emissions?**
CO₂e needs emission factors and an inventory boundary (which scopes, which sites, market- vs location-based). Without those, any number would be invented. I report energy and renewable share instead and state the boundary clearly.

**Q9. How does the scorecard work?**
Four components with illustrative weights: EMS/documentation 30%, performance 25%, audit findings 25%, CAPA 20%. Bands at 80/65/50 give Low/Medium/High/Critical, plus escalation overrides for severe unresolved issues.

**Q10. Are the weights from ISO 14001?**
No — ISO 14001 has no supplier scoring criteria. Weights are business assumptions for prioritisation, documented as such. EMS/documentation weighs most because without a functioning system, performance gains don't sustain.

**Q11. How is missing evidence treated?**
It scores down explicitly: Not Evidenced = 0 on assessment items, missing certificate = 20/100 on the certification sub-score, findings without actions penalised. Missing is never treated as compliant or neutral.

**Q12. What are escalation overrides and why?**
Rules that force a minimum risk priority regardless of average: open Critical finding → Critical; multiple/open Major at critical suppliers, missing certificate with weak documentation, expired certificate with open Major/Critical → at least High. They stop a good average hiding a severe issue.

**Q13. What did you find?**
Average score 69.1; 20 of 50 suppliers High/Critical covering 43.5% of spend; 16 suppliers with expired/missing certificate evidence; CAPA closure only 22.2% with 32 overdue and 8 findings unactioned; weighted renewable 45.1%, recycling 64.3%.

**Q14. Why is CAPA closure so low?**
In the simulated data, actions were assigned with severity-based targets (30–120 days) but closure discipline lagged, especially at low-EMS suppliers. That's exactly the operational risk the dashboard surfaces for escalation.

**Q15. How are certification statuses derived?**
By formula at the cutoff: no expiry date = Missing; expiry before cutoff = Expired; pending verification flagged separately; expiry within 90 days = Expiring; otherwise Valid. Edition (2015 vs 2026) is tracked for transition planning.

**Q16. What Excel techniques did you use?**
Tables, INDEX/MATCH lookups, COUNTIFS/SUMIFS/AVERAGEIF scorecard aggregation from raw sheets, date arithmetic for certification status and overdue logic, conditional formatting, data validation, charts. Every score is a live formula.

**Q17. What about Power BI?**
I built an implementation package: data model, Power Query M, DAX measures with numerator/denominator and expected values, theme and 3-page layout. Native PBIX authoring wasn't available in my build environment, so I didn't fake one — Excel and the HTML dashboard are the working tools.

**Q18. How did you validate the numbers?**
Automated QA: key integrity, date logic, KPI recomputation, scorecard re-derivation, and Excel formulas recalculated in a spreadsheet engine and matched cell-for-cell against the data pipeline.

**Q19. What is a compliance obligations register?**
The supplier's list of legal and other requirements — permits, regulations, customer requirements — with owners and review dates. Gaps there were a common assessment finding.

**Q20. Difference between correction and corrective action?**
Correction fixes the immediate issue (clean the spill, relabel drums). Corrective action eliminates the root cause so it doesn't recur (fix the storage procedure, retrain, verify). CAPA tracks the second, with effectiveness review.

**Q21. How would you prioritise supplier engagement?**
Critical first — especially high-spend/high-criticality — with 90-day reassessment and improvement plans; certificate recovery for expired/missing; weekly escalation of overdue CAPA; Medium 6-monthly, Low annually.

**Q22. What would you do with a high-spend Critical supplier you can't exit?**
Structured improvement plan with milestones, increased audit frequency, executive escalation on both sides, contingency sourcing in parallel, and contractual evidence requirements at renewal. Risk priority informs engagement intensity, not automatic exit.

**Q23. How does this connect to product stewardship?**
Stewardship means managing environmental impact across the value chain, not just own operations. Supplier EMS assessment is how a manufacturer extends that responsibility upstream.

**Q24. What are the project's limitations?**
Simulated data, illustrative weights/benchmarks, single snapshot, no legal-compliance determination, cross-category intensity not comparable, Power BI as package not built report.

**Q25. How would you extend it with real data?**
Connect certificate verification to certification-body registers, add emission factors with a defined GHG boundary, trend scores quarter-on-quarter, and integrate spend/quality/delivery into a combined supplier risk view.

## 10 challenging follow-ups
**Q1. Your Critical count is 9 of 50 — is your scoring too harsh?**
Bands and penalties are documented assumptions; the distribution (21 Low, 11 Medium, 9 High, 9 Critical) reflects deliberately varied simulated maturity. In production I'd calibrate bands with stakeholders against audit outcomes — the framework matters more than the exact cutoffs.

**Q2. A supplier scores 85 but has an open Major finding. Low risk?**
No — if it's High-criticality, the override forces at least High. The average describes general maturity; the override describes unresolved severity. Both are reported.

**Q3. Why does no-findings score 90, not 100?**
Absence of findings in one audit sample isn't proof of a perfect EMS — audit scope and sampling matter. 90 rewards a clean audit without overstating certainty.

**Q4. Certification is only part of 30% — underweighting it?**
Deliberately. A certificate without performance, documentation and CAPA discipline is weak evidence. Certification evidence is 30% of the EMS component (9% overall), so it matters but can't mask operational gaps.

**Q5. Your benchmarks (60% renewable, 85% recycling) — source?**
Illustrative improvement targets, labelled as assumptions. With real data I'd set them from portfolio distribution and sector references, and document the change.

**Q6. Spend exposure — does spend change the environmental score?**
No. Score is environmental only; spend and criticality are exposure overlays for prioritisation. Mixing money into the environmental score would distort both.

**Q7. What if a supplier refuses to share data?**
Missing evidence scores down and documentation completeness drops, which can trigger overrides. Commercially, evidence requirements belong in contracts; analytically, refusal is itself a risk signal, recorded as such — not assumed compliance.

**Q8. How do you know the Excel formulas are right?**
They were recalculated in a spreadsheet engine and matched the independently computed scorecard for all 50 suppliers, plus automated QA on keys, dates and KPI totals.

**Q9. ISO 14001:2026 — what changes for suppliers?**
Stronger climate/biodiversity/resource-efficiency alignment, leadership and value-chain emphasis. Suppliers on 2015 certificates need transition plans within their cycle; my tracker records edition and expiry to manage that.

**Q10. Isn't this just a dashboard exercise?**
The dashboard is the surface. The work is the evidence model: explicit missing-evidence handling, weighted KPIs, category-benchmarked intensity, severity-based CAPA logic and overrides — decisions a compliance team actually has to defend.

## 5 business scenarios
**S1. A High-spend supplier's certificate expired 2 months ago but performance is strong.**
Score drops via certification sub-score; if any open Major/Critical finding exists, override forces High. Action: verify renewal audit date, request interim evidence (EMS records, internal audit), agree a dated recovery plan — don't assume legal breach, don't ignore it.

**S2. Two suppliers: A scores 72 with an open Major finding; B scores 58 with no findings. Who first?**
Check criticality/spend and override status. A's unresolved Major may need immediate CAPA escalation; B needs broader EMS improvement. Sequence by severity and exposure, not score alone.

**S3. Recycling rate improves but hazardous waste rises sharply.**
Don't celebrate the headline KPI. Investigate process change, check hazardous-waste controls and manifests, and review intensity per unit — the scorecard's separate components stop one KPI masking another.

**S4. A supplier submits a certificate for a different site.**
Scope/site mismatch = evidence not valid for supplied processes. Record as pending verification/missing for this scope, request correct certificate, and note it in assessment gaps.

**S5. CAPA actions keep closing late but eventually close.**
Closure rate alone flatters them; overdue count and effectiveness review expose discipline. Escalate ageing actions, shorten targets for Major findings, and tie reassessment frequency to CAPA behaviour.

## One-page cheat sheet
- ISO 14001:2026 current (Apr 2026); 2015 + 2024 climate amendment withdrawn; transition in cycle.
- Certification ≠ legal compliance; uncertified ≠ illegal. Four separate concepts.
- PDCA: Plan aspects/obligations/objectives → Do controls/CAPA → Check KPIs/audits → Act escalate/improve.
- Scorecard: EMS/doc 30 · Performance 25 · Audit 25 · CAPA 20 (illustrative, not ISO).
- Bands: ≥80 Low · 65–79 Medium · 50–64 High · <50 Critical + overrides.
- Missing evidence scores down, never passes. No future-dated closures.
- Weighted KPIs: renewable 45.1% · recycling 64.3% · incidents 69.
- Findings: avg 69.1 · High/Critical 20/50 · spend exposed 43.5% · expired/missing certs 16 · CAPA closure 22.2% · overdue 32 · unactioned findings 8.
- No CO₂e without factors/boundaries. Intensity within category only.
- Excel live formulas verified; Power BI = package, no fake PBIX; HTML dashboard = working demo.

## V2 evidence and CAPA controls
26 actions have implementation completion recorded; only 16 are verified and effective. Eight await verification; two await effectiveness review. Keep their findings open. Thirty-two implementations remain overdue. Partially verified assessments have at least Medium priority; not verified have at least High. These are internal review policies, not ISO requirements. Certificate edition must be consistent with issue date.

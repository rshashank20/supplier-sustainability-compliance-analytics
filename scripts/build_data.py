#!/usr/bin/env python3
"""Generate seeded simulated supplier sustainability datasets + scorecard.
Cutoff 2026-12-01. All records simulated; no IBM affiliation.
"""
import csv, json, math, os, random
from datetime import date, timedelta
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data/raw"); PROC = os.path.join(ROOT, "data/processed")
os.makedirs(RAW, exist_ok=True); os.makedirs(PROC, exist_ok=True)
rng = random.Random(14001)
CUTOFF = date(2026, 12, 1)

countries = ["India","China","Vietnam","Malaysia","Thailand","Mexico","Poland","Czechia","Taiwan","South Korea"]
categories = {
 "Printed Circuit Boards": ("panels", 42, 14, 0.55),
 "Semiconductor Assembly": ("k units", 28, 9, 0.38),
 "Power Supply Units": ("units", 18, 6, 0.30),
 "Enclosures & Sheet Metal": ("units", 9, 3.2, 0.16),
 "Cables & Connectors": ("k units", 12, 4, 0.22),
 "Cooling & Fans": ("units", 7, 2.5, 0.14),
 "Storage Devices": ("k units", 24, 8, 0.34),
 "Packaging Materials": ("tonnes", 3.5, 1.2, 0.10),
}
cat_names = list(categories)
name_parts = ["Apex","Nova","Vertex","Meridian","Atlas","Quantum","Harbor","Summit","Orion","Vector",
 "Pinnacle","Nexus","Crest","Forge","Lumen","Axis","Prime","Stellar","Cobalt","Granite"]
name_suffix = ["Electronics","Systems","Components","Industries","Technologies","Manufacturing","Solutions","Works"]
managers = ["A. Rao","M. Chen","S. Patel","J. Novak","L. Garcia","K. Tan","P. Nguyen","D. Kim","R. Singh","E. Kowalski"]

suppliers = []
used_names = set()
for i in range(1, 51):
    while True:
        nm = f"{rng.choice(name_parts)} {rng.choice(name_suffix)} {i:02d} (Simulated)"
        if nm not in used_names:
            used_names.add(nm); break
    q = min(0.97, max(0.05, rng.betavariate(3.0, 2.0)))  # latent EMS quality
    cat = cat_names[(i-1) % len(cat_names)] if i <= 40 else rng.choice(cat_names)
    spend = round(rng.lognormvariate(math.log(9_000_000), 0.75) / 10000) * 10000
    crit = "High" if spend > 18_000_000 or rng.random() < 0.22 else ("Medium" if rng.random() < 0.65 else "Low")
    suppliers.append({
        "supplier_id": f"SUP-{i:03d}", "supplier_name": nm,
        "country": countries[(i-1) % 10] if i <= 30 else rng.choice(countries),
        "supplier_category": cat, "annual_procurement_spend_usd": spend,
        "supplier_criticality": crit,
        "risk_exposure_category": rng.choice(["High","Medium","Medium","Low"]),
        "responsible_procurement_manager": rng.choice(managers),
        "_q": q,
    })

# --- Certification tracker: forced distribution, correlated with quality ---
order = sorted(suppliers, key=lambda s: s["_q"], reverse=True)
cert_plan = {}
for idx, s in enumerate(order):
    if idx < 24: cert_plan[s["supplier_id"]] = "Valid"
    elif idx < 29: cert_plan[s["supplier_id"]] = "Expiring"
    elif idx < 34: cert_plan[s["supplier_id"]] = "Pending"
    elif idx < 42: cert_plan[s["supplier_id"]] = "Expired"
    else: cert_plan[s["supplier_id"]] = "Missing"

certs = []
for s in suppliers:
    plan = cert_plan[s["supplier_id"]]
    base = {"certificate_id": f"SIM-CERT-{s['supplier_id'][-3:]}", "supplier_id": s["supplier_id"],
            "certification_type": "ISO 14001", "certification_scope": f"{s['supplier_category']} manufacturing site (simulated)",
            "supporting_documentation_reference": f"SIM-DOC-CERT-{s['supplier_id'][-3:]}"}
    if plan == "Missing":
        base.update(issue_date="", expiry_date="", verification_status="Not Provided",
                    certification_status="Missing", standard_edition="Not Provided",
                    supporting_documentation_reference="NOT-PROVIDED")
    elif plan == "Expired":
        exp = CUTOFF - timedelta(days=rng.randint(20, 420))
        base.update(issue_date=(exp - timedelta(days=1095)).isoformat(), expiry_date=exp.isoformat(),
                    verification_status=rng.choice(["Verified","Verified","Pending Verification"]),
                    certification_status="Expired", standard_edition="ISO 14001:2015")
    elif plan == "Expiring":
        exp = CUTOFF + timedelta(days=rng.randint(12, 88))
        base.update(issue_date=(exp - timedelta(days=1095)).isoformat(), expiry_date=exp.isoformat(),
                    verification_status="Verified", certification_status="Valid - Expiring Within 90 Days",
                    standard_edition="ISO 14001:2015")
    elif plan == "Pending":
        exp = CUTOFF + timedelta(days=rng.randint(200, 900))
        base.update(issue_date=(exp - timedelta(days=1095)).isoformat(), expiry_date=exp.isoformat(),
                    verification_status="Pending Verification", certification_status="Valid - Pending Verification",
                    standard_edition="ISO 14001:2015" if exp < date(2028,6,1) else "ISO 14001:2026")
    else:
        exp = CUTOFF + timedelta(days=rng.randint(120, 1000))
        issue = exp - timedelta(days=1095)
        base.update(issue_date=issue.isoformat(), expiry_date=exp.isoformat(),
                    verification_status="Verified", certification_status="Valid",
                    standard_edition="ISO 14001:2026" if issue >= date(2026,4,15) else "ISO 14001:2015")
    if base["issue_date"]:
        base["standard_edition"] = "ISO 14001:2026" if base["issue_date"] >= "2026-04-15" else "ISO 14001:2015"
    certs.append(base)
cert_by = {c["supplier_id"]: c for c in certs}

# --- Environmental assessment ---
def level(q, p_full=0.75):
    r = rng.random()
    if r < q * p_full: return "In Place"
    if r < q * p_full + 0.35: return "Partial"
    return "Not Evidenced"

assessments = []
gap_pool = {
 "environmental_policy": "Environmental policy not evidenced",
 "ems_status": "EMS procedures incomplete",
 "compliance_obligations_register": "Compliance obligations register outdated",
 "environmental_training": "Training records incomplete",
 "hazardous_waste_management": "Hazardous waste manifests incomplete",
 "emergency_preparedness": "Emergency drill records missing",
 "internal_audit_programme": "Internal audit programme not evidenced",
 "monitoring_and_measurement": "Monitoring records incomplete",
}
for s in suppliers:
    q = s["_q"]; row = {"supplier_id": s["supplier_id"]}
    for f in gap_pool:
        row[f] = level(q)
    if cert_plan[s["supplier_id"]] == "Missing":
        row["ems_status"] = rng.choice(["Partial","Not Evidenced"])
    doc = round(min(100, max(18, 25 + q*72 + rng.gauss(0,7))))
    row["documentation_completeness_pct"] = doc
    row["assessment_date"] = (CUTOFF - timedelta(days=rng.randint(15, 300))).isoformat()
    row["evidence_verification_status"] = "Verified" if doc >= 75 and rng.random() < 0.85 else ("Partially Verified" if doc >= 50 else "Not Verified")
    gaps = [gap_pool[f] for f in gap_pool if row[f] != "In Place"]
    if doc < 60: gaps.append("Documentation completeness below 60%")
    row["identified_gaps"] = "; ".join(gaps) if gaps else "No material gaps identified in simulated assessment"
    assessments.append(row)
assess_by = {a["supplier_id"]: a for a in assessments}

# --- Monthly performance Dec 2025 - Nov 2026 ---
months = []
y, m = 2025, 12
for _ in range(12):
    months.append(f"{y}-{m:02d}"); m += 1
    if m == 13: y, m = 2026, 1
perf = []
for s in suppliers:
    q = s["_q"]; unit, e_base, w_base, haz_frac = categories[s["supplier_category"]]
    scale = 0.5 + (s["annual_procurement_spend_usd"] / 25_000_000)
    output0 = rng.uniform(800, 4200) * scale
    renewable_share = min(0.92, max(0.02, q*0.75 + rng.gauss(0, 0.10)))
    recycle_rate = min(0.97, max(0.18, 0.35 + q*0.55 + rng.gauss(0, 0.06)))
    eff = 1.35 - q*0.55  # intensity multiplier: better EMS -> lower intensity
    prev_ei = None
    for mi, month in enumerate(months):
        seasonal = 1 + 0.08*math.sin(mi/12*2*math.pi)
        output = output0 * seasonal * rng.uniform(0.92, 1.08) * (1 + mi*0.004)
        elec = output * e_base * eff * rng.uniform(0.94, 1.06)
        ren = elec * min(0.95, max(0.0, renewable_share + mi*0.004 + rng.gauss(0,0.02)))
        water = output * w_base * (1.3 - q*0.5) * rng.uniform(0.93, 1.07)
        waste = output * rng.uniform(6, 14) * (1.25 - q*0.4)
        recycled = waste * min(0.98, max(0.05, recycle_rate + rng.gauss(0,0.03)))
        haz = waste * haz_frac * rng.uniform(0.8, 1.2)
        incidents = 1 if rng.random() < (0.16 - q*0.12) else 0
        if rng.random() < 0.012: incidents += 1
        ei = elec/output; wi = water/output
        perf.append({
            "supplier_id": s["supplier_id"], "month": month,
            "electricity_kwh": round(elec), "renewable_electricity_kwh": round(ren),
            "water_m3": round(water,1), "waste_generated_kg": round(waste),
            "waste_recycled_kg": round(recycled), "hazardous_waste_kg": round(haz),
            "production_output": round(output,1), "production_output_unit": unit,
            "environmental_incidents": incidents,
            "renewable_electricity_pct": round(ren/elec*100,2),
            "waste_recycling_rate_pct": round(recycled/waste*100,2),
            "energy_intensity_kwh_per_unit": round(ei,3),
            "water_intensity_m3_per_unit": round(wi,3),
            "energy_intensity_mom_change_pct": "" if prev_ei is None else round((ei-prev_ei)/prev_ei*100,2),
        })
        prev_ei = ei

# --- Audit findings (80) + corrective actions ---
areas = ["Compliance Obligations","Hazardous Waste","Waste Management","Energy & Resource Use",
 "Water & Effluent","Emergency Preparedness","Documentation & Records","Training & Awareness",
 "Monitoring & Measurement","Chemical Storage"]
desc = {
 "Compliance Obligations":"Compliance obligations register does not reflect current permit conditions",
 "Hazardous Waste":"Hazardous waste storage labelling / manifest gaps observed",
 "Waste Management":"Waste segregation inconsistent at production area",
 "Energy & Resource Use":"Energy monitoring incomplete for a production line",
 "Water & Effluent":"Effluent monitoring records incomplete for review period",
 "Emergency Preparedness":"Spill-response drill overdue / records unavailable",
 "Documentation & Records":"EMS documented information not under version control",
 "Training & Awareness":"Environmental training matrix incomplete for new operators",
 "Monitoring & Measurement":"Calibration records missing for monitoring equipment",
 "Chemical Storage":"Chemical storage bunding / secondary containment deficiency",
}
root_causes = ["Procedure not updated","Training gap","Resource constraint","Monitoring not scheduled",
 "Responsibility unclear","Record retention failure","Supplier internal communication gap"]
weights = [(1.05 - s["_q"])**2 for s in suppliers]
findings = []
for i in range(1, 81):
    s = rng.choices(suppliers, weights=weights)[0]
    sev_r = rng.random() + (0.25 if s["_q"] < 0.35 else 0)
    sev = "Critical" if sev_r > 1.12 else ("Major" if sev_r > 0.82 else ("Minor" if sev_r > 0.38 else "Observation"))
    audit_date = CUTOFF - timedelta(days=rng.randint(30, 420))
    area = rng.choice(areas)
    findings.append({
        "audit_id": f"SIM-AUD-{s['supplier_id'][-3:]}-{audit_date.year}",
        "finding_id": f"FND-{i:03d}", "supplier_id": s["supplier_id"],
        "audit_date": audit_date.isoformat(), "assessment_area": area,
        "finding_description": desc[area] + " (simulated)",
        "finding_severity": sev, "root_cause": rng.choice(root_causes),
        "finding_status": "Open",  # set below from actions
        "supporting_evidence_reference": f"SIM-EV-{i:03d}",
        "_audit": audit_date,
    })

actions = []
depts = ["Environmental Compliance","Sustainability","Quality","Procurement","Engineering","Supplier EHS"]
no_action_ids = set(rng.sample([f["finding_id"] for f in findings if f["finding_severity"] in ("Minor","Observation")], 8))
for f in findings:
    if f["finding_id"] in no_action_ids:
        f["finding_status"] = "Open"; continue
    assigned = f["_audit"] + timedelta(days=rng.randint(3, 21))
    if assigned > CUTOFF - timedelta(days=5): assigned = CUTOFF - timedelta(days=rng.randint(6, 40))
    target = assigned + timedelta(days={"Critical":30,"Major":60,"Minor":90,"Observation":120}[f["finding_severity"]])
    q = next(s["_q"] for s in suppliers if s["supplier_id"] == f["supplier_id"])
    close_p = 0.42 + q*0.48 - (0.18 if f["finding_severity"] in ("Critical","Major") else 0)
    closed = rng.random() < close_p and target <= CUTOFF
    if closed:
        actual = min(CUTOFF, assigned + timedelta(days=rng.randint(10, max(11,(target-assigned).days))))
        status = "Closed"; f["finding_status"] = "Closed"
        verif = rng.choice(["Verified","Verified","Verified","Pending Verification"])
        eff = rng.choice(["Effective","Effective","Effective","Partially Effective"]) if verif == "Verified" else "Pending Review"
    else:
        actual = None; f["finding_status"] = "Open"
        status = "Overdue" if target < CUTOFF else "Open"
        verif = "Not Applicable"; eff = "Pending Review"
    actions.append({
        "action_id": f"CAPA-{len(actions)+1:03d}", "finding_id": f["finding_id"],
        "supplier_id": f["supplier_id"],
        "corrective_action_description": f"Address {f['assessment_area'].lower()} finding: update procedure, retrain owners, verify evidence (simulated)",
        "responsible_department": rng.choice(depts),
        "assigned_date": assigned.isoformat(), "target_closure_date": target.isoformat(),
        "actual_closure_date": actual.isoformat() if actual else "",
        "verification_status": verif, "effectiveness_review": eff,
        "corrective_action_status": status,
    })
action_by = {a["finding_id"]: a for a in actions}
for a in actions:
    if a["corrective_action_status"] == "Closed":
        if a["verification_status"] != "Verified":
            a["corrective_action_status"] = "Verification Pending"
        elif a["effectiveness_review"] != "Effective":
            a["corrective_action_status"] = "Effectiveness Review"
for f in findings:
    f.pop("_audit")
    f["audit_id"] = f"SIM-AUD-{f['supplier_id'][-3:]}-{f['audit_date'].replace('-', '')}"
    f["finding_status"] = "Closed" if action_by.get(f["finding_id"], {}).get("corrective_action_status") == "Closed" else "Open"
prev = {}
for r in perf:
    r["renewable_electricity_pct"] = round(r["renewable_electricity_kwh"]/r["electricity_kwh"]*100,2)
    r["waste_recycling_rate_pct"] = round(r["waste_recycled_kg"]/r["waste_generated_kg"]*100,2)
    r["energy_intensity_kwh_per_unit"] = round(r["electricity_kwh"]/r["production_output"],3)
    r["water_intensity_m3_per_unit"] = round(r["water_m3"]/r["production_output"],3)
    v = prev.get(r["supplier_id"])
    r["energy_intensity_mom_change_pct"] = round((r["energy_intensity_kwh_per_unit"]-v)/v*100,2) if v else ""
    prev[r["supplier_id"]] = r["energy_intensity_kwh_per_unit"]

# --- Scorecard ---
lvl_score = {"In Place":100, "Partial":50, "Not Evidenced":0}
cert_score = {"Valid":100, "Valid - Expiring Within 90 Days":85, "Valid - Pending Verification":55,
              "Expired":25, "Missing":20}
perf_by = defaultdict(list); find_by = defaultdict(list); act_by = defaultdict(list)
for r in perf: perf_by[r["supplier_id"]].append(r)
for r in findings: find_by[r["supplier_id"]].append(r)
for r in actions: act_by[r["supplier_id"]].append(r)
# category intensity benchmarks: (good, poor) from category base
bench = {c:(v[1]*0.85, v[1]*1.55) for c,v in categories.items()}
wbench = {c:(v[2]*0.85, v[2]*1.55) for c,v in categories.items()}
def band_score(val, good, poor):
    return min(100, max(0, 100*(poor-val)/(poor-good)))

scorecard = []
for s in suppliers:
    sid = s["supplier_id"]; a = assess_by[sid]; c = cert_by[sid]
    items = [lvl_score[a[f]] for f in gap_pool]
    ems = round(0.70*(sum(items)/len(items)*0.8 + a["documentation_completeness_pct"]*0.2) + 0.30*cert_score[c["certification_status"]],1)
    pr = perf_by[sid]
    elec = sum(r["electricity_kwh"] for r in pr); ren = sum(r["renewable_electricity_kwh"] for r in pr)
    waste = sum(r["waste_generated_kg"] for r in pr); rec = sum(r["waste_recycled_kg"] for r in pr)
    out = sum(r["production_output"] for r in pr); water = sum(r["water_m3"] for r in pr)
    inc = sum(r["environmental_incidents"] for r in pr)
    ren_pct = ren/elec*100; rec_pct = rec/waste*100; ei = elec/out; wi = water/out
    perf_score = round(0.25*min(100, ren_pct/60*100) + 0.25*min(100, rec_pct/85*100)
                       + 0.20*band_score(ei, *bench[s["supplier_category"]])
                       + 0.20*band_score(wi, *wbench[s["supplier_category"]])
                       + 0.10*max(0, 100-25*inc),1)
    fl = find_by.get(sid, [])
    if not fl:
        audit_score = 90.0
    else:
        pen = sum({"Critical":26,"Major":16,"Minor":7,"Observation":3}[f["finding_severity"]] if f["finding_status"]=="Open"
                  else {"Critical":9,"Major":6,"Minor":2,"Observation":1}[f["finding_severity"]] for f in fl)
        audit_score = round(max(0, 100-pen),1)
    al = act_by.get(sid, [])
    if not fl and not al:
        capa_score = 80.0
    elif not al:
        capa_score = 25.0
    else:
        closed = [x for x in al if x["corrective_action_status"]=="Closed"]
        overdue = [x for x in al if x["corrective_action_status"]=="Overdue"]
        eff_ok = [x for x in closed if x["effectiveness_review"]=="Effective"]
        no_act = len([f for f in fl if f["finding_id"] in no_action_ids])
        capa_score = round(max(0, min(100, 55*(len(closed)/len(al)) + 25*(len(eff_ok)/max(1,len(closed)))
                                      + 20 - 12*len(overdue) - 10*no_act)),1)
    total = math.floor((0.30*ems + 0.25*perf_score + 0.25*audit_score + 0.20*capa_score)*10 + 0.50000001)/10
    risk = "Low" if total >= 80 else ("Medium" if total >= 65 else ("High" if total >= 50 else "Critical"))
    rank = {"Low":0,"Medium":1,"High":2,"Critical":3}
    overrides = []
    open_f = [f for f in fl if f["finding_status"]=="Open"]
    if any(f["finding_severity"]=="Critical" for f in open_f):
        overrides.append("Open Critical finding forces Critical priority"); risk = "Critical"
    if sum(1 for f in open_f if f["finding_severity"]=="Major") >= 2 :
        overrides.append("Two or more open Major findings force at least High"); risk = "High" if rank[risk] < 2 else risk
    if any(f["finding_severity"]=="Major" for f in open_f) and s["supplier_criticality"]=="High" :
        overrides.append("Open Major finding at High-criticality supplier forces at least High"); risk = "High" if rank[risk] < 2 else risk
    if c["certification_status"]=="Missing" and a["documentation_completeness_pct"] < 60 :
        overrides.append("Missing certificate evidence with documentation below 60% forces at least High"); risk = "High" if rank[risk] < 2 else risk
    if c["certification_status"]=="Expired" and any(f["finding_severity"] in ("Critical","Major") for f in open_f) :
        overrides.append("Expired certificate with open Major/Critical finding forces at least High"); risk = "High" if rank[risk] < 2 else risk
    if a["evidence_verification_status"] == "Not Verified":
        overrides.append("Unverified assessment evidence forces at least High")
        risk = "High" if rank[risk]<2 else risk
    elif a["evidence_verification_status"] == "Partially Verified":
        overrides.append("Partially verified assessment forces at least Medium")
        risk = "Medium" if rank[risk]<1 else risk
    scorecard.append({
        "supplier_id": sid, "supplier_name": s["supplier_name"], "country": s["country"],
        "supplier_category": s["supplier_category"], "supplier_criticality": s["supplier_criticality"],
        "annual_procurement_spend_usd": s["annual_procurement_spend_usd"],
        "certification_status": c["certification_status"],
        "ems_documentation_score": ems, "environmental_performance_score": perf_score,
        "audit_findings_score": audit_score, "capa_effectiveness_score": capa_score,
        "overall_sustainability_score": total, "risk_priority": risk,
        "escalation_override": "; ".join(overrides) if overrides else "None",
        "renewable_electricity_pct_weighted": round(ren_pct,1),
        "waste_recycling_rate_pct_weighted": round(rec_pct,1),
        "energy_intensity_kwh_per_unit": round(ei,2), "water_intensity_m3_per_unit": round(wi,2),
        "environmental_incidents_12m": inc,
        "open_findings": len(open_f), "total_findings": len(fl),
        "open_actions": len([x for x in al if x["corrective_action_status"]!="Closed"]),
        "overdue_actions": len([x for x in al if x["corrective_action_status"]=="Overdue"]),
    })
scorecard.sort(key=lambda r: r["overall_sustainability_score"])
for i, r in enumerate(scorecard, 1): r["score_rank_lowest_first"] = i

def write_csv(path, rows, fields=None):
    fields = fields or [k for k in rows[0] if not k.startswith("_")]
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    return fields

sup_out = [{k:v for k,v in s.items() if not k.startswith("_")} for s in suppliers]
write_csv(f"{RAW}/supplier_master.csv", sup_out)
write_csv(f"{RAW}/certification_tracker.csv", certs)
write_csv(f"{RAW}/environmental_performance.csv", perf)
write_csv(f"{RAW}/environmental_assessment.csv", assessments)
write_csv(f"{RAW}/audit_findings.csv", findings)
write_csv(f"{RAW}/corrective_actions.csv", actions)
write_csv(f"{PROC}/supplier_scorecard.csv", scorecard)

# monthly totals (weighted)
monthly = []
for month in months:
    rows = [r for r in perf if r["month"]==month]
    elec=sum(r["electricity_kwh"] for r in rows); ren=sum(r["renewable_electricity_kwh"] for r in rows)
    waste=sum(r["waste_generated_kg"] for r in rows); rec=sum(r["waste_recycled_kg"] for r in rows)
    monthly.append({"month":month,"electricity_kwh":elec,"renewable_electricity_kwh":ren,
        "renewable_pct_weighted":round(ren/elec*100,1),"water_m3":round(sum(r["water_m3"] for r in rows)),
        "waste_generated_kg":waste,"waste_recycled_kg":rec,"recycling_rate_pct_weighted":round(rec/waste*100,1),
        "hazardous_waste_kg":sum(r["hazardous_waste_kg"] for r in rows),
        "environmental_incidents":sum(r["environmental_incidents"] for r in rows)})
write_csv(f"{PROC}/monthly_performance_summary.csv", monthly)

risk_counts = {k: sum(1 for r in scorecard if r["risk_priority"]==k) for k in ["Low","Medium","High","Critical"]}
cert_counts = {}
for c in certs: cert_counts[c["certification_status"]] = cert_counts.get(c["certification_status"],0)+1
total_spend = sum(s["annual_procurement_spend_usd"] for s in suppliers)
high_spend = sum(r["annual_procurement_spend_usd"] for r in scorecard if r["risk_priority"] in ("High","Critical"))
metrics = {
 "cutoff_date": CUTOFF.isoformat(), "suppliers": 50, "countries": len(set(s["country"] for s in suppliers)),
 "performance_records": len(perf), "assessments": len(assessments), "certification_records": len(certs),
 "audit_findings": len(findings), "corrective_actions": len(actions),
 "findings_without_action": len(no_action_ids),
 "risk_counts": risk_counts, "certification_counts": cert_counts,
 "average_score": round(sum(r["overall_sustainability_score"] for r in scorecard)/50,1),
 "total_spend_usd": total_spend, "high_critical_spend_usd": high_spend,
 "high_critical_spend_pct": round(high_spend/total_spend*100,1),
 "open_findings": sum(1 for f in findings if f["finding_status"]=="Open"),
 "open_major_critical_findings": sum(1 for f in findings if f["finding_status"]=="Open" and f["finding_severity"] in ("Major","Critical")),
 "closed_actions": sum(1 for a in actions if a["corrective_action_status"]=="Closed"),
 "overdue_actions": sum(1 for a in actions if a["corrective_action_status"]=="Overdue"),
 "action_closure_rate_pct": round(sum(1 for a in actions if a["corrective_action_status"]=="Closed")/len(actions)*100,1),
 "expiring_90d": cert_counts.get("Valid - Expiring Within 90 Days",0),
 "renewable_pct_weighted": round(sum(r["renewable_electricity_kwh"] for r in perf)/sum(r["electricity_kwh"] for r in perf)*100,1),
 "recycling_rate_pct_weighted": round(sum(r["waste_recycled_kg"] for r in perf)/sum(r["waste_generated_kg"] for r in perf)*100,1),
 "total_incidents": sum(r["environmental_incidents"] for r in perf),
 "overrides_applied": sum(1 for r in scorecard if r["escalation_override"]!="None"),
 "lowest_suppliers": [r["supplier_id"] for r in scorecard[:5]],
 "highest_suppliers": [r["supplier_id"] for r in scorecard[-5:]],
}
metrics["verification_pending"] = sum(a["corrective_action_status"]=="Verification Pending" for a in actions)
metrics["effectiveness_review"] = sum(a["corrective_action_status"]=="Effectiveness Review" for a in actions)
metrics["implementation_completed"] = sum(bool(a["actual_closure_date"]) for a in actions)
json.dump(metrics, open(f"{ROOT}/data/metrics.json","w"), indent=2)
json.dump({"suppliers":sup_out,"certifications":certs,"assessments":assessments,"performance":perf,
           "findings":findings,"actions":actions,"scorecard":scorecard,"monthly":monthly,"metrics":metrics},
          open(f"{ROOT}/data/dashboard_data.json","w"))
print(json.dumps(metrics, indent=2))

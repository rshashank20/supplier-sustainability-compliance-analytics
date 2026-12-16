#!/usr/bin/env python3
"""Build self-contained interactive HTML dashboard + matplotlib previews + PDCA diagram."""
import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data=json.load(open(f"{ROOT}/data/dashboard_data.json"))
m=data["metrics"]

html = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Supplier Sustainability | Compliance Analytics</title>
<style>
:root{--navy:#0f2a44;--teal:#0e7c7b;--bg:#f4f7fa;--card:#fff;--mut:#5d6d7e;--red:#c0392b;--amb:#d68910;--grn:#1e8449}
*{box-sizing:border-box}body{margin:0;font-family:Segoe UI,Calibri,Arial,sans-serif;background:var(--bg);color:#1b2a3a}
header{background:var(--navy);color:#fff;padding:22px 28px}header h1{margin:0;font-size:24px}header p{margin:6px 0 0;color:#cfe0ef;font-size:13px}
.badge{display:inline-block;background:var(--amb);color:#fff;border-radius:4px;padding:2px 8px;font-size:11px;font-weight:700;margin-left:8px;vertical-align:middle}
main{padding:20px 28px;max-width:1400px;margin:auto}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:16px}
.kpi{background:var(--card);border-radius:10px;padding:14px;box-shadow:0 1px 4px rgba(15,42,68,.08)}
.kpi .v{font-size:26px;font-weight:700;color:var(--navy)}.kpi .l{font-size:12px;color:var(--mut);margin-top:2px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border-radius:10px;padding:16px;box-shadow:0 1px 4px rgba(15,42,68,.08);margin-bottom:16px}
.card h2{margin:0 0 12px;font-size:16px;color:var(--navy)}
.bar{display:flex;align-items:center;gap:10px;margin:7px 0;font-size:13px}
.bar .lab{width:210px;color:var(--mut)}.bar .track{flex:1;background:#e8eef4;border-radius:5px;height:18px}
.bar .fill{height:18px;border-radius:5px}.bar .n{width:36px;font-weight:700}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:12px}
select,input{padding:8px;border:1px solid #c9d4df;border-radius:6px;font-size:13px}
button{background:var(--teal);color:#fff;border:0;border-radius:6px;padding:8px 14px;cursor:pointer;font-size:13px}
table{width:100%;border-collapse:collapse;font-size:12.5px}th{background:var(--navy);color:#fff;text-align:left;padding:8px;position:sticky;top:0}
td{padding:7px 8px;border-bottom:1px solid #e8eef4}tr.row{cursor:pointer}tr.row:hover{background:#eef5f5}
.pill{border-radius:10px;padding:2px 9px;color:#fff;font-size:11px;font-weight:700}
.Critical{background:var(--red)}.High{background:var(--amb)}.Medium{background:#b7950b}.Low{background:var(--grn)}
.tblwrap{max-height:520px;overflow:auto}
#detail{display:none}.scoregrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.note{font-size:12px;color:var(--mut)}footer{padding:16px 28px;color:var(--mut);font-size:12px}
</style></head><body>
<header><h1>Supplier Sustainability &amp; Environmental Compliance Analytics<span class="badge">SIMULATED DATA</span></h1>
<p>50 suppliers · 10 countries · 12 months performance · cutoff 1 Dec 2026 · Certification status is not legal compliance; an uncertified supplier is not automatically violating environmental law.</p></header>
<main>
<section class="card"><h2>Filter the portfolio</h2><div class="filters">
<select id="fCountry" aria-label="Country"><option value="">All countries</option></select>
<select id="fCat" aria-label="Category"><option value="">All categories</option></select>
<select id="fRisk" aria-label="Risk priority"><option value="">All risk priorities</option><option>Critical</option><option>High</option><option>Medium</option><option>Low</option></select>
<select id="fCert" aria-label="Certificate status"><option value="">All certificate statuses</option></select>
<input id="fSearch" placeholder="Supplier ID or name" aria-label="Supplier search"><button id="clearBtn">Reset</button><span id="count" class="note"></span></div></section>
<section class="kpis" id="kpis"></section>
<div class="grid">
 <section class="card"><h2>Suppliers by risk priority</h2><div id="riskbars"></div>
 <p class="note">Operational review queue from an illustrative scorecard (EMS/documentation 30%, performance 25%, audit findings 25%, CAPA 20%) with escalation overrides — not an ISO 14001 score.</p></section>
 <section class="card"><h2>Certification status (ISO 14001)</h2><div id="certbars"></div>
 <p class="note">Missing/expired evidence lowers the EMS score; it does not by itself prove a legal violation.</p></section>
</div>
<section class="card"><h2>Monthly weighted performance — renewable electricity % vs waste recycling %</h2>
<div id="trend"></div><p class="note">Weighted by totals (Σ renewable kWh ÷ Σ electricity kWh), never an average of supplier percentages.</p></section>
<div class="grid"><section class="card"><h2>Open audit findings by severity</h2><div id="severity"></div></section><section class="card"><h2>Corrective action pipeline</h2><div id="actionbars"></div><p class="note">Closed requires recorded completion, verified evidence and effective action. Overdue means implementation not completed by target date.</p></section></div>
<section class="card"><h2>Supplier scorecard</h2>
<div class="filters"><button id="exportBtn">Export filtered CSV</button></div>
<div class="tblwrap"><table><thead><tr><th>Supplier</th><th>Country</th><th>Category</th><th>Score</th><th>Risk</th><th>Certificate</th><th>Renewable %</th><th>Recycling %</th><th>Open findings</th><th>Overdue CAPA</th></tr></thead>
<tbody id="tbody"></tbody></table></div>
<p class="note">Click a supplier row for drill-down.</p></section>
<section class="card" id="detail"></section>
</main>
<footer>Simulated portfolio project by R. Shashank · Not affiliated with IBM · No carbon-emissions figures: emission factors and boundaries were not defined.</footer>
<script>
const D=__DATA__;
const $=id=>document.getElementById(id);
const money=v=>'$'+(v/1e6).toFixed(1)+'M';
const colors={Critical:'#c0392b',High:'#d68910',Medium:'#b7950b',Low:'#1e8449'};
function bars(el,obj,colorFn){const max=Math.max(1,...Object.values(obj));
 el.innerHTML=Object.entries(obj).map(([k,v])=>`<div class="bar"><div class="lab">${k}</div><div class="track"><div class="fill" style="width:${v/max*100}%;background:${colorFn(k)}"></div></div><div class="n">${v}</div></div>`).join('');}
// trend SVG
function trend(ms){if(!ms.length){$('trend').textContent="No performance records for selection.";return;}const w=1100,h=260,p=44;
 const X=i=>p+i*(w-2*p)/(ms.length-1),Y=v=>h-p-(v/100)*(h-2*p);
 const line=(key,col)=>`<polyline fill="none" stroke="${col}" stroke-width="2.5" points="${ms.map((r,i)=>X(i)+','+Y(r[key])).join(' ')}"/>`+
  ms.map((r,i)=>`<circle cx="${X(i)}" cy="${Y(r[key])}" r="3.5" fill="${col}"><title>${r.month}: ${r[key]}%</title></circle>`).join('');
 $('trend').innerHTML=`<svg viewBox="0 0 ${w} ${h}" style="width:100%">${[0,25,50,75,100].map(v=>`<line x1="${p}" x2="${w-p}" y1="${Y(v)}" y2="${Y(v)}" stroke="#e8eef4"/><text x="6" y="${Y(v)+4}" font-size="11" fill="#5d6d7e">${v}%</text>`).join('')}
 ${line('renewable_pct_weighted','#0e7c7b')}${line('recycling_rate_pct_weighted','#0f2a44')}
 ${ms.map((r,i)=>i%2? '':`<text x="${X(i)-18}" y="${h-14}" font-size="11" fill="#5d6d7e">${r.month}</text>`).join('')}
 <text x="${w-330}" y="22" font-size="12" fill="#0e7c7b">■ Renewable %</text><text x="${w-200}" y="22" font-size="12" fill="#0f2a44">■ Recycling %</text></svg>`;}
const sc=[...D.scorecard].sort((a,b)=>a.overall_sustainability_score-b.overall_sustainability_score);
[...new Set(sc.map(r=>r.country))].sort().forEach(c=>$('fCountry').innerHTML+=`<option>${c}</option>`);
[...new Set(sc.map(r=>r.supplier_category))].sort().forEach(c=>$('fCat').innerHTML+=`<option>${c}</option>`);
[...new Set(sc.map(r=>r.certification_status))].sort().forEach(c=>$('fCert').innerHTML+=`<option>${c}</option>`);
let filtered=sc;
const sum=(arr,key)=>arr.reduce((s,r)=>s+Number(r[key]||0),0);
const pct=(n,d)=>d?(100*n/d).toFixed(1)+'%':'—';
const counts=(arr,key,labels)=>Object.fromEntries(labels.map(l=>[l,arr.filter(x=>x[key]===l).length]));
function overview(rows){
 const ids=new Set(rows.map(r=>r.supplier_id)), perf=D.performance.filter(r=>ids.has(r.supplier_id)), findings=D.findings.filter(r=>ids.has(r.supplier_id)&&r.finding_status==='Open'), acts=D.actions.filter(r=>ids.has(r.supplier_id)), high=rows.filter(r=>['High','Critical'].includes(r.risk_priority));
 const risk=counts(rows,'risk_priority',['Critical','High','Medium','Low']), cert=counts(rows,'certification_status',Object.keys(D.metrics.certification_counts)), ac=counts(acts,'corrective_action_status',['Closed','Verification Pending','Effectiveness Review','Overdue','Open']);
 const kpis=[[rows.length,'Suppliers in selection'],[rows.length?(sum(rows,'overall_sustainability_score')/rows.length).toFixed(1):'—','Average score / 100'],[high.length,'High + Critical priority'],[money(sum(high,'annual_procurement_spend_usd'))+' · '+pct(sum(high,'annual_procurement_spend_usd'),sum(rows,'annual_procurement_spend_usd')),'Spend exposed'],[cert.Expired+cert.Missing,'Expired / missing evidence'],[cert['Valid - Expiring Within 90 Days'],'Expiring ≤90 days'],[findings.filter(x=>['Major','Critical'].includes(x.finding_severity)).length,'Open major / critical findings'],[ac.Overdue,'Overdue implementation'],[pct(ac.Closed,acts.length),'Verified-effective CAPA closure'],[pct(sum(perf,'renewable_electricity_kwh'),sum(perf,'electricity_kwh')),'Weighted renewable electricity'],[pct(sum(perf,'waste_recycled_kg'),sum(perf,'waste_generated_kg')),'Weighted waste recycling'],[sum(perf,'environmental_incidents'),'Environmental incidents']];
 $('kpis').innerHTML=kpis.map(k=>`<div class="kpi"><div class="v">${k[0]}</div><div class="l">${k[1]}</div></div>`).join('');
 bars($('riskbars'),risk,k=>colors[k]);bars($('certbars'),cert,k=>k==='Valid'?'#1e8449':'#d68910');
 bars($('severity'),counts(findings,'finding_severity',['Critical','Major','Minor','Observation']),k=>k==='Critical'||k==='Major'?'#c0392b':'#d68910');
 bars($('actionbars'),ac,k=>k==='Closed'?'#1e8449':k==='Overdue'?'#c0392b':'#d68910');
 trend(rows.length?D.monthly.map(m=>{const p=perf.filter(x=>x.month===m.month);return {month:m.month,renewable_pct_weighted:+pct(sum(p,'renewable_electricity_kwh'),sum(p,'electricity_kwh')).replace('%',''),recycling_rate_pct_weighted:+pct(sum(p,'waste_recycled_kg'),sum(p,'waste_generated_kg')).replace('%','')}}):[]);
 $('detail').style.display='none';
}
function render(){const c=$('fCountry').value,cat=$('fCat').value,risk=$('fRisk').value,cert=$('fCert').value,q=$('fSearch').value.toLowerCase();
 filtered=sc.filter(r=>(!c||r.country===c)&&(!cat||r.supplier_category===cat)&&(!risk||r.risk_priority===risk)&&(!cert||r.certification_status===cert)&&(!q||(r.supplier_id+' '+r.supplier_name).toLowerCase().includes(q)));
 overview(filtered);$('count').textContent=filtered.length+' of '+sc.length+' suppliers';
 $('tbody').innerHTML=filtered.map(r=>`<tr class="row" data-id="${r.supplier_id}"><td><b>${r.supplier_id}</b><br><span class="note">${r.supplier_name}</span></td><td>${r.country}</td><td>${r.supplier_category}</td><td><b>${r.overall_sustainability_score}</b></td><td><span class="pill ${r.risk_priority}">${r.risk_priority}</span></td><td>${r.certification_status}</td><td>${r.renewable_electricity_pct_weighted}%</td><td>${r.waste_recycling_rate_pct_weighted}%</td><td>${r.open_findings}/${r.total_findings}</td><td>${r.overdue_actions}</td></tr>`).join('');
 document.querySelectorAll('tr.row').forEach(tr=>tr.onclick=()=>detail(tr.dataset.id));}
['fCountry','fCat','fRisk','fCert'].forEach(id=>$(id).onchange=render);$('fSearch').oninput=render;$('clearBtn').onclick=()=>{['fCountry','fCat','fRisk','fCert','fSearch'].forEach(id=>$(id).value='');render()};render();
$('exportBtn').onclick=()=>{const cols=Object.keys(sc[0]);
 const csv=[cols.join(',')].concat(filtered.map(r=>cols.map(c=>`"${String(r[c]).replaceAll('"','""')}"`).join(','))).join('\\n');
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));
 a.download='supplier_scorecard_filtered.csv';a.click();};
function detail(id){const r=sc.find(x=>x.supplier_id===id);
 const cert=D.certifications.find(x=>x.supplier_id===id),as=D.assessments.find(x=>x.supplier_id===id);
 const f=D.findings.filter(x=>x.supplier_id===id),a=D.actions.filter(x=>x.supplier_id===id);
 const perf=D.performance.filter(x=>x.supplier_id===id);
 $('detail').style.display='block';
 $('detail').innerHTML=`<h2>${r.supplier_id} — ${r.supplier_name}</h2>
 <p class="note">${r.country} · ${r.supplier_category} · Criticality ${r.supplier_criticality} · Spend ${money(r.annual_procurement_spend_usd)} · Certificate: ${cert.certification_status} (${cert.standard_edition}${cert.expiry_date?', expires '+cert.expiry_date:''})</p>
 <div class="scoregrid">${[['Overall',r.overall_sustainability_score],['EMS/documentation (30%)',r.ems_documentation_score],['Performance (25%)',r.environmental_performance_score],['Audit findings (25%)',r.audit_findings_score],['CAPA (20%)',r.capa_effectiveness_score]].map(x=>`<div class="kpi"><div class="v">${x[1]}</div><div class="l">${x[0]}</div></div>`).join('')}</div>
 <p><b>Risk priority:</b> <span class="pill ${r.risk_priority}">${r.risk_priority}</span> &nbsp;<b>Override:</b> ${r.escalation_override}</p>
 <p><b>Assessment gaps:</b> ${as.identified_gaps} (documentation ${as.documentation_completeness_pct}%)</p>
 <h3>Audit findings (${f.length})</h3>${f.length?`<table><tr><th>ID</th><th>Area</th><th>Severity</th><th>Status</th><th>Root cause</th></tr>${f.map(x=>`<tr><td>${x.finding_id}</td><td>${x.assessment_area}</td><td>${x.finding_severity}</td><td>${x.finding_status}</td><td>${x.root_cause}</td></tr>`).join('')}</table>`:'<p class="note">No findings recorded in simulated audit sample.</p>'}
 <h3>Corrective actions (${a.length})</h3>${a.length?`<table><tr><th>ID</th><th>Finding</th><th>Owner</th><th>Target</th><th>Status</th><th>Effectiveness</th></tr>${a.map(x=>`<tr><td>${x.action_id}</td><td>${x.finding_id}</td><td>${x.responsible_department}</td><td>${x.target_closure_date}</td><td>${x.corrective_action_status}</td><td>${x.effectiveness_review}</td></tr>`).join('')}</table>`:'<p class="note">No corrective actions recorded.</p>'}
 <h3>Monthly performance</h3><table><tr><th>Month</th><th>Electricity kWh</th><th>Renewable %</th><th>Water m³</th><th>Recycling %</th><th>Incidents</th></tr>
 ${perf.map(x=>`<tr><td>${x.month}</td><td>${x.electricity_kwh.toLocaleString()}</td><td>${x.renewable_electricity_pct}%</td><td>${x.water_m3}</td><td>${x.waste_recycling_rate_pct}%</td><td>${x.environmental_incidents}</td></tr>`).join('')}</table>`;
 $('detail').scrollIntoView({behavior:'smooth'});}
</script></body></html>"""

html = html.replace("__DATA__", json.dumps(data))
out=f"{ROOT}/assets/Supplier_Sustainability_Dashboard.html"
open(out,"w").write(html)
print("dashboard", out, len(html))

# --- Preview images + PDCA diagram ---
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY="#0f2a44"; TEAL="#0e7c7b"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":"#5d6d7e"})
sc=data["scorecard"]; mo=data["monthly"]
# Page 1 preview
fig,axes=plt.subplots(1,2,figsize=(12,4.6))
risk=["Critical","High","Medium","Low"]; vals=[m["risk_counts"][k] for k in risk]
axes[0].barh(risk,vals,color=["#c0392b","#d68910","#b7950b","#1e8449"]); axes[0].set_title("Suppliers by risk priority")
for i,v in enumerate(vals): axes[0].text(v+0.3,i,str(v),va="center",fontweight="bold")
cert=m["certification_counts"]
axes[1].barh(list(cert.keys()),list(cert.values()),color=TEAL); axes[1].set_title("Certification status")
fig.suptitle("Page 1 preview — Supplier Sustainability Overview (simulated, design preview)",color=NAVY,fontweight="bold")
fig.tight_layout(); fig.savefig(f"{ROOT}/assets/dashboard_previews/page1_supplier_overview_preview.png",dpi=150); plt.close(fig)
# Page 2
fig,ax=plt.subplots(figsize=(12,4.6))
x=[r["month"] for r in mo]
ax.plot(x,[r["renewable_pct_weighted"] for r in mo],marker="o",color=TEAL,label="Renewable electricity % (weighted)")
ax.plot(x,[r["recycling_rate_pct_weighted"] for r in mo],marker="o",color=NAVY,label="Waste recycling % (weighted)")
ax.set_ylim(0,100); ax.set_ylabel("%"); ax.legend(); ax.grid(alpha=.25)
ax.set_title("Page 2 preview — Environmental Performance (simulated, design preview)",color=NAVY,fontweight="bold")
plt.setp(ax.get_xticklabels(),rotation=40,ha="right"); fig.tight_layout()
fig.savefig(f"{ROOT}/assets/dashboard_previews/page2_environmental_performance_preview.png",dpi=150); plt.close(fig)
# Page 3
fig,axes=plt.subplots(1,2,figsize=(12,4.6))
sev={}
for f in data["findings"]:
    if f["finding_status"]=="Open": sev[f["finding_severity"]]=sev.get(f["finding_severity"],0)+1
order=["Critical","Major","Minor","Observation"]
axes[0].bar([k for k in order if k in sev],[sev.get(k,0) for k in order if k in sev],color="#c0392b")
axes[0].set_title("Open findings by severity")
acts={k:sum(a["corrective_action_status"]==k for a in data["actions"]) for k in ["Closed","Overdue","Open","Verification Pending","Effectiveness Review"]}
axes[1].bar(list(acts.keys()),list(acts.values()),color=["#1e8449","#c0392b","#d68910","#607d9c","#607d9c"]); axes[1].tick_params(axis="x",labelrotation=20)
axes[1].set_title("Corrective actions by status")
fig.suptitle("Page 3 preview — Certification, Audits & CAPA (simulated, design preview)",color=NAVY,fontweight="bold")
fig.tight_layout(); fig.savefig(f"{ROOT}/assets/dashboard_previews/page3_certification_audits_capa_preview.png",dpi=150); plt.close(fig)
# PDCA diagram
fig,ax=plt.subplots(figsize=(9,5.4)); ax.axis("off")
boxes=[(0.08,0.62,"PLAN\nAspects/impacts · obligations\nobjectives · scorecard rules",NAVY),
       (0.56,0.62,"DO\nCollect evidence · verify certs\nassess suppliers · assign CAPA",TEAL),
       (0.56,0.10,"CHECK\nMonitor KPIs · internal audits\nfindings · effectiveness review",NAVY),
       (0.08,0.10,"ACT\nEscalate · improve plans\nreassess · update register",TEAL)]
for x,y,t,c in boxes:
    ax.add_patch(plt.Rectangle((x,y),0.36,0.28,facecolor=c,edgecolor="none"))
    ax.text(x+0.18,y+0.14,t,color="white",ha="center",va="center",fontsize=10,fontweight="bold")
for (x1,y1,x2,y2) in [(0.44,0.76,0.56,0.76),(0.74,0.62,0.74,0.38),(0.56,0.24,0.44,0.24),(0.26,0.38,0.26,0.62)]:
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="->",lw=2,color=NAVY))
ax.set_title("PDCA supplier environmental compliance cycle",color=NAVY,fontweight="bold",fontsize=13)
fig.tight_layout(); fig.savefig(f"{ROOT}/assets/workflow_diagrams/pdca_supplier_compliance_cycle.png",dpi=150); plt.close(fig)
print("previews + PDCA done")

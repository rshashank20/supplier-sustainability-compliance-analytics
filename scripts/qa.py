from pathlib import Path
import json,openpyxl
root=Path(__file__).resolve().parents[1]
d=json.loads((root/'data/dashboard_data.json').read_text());m=d['metrics']
w=openpyxl.load_workbook(root/'excel/Supplier_Sustainability_Compliance_Analytics.xlsx',data_only=True)
rows={r[0]:r for r in w['Supplier Scorecard'].iter_rows(min_row=4,values_only=True)}
checks={
'50 unique suppliers':len({r['supplier_id'] for r in d['suppliers']})==50,
'600 unique supplier months':len({(r['supplier_id'],r['month']) for r in d['performance']})==600,
'80 findings, 72 actions':len(d['findings'])==80 and len(d['actions'])==72,
'all supplier FK valid':all(r['supplier_id'] in rows for k in ['certifications','assessments','actions','findings','performance'] for r in d[k]),
'action links valid':set(a['finding_id'] for a in d['actions'])<=set(f['finding_id'] for f in d['findings']),
'closure evidence':all(a['verification_status']=='Verified' and a['effectiveness_review']=='Effective' and a['actual_closure_date'] for a in d['actions'] if a['corrective_action_status']=='Closed'),
'closed findings reconcile':{f['finding_id'] for f in d['findings'] if f['finding_status']=='Closed'}=={a['finding_id'] for a in d['actions'] if a['corrective_action_status']=='Closed'},
'certificate edition dates':all(c['standard_edition']!='ISO 14001:2026' or c['issue_date']>='2026-04-15' for c in d['certifications']),
'score and risk Excel vs CSV':all(rows[r['supplier_id']][11]==r['overall_sustainability_score'] and rows[r['supplier_id']][12]==r['risk_priority'] for r in d['scorecard']),
'Excel formula errors absent':not any(c.data_type=='e' for sh in w for r in sh for c in r),
'KPI Excel vs data':all(w['Management Dashboard'].cell(i,2).value==m[key] for i,key in [(8,'suppliers'),(9,'average_score'),(11,'high_critical_spend_usd'),(12,'high_critical_spend_pct'),(15,'open_major_critical_findings'),(16,'overdue_actions'),(17,'action_closure_rate_pct'),(18,'renewable_pct_weighted'),(19,'recycling_rate_pct_weighted'),(20,'total_incidents'),(21,'verification_pending'),(22,'effectiveness_review')]),
'Power BI data copies match':all((root/'powerbi/data_model'/p.name).read_bytes()==p.read_bytes() for p in [*(root/'data/raw').glob('*.csv'),*(root/'data/processed').glob('*.csv')])}
print(json.dumps(checks,indent=2));assert all(checks.values())
(root/'data/qa_results.json').write_text(json.dumps(checks,indent=2))
(root/'QA_REPORT.md').write_text('# V2 validation\n\n'+''.join(f'- PASS: {x}\n' for x in checks)+'\nScope: data and cached Excel validation. Power BI Desktop report not built or tested. Dashboard JavaScript tested using DOM stub: global filter, empty result, reset, drilldown, CSV export. Actual browser rendering not evaluated.\n')

from pathlib import Path
import json
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
from xml.sax.saxutils import escape
root=Path(__file__).resolve().parents[1]
d=json.loads((root/'data/dashboard_data.json').read_text());m=d['metrics']
navy=colors.HexColor('#17354B'); teal=colors.HexColor('#147D7D')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Topic',fontName='Helvetica-Bold',fontSize=24,leading=29,textColor=navy,spaceAfter=12))
styles.add(ParagraphStyle(name='Sub',fontName='Helvetica-Bold',fontSize=13,leading=17,textColor=teal,spaceBefore=12,spaceAfter=5))
styles.add(ParagraphStyle(name='Body2',fontName='Helvetica',fontSize=10,leading=14,textColor=navy,spaceAfter=7))
styles.add(ParagraphStyle(name='Small',fontName='Helvetica',fontSize=8,leading=11,textColor=navy))
styles.add(ParagraphStyle(name='White',fontName='Helvetica-Bold',fontSize=9,leading=12,textColor=colors.white))
def p(t,style='Body2'):return Paragraph(escape(t),styles[style])
def tbl(rows,widths):
 content=[[p(str(x),'White' if i==0 else 'Small') for x in r] for i,r in enumerate(rows)]
 t=Table(content,colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ECF3F5'),colors.white]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),1,teal)]))
 return t
def doc(file,title,subtitle,sections):
 def footer(canvas,doc):
  canvas.setStrokeColor(teal);canvas.line(42,44,553,44);canvas.setFillColor(navy);canvas.setFont('Helvetica',8);canvas.drawString(42,30,'R. Shashank  |  Simulated portfolio case study  |  1 Dec 2026 snapshot');canvas.drawRightString(553,30,str(doc.page))
 story=[p(title,'Topic'),p(subtitle)]
 for heading,items in sections:
  story.append(p(heading,'Sub'))
  for item in items:
   story.append(p(item) if isinstance(item,str) else item)
 SimpleDocTemplate(str(root/'documentation'/file),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=42,bottomMargin=62,title=title,author='R. Shashank').build(story,onFirstPage=footer,onLaterPages=footer)

doc('Supplier_Sustainability_Management_Report.pdf','Supplier sustainability | Management review','Decision brief for a simulated global hardware supply chain. No actual supplier or IBM information is used.',[
 ('Portfolio snapshot',[tbl([['Measure','Result','Implication'],['Suppliers and monthly records','50 / 600','10 countries, 12 months'],['Average score','69.1 / 100','Internal prioritisation only'],['High / Critical priority','20 / 50','9 High, 11 Critical'],['High / Critical spend','$299.01M (43.5%)','Exposure, not loss'],['Open audit findings','64 / 80','18 major or critical'],['Verified CAPA closure','16 / 72 (22.2%)','32 implementations overdue; 10 completed but awaiting assurance'],['Environmental KPIs','45.1% renewable; 64.3% recycling','Ratios of totals; 69 incidents']],[160,145,205])]),
 ('Priority actions',['Escalate Critical suppliers and open major/critical findings to procurement and environmental compliance owners. Assign the eight unactioned findings, obtain evidence for eight pending verifications, and reassess the two partially effective actions. Recover missing/expired certificates and verify scope and issuer.']),
 ('Decision boundaries',['The weighted scorecard (EMS 30%, performance 25%, audit 25%, CAPA 20%) and priority overrides are illustrative business rules. An EMS certificate is not proof of legal compliance. Confirm legal obligations with qualified local teams. No carbon calculation or financial loss estimate is made.'])])
doc('Supplier_Environmental_Assessment_SOP.pdf','Supplier environmental assessment | SOP','Buyer-side simulated internal process. Owner: Supplier environmental compliance team; review cycle: risk-based.',[
 ('Workflow',[tbl([['Step','Owner','Expected record'],['1. Scope and triage','Procurement','Supplier ID, site, category, criticality, spend'],['2. Request evidence','Supplier EHS','Certificate scope/issuer/dates; EMS evidence list'],['3. Validate','Compliance reviewer','Document reference and verification status; missing evidence marked explicitly'],['4. Assess and score','Compliance analyst','Checklist, weighted score, findings, priority overrides'],['5. Assign and follow up','Supplier and procurement','Owner, action, due date, completion evidence'],['6. Verify and review','Independent reviewer / manager','Effectiveness decision and next assessment']],[105,115,290])]),
 ('Escalation policy',['Open Critical finding forces Critical review. Two open Major findings, Major at high-criticality supplier, missing certificate with weak documents, expired certificate with severe finding, or unverified assessment: at least High. Partial verification: at least Medium. These are internal illustrative policies.']),
 ('Evidence and controls',['Use a dated evidence log. Verify certificate issuer, scope, site, expiry and edition; check with certification body when unclear. Keep compliance obligations separate from certificate status. Do not assert legal conformance from the scorecard.'])])
doc('ISO14001_Supplier_Assessment_Checklist.pdf','Supplier EMS evidence checklist','ISO 14001-informed buyer-side checklist; not an accredited certification audit or a reproduction of the standard.',[
 ('Assessment criteria',[tbl([['Area','Example evidence to request','Record'],['Environmental policy','Approved policy and communication','In Place / Partial / Not Evidenced'],['EMS status','Aspects/impacts register; objectives; procedures','Same'],['Compliance obligations','Current register and evaluation records','Same'],['Environmental training','Training matrix and records','Same'],['Hazardous waste','Manifests, storage and segregation records','Same'],['Emergency readiness','Response plan, drills and review','Same'],['Internal audit','Audit programme, findings and action logs','Same'],['Monitoring and measurement','KPI logs, calibration and abnormal-event records','Same']],[135,220,155])]),
 ('Scoring and verification',['In Place = 100, Partial = 50, Not Evidenced = 0; evidence completeness feeds the EMS score. Record document reference, date, site, reviewer and verification status. No evidence is never a pass. ISO 14001:2026 was published April 2026; historical certificate edition and the applicable transition schedule must be checked with the issuer.']),
 ('Scope',['A certificate supports the EMS evidence record, not a finding of regulatory compliance. Use official ISO sources in references/Regulatory_Sources.md and competent local regulatory guidance.'])])
doc('Corrective_Action_Management_Procedure.pdf','Corrective action management | CAPA','Objective: resolve findings, verify implementation and confirm effectiveness before closure.',[
 ('Action lifecycle',[tbl([['Status','Criteria','Next action'],['Open','Not completed; target not passed','Assign owner; record root cause and action'],['Overdue','Implementation incomplete after target','Escalate, agree recovery plan'],['Verification Pending','Implementation recorded but not verified','Review supporting evidence'],['Effectiveness Review','Verified implementation but not effective','Validate result; revise action if needed'],['Closed','Verified AND effective implementation','Close finding; retain evidence and review date']],[125,185,200])]),
 ('Suggested target windows',['Critical: 30 days; Major: 60; Minor: 90; Observation: 120. These are illustrative internal target windows, not ISO-mandated deadlines. Escalate significant risk without waiting for the due date.']),
 ('PDCA and dashboard reconciliation',['Plan: scope, root cause, owner and target. Do: implement corrective action. Check: verify evidence and test effectiveness. Act: close verified-effective work or reopen/revise it. At cutoff, 26 implementations recorded; 16 verified-effective closures, eight pending verification, two effectiveness reviews, 32 overdue and 14 open not overdue. Eight findings have no action.'])])

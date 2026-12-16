const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(process.argv[2], 'utf8'),src=html.split('<script>')[1].split('</script>')[0];
const elements={};const el=id=>elements[id]??=( {value:'',innerHTML:'',textContent:'',style:{},scrollIntoView(){},click(){}} );
const ctx=vm.createContext({document:{getElementById:el,querySelectorAll:()=>[],createElement:()=>el('link')},URL:{createObjectURL:()=> 'file:test'},Blob:global.Blob});
vm.runInContext(src,ctx);assert.equal(el('count').textContent,'50 of 50 suppliers');assert(el('kpis').innerHTML.includes('43.5%'));assert(el('kpis').innerHTML.includes('22.2%'));assert(el('actionbars').innerHTML.includes('Verification Pending'));
el('fRisk').value='Critical';el('fRisk').onchange();assert.equal(el('count').textContent,'11 of 50 suppliers');assert(el('riskbars').innerHTML.includes('11'));
el('fSearch').value='NOTFOUND';el('fSearch').oninput();assert.equal(el('count').textContent,'0 of 50 suppliers');assert(el('trend').textContent.includes('No performance'));el('clearBtn').onclick();assert.equal(el('count').textContent,'50 of 50 suppliers');vm.runInContext("detail('SUP-035')",ctx);assert(el('detail').innerHTML.includes('SUP-035'));el('exportBtn').onclick();assert.equal(el('link').download,'supplier_scorecard_filtered.csv');console.log('PASS: global filter, zero records, reset, drilldown, CSV export');

import {FileBlob, SpreadsheetFile, Workbook} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('..',import.meta.url)));
const base='../INPUT/IT3180 172880 - RR - MSSV .xlsx';
const read=async name=>JSON.parse((await fs.readFile('AUDIT/'+name+'.json','utf8')).replace(/^\uFEFF/,''));
let w=await SpreadsheetFile.importXlsx(await FileBlob.load(base));
const tab=i=>w.worksheets.getItemAt(i-1),get=(i,a)=>tab(i).getRange(a);
const profile=get(1,'A13').values[0][0];
const filename='IT3180 172880 – RR - 202416568.xlsx';
assert.equal(profile,'SE_02 202416568 TRẦN THÁI MINH UR SE_15 DR SE_08');
console.log((await w.inspect({kind:"sheet",include:"id,name",maxChars:600})).ndjson);
if(process.argv[2]==='notes'){
 const data=w.toProto();
 console.log('Notes',data.notes?.length,data.sheets[6].notes?.length);
 console.log(JSON.stringify((data.notes||[]).filter(n=>n.target?.cell?.sheetName==='DR - Checklist').slice(4,7)));
 console.log(JSON.stringify(data.notes?.slice(-1)));
 console.log(JSON.stringify(data.sheets[6].rows.slice(2,5).map(r=>r.cells[0].value)));
 process.exit(0);
}
if(process.argv[2]==='model'){
 const d=w.toProto(),s=d.sheets[6];
 for(const key of ['columns','sharedFormulas','conditionalFormattings','dataValidations','pane','autoFilter','mergedCells'])console.log(key,JSON.stringify(s[key])?.slice(0,2200));
 console.log('header2',JSON.stringify(s.rows[1]).slice(0,820));
 console.log('row8',JSON.stringify(s.rows[7]).slice(0,2300));
 console.log('Validations',JSON.stringify(d.sheets.map(x=>x.dataValidations)).slice(0,1900));
 console.log('Records',JSON.stringify(d.sheets[1].rows[6].cells.filter(c=>c.formula)).slice(0,850));
 console.log('load',typeof Workbook.load);
 process.exit(0);
}
function expandDR(source) {
 const data=source.toProto(),s=data.sheets[6];
 assert.equal(s.name,'DR - Checklist');
 assert.equal(s.rows[5].cells.find(c=>c.address==='J6').value,'Ghi chú');
 const advance=a=>a.replace(/([J-Q])(?=\d)/g,c=>String.fromCharCode(c.charCodeAt(0)+4));
 const notes=data.notes.filter(n=>n.target?.cell?.sheetName===s.name);
 const member=notes.find(n=>n.target.cell.address==='I6');
 assert.equal(notes.length,18);
 for(const n of notes){
   const cell=n.target.cell;
   if(!/^[J-Q]6$/.test(cell.address))continue;
   cell.address=advance(cell.address);
   n.id=s.name+':'+cell.address;
   if(cell.address==='R6')n.body.plainText=n.body.plainText.replaceAll('cột M','cột Q');
 }
 for(const [letter,ordinal] of [['J','năm'],['K','sáu'],['L','bảy'],['M','tám']]){
   const cell={...member.target.cell,address:letter+'6'};
   data.notes.push({...member,id:s.name+':'+cell.address,target:{cell},body:{plainText:member.body.plainText.replace('thứ tư','thứ '+ordinal)}});
 }
 // Only update the references to the shifted columns in DR's copied instructions.
 const instruction3=s.rows[2].cells.find(c=>c.address==='A3');
 const instruction4=s.rows[3].cells.find(c=>c.address==='A4');
 assert.ok(instruction3.value.includes('F–I') && instruction4.value.includes('L, M, N, Q'));
 instruction3.value=instruction3.value.replace('F–K','F–O').replace('F–I','F–M');
 instruction4.value=instruction4.value.replace('L, M, N, Q','P, Q, R, U').replace('E, O, P','E, S, T');
 for(const col of s.columns){
   if(col.min>=10)col.min+=4;
   if(col.max>=9)col.max+=4;
 }
 for(const merge of s.mergedCells)merge.endAddress=advance(merge.endAddress);
 for(const shared of s.sharedFormulas){shared.anchor=advance(shared.anchor);shared.base=advance(shared.base)}
 for(const row of s.rows){
   const cells=[];
   for(const cell of row.cells){
    cell.address=advance(cell.address);
    if(cell.formula)cell.formula=advance(cell.formula);
    if(cell.formulaRef)cell.formulaRef=advance(cell.formulaRef);
    cells.push(cell);
    if(cell.address==='I'+row.index)for(const col of 'JKLM')cells.push({...cell,address:col+row.index,value:undefined});
   }
   row.cells=cells;
 }
 return Workbook.load(data);
}
w=expandDR(w);
if(process.argv[2]==='links'){
 console.log(w.help("range.hyperlink",{include:"index,examples,notes",maxChars:2000}).ndjson);
 get(2,'F7').formulas=[['=HYPERLINK("https://drive.google.com/file/d/1LC3wIHdPyVHfqYS567facYitB3tv3CMI/view","Danh mục")']];
 get(2,'G7').formulas=[['=HYPERLINK("https://drive.google.com/file/d/1Yrj5wVS9aA3QbgFQ8C5WPduNn_9x7O2c/view","Nghiệm thu 7 US")']];
 w.recalculate();
 console.log('Hyperlink',get(2,'F7:G7').values,get(2,'F7:G7').formulas);
 const out=await SpreadsheetFile.exportXlsx(w);
 await out.save('rr_202416568/test-links.xlsx');
 process.exit(0);
}
if(process.argv[2]==='sample'){
 console.log('Input',profile);
 for (const [i,r] of [[3,'A7:B9'],[7,'O7:P9']])console.log(i,r,get(i,r).formulas);
 console.log('calculation',w.calculationSettings);
 const data=w.toProto();
 console.log('import data shape',Object.keys(data.sheets[2]));
 console.log('sample',JSON.stringify(data.sheets[2].rows[6]).slice(0,950));
 console.log('array',JSON.stringify(data.sheets[2].rows[7]).slice(0,400));
 console.log('design',JSON.stringify(data.sheets[6].mergedCells),JSON.stringify(data.sheets[6].rows[6]).slice(0,520));
 get(2,'B2').values=[[profile]];
 get(3,'C7:C9').values=[['UR04-B03'],['UR04-B02'],['UR04-B02']];
 get(7,'P7:R8').values=[[8,7,3],[6,6,6]];
 get(7,'C7:D8').values=[[8,8],[7,6]];
 console.log('header',get(7,'F6:U6').values,'formulas',get(7,'S7:T8').formulas);
 w.recalculate();
 console.log('after', get(7,'S7:T8').values, get(3,'A7:B9').values,get(2,'E7').values,get(5,'B2').values);
 await (await SpreadsheetFile.exportXlsx(w)).save('rr_202416568/sample.xlsx');
 console.log('sample done');
 process.exit(0);
}
const folder='rr_202416568';
const mode=process.argv[2]||'build',config=await read('RR_PENDING_SYNC_202416568');
assert.equal(config.identity,profile);
assert.equal(config.name+'.xlsx',filename);
const outpath=folder+'/rr-checked.xlsx';
const audit={execution:new Date().toISOString(),filename,sheets:[],samples:[],totals:{},errors:[]};
const col=n=>String.fromCharCode(n+65);
const vnt=t=>{
 const m=t.match(/^(\d{2})\/(\d{2})\/(\d{4}) (\d{2}):(\d{2}):(\d{2})$/);
 assert.ok(m,'Invalid date');
 const [d,mon,y,h,mi,s]=m.slice(1).map(Number);
 return Date.UTC(y,mon-1,d,h,mi,s)/86400000+25569;
};
const esc=s=>s.replaceAll('"','""');
const hyp=val=>'=HYPERLINK("'+esc(val.url)+'","'+esc(val.label)+'")';
function setCells(i,dict){
 for(const [a,v] of Object.entries(dict)){
  const cell=get(i,a);
  assert.ok(!cell.formulas[0][0],a+' has a template formula');
  if(v===null){assert.equal(cell.values[0][0],'Chờ nhóm phản hồi');cell.values=[[null]];continue}
  if(v?.url) {
    assert.ok(v.url.startsWith('https://')&&v.url.length<255&&v.label.length<255);
    cell.formulas=[[hyp(v)]];
    cell.format.font.color='#164E88';
    cell.format.font.underline='single';
  }else if(v?.vn){
    cell.values=[[vnt(v.vn)]];
    cell.setNumberFormat('dd/mm/yyyy hh:mm:ss');
  }else{
    assert.ok(typeof v==='number'||typeof v==='string');
    cell.values=[[v]];
  }
 }
}
const widths={
 2:[16,24,40,30,22,24,59],
 3:[25,19,18.25,32,40,24,47,44,35,24,17,24],
 4:[13,34,14.5,14.5,14.5,16,16,16,16,46,30,16,16,14,15,15,41],
 5:[16,23,40,30,22,24,59],
 6:[25,19,18.25,32,42,24,47,44,35,24,17,24,14,48,28,28,32,35,35],
 7:[13,34,14.5,14.5,14.5,16,16,16,16,16,16,16,16,62,30,16,16,14,15,15,41]
};
function lines(text,cols){
 const capacity=cols*0.91;
 let count=0;
 for(const para of String(text??'').split('\n')){
  let here=0;count++;
  for(const word of para.split(/\s+/)){
   const n=Array.from(word).reduce((a,c)=>a+(/[ijlìí.,:;!|]/u.test(c)?0.51:/[MWQĐÔƯA-Z%]/u.test(c)?1.32:1),0);
   if(here&&here+n>capacity){count++;here=0}
   here+=n+0.53;
   if(here>capacity){const overflow=Math.floor(here/capacity);count+=overflow;here-=overflow*capacity}
  }
 }
 return count;
}
function fit(i,dict){
 const sizes=widths[i],end=({2:30,3:14,4:55,5:22,6:8,7:55})[i];
 sizes.forEach((sz,j)=>{get(i,col(j)+'6').format.columnWidth=sz});
 for(const [r,h] of [[1,27],[2,53],[3,32],[4,32],[5,34],[6,55]])get(i,'A'+r).format.rowHeight=h;
 const labels=get(i,'A7:'+col(sizes.length-1)+end).values;
 for(let r=7;r<=end;r++){
  if(r===35)continue;
  let l=1;
  for(let j=0;j<sizes.length;j++){
   const m=dict[col(j)+r];
   const v=m?.label??m?.vn??m??labels[r-7][j];
   if(v!==null && v!==undefined)l=Math.max(l,lines(v,sizes[j]));
  }
  get(i,'A'+r).format.rowHeight=Math.max(32,Math.min(399,15*l+8));
 }
}
if(mode==='build'||mode==='export'){
 for(let i=2;i<=7;i++){
  const n=tab(i).name,dict=config.sheets[n];
  assert.ok(dict);setCells(i,dict);
  fit(i,dict);
 }
 w.recalculate();
 console.log('Recalculated. UR',get(3,'A7:B14').values,'DR',get(6,'A7:B8').values);
 const packed=await SpreadsheetFile.exportXlsx(w);
 await packed.save(outpath);
 console.log('Saved candidate',outpath);
 if(mode==='export')process.exit(0);
}
const reopen=mode==='final'?'../FINAL_OUTPUT/'+filename:outpath;
w=await SpreadsheetFile.importXlsx(await FileBlob.load(reopen));
const expected=['Định danh',...Object.keys(config.sheets)];
assert.deepEqual(w.worksheets.items.map(t=>t.name),expected);
for(let i=1;i<=7;i++){
 const n=tab(i).name;
 if(i===1){
  assert.equal(get(i,'A13').values[0][0],profile);
  audit.sheets.push({name:n,identity:true});
  continue;
 }
 const dict=config.sheets[n],keys=Object.keys(dict);
 let applied=0;
 const errs=[];
 for(const a of keys){
  const v=dict[a],cl=get(i,a),display=cl.values[0][0],formula=cl.formulas[0][0];
  if(v?.url){
   if(formula!==hyp(v)||display!==v.label)errs.push([a,'hyperlink mismatch',formula===hyp(v),String(display).slice(0,60)]);
  }else if(v?.vn){
   if(Math.abs(Number(display)-vnt(v.vn))>0.00001)errs.push([a,'datetime',display]);
  }else if(v!==display&&!(v===null&&!display))errs.push([a,'value mismatch',String(display).slice(0,35)]);
  applied++;
 }
 const head=get(i,'A1').values[0][0],b2=get(i,'B2').values[0][0];
 if(b2!==profile)errs.push(['B2','identity',b2]);
 if(i===4||i===7){
  const start=i===4?'L':'P',last=i===4?'P':'T';
  const matrix=get(i,start+'7:'+last+'55').values;
  let ok=0,blank=0;
  for(let r=7;r<=55;r++){
   const [n,m,h,fail,rate]=matrix[r-7],na=x=>x===null||x===undefined||x==='';
   if(na(m)||na(h)){
    if(!na(fail)||!na(rate))errs.push([r,'absent',matrix[r-7]]);
    blank++;
   }else{
    if(h>m||h<0||fail!==m-h||(m>0?Math.abs(rate-h/m)>1e-9:!na(rate)))errs.push([r,'sample',matrix[r-7]]);
    ok++;
   }
   const [qty,done,progress]=get(i,'C'+r+':E'+r).values[0];
   if((!na(qty)&&!na(done)&&qty!==0)?Math.abs(progress-done/qty)>1e-9:!na(progress))errs.push([r,'declared',qty,done,progress]);
  }
  audit.totals[n]={ok,blank};
  assert.ok(!get(i,'B35').values[0][0]);
 }
 if(i===3||i===6){
  for(const which of config.checks[i===3?'U':'D']){
   const [id,task,sub]=get(i,'A'+which.r+':C'+which.r).values[0];
   const summary=get(i-1,'E'+which.record).values[0][0];
   audit.samples.push({id,task,sub,summary,ref:which.id});
   if(task!==which.task||sub!==which.sub||id&&id!==which.id)errs.push([which.r,'computed ID',id,task,sub]);
  }
 }
 console.log(n,applied,'header',head,'errors',errs.length,JSON.stringify(errs.slice(0,4)));
 audit.sheets.push({name:n,identity:b2===profile,head,applied,links:Object.values(dict).filter(v=>v?.url).length,errs});
}
const viewRanges=[[2,'D21:G23'],[3,'A7:K8'],[4,'L7:Q11'],[5,'D18:G20'],[6,'M7:S8'],[7,'P43:U47']];
for(const [id,range] of viewRanges){
 const t=await w.inspect({kind:'table',sheetId:tab(id).name,range,include:'values,formulas',tableMaxRows:5,tableMaxCols:12,maxChars:2200});
 await fs.writeFile(folder+'/inspect-'+id+'.ndjson',t.ndjson);
}
const err=await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:100},maxChars:1500,summary:'Excel formula errors'});
audit.errorScan=err.ndjson;
console.log('Check',JSON.stringify(audit.totals),err.ndjson.slice(0,150));
await fs.writeFile('AUDIT/RR-artifact-check.json',JSON.stringify(audit,null,1));
assert.equal(audit.sheets.flatMap(x=>x.errs||[]).length,0);
console.log('Verified',reopen);
if(mode==='review'||mode==='build'||mode==='final'){
 const windows=[[1,'A13:A13'],[2,'A1:G9'],[2,'D26:G30'],[3,'A1:F8'],[3,'G12:L14'],[4,'A6:I11'],[4,'J6:Q11'],[5,'A1:G10'],[6,'C6:K8'],[6,'M6:S8'],[7,'A6:M9'],[7,'N27:U30'],[7,'N42:U45']];
 for(const [i,range] of windows){
  const s=await w.render({sheetName:tab(i).name,range,scale:1,format:'png',headers:false});
  await fs.writeFile(folder+'/view-'+i+'-'+range.replace(':','-')+'.png',new Uint8Array(await s.arrayBuffer()));
 }
 console.log('Rendered previews',windows.length);
}
if(mode==='final'||mode==='build'||mode==='boundary'){
 const tests=[], trial=[
   [2,1,3,2,1,2/3],[2,0,2,0,2,0],[2,null,null,null,'',''],
   [0,0,0,0,0,''],[1,1,1,2,'SAI',''],[1,1,2,-1,'SAI',''],[3,2,2,2,0,1]
 ];
 const empty=v=>v==null||v==='';
 const eq=(a,b)=>b===''?empty(a):typeof b==='number'?typeof a==='number'&&Math.abs(a-b)<1e-10:a===b;
 for(const i of [4,7]){
   const first=i===4?'M':'Q',last=i===4?'N':'R';
   get(i,'C24:D30').values=trial.map(([c,d])=>[c,d]);
   get(i,first+'24:'+last+'30').values=trial.map(([c,d,m,n])=>[m,n]);
 }
 get(3,'C15').values=[['UR01-A02']];
 get(6,'C9').values=[['DR02-01']];
 w.recalculate();
 for(const i of [4,7]){
   const outs=get(i,i===4?'O24:P30':'S24:T30').values;
   const done=get(i,'E24:E30').values;
   for(const [j,[c,d,m,n,f,p]] of trial.entries()){
    const expected=[c&&d!==null?d/c:'',f,p];
    const result=[done[j][0],...outs[j]];
    tests.push({sheet:tab(i).name,row:j+24,inputs:[c,d,m,n],expected,result,pass:expected.every((v,o)=>eq(result[o],v))});
   }
 }
 const nextRows=[[3,'A15:C15'],[6,'A9:C9']].map(([i,a])=>[tab(i).name,a,get(i,a).values[0]]);
 const bad=tests.filter(r=>!r.pass);
 console.log('In-memory probes',tests.length,'mismatches',JSON.stringify(bad).slice(0,700),'nextRows',JSON.stringify(nextRows));
 await fs.writeFile('AUDIT/RR-boundaries.json',JSON.stringify({file:reopen,at:new Date().toISOString(),tests,nextRows},null,1));
 assert.equal(bad.length,0);
 assert.equal(nextRows[0][2][1],'UR01');
 assert.equal(nextRows[1][2][1],'DR02');
}
// NEXT

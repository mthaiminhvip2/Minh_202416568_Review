import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import {marked} from 'marked';
const drive=JSON.parse(await fs.readFile('AUDIT/drive.json','utf8'));
const urls=new Set([...Object.values(drive.dirs),...Object.values(drive.files)].filter(x=>x.ok).map(x=>x.url));
const reports=['SE_15_User_Review_Report.md','SE_08_Developer_Review_Report.md'];
const names=['UR_SE_15','DR_SE_08','Evidence_Index'];
const audit=[];
for (const [i,n] of [...reports,'EVIDENCE_MANIFEST.md'].entries()) {
 const publicPath='SHARE_202416568/'+names[i]+'/'+n;
 if(i===2&&!await fs.stat(publicPath).catch(()=>false))continue;
 for(const p of i===2?[publicPath]:['../FINAL_OUTPUT/'+n,publicPath]){
  const s=await fs.readFile(p,'utf8'),lex=marked.lexer(s,{gfm:true});
  const refs=[],headers=[],errors=[];
  let tables=0;
  marked.walkTokens(lex,t=>{
    if(t.type==='link')refs.push(t.href);
    if(t.type==='heading')headers.push(t.text);
    if(t.type==='table')tables++;
    if(t.type==='html'&&!/^<br\s*\/?>$/i.test(t.raw))errors.push(t.raw.slice(0,45));
  });
  const raw=[...s.matchAll(/\]\((https?:[^)\n]+)\)/g)].map(m=>m[1]);
  console.log(n,p===publicPath?'filtered':'local',refs.length,'rendered vs',raw.length,'original',headers.length,'headings',tables,'tables',errors.slice(0,3));
  const missing=raw.filter(x=>!refs.includes(x));
  if(missing.length)console.log('missing',missing.map(x=>x.slice(0,30)));
  assert.equal(refs.length,raw.length);
  assert.equal(missing.length,0);
  assert.equal(headers.length,s.replace(/^(`{3}|~{3})[\s\S]*?^\1\s*$/gm,'').split('\n').filter(l=>/^#+ /.test(l)).length);
  assert.equal(tables,s.split('\n').filter(l=>/^\|[ :]*---/.test(l)).length);
  for (const u of refs){
    assert.equal(new URL(u).protocol,'https:');
    if(p===publicPath)assert.ok(urls.has(u)||u.startsWith('https://github.com/'));
  }
  audit.push({p,headings:headers.length,tables,refs:refs.length,unique:new Set(refs).size,unparsed:missing.length});
 }
}
await fs.writeFile('AUDIT/markdown-check.json',JSON.stringify(audit,null,1));

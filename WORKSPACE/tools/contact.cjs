const fs=require('node:fs'),{chromium}=require('../runtime/node_modules/playwright');
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true,args:['--mute-audio','--disable-background-networking']});
try{const p=await b.newPage({viewport:{width:1320,height:1296}});await p.route('**/*',r=>r.abort());
const all=fs.readdirSync('AUDIT').filter(d=>/^ur[a-z]+1$|^before2$|^after1$/.test(d)&&fs.statSync('AUDIT/'+d).isDirectory()).flatMap(d=>fs.readdirSync('AUDIT/'+d).filter(x=>x.endsWith('.png')).map(x=>d+'/'+x)).sort((a,b)=>a.split('/')[1].localeCompare(b.split('/')[1]));
fs.writeFileSync('AUDIT/screenlist.json',JSON.stringify(all,null,1));
for(let i=0;i<all.length;i+=12){
 const html='<style>body{margin:0;display:grid;grid-template-columns:repeat(3,440px);font:bold 16px Arial;background:#eee}section{height:324px;}img{display:block;width:438px;height:300px;object-fit:contain;background:white}</style>'+all.slice(i,i+12).map(f=>'<section>'+f+'<img src="data:image/png;base64,'+fs.readFileSync('AUDIT/'+f).toString('base64')+'"></section>').join('');
 await p.setContent(html);await p.screenshot({path:'AUDIT/qa-'+i/12+'.png'});console.log(i,all.length)
}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
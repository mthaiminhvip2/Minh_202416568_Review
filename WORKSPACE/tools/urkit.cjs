const {chromium}=require('../runtime/node_modules/playwright');
const {Client}=require('../runtime/node_modules/pg');
const fs=require('node:fs'),assert=require('node:assert/strict'),{execFileSync}=require('node:child_process');
const base='http://127.0.0.1:46568';
const sha=execFileSync('git',['-C','run15','rev-parse','HEAD'],{encoding:'utf8'}).trim();
assert.equal(sha,'d6f3af68643c34ee9f697c58c4248b593ebc7238');
const run=process.argv[2]; assert(/^[a-z0-9_-]+$/.test(run));
const dir='AUDIT/'+run,tm=()=>new Date().toISOString(),records=[];
fs.mkdirSync(dir);
const db=new Client({host:'127.0.0.1',port:56568,user:'review202416568',database:'ur202416568',password:process.env.POSTGRES_PASSWORD,options:'-c default_transaction_read_only=on'});
const q=async(sql,params)=>(await db.query(sql,params)).rows;
const history=async code=>q('SELECT new_status s, previous_status prev, proof_image_url pod, location_lat lat, location_lng lng FROM order_status_logs l JOIN orders o ON l.order_id=o.id WHERE tracking_code=$1 ORDER BY l.id',[code]);
const order=async code=>(await q('SELECT tracking_code code, current_status s, assigned_shipper_id sid, weight_gram g, shipping_fee fee,cod_amount cod,delivery_attempts tries FROM orders WHERE tracking_code=$1',[code]))[0];
const body=async p=>p.locator('body').innerText();
const go=async(p,path)=>{await p.goto(base+path,{waitUntil:'domcontentloaded',timeout:90000});await p.waitForLoadState('networkidle',{timeout:25000}).catch(()=>{});await p.waitForTimeout(340)};
const btn=(p,name)=>p.getByRole('button',{name,exact:typeof name==='string'});
const snap=async(p,name,mask=[])=>p.screenshot({path:dir+'/'+name+'.png',animations:'disabled',fullPage:true,mask,maskColor:'#334155',timeout:15000});
function check(id,story,role,init,steps,expected,actual,ok,proof=''){
 if(typeof actual==='object')actual=JSON.stringify(actual);
 const result=ok===null?'BLOCKED':ok?'PASS':'FAIL',r={id,story,role,init,steps,expected,actual,result,time:tm(),sha,proof};
 records.push(r);fs.appendFileSync(dir+'/cases.jsonl',JSON.stringify(r)+'\n');console.log(id,result,String(actual).slice(0,280))
}
let browser;
async function open(label){
 const ctx=await browser.newContext({locale:'vi-VN',timezoneId:'Asia/Ho_Chi_Minh',viewport:{width:1440,height:980},geolocation:{latitude:21,longitude:105},permissions:['geolocation']});
 await ctx.route('**/*',r=>r.request().url().startsWith(base+'/')?r.continue():r.abort());
 const p=await ctx.newPage();p.setDefaultTimeout(18000);p.setDefaultNavigationTimeout(90000);
 p.on('pageerror',e=>fs.appendFileSync(dir+'/page-errors.log',tm()+' '+e.name+' '+String(e.message).slice(0,140)+'\n'));
 p.on('response',r=>{if(['document','fetch'].includes(r.request().resourceType())&&r.url().startsWith(base))fs.appendFileSync(dir+'/http.log',tm()+' '+(label||'guest')+' '+r.status()+' '+r.request().method()+' '+r.url().slice(base.length).split('?_rsc')[0]+'\n')});
 if(label){
  assert(['staff.cg','manager.cg','shipper01','shipper02'].includes(label));
  const seed=fs.readFileSync('run15/src/infrastructure/database/prisma/seed.ts','utf8'),sample=seed.match(/defaultPasswordHash = await bcrypt\.hash\('([^']+)'/)[1];
  await go(p,'/login');await p.getByPlaceholder(/Nhập tên đăng nhập/).fill(label);await p.locator('input[type=password]').fill(sample);
  await p.locator('form button[type=submit]').click();
  try{await p.waitForURL(/\/(hub\/dashboard|shipper\/deliveries)/,{timeout:60000});await p.waitForLoadState('domcontentloaded');}catch(e){throw Error('Đăng nhập local chưa tới trang nghiệp vụ '+label+' · '+p.url().slice(base.length))}
 }
 return p
}
async function main(task){
 try{await db.connect();browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking','--mute-audio']});console.log(tm(),sha,browser.version(),(await q("select current_database() as db,current_setting('transaction_read_only') as ro"))[0]);await task();
 console.log('FINISHED',records.length,Object.fromEntries(['PASS','FAIL','BLOCKED'].map(x=>[x,records.filter(y=>y.result===x).length])))}
 finally{if(browser)await browser.close();await db.end()}
}
module.exports={main,sha,base,tm,open,dir,run,records,q,history,order,body,go,btn,snap,check};
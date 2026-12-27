// Trần Thái Minh • private test workspace only
const {chromium}=require('../runtime/node_modules/playwright');
const fs=require('node:fs'), assert=require('node:assert/strict'), crypto=require('node:crypto'), {execFileSync}=require('node:child_process');
const [stage,run]=process.argv.slice(2);
assert(['run08','fix08'].includes(stage)&&/^[a-z0-9_-]+$/.test(run));
const base=stage==='run08'?46569:46571, api='http://127.0.0.1:'+base+'/api', web='http://127.0.0.1:'+(base+1);
const sha=execFileSync('git',['-C',stage,'rev-parse','HEAD'],{encoding:'utf8'}).trim();
const dir='AUDIT/'+run, tm=()=>new Date().toISOString(), records=[];
fs.mkdirSync(dir);
const salt=crypto.randomBytes(5).toString('hex');
function check(id,story,role,init,steps,expected,actual,ok){
 const result=ok?'PASS':'FAIL';
 const r={id,story,role,init,steps,expected,actual,result,time:tm(),sha};
 records.push(r); fs.appendFileSync(dir+'/cases.jsonl',JSON.stringify(r)+'\n');
 console.log(id,result,actual)
}
async function call(who,path,method='GET',body,strict=true){
 let res=await fetch(api+path,{method,headers:{'Content-Type':'application/json',...(who?{Authorization:'Bearer '+who.token}:{})},body:body?JSON.stringify(body):undefined});
 let data=await res.json().catch(()=>({}));
 fs.appendFileSync(dir+'/api.log',tm()+' '+(who?.label||'fixture')+' '+method+' '+path+' '+res.status+'\n');
 if(strict&&!res.ok)throw Error([path,res.status,data.message,Object.keys(data.errors||{})].join(' '));
 return {...data,code:res.status};
}
async function account(label){
 const details={email:'se02-'+salt+'-'+label+'@example.com',password:crypto.randomBytes(18).toString('hex')};
 await call(null,'/auth/register','POST',{...details,fullName:'Thử nghiệm '+label});
 const r=await call(null,'/auth/login','POST',details);return {...r,label};
}
const post=async(owner,title)=>(await call(owner,'/posts','POST',{title,categoryId:2,description:'Dữ liệu kiểm thử trên máy, không giao dịch.',itemCondition:'used',location:'Khu thử A'})).post;
const ask=async(u,p)=> (await call(u,'/posts/'+p.id+'/requests','POST',{receiveMethod:'direct',message:'Xin nhận để học tập'})).request;
const patch=(u,path,body)=>call(u,path,'PATCH',body,false);
const notif='/users/me/notifications',list=(u,s='')=>call(u,notif+'?limit=12'+s);
const btn=(p,name)=>p.getByRole('button',{name,exact:true});
const snap=async(p,name)=>{await p.screenshot({path:dir+'/'+name+'.png',animations:'disabled',fullPage:true})};
let browser;
async function open(u,path){
 const context=await browser.newContext({locale:'vi-VN',timezoneId:'Asia/Ho_Chi_Minh',viewport:{width:1440,height:960},storageState:{cookies:[],origins:[{origin:web,localStorage:[{name:'auth_token',value:u.token},{name:'auth_user',value:JSON.stringify(u.user)}]}]}});
 await context.route('**/*',r=>r.request().url().startsWith(web+'/')||r.request().url().startsWith(api+'/')?r.continue():r.abort());
 const p=await context.newPage();p.setDefaultTimeout(6500);
 p.on('pageerror',e=>fs.appendFileSync(dir+'/browser.log',tm()+' '+e.message.slice(0,150)+'\n'));
 await p.goto(web+path,{waitUntil:'networkidle'});return p
}
async function bell(p){
 const res=p.waitForResponse(r=>r.request().method()==='GET'&&r.url().startsWith(api+notif+'?'));
 await p.locator('.notif-bell-btn').click();await (await res).finished();await p.waitForTimeout(200);
}
async function extra(){
 assert(stage==='fix08'&&sha==='3b9fe637d95f2ae58bb1ad945792b3fffb5094f8');
 const d=await account('D'),e=await account('E');
 for(let i=1;i<=25;i++)await ask(e,await post(d,'Đối chiếu '+String(i).padStart(2,'0')));
 const first=await list(d),one=first.data[0];assert.equal(first.pagination.total,25);
 await patch(d,'/notifications/'+one.id+'/read');
 const p=await open(d,'/pages/my-posts.html');await bell(p);
 const drop=p.locator('.notif-dropdown'),badge=p.locator('#notif-unread-badge'),fil=drop.getByRole('combobox'),next=btn(drop,'Sau'),prev=btn(drop,'Trước');
 const count=async()=>((await drop.innerText()).match(/Đối chiếu/g)||[]).length;
 const badgeNo=async()=>+(await badge.innerText());
 const turn=async(text)=>{await next.click();await drop.getByText(text,{exact:true}).waitFor();return count()};
 const init=await prev.isDisabled(),n1=await count(),n2=await turn('2/3'),n3=await turn('3/3'),end=await next.isDisabled();
 check('D15','US11.4','D','25 mục gồm 1 đã đọc','Duyệt ba trang và kiểm nút ở hai biên','12, 12, 1. Khóa Trước ở đầu và Sau ở cuối',JSON.stringify({init,n1,n2,n3,end}),init&&end&&n1===12&&n2===12&&n3===1);
 const pattern=api+notif+'?*';let unblock,delayed=false;
 const gate=new Promise(r=>{unblock=r});
 const delay=async r=>{if(r.request().method()==='GET'&&new URL(r.request().url()).searchParams.get('isRead')==='true'){delayed=true;await gate}await r.continue()};
 await p.route(pattern,delay);
 const wait=p.waitForRequest(r=>r.method()==='GET'&&r.url().includes('isRead=true'));
 await fil.selectOption('true');await wait;
 try{await fil.selectOption('false');await drop.getByText('1/2',{exact:true}).waitFor()}finally{unblock()}
 await p.waitForTimeout(1000);await p.unroute(pattern,delay);
 const current=await fil.inputValue(),label=await drop.getByText('1/2',{exact:true}).isVisible(),n=await count(),total=await badgeNo(),hasRead=await drop.getByText(one.message,{exact:true}).isVisible();
 check('D16','US11.4','D','Ở trang cuối của 25 thông báo','Trì hoãn lần lọc Đã đọc, đổi sang Chưa đọc rồi cho phản hồi cũ về','Vẫn lọc chưa đọc ở trang 1/2, 12 dòng, tổng 24, không có mục đã đọc',JSON.stringify({delayed,current,label,n,total,hasRead}),delayed&&current==='false'&&label&&n===12&&total===24&&!hasRead);
 const all=drop.getByText('Đánh dấu tất cả đã đọc',{exact:true}),url=api+'/notifications/read-all';let calls=0;
 const err=async r=>{if(r.request().method()!=='PATCH')return r.continue();calls++;await new Promise(done=>setTimeout(done,500));await r.fulfill({status:503,json:{detail:'Thử lại'}})};
 await p.route(url,err);
 await all.dblclick();await drop.getByRole('alert').getByText(/Chưa thể/).waitFor({timeout:3500}).catch(()=>{});
 const warn=(await drop.getByRole('alert').innerText()).includes('Chưa thể'),left=(await list(d)).unreadCount;
 check('D17','US11.5','D','24 chưa đọc','Bấm đúp Đánh dấu tất cả, mô phỏng 503 trong trình duyệt','Chỉ gửi một lần, có cảnh báo, không đổi 24 mục',JSON.stringify({calls,warn,left}),calls===1&&warn&&left===24);
 await p.unroute(url,err);
 await all.click();await drop.getByText('Chưa có thông báo nào',{exact:true}).waitFor();
 const rest=(await list(d)).unreadCount,hide=!(await badge.isVisible()),empty=await count(),reset=await drop.getByText('1/1',{exact:true}).isVisible();
 check('D18','US11.5','D','Lỗi mạng đã kết thúc','Thử lại bằng API thật ở bộ lọc chưa đọc','Không còn mục, ẩn số, về trang 1/1',JSON.stringify({rest,hide,empty,reset}),rest===0&&hide&&empty===0&&reset)
}

(async()=>{try{
 browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});
 console.log(tm(),sha,browser.version());
 await extra();
 console.log('FINISHED',records.length,'PASS',records.filter(r=>r.result==='PASS').length,'FAIL',records.filter(r=>r.result==='FAIL').length)
}finally{if(browser)await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
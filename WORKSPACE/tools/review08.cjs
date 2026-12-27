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
async function core(){
 const [a,b,c]=await Promise.all(['A','B','C'].map(account));
 const item=await post(a,'Bộ sách Toán • 08');
 const r1=await ask(b,item),r2=await ask(c,item),req='/requests/',hd='/handovers/';
 const first=(await call(a,'/posts/'+item.id+'/requests')).data;
 const approve=await patch(a,req+r1.id+'/accept');const h=approve.handover;
 const oth=(await call(c,'/users/me/requests')).data[0];
 check('D01','US8.1/8.2/9.1/9.2','A chủ, B và C xin','Sách available, 3 tài khoản mới','B và C gửi lời nhắn, A xem và chọn B','Nhận đủ, B accepted, bài reserved, có bàn giao pending, C vẫn chờ',JSON.stringify([item.id,first.map(r=>r.message),approve.request.status,approve.post.status,h.status,oth.status]),first.length===2&&first.every(r=>r.message==='Xin nhận để học tập')&&approve.request.status==='accepted'&&approve.post.status==='reserved'&&h.status==='pending'&&oth.status==='pending');
 const blocked=await patch(b,hd+h.id+'/complete'),deny=await patch(b,req+r1.id+'/cancel');
 const location='Cổng A';
 const up=await patch(a,hd+h.id,{meetingTime:'2027-01-12T06:30:00+07:00',meetingLocation:location});
 const seen=await call(b,'/posts/'+item.id+'/handover');
 const before=(await list(b)).data;
 await patch(a,hd+h.id,{meetingLocation:location});
 const after=(await list(b)).data;
 check('D02','US8.4/10.3/10.4/11.3','A và B','B được chọn','B thử hoàn tất và hủy yêu cầu đã duyệt, A cập nhật hẹn 2 lần, B đọc','403, 409, lưu đúng điểm gặp, không báo trùng',JSON.stringify([blocked.code,deny.code,up.code,seen.handover.meetingLocation,before.length,after.length]),blocked.code===403&&deny.code===409&&up.code===200&&seen.handover.meetingLocation===location&&before.length===after.length);
 const pb=await open(b,'/pages/handover.html?postId='+item.id);await bell(pb);
 const msg=after.find(n=>n.type==='handover_updated')?.message||'';
 check('D03','US11.3 · BUG-02','B','A đặt 06:30 UTC+7 ngày 12/01/2027','Mở bàn giao và chuông, đối chiếu cả API và chữ thực trên giao diện','06:30 12/01/2027',msg,msg.includes('06:30 12/01/2027')&&await pb.locator('.notif-dropdown').getByText(msg).isVisible());
 await snap(pb,'D03-appointment');
 const pa=await open(a,'/pages/handover.html?postId='+item.id);
 const count=async()=>Number((await pa.locator('.nav-count').allTextContents())[0]||0);
 const n0=await count();await snap(pa,'D04-pending');
 await btn(pa,'Đã bàn giao thành công').click();await btn(pa,'Xác nhận đã bàn giao').click();
 await btn(pa,'Đánh giá Thử nghiệm B').waitFor();await pa.waitForTimeout(400);const n1=await count();
 await snap(pa,'D04-complete');
 await btn(pa,'Đánh giá Thử nghiệm B').click();await pa.locator('label[for=star-5]').click();await btn(pa,'Gửi đánh giá').click();await pa.waitForTimeout(800);
 const n2=await count();await snap(pa,'D04-rated');
 check('D04','US10.4/12.5 · BUG-01','A','Lượt đầu tiên của A','A xác nhận giao thành công rồi gửi 5 sao, không tải lại','Số chờ đánh giá 0 → 1 → 0',[n0,n1,n2].join(' → '),n0===0&&n1===1&&n2===0);
 await pb.reload({waitUntil:'networkidle'});await snap(pb,'D05-receiver');
 const hist=await Promise.all([a,b,c].map(u=>call(u,'/users/me/handovers')));
 const hold=await call(b,'/posts/'+item.id+'/handover'),cReq=(await call(c,'/users/me/requests')).data[0],done=(await call(a,'/posts/'+item.id)).post;
 const v=[hold.handover.status,done.status,cReq.status,cReq.rejectionReason,...hist.map(r=>r.pagination.total)];
 check('D05','US10.4/10.5/11.2','A, B, C','A đã giao cho B','B xem bàn giao, cả ba kiểm lịch sử, C xem yêu cầu','completed, given, C rejected có lý do, số lịch sử 1/1/0',JSON.stringify(v),v[0]==='completed'&&v[1]==='given'&&v[2]==='rejected'&&!!v[3]&&v.slice(4).join()==='1,1,0');
 const alt=await post(a,'Đèn bàn • 08');const reqs=[await ask(b,alt),await ask(c,alt)];
 const race=await Promise.all(reqs.map(x=>patch(a,req+x.id+'/accept')));
 const accepted=race.findIndex(x=>x.code===200),win=race[accepted],loser=1-accepted;
 const cancel=await patch([b,c][accepted],hd+win.handover.id+'/cancel');
 const next=await patch(a,req+reqs[loser].id+'/accept');
 const v2=[...race.map(x=>x.code).sort(),cancel.post.status,cancel.request.status,next.code,next.handover.receiverId===[b,c][loser].user.id];
 check('D06','US9.2/9.4','A và người được chọn','Hai yêu cầu pending cùng một bài','A duyệt đồng thời hai yêu cầu, bên được chọn hủy bàn giao, A chọn người kia','Một 200, một 409, available và cancelled, chọn tiếp thành công',JSON.stringify(v2),v2.join()==='200,409,available,cancelled,200,true');
 const citem=await post(a,'Giá sách • 08'),creq=await ask(b,citem);
 const concurrent=await Promise.all([patch(b,req+creq.id+'/cancel'),patch(a,req+creq.id+'/accept')]);
 const cstate=(await call(a,'/posts/'+citem.id+'/requests')).data[0].status, pstate=(await call(a,'/posts/'+citem.id)).post.status;
 check('D07','US8.4/9.2','A và B','B đang chờ','B rút yêu cầu đồng thời A duyệt, tải lại cả hai trạng thái','Chỉ một 200, bên kia 409, trạng thái khớp',JSON.stringify([concurrent.map(x=>x.code),cstate,pstate]),concurrent.map(x=>x.code).sort().join()==='200,409'&&['cancelled/available','accepted/reserved'].includes(cstate+'/'+pstate));
 const exp=await open(c,'/pages/my-posts.html');
 await exp.route('**/api/users/me/notifications/unread-count',r=>r.fulfill({status:401,json:{message:'Phiên thử kết thúc'}}));
 await exp.evaluate(async()=>{try{await (await import('/js/api/notifications.js')).fetchUnreadCount()}catch{}});
 await exp.waitForURL('**/login.html?**').catch(()=>{});await exp.waitForTimeout(400);
 const dest=exp.url().slice(web.length);
 check('D08','US03 · BUG-03','C','Đang ở Bài đăng của tôi','Giả lập duy nhất HTTP 401 ở truy vấn số chưa đọc, gọi lại hàm chuông','Về đăng nhập, expired=1, giữ next và hiện báo hết hạn',dest,dest.includes('expired=1')&&decodeURIComponent(dest).includes('next=/pages/my-posts.html')&&(await exp.locator('body').innerText()).includes('hết hạn'));
 await snap(exp,'D08-expired');
}
async function notifications(){
 const d=await account('D'),e=await account('E');
 for(let i=1;i<=13;i++)await ask(e,await post(d,'Sách thực hành '+String(i).padStart(2,'0')));
 let l=await list(d),oldest=(await list(d,'&page=2')).data[0],mark=l.data[2];
 const read1=await patch(d,'/notifications/'+mark.id+'/read'),read2=await patch(d,'/notifications/'+mark.id+'/read');
 const readOnly=await list(d,'&isRead=true'),unreadOnly=await list(d,'&isRead=false');
 const p=await open(d,'/pages/my-posts.html');await bell(p);
 const drop=p.locator('.notif-dropdown'),badge=p.locator('#notif-unread-badge');
 const n=await badge.innerText();
 check('D09','US11.4/11.5','D, E','13 bài độc lập của D, E xin từng bài','D đọc thông báo 11 hai lần, xem page=2, lọc API, mở chuông','API 12 + 1, chỉ 1 đã đọc, 12 chưa đọc, thời điểm đọc bất biến, chuông 12',JSON.stringify([l.pagination,oldest.message,readOnly.pagination.total,unreadOnly.pagination.total,read1.notification.readAt===read2.notification.readAt,n]),l.data.length===12&&l.pagination.total===13&&oldest.message.includes('01')&&readOnly.pagination.total===1&&unreadOnly.pagination.total===12&&read1.notification.readAt===read2.notification.readAt&&n==='12');
 await snap(p,'D10-bell');
 const next=drop.getByRole('button',{name:/trang sau|tiếp theo|^sau$/i}),prev=drop.getByRole('button',{name:/trang trước|^trước$/i});
 const hasNext=await next.count()>0,first=(await drop.innerText()).match(/Sách thực hành \d+/g)||[];
 if(hasNext){await next.first().click();await drop.getByText(oldest.message).waitFor();await snap(p,'D10-page2')}
 const reachable=await drop.getByText(oldest.message).isVisible();
 check('D10','US11.4 · PB56','D','13 thông báo trong đó 01 cũ nhất','Mở chuông, xem cuối danh sách, tìm điều hướng, chuyển trang nếu có','Đọc được mục 01 ở trang 2, danh sách gần nhất trước','Trang đầu '+first.length+' mục, đầu '+first[0]+', cuối '+first.at(-1)+', chuyển trang '+hasNext+', tới 01 '+reachable,reachable&&hasNext&&first[0]?.endsWith('13')&&first.at(-1)?.endsWith('02'));
 if(hasNext){await prev.first().click();await drop.getByText(mark.message).waitFor()}
 const sel=drop.locator('select');let detail='Không có điều khiển lọc',filter=false;
 if(await sel.count()){
  await sel.selectOption({label:'Đã đọc'});await drop.getByText(l.data[0].message).waitFor({state:'hidden'});await p.waitForTimeout(120);
  const rc=((await drop.innerText()).match(/Sách thực hành/g)||[]).length,rb=await badge.innerText();await snap(p,'D11-read');
  await sel.selectOption({label:'Chưa đọc'});await drop.getByText(oldest.message).waitFor();const uc=((await drop.innerText()).match(/Sách thực hành/g)||[]).length;
  detail='Đã đọc '+rc+', chưa đọc '+uc+', chuông khi lọc đã đọc '+rb;filter=rc===1&&uc===12&&rb==='12'&&!await drop.getByText(mark.message).isVisible();await snap(p,'D11-unread');
  await sel.selectOption({label:'Tất cả'});await drop.getByText(mark.message).waitFor()
 }
 check('D11','US11.4 · PB56','D','Đã đọc duy nhất số 11','Dùng điều khiển lọc đã đọc, chưa đọc rồi tất cả','1 đã đọc, 12 chưa đọc, chuông luôn 12',detail,filter);
 const target=l.data[0],url=p.url(),path='/notifications/'+target.id+'/read';
 const route=async r=>r.request().method()==='PATCH'?r.fulfill({status:503,json:{message:'Dịch vụ tạm gián đoạn'}}):r.continue();
 await p.route(api+path,route);
 await Promise.all([p.waitForResponse(r=>r.url()===api+path&&r.status()===503),drop.getByText(target.message).click()]);
 await p.waitForTimeout(650);
 const still=(await list(d)).data[0],stayed=p.url()===url, alert=(await drop.getByRole('alert').allTextContents()).join();
 check('D12','US11.6 · PB58','D','Mục số 13 chưa đọc ở đầu danh sách, API đánh dấu bị giả lập 503 đúng một lần','Bấm mục 13, kiểm tra nơi đến và đọc lại trạng thái từ API thật','Chỉ chuyển sau khi đánh dấu thành công, còn ở trang cũ và cho thử lại',JSON.stringify([p.url().slice(web.length),still.isRead,alert]),stayed&&!still.isRead&&!!alert);
 await snap(p,'D12-write-failed');
 await p.unroute(api+path,route);if(!stayed){await p.goto(url,{waitUntil:'networkidle'});await bell(p)}
 await drop.getByText(target.message).click();await p.waitForURL('**/post-requests.html?**');await p.waitForTimeout(350);
 const read=(await list(d)).data[0],url2=new URL(p.url());
 check('D13','US11.1/11.6','D','Dịch vụ ghi sẵn sàng','Thử lại mục 13, đối chiếu liên kết và trạng thái API thực','Đánh dấu thành công và đến đúng danh sách của bài',JSON.stringify([read.isRead,url2.pathname+url2.search,target.postId]),read.isRead&&+url2.searchParams.get('postId')===target.postId);
 await bell(p);await drop.getByText('Đánh dấu tất cả đã đọc').click();await p.waitForTimeout(550);
 const rest=(await list(d)).unreadCount;
 check('D14','US11.5','D','Còn 11 chưa đọc','Bấm đánh dấu tất cả, kiểm API và chuông','0 chưa đọc và ẩn số','Còn '+rest+', số hiển thị '+await badge.isVisible(),rest===0&&!await badge.isVisible());
}
(async()=>{try{
 browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-background-networking']});
 console.log(tm(),sha,browser.version());
 await core();await notifications();
 console.log('FINISHED',records.length,'PASS',records.filter(r=>r.result==='PASS').length,'FAIL',records.filter(r=>r.result==='FAIL').length)
}finally{if(browser)await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
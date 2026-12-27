const {main,q,history,order,dir,body,go,btn,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const c=JSON.parse(fs.readFileSync('AUDIT/urcreate1/codes.json','utf8'));
main(async()=>{
 const st=await open('staff.cg');
 await go(st,'/');
 const nav=st.locator('header a[href="/hub/dashboard"]'),menu=await nav.count(),label=menu?await nav.first().innerText():'';
 await snap(st,'U48-home',[nav.locator('span')]);
 const homeLink=menu&&/Bàn Làm Việc/i.test(label);
 if(homeLink){await nav.first().click();await st.waitForURL('**/hub/dashboard',{timeout:30000})}
 const path=new URL(st.url()).pathname;
 check('U48','Đối chứng U38 · ad74a54','Nhân viên','Đã đăng nhập tại trạm','Mở trang chủ, kiểm liên kết theo phiên, bấm Bàn làm việc','Quay lại bàn làm việc đúng vai mà không phải đăng nhập lại',{homeLink,path},homeLink&&path==='/hub/dashboard','U48-home');
 await go(st,'/shipments/inbound');
 const inp=st.getByPlaceholder(/Nhập mã vận đơn/),logs=await history(c.U13);
 const row=st.locator('tbody tr').filter({hasText:c.U13});
 await inp.fill(c.U13);await inp.press('Enter');await row.waitFor({state:'visible',timeout:35000});
 const msg=await row.innerText(),newLogs=await history(c.U13);
 await snap(st,'U49-rescan',[st.locator('header,aside')]);
 check('U49','Đối chứng U41 · AC-04.01.01 và slide 17','Nhân viên','Đơn '+c.U13+' chưa xuất, có 1 log AT_HUB','Nhập mã tại Nhập kho, chờ hẳn dòng kết quả rồi so lịch sử','Theo hướng dẫn tạo và quét, phải nhập kho thành công và ghi log',{msg:msg.replace(/\s+/g,' '),before:logs.length,after:newLogs.length},newLogs.length===logs.length+1&&/thành công/i.test(msg),'U49-rescan');
 await go(st,'/orders');
 const inputs=await st.locator('input').evaluateAll(xs=>xs.map(x=>x.placeholder));
 console.log('fields',inputs);
 const search=st.locator('input').filter({visible:true}).first();
 await search.fill('Người Nhận Mẫu');await search.press('Enter');await st.waitForTimeout(2200);
 const rows=st.locator('tbody tr'), matches=await rows.filter({hasText:'Người Nhận Mẫu'}).count();
 const total=await rows.count();
 const dbCount=Number((await q("select count(*) as n from orders where receiver_name=$1",['Người Nhận Mẫu']))[0].n);
 console.log('Filter',total,matches,dbCount);
 await snap(st,'U50-search',[st.locator('header,aside,tbody td:not(:nth-child(2))')]);
 check('U50','AC-03.02.01 · lọc đơn theo người nhận','Nhân viên','Trạm có '+dbCount+' đơn thử cho Người Nhận Mẫu','Nhập đúng tên vào ô tìm kiếm đơn và Enter, kiểm từng dòng trang đầu','Có kết quả, tất cả dòng trang đầu đúng tên và không vượt số đơn trong DB thử',{total,matches,dbCount},total===matches&&matches>0&&total<=dbCount,'U50-search');
}).catch(e=>{console.error(e);process.exitCode=1})
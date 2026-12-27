const {main,dir,q,history,order,body,go,btn,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const codes=JSON.parse(fs.readFileSync('AUDIT/urcreate1/codes.json','utf8')),code=codes.U01;
main(async()=>{
 const ship=await open('shipper01'),guest=await open();
 const tracking=async(input)=>{await go(guest,'/tracking');await guest.locator('input[name=code]').fill(input);await guest.locator('form button[type=submit]').click();await guest.waitForURL(/tracking\?code=/);await guest.waitForTimeout(700);return (await body(guest)).replace(/\s+/g,' ')};
 const row=ship.getByText(code,{exact:true}).first();
 const mask=[ship.locator('header,aside,[href^="tel:"]'),ship.getByText(/^0\d{9}$/),ship.locator('div.p-4.space-y-3').filter({hasNotText:code}),ship.getByText(/Lat: /)];
 if((await order(code)).s==='OUT_FOR_DELIVERY'){
 await row.waitFor();
 const card=row.locator('xpath=../../..');
 await snap(ship,'U22-route',mask);
 const content=await card.innerText();
 const notes=(await q("select notes from orders where tracking_code=$1",[code]))[0].notes;
 console.log('route details',JSON.stringify([content.includes('Điểm nhận lô U01'),content.includes(notes)]));
 await btn(card,/Giao Thành Công/i).click();
 const cod=ship.locator('form input[inputmode=numeric]'),pod=ship.getByPlaceholder('https://r2.deliveryhub.vn/pod/...'),submit=btn(ship,/Hoàn tất giao hàng/i);
 await cod.fill('239999');await submit.click();await ship.waitForTimeout(600);
 const v=await body(ship),wrong=(await order(code)).s;
 check('U22','AC-04.03.02','Người giao 01',code+' đang giao, cần 240.000 đ','Nhập 239.999 đ rồi bấm hoàn tất','Từ chối, đơn không đổi',wrong+' · '+v.split('\n').filter(t=>t.includes('không khớp')).join(''),wrong==='OUT_FOR_DELIVERY'&&v.includes('không khớp'),'U22-cod');
 await snap(ship,'U22-cod',mask);
 await cod.fill('240000');await pod.fill('https://example.org/test.jpg');await submit.click();await ship.waitForTimeout(1900);
 const s=(await order(code)).s,tx=await body(ship);
 check('U23','AC-04.03.02','Người giao 01',code+' đang giao, thu đúng COD','Nhập URL example.org ngoài danh sách, bấm hoàn tất','Không chuyển trạng thái, không thêm log',{s,logs:(await history(code)).length,feedback:tx.split('\n').filter(t=>t.includes('Không thể hoàn tất')).join('')},s==='OUT_FOR_DELIVERY'&&(await history(code)).length===2,'U23-pod');
 await snap(ship,'U23-pod',mask);
 if(s==='OUT_FOR_DELIVERY'){
 if(!await pod.isVisible())await btn(card,/Giao Thành Công/i).click();
 const url='https://r2.deliveryhub.vn/pod/delivered-sample.jpg';await pod.fill(url);await cod.fill('240000');await btn(ship,/Lấy GPS/i).click();await ship.waitForTimeout(680);
 await snap(ship,'U24-ready',mask);
 await submit.click();await ship.waitForTimeout(2300);
 const o=await order(code),ls=await history(code),last=ls.at(-1);
 check('U24','AC-04.03.01','Người giao 01',code+' đang giao, đã kiểm COD sai','Nhập 240.000 đ, URL mẫu POD thuộc miền hợp lệ, GPS giả lập, bấm hoàn tất','DELIVERED và log kèm POD, GPS đúng giá trị giả lập',{code,status:o.s,logs:ls.map(r=>r.s),urlMatch:last.pod===url,geoMatch:+last.lat===21&&+last.lng===105,stillVisible:await row.isVisible()},o.s==='DELIVERED'&&ls.length===3&&last.s==='DELIVERED'&&last.pod===url&&+last.lat===21&&+last.lng===105,'U24-ready U24-done');
 await snap(ship,'U24-done',mask)
 }
 }
 const t=await tracking('  '+code.toLowerCase()+'  ');
 fs.writeFileSync(dir+'/tracking.txt',t);
 const maskName=t.includes('N*')&&!t.includes('Người Nhận Mẫu'),maskPhone=t.includes('***')&&!t.includes('0900000001');
 const states=[/đã nhập kho|nhập trạm|tại kho|tiếp nhận/i.test(t),/đang giao|đi giao|đi phát/i.test(t),/giao thành công|đã giao/i.test(t)];
 check('U25','AC-06.01.01 / BR-06.01.01–03','Khách',code+' đã qua điều phối','Nhập mã viết thường kèm khoảng trắng tại /tracking, so lịch sử, thông tin che','Tìm đúng mã, 3 trạng thái, tên và SĐT được che',{code,found:t.includes(code),states,maskName,maskPhone},t.includes(code)&&states.every(Boolean)&&maskName&&maskPhone,'U25-public');
 await snap(guest,'U25-public');
 for(const [id,m] of [['U26','TRK-20990101-ZZZZZZ'],['U27','12']]){
  const msg=await tracking(m),err=msg.substring(msg.indexOf('Không tìm thấy'),msg.indexOf('Không tìm thấy')+165);
  check(id,'AC-06.01.02','Khách','Không có mã '+m,'Gõ '+m+' và tra cứu','Báo không tồn tại hoặc sai định dạng',err||msg.slice(-220),/không tồn tại|không hợp lệ|tối thiểu|ít nhất|ký tự/i.test(msg),'U2'+id.at(-1)+'-error');
  await snap(guest,id+'-error')
 }
 const p=await open('staff.cg');
 await go(p,'/orders/'+code);
 const detail=await body(p);
 await snap(p,'U28-detail',[p.locator('header,aside'),p.getByText(/0\d{9}/)]);
 await go(p,'/orders');const hit=p.locator('tr').filter({hasText:code});
 const list=await hit.innerText();
 check('U28','AC-03.02.01 / AC-04.03.01','Nhân viên trạm',code+' sau xác nhận giao','Mở chi tiết, danh sách và so log CSDL','Danh sách và chi tiết đều giao thành công, 3 mốc',{detail:/giao thành công|đã giao/i.test(detail),list:/giao thành công|đã giao/i.test(list),logs:(await history(code)).map(x=>x.s)},/giao thành công|đã giao/i.test(detail)&&/giao thành công|đã giao/i.test(list)&&(await history(code)).length===3,'U28-detail');
 await go(p,'/shipments/inbound');const input=p.getByPlaceholder(/Nhập mã vận đơn/);
 await input.fill(code);await input.press('Enter');await p.waitForTimeout(1300);
 const fail=(await body(p)).split('\n').filter(x=>/đã kết thúc|không thể quét/i.test(x));
 check('U29','AC-04.01.02','Nhân viên trạm',code+' đã giao','Quét lại mã tại Nhập kho','Từ chối, giữ DELIVERED, không tạo log mới',fail.join(' '),fail.length>0&&(await order(code)).s==='DELIVERED'&&(await history(code)).length===3,'U29-scan');
 await snap(p,'U29-scan',[p.locator('header,aside')]);
}).catch(e=>{console.error(e);process.exitCode=1})
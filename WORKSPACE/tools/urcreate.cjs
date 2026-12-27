const {main,dir,run,q,order,history,body,go,snap,open,check}=require('./urkit.cjs'),fs=require('node:fs');
const cases=[
 ['U01',1000,240000,20,15,5],
 ['U02',1001,0,20,15,5],
 ['U03',1,50000000,1,1,1],
 ['U04',50000,10000,20,15,5],
 ['U05',500,10000,41,61,2],
 ['U06',500,10000,40,25,5],
 ['U07',0,0,20,15,5,'invalid'],
 ['U08',50001,0,20,15,5,'invalid'],
 ['U09',500,-125000,20,15,5,'invalid'],
 ['U10',500,50000001,20,15,5,'invalid'],
 ['U11',500,0,20,15,5,'phone'],
 ['U12',500,0,20,15,5,'tag'],
 ['U13',1501,0,20,15,5],
 ['U14',999,0,50,20,6],
 ['U15',500,0,200,200,200,'fee']
];
async function create(p,[id,w,c,l,b,h,kind]){
 await go(p,'/orders/create');
 const inp=p.locator('form input'),v=[['Kho Mẫu',0],['0900000000',1],['Điểm thử số 1',2],['Người Nhận Mẫu',3],[kind==='phone'?'12345':'0900000001',4],['Điểm nhận lô '+id,8],[w,9],[l,10],[b,11],[h,12],[c,13]];
 for(const [value,i] of v)await inp.nth(i).fill(String(value));
 const tag=run+'-'+id;
 await p.locator('form textarea').fill(kind==='tag'?'<script></script> '+tag:tag);
 await p.locator('form textarea').blur();
 const before=await body(p);
 const gotW=await inp.nth(9).inputValue(),gotC=await inp.nth(13).inputValue();
 const vol=l*b*h/5,fee=20000+Math.max(0,Math.ceil((Math.max(w,vol)-1000)/500))*5000;
 const mask=[inp.nth(1),inp.nth(4),p.locator('header'),p.locator('aside')];
 const events=['U01','U05','U06','U08','U09','U15'];
 if(events.includes(id))await snap(p,id+'-input',mask);
 const sub=p.locator('form button[type=submit]');
 const res=await Promise.all([p.waitForResponse(r=>r.request().method()==='POST'&&r.url().includes('/orders/create'),{timeout:13000}).catch(()=>null),sub.click()]);
 await p.waitForTimeout(430);
 const text=await body(p), code=text.match(/TRK-\d{8}-[A-Z0-9]{6}/)?.[0];
 const error=await p.locator('.text-rose-800').allTextContents();
 const row=code?await order(code):null,logs=code?await history(code):[];
 const sqlRecords=await q('SELECT count(*) n FROM orders WHERE notes LIKE $1',['%'+tag]);
 const real={nhap_g:gotW,nhap_COD:gotC,phieu:before.match(/Cước vận chuyển:\s*([\d.,]+)/i)?.[1],code:code||'–',g:row?.g,cod:row?.cod,fee:row?.fee,s:row?.s,logs:logs.map(r=>r.s),loi:error,soDon:+sqlRecords[0].n};
 const data=w+' g, '+l+'×'+b+'×'+h+' cm, COD '+c+(kind==='phone'?', SĐT 12345':kind==='tag'?', ghi chú có thẻ script trống':'');
 const shouldReject=!!kind,accepted=!!(code&&row&&logs.length===1&&logs[0].s==='AT_HUB'&&row.s==='AT_HUB'&&+row.g===w&&+row.cod===c&&+row.fee===fee&&+sqlRecords[0].n===1);
 const ok=shouldReject?(!code&&!+sqlRecords[0].n&&!!error.length):accepted;
 if(!ok||['U01','U02','U03','U04','U06','U10','U15'].includes(id))await snap(p,id+'-result',mask);
 check(id,kind==='fee'?'BR-03.01.03/04':kind?'AC-03.01.02':'AC-03.01.01','Nhân viên trạm','Phiếu mới, trạm Cầu Giấy. '+data,'Nhập vào POS, bỏ trống phí thủ công, bấm phát hành, đối chiếu đơn và log qua SQL chỉ đọc',shouldReject?(kind==='fee'?'Cước vượt 10 triệu, chặn hoặc báo lỗi':'Từ chối, có thông báo, không thêm đơn'):'Sinh TRK, 1 log AT_HUB, phí '+fee+' đ (quy đổi '+vol+' g)',real,ok,fs.readdirSync(dir).filter(x=>x.startsWith(id+'-')).join(' '));
 return code
}
main(async()=>{
 const p=await open('staff.cg');
 const codes={};
 for(const c of cases){codes[c[0]]=await create(p,c);fs.writeFileSync(dir+'/codes.json',JSON.stringify(codes,null,2))}
}).catch(e=>{console.error(e);process.exitCode=1})
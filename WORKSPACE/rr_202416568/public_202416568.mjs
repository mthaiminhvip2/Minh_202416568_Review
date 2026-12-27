import {FileBlob, SpreadsheetFile, Workbook} from '@oai/artifact-tool';
import {createHash} from 'node:crypto';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('..',import.meta.url)));
const tag=process.argv[2];
assert.match(tag,/^R\d+$/);
const folder='AUDIT/github-'+tag;
await fs.mkdir(folder);
const rrfile='IT3180 172880 – RR - 202416568.xlsx';
const source='../FINAL_OUTPUT/'+rrfile;
const hash=async f=>createHash('sha256').update(await fs.readFile(f)).digest('hex');
const load=async path=>JSON.parse((await fs.readFile('AUDIT/'+path+'.json','utf8')).replace(/^\uFEFF/,''));
const proof=await load('drive-Proof52'),payload=await load('RR_PENDING_SYNC_202416568'),receipt=await load('acceptance-R63');
assert.equal(await hash(source),receipt.output[rrfile].sha256);
assert.equal(await hash('AUDIT/RR_PENDING_SYNC_202416568.json'),'c8189fb86913def2cc7d31bfb3af5a603d9e1836bd68e82113dd77e23bd1e431');
const files=Object.values(proof.files);
assert.ok(files.length===76&&files.every(x=>x.same&&x.ok&&x.preview));
const manifest=proof.files['Evidence_Index/EVIDENCE_MANIFEST.md'].url;
const allowed=new Set([...files,...Object.entries(proof.dirs).filter(([k])=>k).map(([,v])=>v)].map(x=>x.url));
const gh=['https://github.com/love2206nm/IT3180_Project','https://github.com/DevVoid-echoi/group_8_software_engineering'];
const permit=u=>allowed.has(u)||gh.some(p=>u===p||u.startsWith(p+'/'));
const identity='SE_02 202416568 UR SE_15 DR SE_08';
const tabNames=['Định danh',...Object.keys(payload.sheets)];
const hyp=(url,label)=>'=HYPERLINK("'+url+'","'+label.replaceAll('"','""')+'")';
let w=await SpreadsheetFile.importXlsx(await FileBlob.load(source));
const sheet=i=>w.worksheets.getItemAt(i),cell=(i,a)=>sheet(i).getRange(a);
assert.deepEqual(w.worksheets.items.map(t=>t.name),tabNames);
assert.equal(cell(0,'A13').values[0][0],payload.identity);
assert.equal(cell(1,'B2').values[0][0],payload.identity);
// Keep only the single reviewer's redacted assignment on the identification sheet.
const data=w.toProto();
let redacted=0;
for(const row of data.sheets[0].rows)for(const x of row.cells){
 if(x.value!==undefined&&x.value!==null){
  assert.match(x.address,/^A[0-9]+$/);redacted++;
  x.value=x.address==='A13'?identity:undefined;
 }
}
assert.equal(redacted,158);
w=Workbook.load(data);
cell(1,'B2').values=[[identity]];
const removed=[],aliases=[];
for(const i of [3,6]){
 const content=payload.sheets[tabNames[i]];
 const role=i===3?'UR':'DR', letters=i===3?'FGHI':'FGHIJKLM';
 for(const [num,ch]of [...letters].entries()){
  const a=ch+'6';
  assert.equal(cell(i,a).values[0][0],content[a]);
  cell(i,a).values=[['TV '+String(num+1).padStart(2,'0')]];
  aliases.push([i,a]);
 }
 for(const [a,v]of Object.entries(content)){
  if(!v?.url||permit(v.url))continue;
  assert.equal(cell(i,a).formulas[0][0],hyp(v.url,v.label));
  const item=cell(i,a);
  item.clear({applyTo:'contents'});
  item.values=[[a==='J7'?'Bản công khai dùng mã TV 01–04 cho bốn cột đầu. Bảng đối chiếu trong báo cáo giữ số liệu theo thứ tự của tám thành viên.':v.label+' · Đã ẩn liên kết']];
  item.format.font.color='#39495A';item.format.font.underline='none';
  removed.push([i,a]);
 }
 cell(i,'A5').formulas=[[hyp(manifest,'Bản công khai · '+role+' · Mở danh mục minh chứng đã lọc. Giữ 49 dòng, kể cả dòng 35 để trống.')]];
}
assert.equal(removed.length,18);assert.equal(aliases.length,12);
// Public guide in B, outside the A:A assignment list.
const cover=sheet(0);
cover.showGridLines=false;
cell(0,'A1').format.columnWidth=43;
cell(0,'B1').format.columnWidth=86;
const bar=(r,txt)=>{
 const area=cell(0,'A'+r+':B'+r);area.merge();
 area.format.fill='#20385C'; area.format.font.color='#FFFFFF';area.format.font.bold=true;
 area.format.font.size=r===1?16:12;area.format.rowHeight=r===1?38:28;area.format.verticalAlignment='center';
 cell(0,'A'+r).values=[[txt]];
};
const pair=(r,label,txt,url)=>{
 const left=cell(0,'A'+r),right=cell(0,'B'+r);
 left.values=[[label]];left.format.fill='#E7F0F6';left.format.font.color='#164B5C';left.format.font.bold=true;
 if(url){assert.ok(permit(url));right.formulas=[[hyp(url,txt)]];right.format.font.underline='single';right.format.font.color='#185AA3'}
 else {right.values=[[txt]];right.format.font.color='#24364D'}
 const row=cell(0,'A'+r+':B'+r);row.format.verticalAlignment='center';row.format.wrapText=true;row.format.rowHeight=38;
};
bar(1,'SE_02   /   Review Record   ·   202416568');
pair(2,'Phạm vi công khai','Bản tham khảo đã ẩn tên, danh sách lớp và liên kết nội bộ. Bản nộp trên Google Sheets chưa được xác minh.');
pair(3,'Phiên bản','V1 chưa có căn cứ. V2 chưa xác định. Kết quả chỉ áp dụng cho các commit ghi trong báo cáo.');
bar(4,'Kiểm thử trên bản khảo sát');
pair(5,'UR   ·   SE_15','56 ca hợp lệ, 41 đạt và 15 không đạt. Có 8 phát hiện. Đạt 10/15 tiêu chí của 7 user story.');
pair(6,'DR   ·   SE_08','Sửa 2 lỗi L2 trên bản sao. Từ 11/14 lên 14/14 ca đạt. Thêm 4 ca hồi quy đạt. Bộ tự động đạt 262/262 trên mỗi bản.');
bar(7,'Minh chứng đã lọc');
pair(8,'Báo cáo UR','DeliveryHub · Kiểm thử và đối chiếu từng tiêu chí',proof.files['UR_SE_15/SE_15_User_Review_Report.md'].url);
pair(9,'Báo cáo DR','Cho & Nhận · Truy vết và kiểm thử trước, sau sửa',proof.files['DR_SE_08/SE_08_Developer_Review_Report.md'].url);
pair(10,'Danh mục','Xem ảnh, nhật ký, kết quả và bản vá',manifest);
pair(11,'Tra cứu mã lỗi','Cột G trong Review Record và Findings ghi đủ mã. Excel có thể để trống mã tự tính do công thức riêng của Google Sheets.');
bar(12,'Định danh đã rút gọn');
cell(0,'A13').values=[[identity]];cell(0,'A13').format.font.bold=true;
cell(0,'B13').values=[['Bộ môn Nhập môn CNPM   ·   IT3180   ·   172880   ·   27/12/2026']];
cell(0,'A13:B13').format.rowHeight=30;
cell(0,'A13:B13').format.fill='#E1F0EA';
cell(0,'A13:B13').format.verticalAlignment='center';
w.recalculate();
const outfile=folder+'/'+rrfile;
await (await SpreadsheetFile.exportXlsx(w)).save(outfile);
console.log('Exported public workbook. Removed 157 other roster entries, replaced',aliases.length,'names, removed',removed.length,'source links and replaced two template links.');
w=await SpreadsheetFile.importXlsx(await FileBlob.load(outfile));
assert.deepEqual(w.worksheets.items.map(t=>t.name),tabNames);
assert.equal(cell(0,'A13').values[0][0],identity);
const changed=new Set([...aliases,...removed].map(([i,a])=>i+'/'+a));
let verified=0;
for(let i=1;i<=6;i++){
 assert.equal(cell(i,'B2').values[0][0],identity);
 const vals=payload.sheets[tabNames[i]];
 for(const [a,v] of Object.entries(vals)){
  const r=cell(i,a),got=r.values[0][0];
  if(changed.has(i+'/'+a)||a==='B2')continue;
  if(v?.url){assert.ok(permit(v.url));assert.equal(r.formulas[0][0],hyp(v.url,v.label));assert.equal(got,v.label)}
  else if(v?.vn)assert.ok(Number(got)>46000&&Number(got)<47000);
  else if(v!==null)assert.equal(got,v,'Value mismatch at '+i+'/'+a);
  else assert.ok(!got);
  verified++;
 }
}
assert.equal(verified,918);
const p=await w.inspect({kind:'sheet',include:'id,name',maxChars:900});
await fs.writeFile(folder+'/sheets.ndjson',p.ndjson);
for(const [i,range] of [[0,'A1:B13'],[3,'F6:K9'],[6,'F6:O9']]){
 const rendered=await w.render({sheetName:tabNames[i],range,scale:1,format:'png',headers:false});
 await fs.writeFile(folder+'/proof-'+i+'.png',new Uint8Array(await rendered.arrayBuffer()));
}
const details={sha256:await hash(outfile),source:await hash(source),verified,removed,aliases,identity};
await fs.writeFile(folder+'/public-rr.json',JSON.stringify(details,null,2));
console.log('Reopened 7 tabs. Verified',verified,'unchanged entries. SHA-256',details.sha256);

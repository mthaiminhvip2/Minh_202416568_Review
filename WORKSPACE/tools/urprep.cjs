const {open,main,q,go,body}=require('./urkit.cjs');
main(async()=>{
 console.log(await q('select current_status,count(*) from orders group by current_status'));
 const p=await open('staff.cg');
 for(const url of ['/orders/create','/shipments/dispatch','/orders','/tracking']){
 await go(p,url);
 console.log(url,p.url(),(await body(p)).slice(-370).replace(/0[0-9]{9}/g,'[test]'));
 console.log(await p.locator('form input,form textarea,form button[type=submit],select').evaluateAll(els=>els.map((e,i)=>[i,e.type,e.placeholder,e.inputMode,e.options?.length])));
 }
}).catch(e=>{console.error(e);process.exitCode=1})
const {chromium}=require('../runtime/node_modules/playwright'),fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
(async()=>{
const browser=await chromium.launch({headless:true,channel:'chrome',args:['--mute-audio','--disable-background-networking']});
try{
 for(const file of process.argv.slice(2)){
  if(!/^(15-0-N51|demo08-[0-3])\.mp4$/.test(file)||!fs.existsSync('sources/'+file))continue;
  const p=await browser.newPage({viewport:{width:1200,height:930}});
  try{
   const url=pathToFileURL(path.resolve('sources/'+file)).href;
   await p.route('**/*',r=>r.request().url()===url?r.continue():r.abort());
   await p.goto(url,{waitUntil:'domcontentloaded'});
   await p.waitForFunction(()=>document.querySelector('video')?.readyState>=1,{},{timeout:25000});
   const meta=await p.evaluate(async ()=>{
    const v=document.querySelector('video');v.pause();v.muted=true;
    const W=400,H=225,c=document.createElement('canvas');c.width=W*3;c.height=(H+28)*4;let t=c.getContext('2d'),dur=v.duration,times=[];
    t.fillStyle='#FFFFFF';t.fillRect(0,0,c.width,c.height);
    for(let i=0;i<12;i++){
     const s=Math.min(dur-.1,(i+.42)*dur/12);
     const ready=new Promise((resolve,reject)=>{const id=setTimeout(()=>reject(Error('seek')),15000);v.addEventListener('seeked',()=>{clearTimeout(id);resolve()},{once:true})});
     v.currentTime=s;await ready;const x=W*(i%3),y=(H+28)*Math.floor(i/3);
     t.drawImage(v,x,y,W,H);
     times.push(Number(s.toFixed(1)));t.fillStyle='#172a40';t.font='bold 16px Arial';t.fillText('#'+(i+1)+'     '+s.toFixed(1)+' s',x+8,y+H+19);
    }
    const info={dur,w:v.videoWidth,h:v.videoHeight,times};
    document.body.style='margin:0';document.body.replaceChildren(c);return info;
   });
   const out='AUDIT/'+file.replace('.mp4','-frames');
   await p.locator('canvas').screenshot({path:out+'.png',timeout:15000});
   fs.writeFileSync(out+'.json',JSON.stringify(meta));
   console.log(file,JSON.stringify(meta));
  }catch(e){console.log(file,e.message.slice(0,160))}finally{await p.close()}
 }
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
// Short videos for the CDC question pack: canvas animations recorded in Chromium as WebM.
// Usage: node media_video.js <outDir> [key ...]
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
const SCENES=String.raw`
const W=640,H=360,INK='#1B2A4A',MUTE='#6B7894',RED='#D63B3B',BLUE='#3D6DF2',GREEN='#2E9D4F';
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
function bg(c,col='#fff'){c.fillStyle=col;c.fillRect(0,0,W,H)}
function label(c,s,x,y,size=26,col=INK,align='center',weight='700'){c.font=weight+' '+size+'px Arial, Helvetica, sans-serif';c.fillStyle=col;c.textAlign=align;c.textBaseline='middle';c.fillText(s,x,y)}
const S={
 clock:{dur:7,draw(c,t){ // hands sweep and stop at 3:30
   bg(c); const cx=320,cy=180,r=150; const m=ease(t/5.5)*(3*60+30-0)+0; // minutes from 12:00
   c.fillStyle='#F4F6FB';c.strokeStyle=INK;c.lineWidth=8;c.beginPath();c.arc(cx,cy,r,0,7);c.fill();c.stroke();
   for(let i=1;i<=12;i++){const a=i*Math.PI/6-Math.PI/2;label(c,String(i),cx+Math.cos(a)*(r-30),cy+Math.sin(a)*(r-30),28)}
   const ha=((m/60)%12)*Math.PI/6-Math.PI/2, ma=(m%60)*Math.PI/30-Math.PI/2;
   c.lineCap='round';c.strokeStyle=INK;c.lineWidth=12;c.beginPath();c.moveTo(cx,cy);c.lineTo(cx+Math.cos(ha)*75,cy+Math.sin(ha)*75);c.stroke();
   c.strokeStyle=RED;c.lineWidth=7;c.beginPath();c.moveTo(cx,cy);c.lineTo(cx+Math.cos(ma)*120,cy+Math.sin(ma)*120);c.stroke();
   c.fillStyle=INK;c.beginPath();c.arc(cx,cy,10,0,7);c.fill()}},
 bargraph:{dur:7,draw(c,t){
   bg(c); const months=['Baisakh','Jestha','Asar','Shrawan','Bhadra','Asoj'], mm=[60,150,330,420,300,140];
   label(c,'Rainfall (mm)',320,30,22,MUTE,'center','400'); c.strokeStyle=INK;c.lineWidth=3;c.beginPath();c.moveTo(50,310);c.lineTo(600,310);c.stroke();
   months.forEach((n,i)=>{const k=ease((t-0.4-i*0.7)/1.2), h=mm[i]*0.6*k, x=70+i*90;
     c.fillStyle=BLUE;c.fillRect(x,310-h,60,h); label(c,n,x+30,334,17)});}},
 moon:{dur:9,draw(c,t){ // from one full moon to the next
   bg(c,'#0E1630'); const days=Math.min(29.5,t/8*29.5), p=(days/29.5+0.5)%1; const cx=320,cy=165,r=100, lit='#F3EBC8', dark='#2A3558';
   c.fillStyle=dark;c.beginPath();c.arc(cx,cy,r,0,7);c.fill();
   const waxing=p<0.5; c.fillStyle=lit;c.beginPath();c.arc(cx,cy,r,-Math.PI/2,Math.PI/2,!waxing);c.fill();
   const rx=Math.abs(Math.cos(2*Math.PI*p))*r, gib=p>0.25&&p<0.75; c.fillStyle=gib?lit:dark;c.beginPath();c.ellipse(cx,cy,rx,r,0,0,7);c.fill();
   label(c,'Day '+(days>=29.5?'29.5':Math.floor(days)),320,320,30,'#fff')}},
 rotation:{dur:8,draw(c,t){
   bg(c,'#0E1630'); // sun on the left, earth spinning on the right
   c.fillStyle='#FDB813';c.beginPath();c.arc(-40,180,140,0,7);c.fill();
   const cx=420,cy=180,r=110,rot=t*0.9;
   c.save();c.beginPath();c.arc(cx,cy,r,0,7);c.clip();c.fillStyle='#2C74D6';c.fillRect(cx-r,cy-r,2*r,2*r);
   c.fillStyle='#4CAF50';for(let i=0;i<4;i++){const x=cx-r+(((i*90+rot*100)%(4*90))-60);c.beginPath();c.ellipse(x,cy-20+(i%2)*40,32,48,0.4,0,7);c.fill()}
   c.fillStyle='rgba(0,0,20,.65)';c.fillRect(cx,cy-r,r,2*r);c.restore();
   c.strokeStyle='#fff';c.lineWidth=3;c.setLineDash([6,6]);c.beginPath();c.moveTo(cx,cy-r-30);c.lineTo(cx,cy+r+30);c.stroke();c.setLineDash([]);
   c.beginPath();c.ellipse(cx,cy-r-14,40,10,0,Math.PI*0.1,Math.PI*1.1);c.stroke();
   label(c,'Earth',cx,345,24,'#fff')}},
 rivers:{dur:8,draw(c,t){
   bg(c,'#F4F6FB'); c.fillStyle='#E9DFC9';c.beginPath();c.moveTo(40,120);c.lineTo(600,210);c.lineTo(600,290);c.lineTo(40,230);c.closePath();c.fill();
   label(c,'West',60,90,20,MUTE,'left','400');label(c,'East',580,90,20,MUTE,'right','400');
   const R=[[150,'?',0.5],[330,'Gandaki',2.5],[520,'Koshi',4.5]];
   R.forEach(([x,n,s])=>{const k=ease((t-s)/1.6); if(k<=0)return; c.strokeStyle=BLUE;c.lineWidth=7;c.lineCap='round';
     c.beginPath();const y0=x*0.16+60,y1=y0+200*k;c.moveTo(x,y0);for(let y=y0;y<=y1;y+=4)c.lineTo(x+Math.sin(y/22)*14,y);c.stroke();
     if(k>0.9)label(c,n,x-(n==='Koshi'?30:0),y0-(n==='Koshi'?34:22),n==='?'?40:24,n==='?'?RED:INK)})}},
 adjectives:{dur:9,draw(c,t){
   bg(c); const words=[['The',0],['tall',1],['boy',0],['has',0],['a',0],['red',1],['bag',0],['and',0],['two',1],['old',1],['books.',0]];
   c.font='700 34px Arial, Helvetica, sans-serif'; let x=40,y=150; const hi=Math.floor((t-1)/1.5);
   let n=0; words.forEach(([w,adj])=>{const ww=c.measureText(w+' ').width; if(x+ww>610){x=40;y+=70}
     if(adj){const on=n<=hi;n++; if(on){c.fillStyle='#FFE27A';c.fillRect(x-6,y-26,c.measureText(w).width+12,52)}}
     label(c,w,x,y,34,INK,'left'); x+=ww});}},
 rotate:{dur:9,draw(c,t){ // six players move one position clockwise, twice
   bg(c,'#F2A65A'); c.strokeStyle='#fff';c.lineWidth=6;c.strokeRect(120,40,400,280); c.strokeStyle=INK;c.lineWidth=10;c.beginPath();c.moveTo(120,40);c.lineTo(520,40);c.stroke();
   label(c,'NET',320,22,18,'#fff');
   const P=[[440,250],[440,110],[320,110],[200,110],[200,250],[320,250]]; // positions 1..6, clockwise when seen from above
   const step=Math.min(2,Math.max(0,(t-1)/3)); const base=Math.floor(step), f=ease(step-base);
   for(let i=0;i<6;i++){const a=P[(i+base)%6], b=P[(i+base+1)%6]; // move toward next position (1->6->5..)
     const from=P[(i+6-base)%6], to=P[(i+6-base-1+6)%6]; const x=from[0]+(to[0]-from[0])*f, y=from[1]+(to[1]-from[1])*f;
     c.fillStyle=BLUE;c.beginPath();c.arc(x,y,26,0,7);c.fill();c.strokeStyle='#fff';c.lineWidth=4;c.stroke();label(c,String(i+1),x,y+1,24,'#fff')}}},
 network:{dur:8,draw(c,t){
   bg(c); const pc=(x)=>{c.fillStyle=INK;c.fillRect(x-60,120,120,80);c.fillStyle='#8EB8F2';c.fillRect(x-50,130,100,60);c.fillStyle='#5A6B8C';c.fillRect(x-12,200,24,20);c.fillRect(x-40,218,80,10)};
   pc(100);pc(540); c.strokeStyle=MUTE;c.lineWidth=5;c.beginPath();c.moveTo(160,170);c.lineTo(270,170);c.moveTo(370,170);c.lineTo(480,170);c.stroke();
   c.fillStyle='#12A39A';c.fillRect(270,145,100,50);[290,310,330,350].forEach(x=>{c.fillStyle=(Math.floor(t*4)+x/20)%2<1?'#7CFFB2':'#0B6B63';c.beginPath();c.arc(x,183,4,0,7);c.fill()});
   c.strokeStyle='#12A39A';c.lineWidth=4;c.beginPath();c.moveTo(290,145);c.lineTo(280,115);c.moveTo(350,145);c.lineTo(360,115);c.stroke();
   label(c,'?',320,90,34,RED);
   for(let k=0;k<3;k++){const p=((t*0.45+k/3)%1), x=p<.5?160+p*2*110:370+(p-.5)*2*110, y=170; if(p>.48&&p<.52)continue;
     c.fillStyle=['#E0761C','#C2417A','#2E9D4F'][k];c.fillRect(x-12,y-9,24,18)}
   label(c,'Computer A',100,265,20,MUTE,'center','400');label(c,'Computer B',540,265,20,MUTE,'center','400')}},
 locallevels:{dur:9,draw(c,t){
   bg(c); const rows=[['Metropolitan cities',6],['Sub-metropolitan cities',11],['Municipalities',276],['Rural municipalities',460]];
   let total=0; rows.forEach(([n,v],i)=>{const k=ease((t-0.5-i*1.4)/1.0); if(k<=0)return; const shown=Math.round(v*k); total+=shown;
     label(c,n,70,60+i*52,26,INK,'left','400'); label(c,String(shown),570,60+i*52,30,BLUE,'right')});
   c.strokeStyle=INK;c.lineWidth=3;c.beginPath();c.moveTo(70,268);c.lineTo(570,268);c.stroke();
   label(c,'Total',70,310,30,INK,'left'); label(c,t>6.6?'?':'…',570,310,40,RED,'right')}}
};
window.S=S;
async function record(key){
  const sc=S[key], cv=document.createElement('canvas'); cv.width=W; cv.height=H; document.body.append(cv);
  const c=cv.getContext('2d'); sc.draw(c,0);
  const stream=cv.captureStream(30), rec=new MediaRecorder(stream,{mimeType:'video/webm;codecs=vp9',videoBitsPerSecond:350000}), parts=[];
  rec.ondataavailable=e=>parts.push(e.data);
  const done=new Promise(r=>rec.onstop=r); rec.start(250);
  const t0=performance.now();
  await new Promise(res=>{function f(){const t=(performance.now()-t0)/1000; sc.draw(c,Math.min(t,sc.dur)); if(t<sc.dur+0.3)requestAnimationFrame(f);else res()} f()});
  rec.stop(); await done; cv.remove();
  const buf=await new Blob(parts,{type:'video/webm'}).arrayBuffer(); let s=''; const u=new Uint8Array(buf);
  for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));
  return btoa(s);
}
window.record=record;
window.still=(key,t)=>{const cv=document.createElement('canvas');cv.width=W;cv.height=H;S[key].draw(cv.getContext('2d'),t);return cv.toDataURL()};
`;
(async()=>{
  const out=process.argv[2]; fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(); const p=await b.newPage();
  await p.setContent('<body style="margin:0"></body>'); await p.addScriptTag({content:SCENES});
  const keys=process.argv.slice(3).length?process.argv.slice(3):await p.evaluate(()=>Object.keys(S));
  for(const k of keys){
    const b64=await p.evaluate(k=>record(k),k); fs.writeFileSync(path.join(out,k+'.webm'),Buffer.from(b64,'base64'));
    for(const t of [1,4,99]){const d=await p.evaluate(([k,t])=>still(k,Math.min(t,S[k].dur)),[k,t]);fs.writeFileSync(path.join(out,`${k}-${t}.png`),Buffer.from(d.split(',')[1],'base64'))}
    console.log(k,fs.statSync(path.join(out,k+'.webm')).size);
  }
  await b.close();
})();

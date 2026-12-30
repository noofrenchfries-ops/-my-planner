const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const mode=process.argv[2];
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.existsSync(f)?r.end(fs.readFileSync(f)):(r.statusCode=404,r.end())}).listen(0);
const u=`http://127.0.0.1:${srv.address().port}/index.html`,b=await chromium.launch();const T=JSON.parse(fs.readFileSync(__dirname+'/timing.json'));
const mk=async s=>{const p=await b.newPage({viewport:{width:576,height:1024},deviceScaleFactor:s});p.on('pageerror',e=>console.log(e.message));await p.setContent('');await p.goto(u);const ev=await p.evaluate(()=>init());fs.writeFileSync(__dirname+'/ev.json',JSON.stringify(ev));return p};
if(mode=='test'){const p=await mk(1);let n=0;for(const t of process.argv.slice(3)){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:`t_${String(n++).padStart(2,'0')}.png`})}}
else{fs.rmSync('fr',{recursive:true,force:true});fs.mkdirSync('fr');const N=Math.round(T.TOTAL*30);let i=0;await Promise.all([1,2,3,4].map(async()=>{const p=await mk(1.875);while(i<N){const k=i++;await p.evaluate(t=>draw(t),k/30);await p.screenshot({path:`fr/${String(k).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}))}
await b.close();srv.close()})()

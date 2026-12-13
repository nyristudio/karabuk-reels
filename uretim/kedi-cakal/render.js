const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
 const srv=spawn('python3',['-m','http.server',process.argv[8]||'8765','--bind','127.0.0.1'],{cwd:__dirname,stdio:'ignore'});
 await new Promise(r=>setTimeout(r,800));
 const words=JSON.parse(fs.readFileSync(__dirname+'/words.json'));
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
 await p.goto('http://127.0.0.1:'+(process.argv[8]||'8765')+'/scene.html');await p.waitForFunction('window.ready===true',{timeout:60000});await p.evaluate(w=>window.setup(w),words);
 const mode=process.argv[2];
 if(mode==='test'){for(const t of process.argv.slice(3).map(Number)){const t0=Date.now();const u=await p.evaluate(t=>window.frame(t),t);fs.writeFileSync(`${__dirname}/test_${t}.jpg`,Buffer.from(u.split(',')[1],'base64'));console.log(t,Date.now()-t0,'ms')}}
 else{const dur=parseFloat(process.argv[3]);const N=Math.ceil(dur*30);const i0=parseInt(process.argv[4]||'0'),i1=Math.min(N,parseInt(process.argv[5]||N)),step=parseInt(process.argv[6]||'1');
  for(let i=i0;i<i1;i+=step){const f=`${__dirname}/frames/f${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f))continue;const u=await p.evaluate(t=>window.frame(t),i/30);fs.writeFileSync(f+'.tmp',Buffer.from(u.split(',')[1],'base64'));fs.renameSync(f+'.tmp',f)}
  fs.appendFileSync(__dirname+'/render.log','DONE '+i0+'\n')}
 await b.close();srv.kill();
})();

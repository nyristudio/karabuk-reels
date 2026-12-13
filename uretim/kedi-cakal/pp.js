const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const srv=spawn('python3',['-m','http.server','8767','--bind','127.0.0.1'],{cwd:__dirname,stdio:'ignore'});await new Promise(r=>setTimeout(r,800));
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://127.0.0.1:8767/scene.html');await p.waitForFunction('window.ready===true');await p.evaluate(w=>window.setup(w),JSON.parse(fs.readFileSync(__dirname+'/words.json')));
const u=await p.evaluate(()=>window.pp());fs.writeFileSync(__dirname+'/pp_raw.png',Buffer.from(u.split(',')[1],'base64'));await b.close();srv.kill()})();

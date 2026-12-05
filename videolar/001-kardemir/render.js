const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
 const d=JSON.parse(fs.readFileSync('data.json'));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('console',m=>console.log('PAGE',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://'+process.cwd()+'/scene.html');await p.evaluate(d=>window.setup(d),d);
 const mode=process.argv[2];
 if(mode==='test'){ for(const t of process.argv.slice(3).map(Number)){const u=await p.evaluate(t=>window.frame(t),t);fs.writeFileSync(`test_${t}.jpg`,Buffer.from(u.split(',')[1],'base64'))} }
 else{
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','video_tmp.mp4'],{stdio:['pipe','inherit','inherit']});
  const N=Math.ceil(d.total*30);
  for(let i=0;i<N;i++){const u=await p.evaluate(t=>window.frame(t),i/30);if(!ff.stdin.write(Buffer.from(u.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(i,N)}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));
 }
 await b.close();
})();

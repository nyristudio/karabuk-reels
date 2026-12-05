const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
 const dir=process.argv[2], mode=process.argv[3];
 const d=JSON.parse(fs.readFileSync(dir+'/data.json'));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file:///home/claude/kb/engine.html');await p.evaluate(d=>window.setup(d),d);
 if(mode==='test'){ for(const t of process.argv.slice(4).map(Number)){const u=await p.evaluate(t=>window.frame(t),t);fs.writeFileSync(`${dir}/test_${t}.jpg`,Buffer.from(u.split(',')[1],'base64'))} }
 else{
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',dir+'/video_tmp.mp4'],{stdio:['pipe','inherit','inherit']});
  const N=Math.ceil(d.total*30);
  for(let i=0;i<N;i++){const u=await p.evaluate(t=>window.frame(t),i/30);if(!ff.stdin.write(Buffer.from(u.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));
 }
 await b.close();
})();

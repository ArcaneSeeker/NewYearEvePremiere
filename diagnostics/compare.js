const panel=document.createElement('aside')
panel.style='position:absolute;z-index:6;left:0;top:0;background:#001918df;padding:8px;color:white;font:13px monospace;max-height:47vh;overflow:auto;max-width:100%'
panel.innerHTML='<button>Run PYVER</button> <span></span><pre>run test  FPS gap(ms) drops wait seek errors hold(ms)</pre>'
document.body.append(panel)
const output=panel.querySelector('pre'),label=panel.querySelector('span')
let samples=[],events=[],watch=false,drop=0,held=0,prevTime=0
const baseline=new Map()
for(const v of [vid,spare]){
 const frame=(t,m)=>{
  if(watch&&vid===v)samples.push(performance.now())
  v.requestVideoFrameCallback(frame)
 }
 v.requestVideoFrameCallback(frame)
 for(const name of ['waiting','seeking','error'])v.addEventListener(name,()=>{
  if(watch&&(v===vid||name==='error'))events.push(name)
 })
}
function measureFrame(t){
 if(watch){
   if(vid.paused)held+=Math.min(100,t-prevTime)
   prevTime=t
   for(const v of [vid,spare]){
    const q=v.getVideoPlaybackQuality().droppedVideoFrames
    const old=baseline.get(v)
    if(v===vid&&old&&old.src===v.currentSrc)drop+=Math.max(0,q-old.q)
    baseline.set(v,{q,src:v.currentSrc})
   }
 }
 requestAnimationFrame(measureFrame)
}
requestAnimationFrame(measureFrame)
const at=i=>lengthOf(first.slice(0,i))
const cases=[['loop',at(1)+374*1001/30000],['same',at(4)],['Ella',at(2)],['Dean',at(1)],['bell',at(19)],['ABBA',at(20)],['back',total],['skip',total+at(19)]]
const until=ms=>new Promise(r=>setTimeout(r,Math.max(0,ms-performance.now())))
panel.querySelector('button').onclick=async function(){
 this.disabled=true
 if(!active)await $('#play').onclick()
 for(let n=1;n<=2;n++)for(const [name,point] of cases){
  label.textContent=n+' / 2 '+name
  const mark=performance.now()+3000
  setTarget(now()+3+lead-point)
  await until(mark-1000)
  samples=[];events=[];drop=held=0;baseline.clear();prevTime=performance.now();watch=true
  await until(mark+2000)
  watch=false
  const gap=Math.round(Math.max(0,...samples.slice(1).map((t,i)=>t-samples[i])))
  const counts=['waiting','seeking','error'].map(k=>events.filter(e=>e===k).length)
  output.textContent+='\n'+[n,name.padEnd(5),(samples.length/3).toFixed(1),gap,drop,...counts,Math.round(held)].join(' ')
  panel.scrollTop=panel.scrollHeight
 }
 if(active)$('#play').click()
 $('#reset').click()
 label.textContent='Done PYVER'
 this.disabled=false
}

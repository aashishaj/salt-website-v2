(()=>{
const reduce=matchMedia('(prefers-reduced-motion: reduce)'),one=s=>document.querySelector(s);
reduce.addEventListener('change',()=>location.reload());
if(reduce.matches)return;
let reveal=new IntersectionObserver(items=>items.forEach(({target,isIntersecting})=>{
if(!isIntersecting)return;
target.animate([{opacity:.15,transform:'translateY(22px)'},{opacity:1,transform:'none'}],{duration:760,easing:'cubic-bezier(.2,.7,.2,1)'});
reveal.unobserve(target)
}),{rootMargin:'0px 0px 1% 0px'});
document.querySelectorAll('main section,.intro,main .plate,.reading,.entry,.blue .wrap').forEach(e=>reveal.observe(e));
const ink=new IntersectionObserver(frames=>frames.forEach(({target,isIntersecting})=>{
 if(!isIntersecting)return;
 ink.unobserve(target);
 const etch=()=>target.animate([
 {clipPath:'inset(12% 8% 6% 8% round 50%)',opacity:.22},
 {clipPath:'inset(0% 0% 0% 0% round 0%)',opacity:1}
 ],{duration:1150,easing:'cubic-bezier(.17,.72,.15,1)'});
 if(target.complete)etch();else target.addEventListener('load',etch,{once:true})
}),{threshold:.06});
document.querySelectorAll('main img[src^="/etch/"]').forEach(img=>ink.observe(img));
const seq=one('.sequence');if(!seq)return;
const stage=one('.stage'),marsh=one('.marsh'),flight=one('.flight'),title=one('.opening'),story=one('.origin'),cv=one('canvas'),ctx=cv.getContext('2d');
let progress=0,visible=true,raf=0,last=0,w,h;
function smooth(x,a,b){let t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)}
function render(){
let p=progress,first=smooth(p,0,.27),lift=smooth(p,.08,.48),land=smooth(p,.56,.98);
title.style.opacity=1-first;title.style.transform='translate(-50%,'+(-50-first*40)+'%)';title.inert=p>.34;
marsh.style.opacity=1-lift;marsh.style.transform='scale('+(1+lift*.15)+')';
flight.style.opacity=lift*(1-land);flight.style.transform='translate3d('+(32-64*p)+'%,'+(10-20*p)+'%,0) scale('+(1.12+.22*Math.abs(.5-p))+')';
story.style.opacity=land;story.style.transform='translateY('+(1-land)*9+'%)';story.style.pointerEvents=p>.76?'auto':'none';story.inert=p<.76;
}
let target=0,velocity=0,previous=0;
function followScroll(seconds){
  // Critically damped motion keeps the speed continuous through reversals.
  // Limit the pull of a large flick without changing its destination.
  const rate=30,lead=.12;
  while(seconds>0){
    const dt=Math.min(seconds,1/120);
    const gap=Math.max(-lead,Math.min(lead,target-progress));
    const decay=Math.exp(-rate*dt);
    const delta=(velocity-rate*gap)*dt;
    progress+=gap*(1-decay)+delta*decay;
    velocity=(velocity-rate*delta)*decay;
    seconds-=dt
  }
  if(Math.abs(target-progress)<.0001&&Math.abs(velocity)<.003){
    progress=target;velocity=0
  }
}
function wave(t){
raf=0;if(!visible)return;
const moving=progress!==target||velocity!==0;
if(moving){
  // A stalled frame should not fast-forward the scene.
  followScroll(Math.min(.025,(t-previous)/1000));
  render()
}
previous=t;
// Keep all 26 lines in sync with the bird. Throttle only the idle ripples.
if(moving||t-last>32){last=t;ctx.clearRect(0,0,w,h);
let p=progress,peak=Math.sin(p*Math.PI),y=h*(.977-.34*peak);
ctx.lineWidth=.65;ctx.strokeStyle='rgba(30,94,243,'+(.38*(1-smooth(p,.63,.94)))+')';
for(let i=0;i<26;i++){
ctx.beginPath();for(let j=0;j<=180;j++){
let x=j/180,u=i/26,v=x*16+t*.00048+u*1.85;
ctx.lineTo(w*x,y+h*(.017+.043*peak)*Math.sin(v)+h*(.022+.07*peak)*Math.cos(x*11-t*.00034-u*2)+u*h*.025)
}ctx.stroke()}
}
if(progress!==target||velocity||progress<.95)raf=requestAnimationFrame(wave)
}
function update(){
let b=seq.getBoundingClientRect();visible=b.bottom>0&&b.top<innerHeight;
target=Math.max(0,Math.min(1,(parseFloat(getComputedStyle(stage).top)-b.top)/(seq.offsetHeight-stage.offsetHeight)));
if(!visible){
  if(progress!==target){progress=target;render();ctx.clearRect(0,0,w,h)}
  velocity=0;return
}
if(!raf){previous=performance.now();raf=requestAnimationFrame(wave)}
}
function size(){
  const d=Math.min(devicePixelRatio,2),width=stage.clientWidth,height=stage.clientHeight;
  if(w!==width||h!==height||cv.width!==Math.floor(width*d)){
    w=width;h=height;cv.width=w*d;cv.height=h*d;ctx.scale(d,d);last=-Infinity
  }
  update()
}
size();progress=target;render();
addEventListener('resize',size);addEventListener('scroll',update,{passive:true});
})();

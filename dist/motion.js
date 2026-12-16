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
function wave(t){
raf=0;if(!visible)return;
progress+=(target-progress)*.19;if(Math.abs(progress-target)<.0005)progress=target;
render();
if(t-last>32){last=t;ctx.clearRect(0,0,w,h);
let p=progress,peak=Math.sin(p*Math.PI),y=h*(.977-.34*peak);
ctx.lineWidth=.65;ctx.strokeStyle='rgba(30,94,243,'+(.38*(1-smooth(p,.63,.94)))+')';
for(let i=0;i<26;i++){
ctx.beginPath();for(let j=0;j<=180;j++){
let x=j/180,u=i/26,v=x*16+t*.00048+u*1.85;
ctx.lineTo(w*x,y+h*(.017+.043*peak)*Math.sin(v)+h*(.022+.07*peak)*Math.cos(x*11-t*.00034-u*2)+u*h*.025)
}ctx.stroke()}
}
if(progress!==target||progress<.95)raf=requestAnimationFrame(wave)
}
let target=0;
function update(){
let b=seq.getBoundingClientRect();visible=b.bottom>0&&b.top<innerHeight;
target=Math.max(0,Math.min(1,(parseFloat(getComputedStyle(stage).top)-b.top)/(seq.offsetHeight-stage.offsetHeight)));
if(!visible||Math.abs(target-progress)>.55){progress=target;render()}
if(visible&&!raf)raf=requestAnimationFrame(wave)
}
function size(){let d=Math.min(devicePixelRatio,2);w=stage.clientWidth;h=stage.clientHeight;cv.width=w*d;cv.height=h*d;ctx.scale(d,d);update()}
size();addEventListener('resize',size);addEventListener('scroll',update,{passive:true});
})();

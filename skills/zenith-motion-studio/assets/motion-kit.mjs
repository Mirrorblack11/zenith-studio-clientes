// Canvas 2D. All time arguments are seconds and angles are degrees.
// Camera adapted from Bang Tutorial's Bang Motion journalism rig (MIT).
export function motion(c,{width=540,height=960,fonts={},red='#ef392b',white='#fffef4'}={}){
const pi=Math.PI,{sin,cos,min,max}=Math
const clamp=x=>max(0,min(1,x))
let t=0
const p=(at,d=.3)=>clamp((t-at)/d), ease=(at,d=.35)=>1-(1-p(at,d))**4
const sm=(at,d=.3)=>{let x=p(at,d);return x*x*(3-2*x)}
const pop=(at,d=.32,w=1.1)=>{const v=p(at,d)-1;return 1+(w+1)*v**3+w*v*v}
const rad=a=>a*pi/180,hash=n=>{const v=sin(113.153*n+.7)*48271.317;return v-Math.floor(v)}
function group(x,y,a,s,f,alpha=1){
 if(s<=0||alpha<=0)return
 c.save();c.globalAlpha*=min(1,alpha);c.translate(x,y);if(a)c.rotate(rad(a));if(s!==1)c.scale(s,s);try{f()}finally{c.restore()}
}
function rect(x,y,w,h,color,r=0){
 c.fillStyle=color
 if(!r)c.fillRect(x,y,w,h)
 else{c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
}
function disc(x,y,r,color){if(r<=0)return;c.fillStyle=color;c.beginPath();c.arc(x,y,r,0,2*pi);c.fill()}
function stroke(col,w){
 c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.strokeStyle=col;c.stroke()
}
function path(pts,col,w=1,closed=false){
 c.beginPath()
 for(const [x,y] of pts)c.lineTo(x,y)
 if(closed){c.closePath();c.fillStyle=col;c.fill()}else stroke(col,w)
}
const line=(x,y,a,b,col,w)=>path([[x,y],[a,b]],col,w)
function words(s,x,y,h,col,font='Poster',width=450,align='center',sx=1){
 if(!s||h<=0)return
 c.save()
 c.font=h+'px '+(fonts[font]||'sans-serif')
 const m=c.measureText(s)
 const size=min(width/max(m.width,1),sx)
 c.translate(x,y);c.scale(size,1)
 c.textBaseline='alphabetic';c.textAlign=align;c.fillStyle=col
 c.fillText(s,0,(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2)
 c.restore()
}
function tear(x,y,w,h,color,seed=42,jag=4){
 const pts=[]
 for(let n=0;n<=w;n+=3) pts.push([x+n,y+jag*(hash(seed+n)-.5+.43*sin(n*.112)+.35*sin(n*.023))])
 for(let n=w;n>=0;n-=3) pts.push([x+n,y+h+jag*(hash(seed+153+n)-.5+.49*sin(n*.15)+.34*sin(n*.026))])
 path(pts,color,1,true)
}
function strip(x,y,a,w,h,color,seed=0,jag=4){
 group(x,y,a,1,()=>tear(-w/2,-h/2,w,h,color,seed,jag))
}
function burst(x,y,s,col,n=17,r=.79,a=0){
 group(x,y,a,1,()=>path(Array.from({length:n*2},(_,i)=>[s*cos(pi*i/n)*(i%2?r:1),s*sin(pi*i/n)*(i%2?r:1)]),col,1,true))
}
function barcode(x,y,w,h,col,seed=23){
 for(let i=0;i<w-2;){
 const n=Math.ceil(hash(i+seed)*4)
 rect(x+i,y,n,h,col);i+=n+1+Math.round(hash(i+seed+4)*2)
 }
}
function marker(x,y,a,w,h,col,prog=1,sz=4){
 group(x,y,a,1,()=>{
 const pts=[]
 for(let i=0;i<138*prog;i++){
 const b=pi*.017*i-.36
 pts.push([w*(1-i*.00052)*cos(b)+.5*sin(17*b),h*sin(b)-.065*i+.54*sin(b*5)])
 }
 if(pts.length>1)path(pts,col,sz)
 })
}
function underline(x,y,w,col,k){
 if(k<=0)return
 const pts=[]
 for(let i=0;i<=100*k;i++)pts.push([x+w*i/100,y+sin(i*.36)*.7-8*sin(pi*i/104)])
 path(pts,col,5)
}
function check(x,y,w,col,progress=1){
 if(progress>0)line(x-w*.42,y,x-w*.42+w*.28*min(1,progress*3),y+w*.26*min(1,progress*3),col,w*.126)
 if(progress>1/3)line(x-w*.14,y+w*.26,x-w*.14+w*.56*(progress-1/3)*1.5,y+w*.26-w*.58*(progress-1/3)*1.5,col,w*.126)
}
function stamp(x,y,w,angle,label,at,bg=red,fg=white){
 if(t<at)return
 const u=ease(at,.16)
 group(x,y,angle+11*(1-u),1+1.3*(1-u),()=>{
 const h=w*.265
 rect(-w/2+3,-h/2+4,w,h,'#18132055')
 tear(-w/2,-h/2,w,h,bg,33,2.8)
 rect(-w/2+5,-h/2+5,w-10,h-10,fg)
 rect(-w/2+6.7,-h/2+6.7,w-13.4,h-13.4,bg)
 words(label,0,0,h*.73,fg,'Heavy',w-28)
 for(let i=0;i<145;i++)rect(hash(i+5)*(w-6)-w/2+3,hash(i*7)*(h-4)-h/2+2,hash(21+i)*3,1,bg)
 },min(1,u*3))
}

function frame(seconds,draw,cam={}){
 if(!Number.isFinite(seconds)||seconds<0)throw Error('Invalid frame time')
 t=seconds
 const {x=width/2,y=height/2,z=1,r=0}=cam
 c.save()
 try {
  c.setTransform(c.canvas.width/width,0,0,c.canvas.height/height,0,0)
  c.clearRect(0,0,width,height)
  group(width/2,height/2,r,z,()=>{c.translate(-x,-y);draw(t)})
 } finally {c.restore()}
}
return {frame,p,ease,sm,pop,group,rect,disc,path,line,words,tear,strip,burst,barcode,marker,underline,check,stamp}
}


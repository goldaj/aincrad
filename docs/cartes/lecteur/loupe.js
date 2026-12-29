"use strict";
/* Manipulation d'une planche vectorielle. Le zoom conserve le point sous le curseur
   ou le centre des deux contacts, indépendamment de la caméra de la carte. */
const Loupe=(()=>{
  const zone=document.querySelector("#planche"),cadre=document.querySelector("#feuille");
  const {min,max,abs,hypot}=Math;
  const prises=new Map();
  let active,texte,dessin,k=1,g=0,h=0,depart,glisse=false;
  const nombre=()=>min(cadre.clientWidth/1240,cadre.clientHeight/880);
  function afficher(){
    if(!active)return;
    const s=nombre()*k,w=s*1240,b=s*880;
    const centre=(t,v,n)=>max(-max(0,(n-v)/2),min(max(0,(n-v)/2),t));
    g=centre(g,cadre.clientWidth,w);h=centre(h,cadre.clientHeight,b);
    dessin.style.cssText="width:"+w+"px;height:"+b+"px;left:"+((cadre.clientWidth-w)/2+g)+"px;top:"+((cadre.clientHeight-b)/2+h)+"px";
  }
  function centrer(){k=1;g=h=0;afficher();}
  function zoom(f,x=cadre.clientWidth/2,y=cadre.clientHeight/2){
    const n=max(1,min(9,k*f)),q=n/k;
    g=g*q+(x-cadre.clientWidth/2)*(1-q);
    h=h*q+(y-cadre.clientHeight/2)*(1-q);k=n;afficher();
  }
  function defiler(dx,dy){g-=dx;h-=dy;afficher();}
  function fermer(){
    active=null;texte=null;dessin=null;zone.hidden=true;
    document.body.classList.remove("etude");cadre.replaceChildren();document.querySelector("#loupes").replaceChildren();prises.clear();
  }
  function ouvrir(d,p,btn,z){
    fermer();active=p;texte=Planches.svg(d,p,z);
    cadre.innerHTML=texte;dessin=cadre.firstElementChild;dessin.setAttribute("role","group");
    document.querySelector("#loupes").innerHTML=[
      ["mode:plans","Plans","back","Tous les plans"],["moins","","minus","Réduire"],["centre","","aim","Plan entier"],
      ["plus","","zoom","Agrandir"],["plein","","full","Plein écran de lecture"],["export","Exporter","more","Exporter ce plan"],
      ["debut","Carte","map","Retour au disque"]
    ].map(([a,t,i,info])=>btn(a,t,i,"",info)).join("");
    document.body.classList.add("etude");zone.hidden=false;centrer();
  }
  async function image(format){
    const source=new Blob([texte],{type:"image/svg+xml;charset=utf-8"});
    if(format==="svg")return source;
    const url=URL.createObjectURL(source);
    try{
      const img=new Image();img.src=url;await img.decode();
      const c=document.createElement("canvas");c.width=2480;c.height=1760;
      const ctx=c.getContext("2d");ctx.drawImage(img,0,0,c.width,c.height);
      return await new Promise((ok,ko)=>c.toBlob(b=>b?ok(b):ko(new Error("Échec du tirage"))));
    }finally{URL.revokeObjectURL(url);}
  }
  function point(e){
    const r=cadre.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top];
  }
  function centre(){
    const [a,b]=[...prises.values()];if(!b)return [...a,0];
    return [(a[0]+b[0])/2,(a[1]+b[1])/2,hypot(a[0]-b[0],a[1]-b[1])];
  }
  cadre.addEventListener("wheel",e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*.0019),...point(e));},{passive:false});
  cadre.addEventListener("dblclick",e=>{if(!e.target.closest("[data-act]"))k>1?centrer():zoom(2.4,...point(e));});
  cadre.addEventListener("pointerdown",e=>{
    if(e.button!==0||prises.size>1)return;
    if(!prises.size){glisse=false;depart=point(e);}
    prises.set(e.pointerId,point(e));
    if(prises.size>1)glisse=true;
    e.target.setPointerCapture(e.pointerId);
  });
  cadre.addEventListener("pointermove",e=>{
    if(!prises.has(e.pointerId))return;
    const [x,y,t]=centre(),p=point(e);prises.set(e.pointerId,p);
    const [u,v,z]=centre();
    if(hypot(p[0]-depart[0],p[1]-depart[1])>5)glisse=true;
    if(glisse){if(t>3&&z>3)zoom(z/t,x,y);defiler(x-u,y-v);}
  });
  for(const ev of ["pointerup","pointercancel","lostpointercapture"])cadre.addEventListener(ev,e=>prises.delete(e.pointerId));
  cadre.addEventListener("click",e=>{if(glisse){e.stopPropagation();glisse=false;}},true);
  new ResizeObserver(afficher).observe(cadre);
  return {ouvrir,fermer,zoom,centrer,defiler,image,active:()=>active};
})();

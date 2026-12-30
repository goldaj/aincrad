/* Projection, légendes, profils topographiques et interactions de la carte. */
"use strict";
const Carte=(()=>{
  const {min,max,abs,hypot,floor,ceil,round,PI,sin,cos,log10}=Math;
  const {borne,chemin,cent}=Geo;
  const canvas=document.getElementById("plan"),cadre=document.getElementById("carte");
  const echelle=document.getElementById("echelle"),zoom=document.getElementById("zoom"),position=document.getElementById("position");
  const monde={x:0,y:0,k:1}, T=PI*2;
  const couleurs={"œuvre":"#76e7c7",fans:"#e0b5ff",projet:"#ffd17c",invention:"#ffa3a7"};
  const fr=(v,n=0)=>(Object.is(v,-0)?0:v).toLocaleString("fr-FR",{maximumFractionDigits:n});
  const longueur=v=>v<1000?fr(v,1)+" m":fr(v/1000,2)+" km";
  const ciel=new Image();
  ciel.src=window.CIEL;
  const opts={projet:true,invention:true,terrain:true,fans:true,"œuvre":true,noms:true,soir:false,mode:"carte",pas:20,confiance:"position",
    selection:null,itineraire:null,mesure:[],regle:false,releve:false,cote:250,profil:null};
  let d,decor,attente=0,large=0,haut=0,actions={},cibles=[],dernier=null;
  function projection(w,h,m=monde,libre=false){
    const unite=min((w-(w>520?62:36))/(2*d.rayon),(h-(h>530?106:76))/(2*d.rayon));
    const s=max(.00001,unite*m.k),x=w/2-s*m.x,y=h/2-s*m.y+(libre?0:4);
    return {s,x,y,w,h,rect:[-x/s,-y/s,(w-x)/s,(h-y)/s],proj:([a,b])=>[x+a*s,y+b*s],local:([a,b])=>[(a-x)/s,(b-y)/s]};
  }
  function xy(e){
    const a=canvas.getBoundingClientRect();
    return [e.clientX-a.left,e.clientY-a.top];
  }
  function proj(){return projection(large,haut);}
  function mondeVers(v,centre){
    const m=proj(),[a,b]=centre||[large/2,haut/2],k=borne(v,1,420);
    const [x,y]=m.local([a,b]);
    monde.x=x-(x-monde.x)*monde.k/k;monde.y=y-(y-monde.y)*monde.k/k;monde.k=k;
    recaler();
  }
  function recaler(){
    const t=d.rayon*(opts.releve?1.05:min(1.05,max(0,1-1/monde.k)+.22));
    monde.x=borne(monde.x,-t,t);monde.y=borne(monde.y,-t,t);
    if(monde.k===1)monde.x=monde.y=0;
    raf();
  }
  function viser(x=0,y=0,k=1){
    Object.assign(monde,{x,y,k:borne(k,1,420)});
    recaler();
  }
  function centrer(p){
    viser(p.x,p.y,min(180,max(3,d.rayon/max(38,p.rayon*1.6))));
  }
  function ajuster(ligne){
    const x=ligne.map(v=>v[0]),y=ligne.map(v=>v[1]);
    const g=min(...x),h=min(...y),w=max(...x)-g,b=max(...y)-h;
    const k=min((large-100)/max(1,w),(haut-(opts.circuit?166:130))/max(1,b))/projection(large,haut,{k:1,x:0,y:0}).s;
    viser(g+w/2,h+b/2,borne(k,1,128));
  }
  function entree(p){
    return opts[p.origine==="projet"&&!d.proposition?"terrain":p.origine];
  }
  function ecusson(g,origine,x,y,r){
    g.beginPath();
    if(origine==="invention")g.rect(x-r,y-r,2*r,2*r);
    if(origine==="œuvre")g.arc(x,y,r,0,T);
    if(origine==="fans"){g.moveTo(x,y-r*1.22);g.lineTo(x+r*1.22,y);g.lineTo(x,y+r*1.22);g.lineTo(x-r*1.22,y);g.closePath();}
    if(origine==="projet"){g.moveTo(x,y-r*1.27);g.lineTo(x+r*1.2,y+r*.95);g.lineTo(x-r*1.2,y+r*.95);g.closePath();}
    g.lineWidth=2.2;g.strokeStyle="#102837";g.stroke();g.lineWidth=.85;g.strokeStyle="#ffffeb";g.stroke();
    g.fillStyle=couleurs[origine];g.fill();
  }
  function etiquettes(g,P,k,exporter,u){
    const {w,h,proj}=P;
    const rects=exporter?[]:[[0,0,Math.min(w-40,320),58],[w-78,0,78,101],[0,h-46,w,46],
      w<740&&h<610?[0,h-80,310,48]:[0,h/2-176,66,365]];
    const etape=p=>!opts.circuit?"":p.id===opts.circuit.a.id?"A":p.id===opts.circuit.b.id?"B":"";
    const rang=p=>p.id===opts.selection||etape(p)?-1:p.rang;
    const taille=w<530&&!exporter;
    const points=[];
    for(const p of [...d.sites].sort((a,b)=>rang(a)-rang(b))){
      if(!entree(p))continue;
      const actif=p.id===opts.selection||!!etape(p),r=p.rang;
      if(!actif&&r>(k<1.6?2:k<3.8?3:4))continue;
      const [x,y]=proj([p.x,p.y]);
      if(x<0||x>w||y<0||y>h)continue;
      if(!actif&&points.some(q=>hypot(q.x-x,q.y-y)<17*u))continue;
      points.push({p,x,y,actif,r});
    }
    const hit=[];
    const inter=(a,b,c,f)=>rects.some(([x,y,w,h])=>a+c>x-3*u&&a<x+w+3*u&&b+f>y-4*u&&b<y+h+4*u);
    g.save();
    for(const {p,x,y,actif,r} of points){
      let rad=(actif?7:r===1?5.3:4.15)*u;
      if(actif||r===1){
        g.strokeStyle=actif?"#fff1c0":"#fff7ddda";g.lineWidth=actif?2*u:1*u;
        g.beginPath();g.arc(x,y,rad+3.4*u,0,T);g.stroke();
      }
      ecusson(g,p.origine,x,y,rad);
      hit.push({x:x-10*u,y:y-10*u,w:20*u,h:20*u,id:p.id});
      rects.push([x-rad-1,y-rad-1,rad*2+2,rad*2+2]);
    }
    const police=(taille?10:12)*u;
    g.textBaseline="middle";
    for(const {p,x,y,actif,r} of points){
      if(!opts.noms)continue;
      const maj=actif||r===1;
      g.font=maj?"bold "+(taille?12:15)*u+"px Georgia, serif":"600 "+police+"px Segoe UI, sans-serif";
      const texte=(etape(p)?etape(p)+" · ":"")+p.titre+(opts.mode==="confiance"?" · "+p[opts.confiance]+" %":"");
      const b=g.measureText(texte).width+16*u,c=(maj?26:22)*u,seuil=(maj?14:11)*u;
      const cotes=[[x+seuil,y-c/2],[x-b-seuil,y-c/2],[x-b/2,y-seuil-c],[x-b/2,y+seuil]];
      if(x>w*.58)[cotes[0],cotes[1]]=[cotes[1],cotes[0]];
      let a=cotes.find(([v,q])=>v>=5&&q>=4&&v+b<=w-5&&q+c<h&&!inter(v,q,b,c));
      if(!a&&actif&&opts.circuit){
        for(const dr of [0,1,-1,2,-2,3,-3]){
          for(const sens of [x>w*.5?-1:1,x>w*.5?1:-1]){
            const p=borne(x+seuil*sens-(sens<0?b:0),5,max(5,w-b-5));
            const z=borne(y-c/2+dr*(c*.49+6*u),5,max(5,h-c-5));
            if(inter(p,z,b,c))continue;
            a=[p,z];
            g.strokeStyle="#ffefc4";g.lineWidth=1.5*u;
            g.beginPath();g.moveTo(x,y);g.lineTo(borne(x,p,p+b),borne(y,z,z+c));g.stroke();break;
          }
          if(a)break;
        }
      }
      if(!a&&actif&&!opts.circuit)a=[borne(x+seuil,5,max(5,w-5-b)),borne(y+17,5,max(5,h-c-5))];
      if(!a)continue;
      const [v,q]=a;
      rects.push([v,q,b,c]);hit.push({x:v,y:q,w:b,h:c,id:p.id});
      g.shadowColor="#0b163f70";g.shadowBlur=6*u;g.shadowOffsetY=1.5*u;
      g.fillStyle=actif?"#fbe7b4":"#0d283ce8";g.beginPath();g.roundRect(v,q,b,c,4*u);g.fill();
      g.shadowColor="transparent";g.strokeStyle=actif?"#fff4c4":maj?"#ecd09aa3":"#f4f3d54a";
      g.lineWidth=.8*u;g.stroke();
      g.fillStyle=actif?"#132b38":maj?"#ffedc5":"#fffefa";
      g.fillText(texte,v+8*u,q+c/2+.63*u);
    }
    g.restore();
    if(!exporter)cibles=hit;
  }
  // En lecture continue, réserver un peu de fond au-delà de l'écran.
  // Le tracé, les noms et le point courant restent à la résolution de l'écran.
  let fondMobile=null;
  function paysage(g,p,exporter,u){
    const {w,h,s,rect}=p,ratio=g.getTransform().a/s;
    if(exporter||!opts.defile||w*h*ratio*ratio>8e6){
      if(!exporter)fondMobile=null;
      Peinture.peindre(g,d,decor,rect,s,exporter?{...opts,impression:u}:opts);
      return;
    }
    const cle=[d.etage,w,h,s,opts.soir,opts.terrain,opts.fans].join("|");
    const e=s*ratio;
    let f=fondMobile;
    if(!f||cle!==f.cle||Math.abs(e-f.e)>.00001||rect[0]<f.x||rect[1]<f.y||
       rect[2]>f.x+f.img.width/e||rect[3]>f.y+f.img.height/e){
      const ext=ceil(min(256,Math.max(h,w)*ratio*.22));
      const img=f?.img||document.createElement("canvas");
      img.width=ceil(w*ratio)+2*ext;img.height=ceil(h*ratio)+2*ext;
      const x=rect[0]-ext/e,y=rect[1]-ext/e;
      const ctx=img.getContext("2d");ctx.setTransform(e,0,0,e,-x*e,-y*e);
      Peinture.peindre(ctx,d,decor,[x,y,x+img.width/e,y+img.height/e],s,opts);
      f=fondMobile={img,cle,x,y,e};
    }
    g.drawImage(f.img,f.x,f.y,f.img.width/f.e,f.img.height/f.e);
  }
  function tracer(g,w,h,vue=monde,exporter=false,labels=true) {
    if(!d)return;
    const u=exporter?max(1,w/1280):1;
    const P=projection(w,h,vue,exporter),{s,x,y,rect}=P,R=d.rayon;
    g.save();
    g.fillStyle="#174067";g.fillRect(0,0,w,h);
    if(ciel.naturalWidth){
      let k=max(w/ciel.width,h/ciel.height);
      g.drawImage(ciel,(w-k*ciel.width)/2,(h-k*ciel.height)*.53,ciel.width*k,ciel.height*k);
      if(opts.soir){g.fillStyle="#1926409e";g.fillRect(0,0,w,h);}
    }
    g.beginPath();g.arc(x,y,R*s,0,T);
    g.fillStyle="#395449";g.shadowColor="#02183786";g.shadowBlur=34*u;g.shadowOffsetY=16*u;g.fill();
    g.shadowColor="transparent";
    if(vue.k<4){
      g.strokeStyle="#ecedc3c4";g.lineWidth=u;
      for(let d of [0,5*u]){g.beginPath();g.arc(x,y,R*s+d,0,T);g.stroke();}
      for(let i=0;i<120;i++){
        const a=i/120*T,l=i%10===0?13:i%5===0?9:5;
        g.beginPath();g.moveTo(x+(R*s+2*u)*cos(a),y+(R*s+2*u)*sin(a));
        g.lineTo(x+(R*s+l*u)*cos(a),y+(R*s+l*u)*sin(a));g.stroke();
      }
    }
    g.translate(x,y);g.scale(s,s);
    paysage(g,P,exporter,u);
    if(opts.mode==="relief"&&opts.terrain)Peinture.courbes(g,d,decor,rect,s,opts.pas);
    g.beginPath();g.arc(0,0,R,0,T);g.clip();
    if(opts.mode==="confiance"){
      g.fillStyle="#4a163874";g.fillRect(-R,-R,2*R,2*R);
      for(const p of d.sites.filter(entree).sort((a,b)=>a[opts.confiance]-b[opts.confiance])){
        const r=max(p.rayon*1.8,min(R*.135,65/s)),t=p[opts.confiance];
        const halo=g.createRadialGradient(p.x,p.y,0,p.x,p.y,r);
        const teinte=t>=65?"#29dd9f":t>=40?"#ffe290":t>=20?"#ec813e":"#c55174";
        halo.addColorStop(0,teinte+"da");halo.addColorStop(.64,teinte+"90");halo.addColorStop(1,teinte+"00");
        g.fillStyle=halo;g.fillRect(p.x-r,p.y-r,2*r,2*r);
      }
    }
    function trait(pts,c,b){
      chemin(g,pts);g.strokeStyle=c;g.lineWidth=b*u/s;g.lineJoin="round";g.lineCap="round";g.stroke();
    }
    if(opts.mode==="routes"&&opts.itineraire!=null&&opts.terrain){
      const p=d.voies[opts.itineraire].trace;
      trait(p,"#173347ee",8);trait(p,"#fff5b4",5);trait(p,"#dc8332",2);
    }
    if(opts.circuit&&opts.terrain){
      const {trace,portions,a,b}=opts.circuit;
      trait(trace,"#0a1e31e3",9);trait(trace,"#fff4c9",6);
      for(const q of portions){
        const bateau=q.mode==="barque"||q.mode==="canal";
        const teinte=bateau?"#007792":q.mode==="souterrain"?"#7d438f":q.mode==="variable"?"#cf4074":"#cc5b24";
        if(q.mode==="variable"||q.mode==="souterrain")g.setLineDash([6*u/s,4*u/s]);
        trait(trace.slice(q.debut,q.fin+1),teinte,3);g.setLineDash([]);
      }
      for(const q of [a,b])if(q.ecart*s>15*u){
        g.beginPath();g.arc(...q.pt,6*u/s,0,T);g.fillStyle="#ffcc5d";g.fill();
        g.strokeStyle="#102738";g.lineWidth=2*u/s;g.stroke();
      }
    }
    if(opts.mesure.length){
      trait(opts.mesure,"#0a1e31de",5);trait(opts.mesure,"#fff9b4",2);
      for(const p of opts.mesure){
        g.fillStyle="#ffeda1";g.strokeStyle="#162938";g.lineWidth=1.7/s;
        g.beginPath();g.arc(...p,4.4*u/s,0,T);g.fill();g.stroke();
      }
    }
    if(opts.profil&&(exporter||!Suivi.repere(g,...opts.profil,u/s))){
      g.beginPath();g.arc(...opts.profil,7*u/s,0,T);
      g.fillStyle="#b93b31";g.fill();g.lineWidth=3*u/s;g.strokeStyle="#fff6d8";g.stroke();
    }
    if(opts.releve){
      const {x,y}=monde,r=opts.cote/2;
      g.fillStyle="#ffe86d27";g.fillRect(x-r,y-r,2*r,2*r);
      g.strokeStyle="#112331";g.lineWidth=4/s;g.strokeRect(x-r,y-r,2*r,2*r);
      g.lineWidth=2/s;g.strokeStyle="#ffedac";g.strokeRect(x-r,y-r,2*r,2*r);
      for(let [m,a,b,w,f,t] of d.objets){
        if(abs(a-x)>r||abs(b-y)>r)continue;
        g.save();g.translate(a,b);g.rotate(t*PI/180);g.lineWidth=1/s;g.strokeStyle="#1d2332";g.fillStyle="#ffdd4e80";
        g.beginPath();if(d.disques.includes(m))g.arc(0,0,w/2,0,T);else g.rect(-w/2,-f/2,w,f);g.fill();g.stroke();g.restore();
      }
    }
    g.restore();
    if(labels)etiquettes(g,P,vue.k,exporter,u);
    if(exporter){
      g.fillStyle="#0c253ad9";g.beginPath();g.roundRect(16*u,15*u,420*u,49*u,5*u);g.fill();
      g.font="bold "+18*u+"px Georgia";g.fillStyle="#fff3cd";
      g.fillText("AINCRAD   "+d.etage+"  ·  "+d.titre,29*u,46*u,395*u);
      g.font="600 "+13*u+"px Segoe UI";g.fillText("N ↑   ·   Ø "+longueur(R*2)+"   ·   Dessin de projet",w-268*u,h-24*u,255*u);
      const n=barre(s,u);
      g.fillStyle="#102638cb";g.fillRect(16*u,h-68*u,(n*s+32*u),51*u);
      g.fillStyle="#fff5ce";g.fillText(longueur(n),29*u,h-42*u);
      g.fillRect(30*u,h-33*u,n*s,2*u);
    }
  }
  function barre(s,u=1){
    const maxW=(u===1&&large<500?70:108)*u;
    const degre=10**floor(log10(maxW/s));
    return [5,2,1].find(i=>i*degre*s<=maxW)*degre;
  }
  function raf(){
    if(!attente)attente=requestAnimationFrame(actualiser);
  }
  function actualiser(){
    attente=0;
    if(!d)return;
    large=canvas.clientWidth;haut=canvas.clientHeight;
    if(!large||!haut)return;
    const res=min(2,devicePixelRatio||1);
    const w=round(large*res),h=round(haut*res);
    if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}
    const g=canvas.getContext("2d");g.setTransform(res,0,0,res,0,0);
    tracer(g,large,haut);
    const s=proj().s, n=barre(s);
    echelle.textContent=longueur(n);echelle.style.width=n*s+"px";
    zoom.textContent="×"+fr(monde.k,1);coordonnees(monde.x,monde.y);
    if(opts.releve)actions.majReleve();
  }
  function coordonnees(x,y){
    const z=decor.z(x,y);
    position.textContent=z==null?"Hors du disque":
      "E "+fr(x)+" m  ·  N "+fr(-y)+" m  ·  Z "+fr(z,1)+" m";
  }
  function point(e){
    const [x,y]=xy(e);
    return cibles.find(p=>x>=p.x&&y>=p.y&&x<=p.x+p.w&&y<=p.y+p.h);
  }
  const doigts=new Map();
  let ecart=0,prise=null;
  function pince(){
    const [a,b]=[...doigts.values()];return [hypot(a[0]-b[0],a[1]-b[1]),[(a[0]+b[0])/2,(a[1]+b[1])/2]];
  }
  canvas.addEventListener("pointerdown",e=>{
    if(!d||e.button!==0)return;
    canvas.setPointerCapture(e.pointerId);
    doigts.set(e.pointerId,xy(e));
    prise=doigts.size===1?xy(e):null;
    if(doigts.size===2)ecart=pince()[0];
  });
  canvas.addEventListener("pointermove",e=>{
    if(!d)return;
    const pos=xy(e),p=proj(),a=doigts.get(e.pointerId);
    if(!a){
      if(!opts.releve)coordonnees(...p.local(pos));
      canvas.style.cursor=opts.regle||opts.releve?"crosshair":point(e)?"pointer":"grab";
      return;
    }
    doigts.set(e.pointerId,pos);
    if(doigts.size===2){
      const [dist,m]=pince();if(ecart>0)mondeVers(monde.k*dist/ecart,m);ecart=dist;
    }else{
      if(prise&&hypot(pos[0]-prise[0],pos[1]-prise[1])>5)prise=null;
      monde.x-=(pos[0]-a[0])/p.s;monde.y-=(pos[1]-a[1])/p.s;
      canvas.style.cursor="grabbing";recaler();
    }
  });
  canvas.addEventListener("pointerup",e=>{
    doigts.delete(e.pointerId);
    canvas.style.cursor="";
    if(!prise||!d)return;
    prise=null;const p=proj().local(xy(e)),id=point(e)?.id;
    if(opts.regle||opts.releve){
      if(hypot(...p)>d.rayon)return;
      if(opts.regle){opts.mesure.push(p.map(cent));actions.metres();}
      else{
        const objet=objetProche(p);
        actions.cadrer(objet?objet.p:p,objet?.id);
      }
      raf();
    }else if(id)actions.lieu(id);
  });
  canvas.addEventListener("pointercancel",e=>{doigts.delete(e.pointerId);prise=null;});
  canvas.addEventListener("pointerleave",()=>{if(d)coordonnees(monde.x,monde.y);});
  canvas.addEventListener("wheel",e=>{
    if(!d)return;e.preventDefault();
    mondeVers(monde.k*Math.exp(-borne(e.deltaY*(e.deltaMode?20:1),-230,230)*.00235),xy(e));
  },{passive:false});
  canvas.addEventListener("dblclick",e=>{if(d&&!opts.regle&&!opts.releve)mondeVers(monde.k*2,xy(e));});
  function objetProche([x,y]){
    for(let i=d.objets.length-1;i>=0;i--){
      const [type,a,b,w,h,t]=d.objets[i],r=t*PI/180,u=x-a,v=y-b;
      if(d.disques.includes(type)?hypot(u,v)<=w/2:abs(u*cos(r)+v*sin(r))<=w/2&&abs(v*cos(r)-u*sin(r))<=h/2)
        return {id:"E"+String(i+1).padStart(5,"0"),p:[a,b]};
    }
  }
  function bouger(x,y){monde.x+=x/proj().s;monde.y+=y/proj().s;recaler();}
  function installer(a,b,c){
    d=a;decor=b;actions=c;fondMobile=null;
    large=canvas.clientWidth;haut=canvas.clientHeight;viser();
  }
  function png(tout,labels){
    const c=document.createElement("canvas"),ratio=tout?1:haut/large;
    c.width=4096;c.height=min(6144,round(4096*ratio));
    const avant=opts.noms;
    try{
      if(tout)opts.noms=labels;
      tracer(c.getContext("2d"),c.width,c.height,tout?{k:1,x:0,y:0}:monde,true,labels);
    }finally{opts.noms=avant;}
    return new Promise(resolve=>c.toBlob(resolve,"image/png"));
  }
  new ResizeObserver(raf).observe(cadre);
  ciel.addEventListener("load",raf);
  return {installer,raf,viser,bouger,centrer,ajuster,opts,monde,proj,fr,longueur,entree,png,
    zoomer:f=>mondeVers(monde.k*f),cibles:()=>cibles};
})();

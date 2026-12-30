"use strict";
const fs=require("node:fs"),path=require("node:path");
const {min,max,abs,round,cos,sin,PI,sqrt,hypot,floor,ceil,atan2}=Math;
const Geo=require("../../../docs/cartes/lecteur/geometrie.js");
const {alea,cent,proche,courbe}=Geo;
const {terrain}=require("./terrain.cjs");
const Ruelles=require("./ruelles.cjs");
const d=JSON.parse(fs.readFileSync(0,"utf8")),out=process.argv[2];
const R=d.rayon,N=R/5+1;
const tau=2*PI;
const commun=["triangle","ville","bourg","hameau","damier","quais","bastide","carre","enclos","arbres","port","citadelle","marche","parvis","terrasse","vignes","arcades","rond","souterraine","anneau","jardins","quartier"];
d.villes=d.sites.filter(p=>commun.includes(p.dessin)).map(({id,x,y,rayon:r,dessin:style})=>({id,x,y,r,style}));
d.voies=d.voies.map(v=>({...v,trace:courbe(v.points,12,v.mode==="rue")}));
const D=routes=>routes.map(t=>t.trace);
const fichier=nom=>path.join(out,nom);
const sauver=(nom,str)=>fs.writeFileSync(fichier(nom),str+"\n");
if(process.argv[3]==="texte") {
  const traces=JSON.parse(fs.readFileSync(fichier("traces.json"),"utf8"));
  if(JSON.stringify(traces.voies)!==JSON.stringify(d.voies)) throw Error("Tracés modifiés. Refaire le dessin.");
  process.exit();
}
const ch=terrain(d,out);
const objects=[],rues=[],ponts=[];
const index=(x,y)=>round((x+R)/10)+N*round((y+R)/10);
const eau=(x,y)=>ch.eau[index(x,y)]??1000;
const distance=(x,y,p)=>hypot(x-p[0],y-p[1]);
const direction=(a,b)=>atan2(b[1]-a[1],b[0]-a[0]);
const pointsSurs=d.sites.filter(s=>!commun.includes(s.dessin)&&!["eau","val","bois","pic","plage","vue","roc","marais","brume","bosquet","champ","rivage","ile"].includes(s.dessin));
const boites=new Map();
// Sur les quais et dans les grands quartiers resserrés, le débord de
// chaque toit est réservé sur les quatre normales des deux emprises.
// Les disques restent contrôlés par leur rayon.
function recouvrement(a,b,garde){
  if(!a||!b)return true;
  const [x,y,w,h,t]=a,[u,v,W,H,T]=b,c=cos(t),s=sin(t),C=cos(T),S=sin(T);
  for(const [i,j] of [[c,s],[-s,c],[C,S],[-S,C]]){
    const l=abs(c*i+s*j)*w+abs(c*j-s*i)*h+abs(C*i+S*j)*W+abs(C*j-S*i)*H;
    if(abs(i*(u-x)+j*(v-y))>=l/2+garde)return false;
  }
  return true;
}
function autour(x,y,r,ajouter,emprise){
  for(let i=floor((x-r)/40);i<=floor((x+r)/40);i++)for(let j=floor((y-r)/40);j<=floor((y+r)/40);j++){
    const k=j*5000+i;
    if(ajouter){if(!boites.has(k))boites.set(k,[]);boites.get(k).push(ajouter);}
    else if(boites.get(k)?.some(q=>hypot(x-q[0],y-q[1])<q[2]+r&&recouvrement(emprise,q[3],1.5)))return true;
  }
  return false;
}
function villesLampes(x,y,r){
  return (abs(x)<r+8&&y<-15&&y>-429)||(abs(x-260)<r+16&&abs(y+87)<r+15);
}
function ajouter(type,x,y,w,h,ang=0,fixe=false){
  const r=(d.disques.includes(type)?w:hypot(w,h))/2;
  if(hypot(x,y)+r>R-.1){
    if(fixe)throw Error("Objet majeur en bord de disque "+type+" "+x+" "+y);
    return;
  }
  const serre=(d.etage===50&&hypot(x,y)<740)||(d.etage===4&&abs(x-1040)<309&&abs(y+2920)<309)||
    (d.etage===6&&hypot(x-735,y+2720)<220)||(d.etage===75&&abs(x+410)<528&&abs(y)<528)||
    (d.etage===48&&hypot(x,y)<450);
  const emprise=serre&&!d.disques.includes(type)?[x,y,w,h,ang]:null;
  if(!fixe){
    if(d.etage===74&&abs(x-1281)<r+106&&abs(y+116)<r+29)return;
    if(d.etage===75&&abs(x+410)<r+68&&y>-78&&y<50)return;
    if(d.etage===59&&abs(x-480)<r+54&&abs(y-42)<r+44)return;
    if(d.etage===61&&villesLampes(x,y,r))return;
    if(d.etage===57&&abs(x-594)<r+84&&abs(y-264)<r+61)return;
    if(d.etage===49&&hypot(x+32,y+135)<r+66)return;
    if(d.etage===48&&y>139&&hypot(x,y)>403-r&&hypot(x,y)<453+r)return;
    if(d.etage===48&&abs(x-69)<r+19&&abs(y-187)<r+14)return;
    if(d.etage===47&&abs(x)<r+47&&abs(y+237)<r+57)return;
    if(d.etage===35&&abs(x-230)<r+26&&abs(y-1080)<r+73)return;
    if(eau(x,y)<r+3||autour(x,y,r+1.5,null,emprise)||pointsSurs.some(p=>hypot(x-p.x,y-p.y)<min(160,p.rayon)+r+1))return;
    if(ch.routes[index(x,y)]<r+10){
      for(const v of d.voies){
        if(["barque","canal","nage","souterrain","variable"].includes(v.mode)) continue;
        for(let i=1;i<v.trace.length;i++){
          const a=v.trace[i-1],b=v.trace[i];
          if(abs(a[0]-x)>r+35||abs(a[1]-y)>r+35)continue;
          if(proche(x,y,a,b)<r+v.largeur*.6+1)return;
        }
      }
    }
  }
  if(d.esquisse&&!fixe&&!["arbre","portail","statue","puits","fontaine","horloge","borne","pilier"].includes(type)){
    const c=cos(ang),s=sin(ang);
    const sol=[];
    for(const [a,b] of [[0,0],[1,1],[1,-1],[-1,1],[-1,-1],[0,-1],[0,1],[1,0],[-1,0]]){
      const u=x+(a*w*c-b*h*s)/2,v=y+(a*w*s+b*h*c)/2;
      if(eau(u,v)<11)return;
      const t=ch.z[index(u,v)];
      if(!Number.isFinite(t)||t<1.6)return;
      sol.push(t);
    }
    if(max(...sol)-min(...sol)>max(1.7,.135*hypot(w,h)))return;
  }
  objects.push([type,x,y,w,h,ang*180/PI].map((v,i)=>i?cent(v):v));
  autour(x,y,r,[x,y,r,emprise]);
  return true;
}
const volumes={
  tour:"tour", moulin:"moulin", tronc:"tronc", tente:"tente", moulinet:"moulin",
  dome:"dome", eglise:"chapelle", auberge:"auberge", maison:"maison", forge:"forge", boutique:"boutique",
  hotel:"hotel", chalet:"chalet", ferme:"ferme", phare:"phare", temple:"temple", hangar:"hangar",
  arbre:"arbre", horloge:"horloge", kiosque:"kiosque", pilier:"pilier", fontaine:"fontaine", statue:"statue",
  ecurie:"ecurie", grenier:"grenier", puits:"puits"
};
for(const p of d.sites){
  const type=volumes[p.dessin];
  // Le repère d’un édifice s’atteint par le seuil, pas au centre de son toit.
  if(d.esquisse&&type&&!["tour","arbre","fontaine","statue","horloge","pilier","puits","dome"].includes(type)){
    let ok=false;
    for(let i=0;i<60&&!ok;i++){
      const a=i*2.39996323,r=2.7*p.rayon+5+floor(i/20)*8;
      ok=ajouter(type,p.x+r*cos(a),p.y+r*sin(a),2*p.rayon,(d.disques.includes(type)?2:1.36)*p.rayon,a+PI/2);
    }
    if(!ok)throw Error("Façade sans terrain près de "+p.id);
  }else if(type)ajouter(type,p.x,p.y,2*p.rayon,(d.disques.includes(type)?2:1.36)*p.rayon,0,true);
  if(["seuil","porte","arche","portail"].includes(p.dessin)) ajouter("portail",p.x,p.y,p.rayon*1.35,min(3,p.rayon*.4),0,true);
  if(p.dessin==="place"||p.dessin==="ilot"||p.dessin==="rocher") ajouter("portail",p.x,p.y,6,2,0,true);
}
// Implanter les ouvrages mesurés avant les lots et découper ensuite les venelles.
if(d.proposition)require("./ouvrages.cjs")(d,ajouter);
// Les toitures du palais ont leur propre peinture mais gardent une
// emprise de travail dans le relevé de quartier et dans le CSV.
if(d.etage===100){
  const repere=id=>d.sites.find(p=>p.id===id);
  const c=repere("sommet"),a=repere("aile");
  ajouter("fleche",c.x,c.y,2*c.rayon,2*c.rayon,0,true);
  ajouter("pignons",a.x,a.y,50,150,0,true);
  for(const i of [-1,1]){
    ajouter("galerie",i*168,0,149,22,PI/2,true);
    ajouter("galerie",i*206,0,218,17,PI/2,true);
    for(const j of [-1,1]){
      ajouter("galerie",i*147,j*162,89,18,i*j*-.78,true);
      ajouter("galerie",i*70,j*215,107,17,0,true);
    }
  }
}
function rue(points,w=3,mode="rue"){
  let trace=points.map(p=>p.map(cent));
  if(d.etage===48&&trace.length===2){
    // La cour de l'échoppe interrompt la venelle. Les petits axes
    // se terminent aux quais et laissent les ponts aux rues transversales.
    const [[a,b],[c,e]]=trace,vert=a===c,fixe=vert?a:b;
    let u=vert?b:a,v=vert?e:c;
    if(fixe!==0&&abs(fixe)%135!==0){
      const coupes=vert?[[-216,-190],[190,216]]:[[-171,-145],[145,171]];
      if(fixe===180)coupes.splice(1,0,[52,86]);
      for(const [g,d] of coupes){
        if(u<g&&g<v) rues.push({mode,largeur:w,trace:vert?[[a,u],[a,g]]:[[u,b],[g,b]]});
        if(u<d&&g<v)u=d;
      }
    }
    if(v>u)rues.push({mode,largeur:w,trace:vert?[[a,u],[a,v]]:[[u,b],[v,b]]});
    return;
  }
  rues.push({mode,largeur:w,trace});
}
const pt=(x,y,s,a)=>[x+cos(a)*s,y+sin(a)*s];
function ville(v){
  const {x,y,r,style}=v,sel=d.etage*27623+x*512+y;
  const h=alea(sel);
  const carre=["quais","damier","carre","bastide"].includes(style);
  const petit=["hameau","vignes"].includes(style);
  const rond=["marche","citadelle","anneau","arcades","rond","enclos"].includes(style);
  const couvert=style==="souterraine";
  const seuil=style==="damier"?25:min(46,r*.20);
  const rot=carre||rond?0:h(-.45,.45);
  const enclos=["quais","carre","bastide","citadelle","arcades","enclos","anneau"].includes(style);
  Object.assign(v,{carre,rot,seuil,enclos,couvert});
  if(d.etage===36&&style==="triangle")return require("./ouvrages.cjs").quartier(v,rue,ajouter,h);
  if(!d.sites.some(p=>["portail","fontaine","arche","statue","horloge","arbre","puits-noir","tronc","pilier"].includes(p.dessin)&&hypot(p.x-x,p.y-y)<seuil))
    ajouter(petit?"puits":"portail",x,y,petit?3:6,petit?3:2,rot,true);
  if(d.etage===6&&v.id==="galey")return;
  function lot(x,y,w,b,a){
    const choix=h();
    let t=choix<.07?"arbre":choix<.085?"kiosque":choix<.12&&petit?"grenier":"toit";
    if(d.etage===27)t="cellule";
    if(d.etage===55&&v.id==="granzam")t=choix<.18?"dome":"toit";
    if(t==="arbre"||t==="kiosque") w=b=min(10,w*.78);
    ajouter(t,x,y,w,b,a);
  }
  if(d.etage===4&&v.id==="rovia")return Ruelles.rovia(v,rue,ajouter,h);
  if(d.etage===6&&v.id==="suribus")return Ruelles.suribus(d,v,rue,ajouter,h);
  if(d.etage===50&&v.id==="algade")return Ruelles.algade(v,rue,ajouter,h);
  if(carre || style==="quartier"){
    const ratio=style==="quais"?1.5:1;
    const cases=max(2,round(r/(46*ratio))), pas=r/cases;
    for(let i=1-cases;i<cases;i++){
      const delta=i*pas, ext=carre?r:sqrt(r*r-delta*delta);
      const voie=i?3.5:8;
      if(style!=="quais"||i%2===0){
        rue([[x-ext,y+delta],[x+ext,y+delta]],voie);
        rue([[x+delta,y-ext],[x+delta,y+ext]],voie);
      }
    }
    for(let j=-cases;j<cases;j++)for(let i=-cases;i<cases;i++){
      const x0=x+i*pas,y0=y+j*pas,nb=max(1,floor((pas-8)/18));
      const marge=style==="quais"?12:5;
      for(let k=0;k<nb;k++)for(let l=0;l<nb;l++){
        const w=(pas-marge*2)/nb;
        const u=x0+marge+(k+.5)*w,v=y0+marge+(l+.5)*w;
        if(hypot(u-x,v-y)<seuil+10||(!carre&&hypot(u-x,v-y)>r-14)||w<7)continue;
        if(h()<.08)continue;
        lot(u,v,min(19,w*h(.62,.85)),min(16,w*h(.55,.79)),PI*.5*(i+j>=0?1:0));
      }
    }
  }else{
    // Les maisons suivent les segments de rue, avec une place laissée libre aux rayons.
    const axes=petit?3:rond?8:style==="port"?5:6;
    const rayon=max(16,seuil);
    const angles=Array.from({length:axes},(_,j)=>rot+tau*j/axes+(rond?0:h(-.19,.19)));
    const ecart=h(-.26,.26);
    const tourner=q=>ecart*q/r;
    for(let a of angles){
      rue(Array.from({length:12},(_,i)=>pt(x,y,r*i/11,a+tourner(r*i/11))),petit?3:6);
    }
    const paliers=max(1,round((r-rayon-4)/(petit?38:44))), pas=(r-rayon-4)/paliers;
    for(let i=0;i<paliers;i++){
      let m=rayon+pas*i;
      let ring=Array.from({length:73},(_,j)=>pt(x,y,m,tau*j/72));
      rue(ring,i?3.6:5);
      let bord=m+pas;
      for(let j=0;j<axes;j++){
        const debut=angles[j], fin=j<axes-1?angles[j+1]:angles[0]+tau;
        for(let side of [0,1]){
          const rho=side?bord-pas*.27:m+pas*.27;
          const nb=floor(((fin-debut)*rho-10)/(petit?19:18.5));
          for(let k=0;k<nb;k++){
            const arc=((fin-debut)-10/rho)/nb;
            const a=debut+5/rho+arc*(k+.5)+tourner(rho);
            const c=pt(x,y,rho+h(-.9,.9),a);
            if(h()<(petit?.34:.068))continue;
            lot(...c,min(22,arc*rho*h(.59,.87)),min(pas*.30,h(8,15)),a+PI*.5);
          }
        }
      }
    }
  }
}
for(const v of d.villes) ville(v);
if(d.etage===74){
  for(let cote of [-1,1]){
    for(let i=0;i<6;i++)ajouter("pilier",1210+i*23,-116+13*cote,3.8,3.8,0,true);
    ajouter("dome",1362,-116+16*cote,16,16,0,true);
  }
  ajouter("arbre",310,-120,2.4,2.4,0,true);
}
if(d.etage===48){
  for(let i=0;i<55;i++){
    const a=PI*.14+i*PI*.72/54,[x,y]=pt(0,0,423,a);
    if(abs(x)>8&&eau(x,y)>5)ajouter("arbre",x,y,9,9,0,true);
  }
  for(const x of [16,34,52,84,102,120])ajouter("arbre",x,170,6.6,6.6,0,true);
}
if(d.etage===47){
  // Deux alignements bordent la voie au-delà du portail, interrompus au pont.
  let reste=0;
  const t=d.voies[3].trace;
  for(let i=1;i<t.length;i++){
    const [x,y]=t[i],a=direction(t[i-1],t[i]);
    reste+=distance(x,y,t[i-1]);
    if(reste>10&&y>65&&y<1510){
      for(const s of [-1,1])ajouter("arbre",...pt(x,y,10.5,a+s*PI/2),7.3,7.3);
      reste=0;
    }
  }
}
// Un camp n'est pas une réduction de la ville à remparts.
for(const p of d.sites){
  const {x,y,rayon:r,dessin:t}=p;
  if(t==="radeaux"){
    for(let i=0;i<12;i++){
      const a=i/12*tau;
      ajouter("toit",x+r*.72*cos(a),y+r*.72*sin(a),10,8,a+PI/2,true);
    }
    ajouter("auberge",x,y,16,10,0,true);
  }
  if(t==="place"&&d.etage===3){
    for(let i=0;i<24;i++) {
      const a=i*tau/24;
      if(abs(sin(a))<.32||abs(cos(a))<.32)continue;
      // Les deux étals côté sud laissent le passage aux deux troncs voisins.
      const distance=r*([2,10].includes(i)?.89:.85);
      ajouter(i%4?"boutique":"arbre",x+cos(a)*distance,y+sin(a)*distance,i%4?8:6,6,a+PI/2,true);
    }
  }
  if(d.etage===3&&p.id==="camp-sud"){
    // L'entrée ouvre à l'ouest. La tente du fond lui fait face.
    // Les bains ont leur propre repère dans la composition.
    for(const [u,v,w] of [[18,0,9],[18,-8,4],[3,-17,6],[-4,-20,4.5],[-10,-17,5],
      [-15,-13,4.5],[-19,-7,4.5],[-9,-9,4],[0,-9,4],
      [-19,7,5],[-15,13,4],[-10,17,5],[-4,20,4],[2,19,5],[9,17,5],[15,12,5],
      [-6,9,4.5],[5,11,5]]){
      ajouter("tente",x+u,y+v,w,w,atan2(v,u),true);
    }
    continue;
  }
  if(["camp","tentes"].includes(t)){
    for(let i=0;i<18;i++){
      const a=i/18*tau;
      if(abs(a-PI/2)<.26)continue;
      const [u,v]=pt(x,y,r*.76,a);
      if(d.sites.some(s=>s.dessin==="tente"&&hypot(u-s.x,v-s.y)<7))continue;
      const w=i===13?min(9,r*.33):min(6,r*.19)*(1+.17*sin(i*234));
      const gene=d.voies.some(vv=>!["souterrain","variable","barque","canal","nage"].includes(vv.mode)&&
        vv.trace.some((fin,i,ligne)=>i&&proche(u,v,ligne[i-1],fin)<w*.78+vv.largeur*.5+1));
      if(!gene)ajouter("tente",u,v,w,w,a,true);
    }
  }
}
for(const route of d.voies){
  if(["barque","nage","canal","souterrain","variable"].includes(route.mode))continue;
  const p=route.trace;
  let debut=-1;
  for(let i=0;i<=p.length;i++){
    const humide=i<p.length&&eau(...p[i])<0;
    if(humide&&debut===-1)debut=max(0,i-1);
    if(!humide&&debut!==-1){
      let trace=p.slice(debut,i+1);
      const longueur=trace.reduce((a,b,k)=>k?a+distance(...b,trace[k-1]):0,0);
      if(longueur>0)ponts.push({trace,longueur:cent(longueur),largeur:route.largeur+1.5});
      debut=-1;
    }
  }
}
const traces={unite:"m",x:"est",y:"sud",origine:[0,0],rayon:R,emprise:2*R,details:[],
  implantations:objects.length,voies:d.voies,ponts,rues:Ruelles.decouper(d,objects,rues,ch),villes:d.villes,
  massifs:d.massifs,rivieres:d.rivieres,lacs:d.lacs,zones:d.zones,formes:d.formes};
sauver("traces.json",JSON.stringify(traces));
sauver("implantations.csv","type,x_est_m,y_sud_m,largeur_m,profondeur_m,angle_horaire_deg,statut_geometrie\n"+
  objects.map(a=>a.join(",")+(d.proposition?",invention":",extrapolation")).join("\n"));
console.log("Emprises",objects.length,"· ponts",ponts.map(p=>p.longueur),"· végétation",ch.semis.reduce((n,x)=>n+(x>0),0));

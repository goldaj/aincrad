"use strict";
/* Parcourir les axes au milieu de leur chaussée. Le contrôle porte sur les emprises
   inscrites, pas sur les gabarits de passage ou les murs en trois dimensions. */
const {max,min,abs,cos,sin,hypot,PI}=Math;
const fs=require("node:fs"),path=require("node:path");
const dossier=path.resolve(__dirname,"../../../docs/cartes");
const Geo=require("../../../docs/cartes/lecteur/geometrie.js");
function coupe(o,u,v,marge=0){
  const [,x,y,w,b,t]=o,c=cos(t*PI/180),s=sin(t*PI/180);
  const local=([i,j])=>[(i-x)*c+(j-y)*s,(j-y)*c-(i-x)*s];
  const a=local(u),d=local(v);
  let debut=0,fin=1;
  for(let i=0;i<2;i++){
    const r=(i?b:w)/2+marge,delta=d[i]-a[i];
    if(delta===0){if(abs(a[i])>=r)return false;continue;}
    const p=(r-a[i])/delta,q=(-r-a[i])/delta;
    debut=max(debut,min(p,q));fin=min(fin,max(p,q));
    if(debut>=fin)return false;
  }
  return true;
}
function conflits(a,marge=0){
  const cas=[];
  // Indexer les segments. Les bâtiments sont contrôlés en
  // largeur sur tous leurs voisins, y compris au-delà d'une limite de case.
  const rues=require("./ruelles.cjs").quadrillage();
  for(const [indice,v] of a.voies.filter(v=>v.mode!=="combiné").entries()){
    if(["variable","souterrain","canal","nage","barque"].includes(v.mode))continue;
    const chemin=v.trace,m=v.largeur*marge;
    for(let j=1;j<chemin.length;j++){
      const u=chemin[j-1],z=chemin[j];
      rues.placer(u,z,m,{indice,u,z,m,tour:v.etapes?.includes("tour")});
    }
  }
  for(const [id,o] of a.objets.entries()){
    const [type,x,y,w,b]=o;
    if(["portail","arbre","pilier","fontaine","statue","horloge","puits","borne","dome"].includes(type))continue;
    const r=hypot(w,b)*.5,vus=new Set();
    for(const {indice,u,z,m,tour} of rues.voisins([x,y],[x,y],r)){
      if(vus.has(indice)||type==="tour"&&tour)continue;
      if(max(u[0],z[0])<x-r-m||min(u[0],z[0])>x+r+m||max(u[1],z[1])<y-r-m||min(u[1],z[1])>y+r+m)continue;
      if(!(a.disques.includes(type)?Geo.proche(x,y,u,z)<w/2+m:coupe(o,u,z,m)))continue;
      const cle=a.sites.find(p=>p.x===x&&p.y===y)?.id;
      cas.push([a.etage,cle||("E"+(id+1)),type,x,y,indice+1]);
      vus.add(indice);
    }
  }
  return cas;
}
if(require.main===module){
  const {lire}=require("./verifier.cjs");
  const selection=process.argv.slice(2).map(Number);
  const liste=selection.length?selection:fs.readdirSync(dossier).filter(v=>/^\d\d\d-v1$/.test(v)&&+v.slice(0,3)>2).map(v=>+v.slice(0,3));
  let n=0;
  for(let k of liste){
    const c=conflits(lire(k).a,Number(process.env.AINCRAD_MARGE||0));
    if(c.length)console.log(c.map(r=>r.join(" ")).join(" / "));
    n+=c.length;
  }
  console.log("À examiner",n);
}
module.exports={conflits,coupe};

"use strict";
// Les parties portées (toiles, passerelles, arcs) restent du dessin.
// Seuls les appuis et les volumes au sol occupent une emprise dans le relevé.
module.exports=function ouvrages(d,ajouter){
  const lieu=id=>d.sites.find(p=>p.id===id);
  const poser=(t,x,y,w,b,a=0)=>ajouter(t,x,y,w,b,a,true);
  if(d.etage===38){
    // Le pré est traversé par deux chemins. Laisser les passages libres,
    // écarter chaque fût des voisins et retenir cent assises après essai.
    const p=lieu("pres"),possibles=[];
    for(let i=0;possibles.length<100&&i<530;i++){
      const a=i*2.39996323,r=67+47*Math.sqrt(i)+15*Math.sin(i*53);
      const x=p.x+r*Math.cos(a),y=p.y+r*Math.sin(a)*.89;
      if(possibles.some(([u,v])=>Math.hypot(u-x,v-y)<43))continue;
      const diametre=19+6*Math.cos(i*13.73);
      if(ajouter("colombier",x,y,diametre,diametre,a))possibles.push([x,y]);
    }
    if(possibles.length!==100)throw Error("La centaine de colombiers n’est pas complète");
  }
  if(d.etage===98){
    // Gabarits du plan 098. Les trois portiques gardent le même jour libre de 12 m.
    for(const [type,,contour] of d.formes){
      if(type!=="dalle")continue;
      const [[x,y],,[u,v]]=contour,h=(v-y-12)/2;
      if(u<=x||h<=0)throw Error("Socle des portiques du 098");
      for(const z of [y+h/2,v-h/2])poser("pied-dore",(x+u)/2,z,u-x,h);
    }
  }
  if(d.etage===66){
    // Les lucarnes et les pinacles occupent la partie horizontale des
    // faîtes. Pas de maison flottante dans une noue.
    for(const voie of d.voies){
      if(voie.mode!=="rue")continue;
      for(let j=1;j<voie.points.length;j++){
        const [x,y]=voie.points[j-1],[u,v]=voie.points[j];
        const a=Math.atan2(v-y,u-x),l=Math.hypot(u-x,v-y);
        const c=Math.cos(a),s=Math.sin(a);
        for(let i=33;i<l-28;i+=77){
          for(let signe of [-1,1]){
            const p=x+c*i-s*signe*8,q=y+s*i+c*signe*8;
            poserSiLibre(p,q,signe===1&&j%3===0,a);
          }
        }
      }
    }
    function poserSiLibre(x,y,lucarne,a){
      if(d.sites.some(p=>Math.hypot(x-p.x,y-p.y)<p.rayon+12))return;
      // Sur les rampes les emprises basses restent à moins de 14 m de l'axe.
      if(d.voies.some(v=>v.mode==="rue"&&v.trace.some(z=>Math.hypot(x-z[0],y-z[1])<7)))return;
      if(lucarne)poser("lucarne",x,y,6,4,a);
      else poser("pinacle",x,y,2.4,2.4);
    }
    const p=lieu("plombs"),q=lieu("rose");
    for(let i=-5;i<=5;i++){
      if(!i)continue;
      poser("lucarne",p.x+12*i,p.y-8,6,4);
    }
    for(let i of [-1,1]){
      poser("contrefort",q.x+i*18,q.y,8,19);
      poser("pinacle",q.x+i*11,q.y+29,4.2,4.2);
    }
  }
  if(d.etage===65){
    for(const {x,y,rayon:r} of d.sites.filter(p=>p.dessin==="cour")){
      const a=r+35;
      for(let i of [-1,1])for(let j of [-1,1])poser("poivriere",x+i*a,y+j*a,23,23);
      for(let c of [-1,1])for(let j=-4;j<=4;j++){
        if(j===0)continue;
        const u=(a-16)*j/4.55;
        poser("merlon",x+u,y+c*a,17,11);
        poser("merlon",x+c*a,y+u,11,17);
      }
    }
    const p=lieu("soupiraux"),q=lieu("margelle"),b=lieu("biais");
    for(let i=-1;i<=1;i++)poser("soupirail",p.x+28*i,p.y-17-7*i,13,13);
    for(let i of [-1,1])poser("piedroit",q.x,q.y+i*13,14,9);
    poser("poivriere",b.x+16,b.y-25,24,24);
  }
  if(d.etage===36){
    const p=lieu("orgues"),q=lieu("loggia");
    for(let i=0;i<7;i++){
      const u=(i-3)*13,w=7.6+i*.44;
      poser("tuyau",p.x+u,p.y-25-u*.23,w,w);
    }
    poser("loge",q.x,q.y,15,7);
    const v=lieu("ecope");
    // Les nervures enjambent la voie, on enregistre leurs pieds latéraux.
    for(let j=0;j<6;j++){
      const t=(j-2.5)*11,x=v.x+t*.7,y=v.y-t;
      for(const i of [-1,1])poser("nervure",x+i*23,y+i*9,2.4,4,.41);
    }
  }
  if(d.etage===10){
    const p=lieu("etal"),q=lieu("cuves"),v=lieu("sechoirs");
    poser("echoppe",p.x,p.y,4.6,2.4);
    for(const i of [-1,0,1])poser("cuve",q.x+i*5,q.y-6,3.8,3.8);
    for(const i of [-1,1])for(const j of [-1,1])poser("poteau",q.x+i*9,q.y+j*10,.58,.58);
    // Deux groupes séparés par un large passage diagonal vers les champs.
    for(let i=-6;i<=6;i++)for(let j=-5;j<=5;j++){
      const x=v.x+i*38+(j%2)*6,y=v.y+j*19+Math.sin(i*.65)*8;
      if(Math.abs(x-v.x)<29&&Math.abs(y-v.y)<43)continue;
      if(Math.abs(i)+Math.abs(j)>9)continue;
      const a=.12*Math.cos(i*.65);
      const points=d.voies.filter(r=>r.etapes.includes(v.id));
      if(points.some(r=>r.trace.some(z=>Math.hypot(z[0]-x,z[1]-y)<28)))continue;
      poser("metier",x,y,29,2.4,a);
    }
  }
};

// Trois côtés de longueurs distinctes autour du grand pavement. Les
// extrémités des rangées laissent ouvertes les rues arrivant aux angles.
module.exports.quartier=function quartier(v,rue,ajouter,h){
  Object.assign(v,{rot:0,seuil:53});
  const coins=[[0,-101],[91,60],[-91,60]];
  function sommet(i,k){const [x,y]=coins[i%3];return [v.x+k*x,v.y+k*y];}
  for(let i=0;i<3;i++){
    const [x0,y0]=coins[i],[x1,y1]=coins[(i+1)%3];
    const a=Math.atan2(y1-y0,x1-x0);
    for(let j=0;j<5;j++){
      const k=1.20+.43*j,[x,y]=sommet(i,k),[u,t]=sommet(i+1,k);
      const longueur=Math.hypot(u-x,t-y),nb=Math.floor((longueur-24)/18.8);
      for(let b=0;b<nb;b++){
        if(b%7===5&&j>0)continue;
        const f=(b+.5)/nb;
        const X=x+(u-x)*f,Y=y+(t-y)*f;
        const largeur=h(11,16),prof=h(9,12);
        if(Math.hypot(X-v.x,Y-v.y)>v.r-11)continue;
        ajouter("toit",X,Y,largeur,prof,a);
      }
      if(j<4){
        const m=sommet(i,k+.2),n=sommet(i+1,k+.2);
        rue([m,n],j%2?3.5:5);
      }
    }
  }
};

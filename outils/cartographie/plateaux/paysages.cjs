"use strict";
/* Unités en mètres. Les courbes colorées épousent un relief ou un couvert.
   Seuls les casiers inscrits au champ d’eau peuvent créer des rives. */
const {sin,cos,hypot,abs,min,max,atan2,PI,sqrt,floor,round}=Math;
const {borne,lisse,hache}=require("../../../docs/cartes/lecteur/geometrie.js");
const rvb=s=>s.match(/../g).map(c=>parseInt(c,16));
const frac=x=>x-floor(x), proche=(a,b)=>lisse(1-abs(a)/b), pic=a=>1-abs(sin(a));
function couleur(d,noise) {
  const {famille,palette}=d.esquisse,R=d.rayon;
  const rampe=palette.map(rvb);
  const a={rampe};
  const soleil=(x,y)=>hache(floor(x),floor(y),d.etage)/4294967296;
  switch(famille){
    case "sel":
      a.bassins=["eb8398","c9c4a8","fcaea5","9fd0c8","eda2b3","9cccce"].map(rvb);
      a.casier=(x,y,k,eau,ids,route,terre)=>{
        const u=(x-.27*y)/292,v=(y+.22*x)/214;
        const o=floor(v),i=floor(u+.34*sin(o));
        const seuil=2.6-Math.hypot((x+2020)/560,(y-670)/514);
        if(seuil<0||eau[k]<47)return;
        const t=abs(frac(u+.34*sin(o))-.5)*292,j=abs(frac(v)-.5)*214;
        const q=max(t-133,j-94,t+j-210,19-route,10-terre,-seuil*470);
        if(q<eau[k]){eau[k]=q;ids[k]=1+floor(soleil(i,o)*6);}
      };
      a.patine=(x,y,t,g)=>lisse(3.1-hypot((x+2020)/560,(y-670)/514))*(-.78+.12*g);
      break;
    case "aiguille":{
      const crete=(x,y)=>pic((x-.51*y+100*sin(y/500))/366);
      a.relief=(x,y,u)=>44*crete(x,y)**5*lisse(.2+u+.44*cos(y/161));
      a.patine=(x,y,t,g)=>.61*crete(x,y)**3*(1+.2*g)-.39*lisse(.45-t)*(.7+.4*g);
      break;}
    case "papier":
      a.eau=[67,202,178];
      a.relief=(x,y,u,v)=>16*pic((y+.62*x+83*u)/148)**3;
      a.patine=(x,y,t,g,d,m,e)=>-.65*lisse(1-e/205)+.36*(g+.7)*m;
      break;
    case "cadran":{
      const ombre=(x,y)=>hypot(x-210,y+408)/390+sin(x/540)*.18;
      a.relief=(x,y)=>12*pic(PI*ombre(x,y))**4;
      a.patine=(x,y,t,g,j)=>{let k=ombre(x,y)+j*.013,p=cos(atan2(y+408,x-210)*48);
        return (sin(PI*k)**8*.38+.24*p+.18)*(t+.16)-.51*proche(frac(k)-.5,.04);};
      break;}
    case "calcite":
      a.eau=[148,255,247];
      a.bassins=["61d6d3","73cecf","6de5e7","a0f4e3"].map(rvb);
      a.casier=(x,y,k,eau,ids,route,terre)=>{
        const u=(x+1408)/410,v=(y+1012)/424;
        if(abs(v)>1.45||abs(u)>2)return;
        const s=u+.5*v, t=3.7*(v-.6*u+.27*sin(u*3));
        const i=round(t),j=round(s*1.7+.35*sin(i));
        const d=hypot((t-i)*1.12,(s*1.7+.35*sin(i)-j)*.9)-.45;
        const q=max(d*113,(hypot(s*.68,t*.22)-1)*220,12-route,3-terre);
        if(q<eau[k]){eau[k]=q;ids[k]=1+floor(soleil(i,j)*4);}
      };
      a.relief=(x,y,f,m,j,z)=>.85*(5*round(z/5)-z);
      a.patine=(x,y,t,g,d,m,e)=>-.67*lisse(1-e/146)+.51*pic(t*44+y/95)**3;
      break;
    case "fleurs-bleues":
      a.patine=(x,y,t,g,j,m,e,b)=>lisse(.73+(t-.51)*5+.54*sin(x/158-y/390)+g*.7)*(1-.62*b)*(j>.36?-.7:.76);
      break;
    case "levées":{
      const courbe=(x,y)=>(y+502*cos((x-100)/1063)+225*sin((x+y)/641)+.000041*y*y)/824;
      const levee=(x,y)=>{
        const t=courbe(x,y),range=floor(t+.5);
        return lisse(1.7-abs(range-t)*7.4)*lisse(1.7*sin(x/899+range*1.6)+1.2);
      };
      a.relief=(x,y,u)=>25*levee(x,y)*(1+.24*u);
      a.patine=(x,y,t,g)=>-.48*levee(x,y)+.33*lisse(.58-t+g);
      break;}
    case "filets":
      a.eau=[69,210,212];
      a.relief=(x,y,u)=>18*pic((y-.9*x+250*u)/111)**5;
      a.patine=(x,y,t,g,j)=>-.35*lisse(1-abs(sin((x+y)/357+g*.6))*1.6)+.76*lisse(1.7*j-.22)*lisse(1.1-g*1.6);
      break;
    case "tessons":{
      const b=(x,y)=>.29*pic(x/62+y/128)**4+.52*pic(y/205-x/96)**5;
      a.relief=(x,y,u,g)=>20*b(x,y)*(.77+.23*g);
      a.patine=(x,y,t,g,j)=>-b(x,y)*t+.66*lisse(j*2.7-.64)*lisse(t+.12);
      break;}
    case "nasses":
      a.eau=[89,188,177];
      a.relief=(x,y,g)=>4*pic(x/63+g*1.6)**3;
      a.patine=(x,y,t,g,j,m,e)=>-.55*lisse(1-e/125)+.51*pic((x+abs(y+231)+j*70)/90)**2;
      break;
    case "coquille":{
      a.eau=[46,165,190];
      const strie=(x,y)=>{const u=x+2440,v=y-286;return hypot(u,v)/69-2*atan2(v,u);};
      // Le chemin de la laisse de mer n'existe qu'à marée basse.
      // Tenir compte du même lacet que sur la carte, sans assécher l'eau autour de l'île.
      const lacet=d.voies.find(v=>v.mode==="variable").points;
      a.casier=(x,y,k,eau)=>{
        if(x>720||x< -2370||abs(y)>620)return;
        let dist=1e5;
        for(let i=1;i<lacet.length;i++){
          const [u,v]=lacet[i-1],[a,b]=lacet[i],dx=a-u,dy=b-v;
          const t=borne(((x-u)*dx+(y-v)*dy)/(dx*dx+dy*dy));
          dist=min(dist,hypot(x-u-t*dx,y-v-t*dy));
        }
        eau[k]=max(eau[k],93+14*sin(x/180)+44*sin(x/327)**2-dist);
      };
      a.relief=(x,y)=>9*pic(strie(x,y))**2*proche(x+2410,1240);
      a.patine=(x,y,t,g,j,m,e)=>-.65*pic(strie(x,y))**3*proche(x+2510,1255)-.28*lisse(1-e/170)+.36*lisse(.8-t+g);
      break;}
  }
  return a;
}
module.exports=couleur;

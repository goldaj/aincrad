"use strict";
/* Rues de quartier. Les emprises s'arrêtent à la façade. Les petits ponts
   sont des dessins de traverses, distincts des itinéraires d'étage. */
const {max,min,sin,cos,hypot,floor,ceil,sqrt,atan2,PI,abs}=Math;
const {proche,cent,melange,courbe}=require("../../../docs/cartes/lecteur/geometrie.js");
function quadrillage(){
  const cases=new Map();
  function visiter(a,b,m,fn){
    const bas=floor((min(a[0],b[0])-m)/40),haut=floor((max(a[0],b[0])+m)/40);
    for(let i=bas;i<=haut;i++){
      const g=floor((min(a[1],b[1])-m)/40),d=floor((max(a[1],b[1])+m)/40);
      for(let j=g;j<=d;j++)fn(i*5000+j);
    }
  }
  return {
    placer(a,b,m,p){visiter(a,b,m,k=>{if(!cases.has(k))cases.set(k,[]);cases.get(k).push(p);});},
    voisins(a,b,m){
      const ps=new Set();visiter(a,b,m,k=>{for(const t of cases.get(k)||[])ps.add(t);});return ps;
    }
  };
}
// Distance d'entrée et de sortie sur la droite du segment, en mètres.
// Une petite garde évite de rogner l'encadrement au centimètre d'arrondi.
function facade(q,disque,x,y,dx,dy,m){
  const [,u,v,w,h,ang]=q;
  if(q[0]==="gradins"){
    const X=(x-u)/(w/2+m),Y=(y-v)/(h/2+m),U=dx/(w/2+m),V=dy/(h/2+m);
    const a=U*U+V*V,b=X*U+Y*V,c=X*X+Y*Y-1;
    const delta=b*b-a*c;
    return delta>0?[(-b-sqrt(delta))/a,(-b+sqrt(delta))/a]:null;
  }
  if(disque){
    const long=(u-x)*dx+(v-y)*dy,lat=(u-x)*dy-(v-y)*dx;
    const c=(w/2+m)**2-lat*lat;
    return c>0?[long-sqrt(c),long+sqrt(c)]:null;
  }
  const theta=ang*PI/180,c=cos(theta),s=sin(theta);
  let de=-Infinity,a=Infinity;
  for(const [i,j,r] of [[c,s,w/2+m],[-s,c,h/2+m]]){
    const pos=(u-x)*i+(v-y)*j,dir=dx*i+dy*j;
    if(abs(dir)<1e-10){if(abs(pos)>=r)return null;continue;}
    const milieu=pos/dir,ecart=abs(r/dir);
    de=max(de,milieu-ecart);a=min(a,milieu+ecart);
    if(de>=a)return null;
  }
  return [de,a];
}
// Interpolation du champ en plan. Le niveau d'un pavement au ras de la
// rivière ne suffit pas pour décider qu'une rue se trouve dans l'eau.
function rive(ch,x,y){
  const {R,N,eau}=ch;
  const u=(x+R)/10,v=(y+R)/10,i=floor(u),j=floor(v),k=i+j*N;
  if(i<0||j<0||i>=N-1||j>=N-1)return 1e5;
  return melange(melange(eau[k],eau[k+1],u-i),melange(eau[k+N],eau[k+1+N],u-i),v-j);
}
function decouper(d,objects,rues,ch){
  const cadastre=quadrillage(),axes=quadrillage();
  for(const q of objects){
    const [type,x,y,w,b]=q;
    if(["portail","arbre","pilier","fontaine","statue","horloge","puits","borne","dome"].includes(type))continue;
    cadastre.placer([x,y],[x,y],hypot(w,b)/2,q);
  }
  // Deux édifices de la couche des lieux ont des gradins, sans
  // empreinte de toit. La galerie du 075 a sa propre voie de service.
  for(const p of d.sites){
    const {x,y,rayon:r}=p,nom=d.etage+"/"+p.id;
    if(nom!=="75/colisee"&&nom!=="4/theatre")continue;
    cadastre.placer([x,y],[x,y],r,["gradins",x,y,2*r,nom==="75/colisee"?1.58*r:2*r,0]);
  }
  for(const v of d.voies){
    if(["variable","souterrain","canal","nage","barque"].includes(v.mode))continue;
    for(let i=1;i<v.trace.length;i++){
      const a=v.trace[i-1],b=v.trace[i];
      axes.placer(a,b,v.largeur/2,[a,b,v.largeur]);
    }
  }
  const resultat=[];
  for(const v of rues){
    const p=v.trace,w=v.largeur,borne=[0],obstacles=[],eaux=[];
    let entree,dist=0;
    for(let j=1;j<p.length;j++){
      const [x,y]=p[j-1],[u,b]=p[j],l=hypot(u-x,b-y);
      borne.push(dist+l);
      if(!l)continue;
      const dx=(u-x)/l,dy=(b-y)/l;
      for(const q of cadastre.voisins(p[j-1],p[j],w*.5+.4)){
        const coupe=facade(q,d.disques.includes(q[0]),x,y,dx,dy,w*.5+.4);
        if(coupe&&coupe[0]<l&&coupe[1]>0)obstacles.push([dist+max(0,coupe[0]),dist+min(l,coupe[1])]);
      }
      if(v.mode!=="passerelle"){
        const nb=ceil(l);
        for(let i=0;i<nb;i++){
          const a=(i+.5)*l/nb;
          const mouille=rive(ch,x+a*dx,y+a*dy)<w*.5+.82;
          if(mouille&&entree===undefined)entree=dist+i*l/nb;
          if(!mouille&&entree!==undefined){eaux.push([entree,dist+i*l/nb]);entree=undefined;}
        }
      }
      dist+=l;
    }
    if(entree!==undefined)eaux.push([entree,dist]);
    if(dist<=0)continue;
    function point(m){
      if(m<=0)return p[0];
      if(m>=dist)return p.at(-1);
      const i=borne.findIndex(z=>z>=m),t=(m-borne[i-1])/(borne[i]-borne[i-1]);
      return [0,1].map(k=>cent(melange(p[i-1][k],p[i][k],t)));
    }
    function morceau(de,a,mode=v.mode){
      if(a-de<max(2,w*.82))return;
      const trace=[point(de)];
      for(let j=1;j<p.length-1;j++)if(borne[j]>de+.05&&borne[j]<a-.05)trace.push(p[j]);
      trace.push(point(a));
      resultat.push({mode,largeur:w,trace});
    }
    if(!obstacles.length&&!eaux.length){resultat.push(v);continue;}
    // À Lindarth, les petites rues butent sur les quais. Les prolongements
    // du quadrillage traversent l'eau seulement en dehors d'un autre pont.
    for(const [de,a] of eaux){
      if(v.mode==="rue"&&(d.etage===48||d.etage===75)&&a-de>=8&&a-de<=74&&de>=9&&dist-a>=9){
        const c=point((de+a)/2),b=point(de),u=point(a);
        const surAxe=[...axes.voisins(c,c,w/2+2)].some(([q,r,m])=>proche(...c,q,r)<(w+m)/2+2);
        if(!surAxe&&rive(ch,...c)<-2&&hypot(u[0]-b[0],u[1]-b[1])>.96*(a-de)&&
            !obstacles.some(([i,j])=>i<a+2&&j>de-2))morceau(de,a,"passerelle");
      }
      obstacles.push([de,a]);
    }
    obstacles.sort((a,b)=>a[0]-b[0]);
    let dernier=0;
    for(const [a,b] of obstacles){morceau(dernier,a);dernier=max(dernier,b);}
    morceau(dernier,dist);
  }
  return resultat;
}

// Rovia. De part et d'autre des six canaux, le trottoir blanc
// dessert les façades. Un pont au milieu de l'îlot laisse les angles libres.
// L009, L010 et L020 fixent les usages, le détail des îlots est proposé.
function rovia(v,rue,ajouter,h){
  const {x,y,r}=v,pas=r/2;
  for(let axe of [0,1]){
    const placer=(u,z)=>axe?[x+z,y+u]:[x+u,y+z];
    for(let i of [-1,0,1]){
      const rive=i?9.8:14.5;
      for(let sens of [-1,1])rue([placer(i*pas+sens*rive,-r+6),placer(i*pas+sens*rive,r-6)],i?4.5:6.5,"quai");
      for(let j of [-1.5,-.5,.5,1.5]){
        const u=j*pas;
        if(!i&&abs(j)>1)continue;
        rue([placer(i*pas-rive,u),placer(i*pas+rive,u)],i?4.4:5.2,"passerelle");
      }
    }
  }
  for(let i of [-1.5,-.5,.5,1.5])for(let j of [-1.5,-.5,.5,1.5]){
    const u=x+i*pas,z=y+j*pas;
    const parc=i===1.5&&j===-1.5;
    for(let dir of [0,1]){
      const placer=(e,a)=>dir?[u+a,z+e]:[u+e,z+a];
      const cale=dir===1&&i===-.5&&j===1.5;
      if(!parc)rue([placer(cale?0:-67,0),placer(67,0)],3.3);
      for(let signe of [-1,1]){
        const face=(dir?i:j)+signe*.5,ext=abs(face)===2;
        const retrait=ext?15.6:face===0?26:21.8;
        const long=pas/2-retrait;
        for(let cote of [-1,1]){
          const nombre=dir?3:4;
          for(let k=0;k<nombre;k++){
            const t=cote*(10+k*15+h(-1,1)),a=signe*(long+h(-.9,.9));
            if(h()<.078)continue;
            const [px,py]=placer(t,a);
            if(!face&&hypot(px-x,py-y)<56)continue;
            ajouter(h()<.067?"arbre":"toit",px,py,h(9.2,12.7),h(11,14.2),dir*PI/2);
          }
          if(!dir){
            const [px,py]=placer(cote*h(18,33),signe*h(18,33));
            const jardin=h()<.45||parc;
            ajouter(jardin?"arbre":"toit",px,py,jardin?9:15,jardin?9:13,h(-.09,.09));
          }
        }
      }
    }
  }
}
// Suribus. Les deux alignements suivent le même lit que le dessin fin.
// Les quatre petits ponts et les terrasses sont des hypothèses autour du
// seul tablier coté, sur le grand itinéraire. L021 à L023.
function suribus(d,v,rue,ajouter,h){
  v.seuil=12;
  const {x,y,r}=v;
  const lit=courbe(d.rivieres.find(([w])=>w===24)[1],6);
  function centre(z){
    const i=lit.findIndex((p,j)=>j&&lit[j-1][1]<=z&&p[1]>=z);
    if(i<0)throw Error("La rivière de Suribus ne rejoint plus le quartier");
    const a=lit[i-1],b=lit[i];
    return melange(a[0],b[0],(z-a[1])/(b[1]-a[1]));
  }
  const pos=(u,z)=>[cent(centre(z)+u),z];
  const bras=[-151,-94,32,104];
  for(let b of bras)rue([pos(-19,y+b),pos(19,y+b)],b===32?5:3.5,"passerelle");
  for(let sens of [-1,1]){
    for(let [dist,w] of [[19,6],[66,4],[114,3.8],[156,3.2]]){
      const ext=dist===19?216:dist===66?188:dist===114?146:104;
      const trace=[];
      for(let b=-ext;b<=ext;b+=4){
        const p=pos(sens*(dist+(dist===19?0:4*sin(b/36+dist))),y+b);
        if(hypot(p[0]-x,p[1]-y)<r+18)trace.push(p);
      }
      rue(trace,w,dist===19?"quai":"rue");
    }
    for(let b of [...bras,161]){
      const ext=sqrt(r*r-b*b);
      rue([pos(sens*19,y+b),pos(sens*91,y+b),[x+sens*ext,y+b+(b===161?0:sens*h(-10,10))]],4);
    }
    for(let t of [33,52,81,98,128,143,171,190,206]){
      for(let b=-203+h(0,8);b<214;b+=h(15.6,20.2)){
        if(bras.some(a=>abs(a-b)<10)||abs(161-b)<10||abs(-40-b)<10)continue;
        const z=cent(y+b),a=atan2(centre(z+6)-centre(z-6),12);
        const [px,py]=pos(sens*(t+h(-1,1)+(t>=52?2.8*sin(b/36+66):0)),z);
        if(hypot(px-x,py-y)>r-8)continue;
        const vert=h()<.1;
        ajouter(vert?"arbre":"toit",px,py,vert?8:h(10,14),vert?8:h(11.5,15),PI*.5-a);
      }
    }
  }
}

// Algade. Les quatre chaussées restent droites (L004). Par quartier, des
// ruelles d'écartement variable se ramifient. Une ruelle peut finir dans
// un îlot. Le texte ne donne ni le rayon marchand ni un cadastre.
function algade(v,rue,ajouter,h){
  const {r,seuil}=v;
  const interp=(a,b,t)=>[melange(a[0],b[0],t),melange(a[1],b[1],t)];
  for(const sx of [-1,1])for(const sy of [-1,1]){
    function lignes(){
      const a=[0];
      while(a.at(-1)<r+35)a.push(a.at(-1)+h(34,66));
      return a;
    }
    const l=lignes(),b=lignes(),t=h(0,6),q=h(0,6);
    const sommets=b.map(y=>l.map(x=>{
      if(!x||!y)return [sx*x,sy*y];
      const m=min(x/110,y/110,1);
      const dx=m*(18*sin(y/70+t)+21*sin(y/155+x/175)+h(-6,6));
      const dy=m*(15*cos(x/65+q)+16*sin(x/108+y/170+q)+h(-6,6));
      return [sx*(x+dx),sy*(y+dy)];
    }));
    // Couper les deux extrémités au cercle marchand. Les rares rues
    // recourbées près de la limite peuvent en ressortir.
    function traverse(a,b,w){
      const vx=b[0]-a[0],vy=b[1]-a[1],len2=vx*vx+vy*vy;
      const t=-(a[0]*vx+a[1]*vy)/len2,d=t*t+(r*r-a[0]**2-a[1]**2)/len2;
      if(d<=0)return;
      const u=max(0,t-sqrt(d)),v=min(1,t+sqrt(d));
      if((v-u)*sqrt(len2)>3)rue([interp(a,b,u),interp(a,b,v)],w);
    }
    for(let i=0;i<l.length-1;i++)for(let j=0;j<b.length-1;j++){
      const a=sommets[j][i],b0=sommets[j][i+1],c=sommets[j+1][i+1],d=sommets[j+1][i];
      const coins=[a,b0,c,d];
      if(coins.every(p=>hypot(...p)>r+35))continue;
      if(i){
        const w=i%4===0?4.8:2.8;
        traverse(a,h()<.12&&w<4?interp(a,d,h(.43,.75)):d,w);
      }
      if(j){
        const w=j%4===0?5.4:3;
        traverse(a,h()<.16&&w<4?interp(a,b0,h(.28,.74)):b0,w);
      }
      const premier=h()<.5?0:1;
      for(let f of [0,2,1,3]){
        const face=(premier+f)%4;
        const u=coins[face],z=coins[(face+1)%4],U=coins[(face+3)%4],Z=coins[(face+2)%4];
        const long=hypot(u[0]-z[0],u[1]-z[1]),angle=Math.atan2(z[1]-u[1],z[0]-u[0]);
        const grand=face===0&&!j||face===3&&!i;
        const n=max(1,floor(long/h(8.7,10.6)));
        for(let k=0;k<n;k++){
          const pct=(k+.5)/n,e=interp(u,z,pct),l=interp(U,Z,pct);
          const hauteur=hypot(e[0]-l[0],e[1]-l[1]);
          const cote=grand?h(14.7,16.3):h(10.3,12.4);
          if(cote>.49*hauteur||!grand&&h()<.055)continue;
          const p=interp(e,l,cote/hauteur),rho=hypot(...p);
          if(rho>r-7||rho<seuil+6)continue;
          const w=min(long/n-1.6,h(7.7,11.6)),b=h(9.7,14.6);
          ajouter("toit",...p,w,b,angle+h(-.032,.032));
        }
      }
      const centre=interp(interp(a,c,.5),interp(b0,d,.5),.5);
      if(hypot(...centre)<r-15&&hypot(...centre)>seuil+7&&h()<.66)
        ajouter(h()<.3?"arbre":"toit",...centre,9,10,t*.4+q*.5);
    }
  }
}
module.exports={decouper,rovia,suribus,algade,quadrillage};

"use strict";
const Geo=require("../../../docs/cartes/lecteur/geometrie.js");
const {abs,sin,cos,min,max,sqrt,hypot,floor,ceil,round,PI,atan2}=Math;
const {borne,lisse,melange,hache,alea,courbe,graine}=Geo;
const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib");
const grille=require("../grille.cjs");
const {createCanvas}=require("@napi-rs/canvas");

// Terre à l'ombre et au soleil, roches sombres et claires, famille de frondaisons.
const milieux={
  foret:["245950","adc963","536061","c1c19d",1],
  pins:["224545","82a25e","465362","a7a79b",2],
  brume:["235b58","95c985","506575","c2cda7",1],
  pres:["57834e","e3d777","70685d","d7b783",3],
  cote:["638950","dfdc8d","695649","f0d7a4",3],
  fleurs:["699750","e9e277","6d7664","dfd2ad",4],
  bleu:["478176","a6cdc4","525a6b","b3c2c5",2],
  roc:["685945","d7bb79","554958","c6aa92",6],
  ruines:["757349","d5c285","57565c","cbb58e",6],
  aride:["875333","f8ce77","603c3a","d6975f",7],
  sable:["c78945","fff0b0","965339","ffcc77",7],
  glacier:["748997","f5faff","394865","b1bed2",8],
  givre:["607e82","e0eddf","4e576a","c3cccc",8],
  neige:["92afbe","fffff5","505a6d","e1e9e5",8],
  marais:["305b59","a9bb5e","444f50","aab486",9],
  jonc:["508573","c5c261","595b54","b2aa87",9],
  canyon:["7c6844","debd76","663e39","d49967",7],
  craie:["729a63","f7e6a3","746a6d","fff1d2",3],
  cuivre:["98502f","e9b964","683e44","ca9160",5],
  lande:["665671","ccac9b","554b65","c9a98b",5],
  automne:["8b6636","ead473","704e45","e1bf8c",5],
  cendre:["50465a","a5978d","383143","b39d91",6],
  verger:["619049","d4e064","796857","d3c591",3],
  basalte:["554d52","ac9273","332c41","ac9083",6],
  jardin:["42855e","c3db75","757367","e3daba",4],
  glace:["66a1b7","cefffe","547791","cbf9ff",8],
  garance:["867033","efd481","915039","efd6a5",3],
  plume:["639787","f9ecbb","687278","eee9d9",3],
  tourbe:["304a43","8b9961","253946","94a69f",6],
  ardoise:["273356","8199ad","273150","d7d4be",6],
};
const palette=Object.values(milieux).map(v=>v.slice(0,4).map(s=>s.match(/../g).map(c=>parseInt(c,16))));
const liste=Object.keys(milieux);
const indice=s=>{const k=liste.indexOf(s);if(k<0) throw Error("Milieu inconnu "+s);return k;};
const familles=Object.values(milieux).map(v=>v[4]);

// Une même phase pour la courbure du terrain et les épis vus depuis le ciel.
function plis(x,y){
  return (y-.24*x+129*sin(x/500+y/1100)+92*sin(y/391)
    +57*sin((x+y)/287)+65*cos(y/371-x/498)+97*cos(x/274-y/769))/49;
}
function bruit(sel){
  const t=new Float32Array(512*512),h=alea(sel);
  for(let i=0;i<t.length;i++) t[i]=h(-1,1);
  return (x,y)=>{
    let a=floor(x),b=floor(y),u=x-a,v=y-b;
    u=u*u*(3-2*u);v=v*v*(3-2*v);
    let j=(b&511)*512,k=((b+1)&511)*512,p=a&511,q=(a+1)&511;
    return melange(melange(t[j+p],t[j+q],u),melange(t[k+p],t[k+q],u),v);
  };
}
function champ(d) {
  const R=d.rayon,N=R/5+1,nb=N*N, noise=bruit(d.etage*27183+4271);
  const F=(v=0)=>new Float32Array(nb).fill(v);
  const z=F(),crag=F(),eau=F(1000),routes=F(2000),terres=F(2000),force=F(),type=new Uint8Array(nb),
        texture=F(),densite=F(),frange=F(),rug=F(),cime=F(),ancrage=F(),sec=F();
  const fond=indice(d.sol.biome);
  const dessin=d.esquisse?require("./paysages.cjs")(d,noise):null;
  const casiers=dessin?.casier?new Uint8Array(N*N):null;
  function parcourir(x,y,u,v,fn){
    const l=max(0,floor((x+R)/10)),r=min(N-1,ceil((u+R)/10));
    for(let j=max(0,floor((y+R)/10));j<=min(N-1,ceil((v+R)/10));j++){
      for(let i=l;i<=r;i++) fn(i*10-R,j*10-R,i+j*N);
    }
  }
  // Champ de distance aux chaînes, aux chemins et aux cours d'eau.
  function trait(tab,points,w,limite,step=45,fixe=false) {
    const ligne=points.length>1?courbe(points,step,fixe):[points[0],points[0]];
    const h=w+limite;
    for(let i=1;i<ligne.length;i++){
      const [x,y]=ligne[i-1],[u,v]=ligne[i],dx=u-x,dy=v-y,n=dx*dx+dy*dy||1;
      parcourir(min(x,u)-h,min(y,v)-h,max(x,u)+h,max(y,v)+h,(a,b,k)=>{
        const t=borne(((a-x)*dx+(b-y)*dy)/n),p=a-x-dx*t,q=b-y-dy*t;
        tab[k]=min(tab[k],sqrt(p*p+q*q)-w);
      });
    }
  }
  function ellipse(arr,fn) {
    const [mode,m,n,a,b,deg]=arr,r=max(a,b)*1.45+130;
    let c=cos(deg*PI/180),s=sin(deg*PI/180);
    const fixe=["bassin","douve","ile-nette","rond","intact"].includes(mode);
    const bord=fixe?0:min(a,b)*(mode==="couronne"||mode==="ile-ronde"?.044:mode==="marais"?.43:.23);
    parcourir(m-r,n-r,m+r,n+r,(x,y,k)=>{
      const u=((x-m)*c+(y-n)*s)/a, v=((y-n)*c-(x-m)*s)/b;
      let dst=(sqrt(u*u+v*v)-1)*min(a,b);
      if(mode==="etoile")dst+=min(a,b)*(.16+.16*cos(5*atan2(v,u)-1.4));
      if(!fixe&&mode!=="etoile"&&abs(dst)<max(a,b)*.7+160){
        dst+=bord*(noise(4*u+11,4*v-5)*.49+noise(9*u,9*v)*.21+noise(19*u,19*v)*.09+noise(1.7*u,1.7*v)*.73);
      }
      fn(dst,k,x,y);
    });
  }
  for(const [w,p] of d.rivieres) trait(eau,p,w/2,125,24);
  for(const v of d.voies) if(v.mode==="canal") trait(eau,v.points,v.largeur/2,125,16);
  for(const a of d.lacs) ellipse(a,(v,k)=>{
    if(a[0].startsWith("ile")) eau[k]=max(eau[k],-v);
    else eau[k]=min(eau[k],v);
  });
  for(const v of d.voies){
    if(["barque","canal","nage"].includes(v.mode)) {
      // Les traversées nautiques ne taillent pas un chemin au fond du lac.
    }else if(!["souterrain","variable"].includes(v.mode)){
      trait(routes,v.points,v.largeur/2,96,16,v.mode==="rue");
    }
  }
  for(const v of d.villes) {
    const {x,y,r,style}=v;
    parcourir(x-r-90,y-r-90,x+r+90,y+r+90,(u,v,k)=>{
      const d=["carre","damier","quais","bastide"].includes(style)?max(abs(u-x),abs(v-y)):hypot(x-u,y-v);
      terres[k]=min(terres[k],d-r);
    });
  }
  for(const p of d.sites){
    if(["bois","pic","eau","mare","champ","chute","plage","pont","brume","vue","roc","rivage","ile","val","foret","roseaux","marais","bosquet"].includes(p.dessin))continue;
    const r=p.rayon,c=1.35*r+18;
    parcourir(p.x-c,p.y-c,p.x+c,p.y+c,(x,y,k)=>{
      const u=hypot(x-p.x,y-p.y);
      terres[k]=min(terres[k],u-r);
      if(["sources","source","gorge"].includes(p.dessin)) routes[k]=min(routes[k],u-r);
    });
  }
  if(d.esquisse)for(const p of d.sites){
    if(!["phare","moulin","auberge","maison","forge","boutique","grenier","temple","hangar","ferme","kiosque","chalet","ecurie","hotel","eglise","dome"].includes(p.dessin))continue;
    const r=p.rayon*4.2+32;
    parcourir(p.x-r,p.y-r,p.x+r,p.y+r,(x,y,k)=>{terres[k]=min(terres[k],hypot(x-p.x,y-p.y)-r);});
  }
  if(d.etage===65)for(const [type,w,p] of d.formes){
    if(["aile","rempart"].includes(type))trait(terres,p,w*.57,45,20,true);
  }
  for(const [mode,w,H,p] of d.massifs){
    const dist=F(1e6);
    trait(dist,p,0,w*1.6,max(w*.52,110));
    for(let k=0;k<nb;k++){
      if(dist[k]>1.59*w) continue;
      const x=(k%N)*10-R,y=floor(k/N)*10-R;
      let b=noise(x/510,y/510)*.55+noise(x/196,y/196)*.26+noise(x/70,y/70)*.11+noise(x/31,y/31)*.045;
      let u=dist[k]/w;
      let v=u+b*min(.62,u*.88);
      const cassure=abs(noise(x/157+b*.68,y/145-b*.85)+noise(x/57,y/57)*.29+noise(x/26,y/26)*.12);
      const strie=1-.29*cassure;
      const relief=mode==="table" ? lisse((.94-v)/.30)*(.96+b*.05) :
        mode==="colline" ? lisse(1-v*.9)*(.84+b*.24) :
        mode==="talus" ? lisse((1-u)/.48) :
        mode==="dune" ? lisse(1-v)*(.78+.14*sin(x/48+y/205+b*.48)) :
        mode==="cratere" ? lisse(1-abs(v-.73)*3.3)*strie :
        mode==="pic" ? (1-lisse(v*.99))*(1.04-.37*u+b*.42)*strie :
        (1-lisse(v*.9))*(.92-.22*u+b*.31)*strie;
      if(H>0) cime[k]=max(cime[k],H*relief);
      else ancrage[k]=min(ancrage[k],H*relief);
      if(!["colline","dune","talus"].includes(mode)) crag[k]=max(crag[k],borne(relief*1.35));
    }
  }
  // Le milieu s'applique par touches. La direction locale ne dépend pas du bord du cadre.
  type.fill(fond);
  if(d.etage===6){
    const secteurs=["foret","aride","marais","basalte","sable"].map(indice);
    parcourir(-R,-R,R,R,(x,y,k)=>{
      const a=atan2(y,x)*180/PI;
      const i=a < -162?2:a < -96?1:a < -16?0:a<53?4:a<127?3:2;
      type[k]=secteurs[i];
      force[k]=lisse((hypot(x,y)-400)/140);
    });
  }
  for(const a of d.zones){
    const id=indice(a[0]);
    ellipse(a,(dist,k)=>{
      const v=lisse(.5-dist/min(340,max(30,min(a[3],a[4])*.45)));
      if(v>force[k]*.77){type[k]=id;force[k]=v;}
    });
  }
  const {niveau,force:ampleur,bois}=d.sol;
  const cours=d.sites.filter(p=>p.dessin==="cour"&&d.etage===65);
  parcourir(-R,-R,R,R,(x,y,k)=>{
    const dx=noise(x/1280+17,y/1280)*244+noise(x/282,y/282)*44;
    const dy=noise(x/1050,y/1050-81)*222+noise(x/267-991,y/267)*42;
    const u=x+dx,v=y+dy;
    const grand=noise(u/1090,v/1090),moyen=noise(u/421,v/421);
    const fin=noise(u/145,v/145),finesse=noise(u/64,v/64),grain=noise(x/26,y/26);
    const variations=.69*grand+.32*moyen+.127*fin+.043*finesse+.02*grain;
    const brut=niveau+ampleur*(.43+.71*variations)+cime[k]+ancrage[k];
    let distance=eau[k];
    const col=lisse((routes[k]+2)/(crag[k]>.1?88:24));
    let forme=brut-(1-col)*cime[k]*.67;
    if(dessin){
      if(dessin.relief)forme+=dessin.relief(x,y,grand,moyen,fin,brut)*lisse((min(routes[k],terres[k])+6)/88);
      if(casiers){dessin.casier(x,y,k,eau,casiers,routes[k],terres[k]);distance=eau[k];}
    }
    if(d.etage===36){
      // Crêtes longues et dissymétriques, adoucies à l'approche des rues.
      const pli=plis(x,y)+.34*grand;
      const hauteur=1-abs(sin(pli*.5));
      forme+=(9+19*lisse(.33+grand+moyen))*hauteur*hauteur*lisse((routes[k]+7)/97)*lisse((hypot(x-300,y+400)-280)/160);
    }
    const rivage=lisse(max(0,distance)/max(42,min(195,forme*1.1+15)));
    z[k]=borne(melange(1,forme,rivage),-50,569);
    // La grille porte les fonds à ciel ouvert des trois cours.
    // Les murs et les marches détaillées appartiennent au plan rapproché.
    if(d.etage===65)for(const p of cours){
      const bord=max(abs(x-p.x),abs(y-p.y))-p.rayon;
      if(bord>83)continue;
      terres[k]=min(terres[k],bord-48);
      const fond={haute:48,moyenne:30,basse:12}[p.id];
      const mur=melange(fond,63,lisse((bord+18)/30));
      z[k]=melange(mur,z[k],lisse((bord-61)/22));
      crag[k]=max(crag[k],lisse((40-abs(bord))/30));
    }
    // Une coupure sombre à huit pans autour du terre-plein du palais.
    // Les deux tabliers sont superposés à ce fond de terrain.
    if(d.etage===100){
      const a=abs(x),b=abs(y),limite=max(a-320,b-320,(a+b-489)*.7071);
      if(limite<165){
        const fond=melange(5,forme,lisse((limite-105)/60));
        z[k]=melange(38+noise(x/130,y/130),fond,lisse((limite-14)/27));
        if(limite<32)terres[k]=min(terres[k],limite-22);
        if(limite<144)crag[k]=lisse((limite-12)/32)*lisse((148-limite)/33);
      }
    }
    const famille=familles[force[k]>(hache(x,y,131)/4294967296*.7+.15)?type[k]:fond];
    texture[k]=.56+.23*moyen+.19*fin+.109*finesse+.09*grain+.10*grand;
    const tache=.43*noise(u/290+66,v/310)+.29*fin+.21*finesse+.08*grain+.19*grand-.22*moyen;
    let dens=bois/100;
    if(type[k]!==fond) dens=melange(dens,[0,.82,.71,.22,.11,.44,.03,.04,.27,.25][familles[type[k]]],force[k]);
    densite[k]=d.etage===66?0:borne((dens+tache-.345)*1.55);
    rug[k]=grain;
    frange[k]=famille;
    sec[k]=lisse((min(routes[k],terres[k])-2)/14);
  });
  if(d.etage===66){
    // L'extrados est approché par un demi-ovale. Les épaisseurs, l'intrados
    // et les volumes sous les toits restent indéterminés. La maille des rues
    // sera redressée après celle des berceaux.
    for(const [type,w,[[x,y],[u,v]]] of d.formes){
      if(type!=="voute")continue;
      const r=w/2,long=hypot(u-x,v-y),c=(u-x)/long,s=(v-y)/long;
      parcourir(min(x,u)-r,min(y,v)-r,max(x,u)+r,max(y,v)+r,(a,b,k)=>{
        const arc=abs((a-x)*s-(b-y)*c),avance=(a-x)*c+(b-y)*s;
        if(arc>r||avance<0||avance>long)return;
        z[k]=max(z[k],17+43*sqrt(1-(arc/r)**2));
        terres[k]=-1;
      });
    }
  }
  // Un emplacement par cellule. Le voisinage peut être redessiné sans déplacer le couvert.
  const semis=new Uint8Array(nb),pente=F(),soleil=F();
  for(let j=0;j<N;j++) for(let i=0;i<N;i++){
    const k=j*N+i, x=i*10-R,y=j*10-R;
    const dx=((z[k+(i+1<N?1:0)]-z[k-(i?1:0)])/20),dy=((z[k+(j+1<N?N:0)]-z[k-(j?N:0)])/20);
    const m=sqrt(dx*dx+dy*dy);
    pente[k]=m;
    const lum=(1+1.32*dx+1.48*dy)/sqrt(1+dx*dx+dy*dy);
    let ombre=0;
    for(let a=1;a<min(i,j,30);a+=a<5?1:3)
      ombre=max(ombre,borne((z[k-a*N-a]-z[k])/(a*14)-.51));
    soleil[k]=borne(.77+.24*lum-.32*ombre,.41,1.32);
    if(x*x+y*y>(R-11)**2||eau[k]<6||terres[k]<8||routes[k]<8||d.etage===66) continue;
    const [a,b,rand]=graine(i,j,d.etage);
    const d0=rand/65536, d1=(hache(i,j,711)>>>16)/65536;
    // Le champ des deux vues des portiques du 098 ne reçoit que de la bruyère basse.
    if(d.etage===98&&x>=-898&&x<-76&&y>=-335&&y<=61)continue;
    const taux=(d.etage===27?0:densite[k])*sec[k]*lisse((.86-m)*1.55)*(1-.62*crag[k]);
    let fam=frange[k],r=0;
    if(d0<taux){
      r=3+floor(d1*9);
      if(fam===6) fam=2;
      if(fam===7&&d0>.04) fam=3;
      if(fam===4&&d0>.04) fam=3;
    }else if((d0-taux)<.05+m*.24){
      fam=10;r=1+floor(d1*10);
    }else if((fam===4||fam===9||fam===3)&&d1>.84) {
      fam=11;r=1+floor(d0*14);
    }
    if(r) semis[k]=fam*16+r;
  }
  return {R,N,z,noise,fond,dessin,casiers,texture,force,type,pente,soleil,semis,rug,densite,crag,eau,terres,routes};
}


// Échantillonnage du relief métrique, puis grain du dessin à une échelle plus fine.
function peindre(d,ch,out) {
  const {R,N,noise,fond,texture,force,type,pente,soleil,semis,densite,crag,eau,terres}=ch;
  const P=R>3200?2816:R>1600?2304:1920;
  const canvas=createCanvas(P,P), g=canvas.getContext("2d"),im=g.createImageData(P,P);
  const a=im.data, e=2*R/P;
  const etang=["marais","jonc"].includes(d.sol.biome);
  const eau0=etang?[17,81,75]:[15,75,120],eau1=etang?[79,149,112]:[35,168,173],eau2=etang?[166,189,131]:[145,232,206];
  const {dessin,casiers}=ch;
  const couleurs=new Array(palette.length);
  for(let i=0;i<palette.length;i++){
    const ramp=dessin&&i===fond?dessin.rampe:palette[i],tab=new Float32Array(512*3);
    for(let k=0;k<256;k++)for(let j=0;j<3;j++){
      tab[k*3+j]=melange(ramp[0][j],ramp[1][j],k/255);
      tab[k*3+j+768]=melange(ramp[2][j],ramp[3][j],k/255);
    }
    couleurs[i]=tab;
  }
  for(let j=0;j<P;j++){
    const y=(j+.5)*e-R;
    const J=(j+.5)*(N-1)/P, py=floor(J),v=J-py;
    for(let i=0;i<P;i++){
      const x=(i+.5)*e-R;
      if(x*x+y*y>(R+e*1.6)**2) continue;
      const pos=4*(i+j*P),I=(i+.5)*(N-1)/P,px=floor(I),u=I-px;
      const k=px+py*N;
      const interp=t=>melange(melange(t[k],t[k+1],u),melange(t[k+N],t[k+N+1],u),v);
      const hash=hache(i,j,d.etage)/4294967296-.5;
      const touche=noise((x+y*.3)/23,(y-x*.2)/13);
      const g1=noise(x/8,y/6.4),grain=.51*hash+.34*g1+.24*touche;
      const l=interp(soleil),mineral=interp(crag),p=interp(pente);
      const shore=interp(eau)+grain*3;
      a[pos+3]=255;
      if(shore<0){
        const reflet=noise(x/57,y/7)*.7+noise(x/25,y/3.2)*.53;
        const bleu=borne(-shore/180+grain*.06+reflet*.027+interp(texture)*.22-.15);
        const opal=lisse(1+shore/36+grain*.07);
        const ecume=lisse((shore+3)/3)*.65+max(0,reflet-.55)*.17;
        for(let c=0;c<3;c++){
          let b=melange(eau1[c],eau0[c],bleu);
          b=melange(b,eau2[c],opal);
          if(casiers&&casiers[k])b=melange(dessin.bassins[casiers[k]-1][c],255,opal*.36);
          else if(dessin?.courant)b=melange(b,dessin.courant(x,y)[c],.8-.13*bleu);
          else if(dessin?.eau)b=melange(b,dessin.eau[c],.22+.24*(1-bleu));
          a[pos+c]=melange(b,240,ecume)+(grain*7+reflet*7)*(.5+.5*opal)+noise(x/196,y/208)*9;
        }
        continue;
      }
      const penteForte=lisse((p-.14+grain*.15+mineral*.11)*2.1);
      const pierre=borne(.1+mineral*.4+penteForte*.95+grain*.19);
      const tc=interp(texture),bois=interp(densite);
      const mat=3*floor(255*borne(tc+grain*.25-.16*bois));
      const b=768+3*floor(255*borne(tc*.62+.33*touche+.18*g1+.23+hash*.21));
      const id=type[k+(u>.5?1:0)+(v>.5?N:0)];
      const h=interp(force),src=couleurs[fond],dest=couleurs[id];
      const sable=(1-lisse((shore-2+grain*5)/14))*(1-penteForte);
      const cour=1-lisse((interp(terres)+12+grain*18)/31);
      const terrain=melange(pierre,.08,cour);
      // Au sud de Floria les bandes épousent la pente et s'interrompent
      // sur les rochers. Le centre de la clairière reste dégagé.
      let bande=0,teinte;
      // Les courbes de niveau servent ici de guide aux terrasses, la terre
      // retournée alterne avec des rangées de feuilles et des murs de craie.
      if(dessin?.patine){
        const q=dessin.patine(x,y,tc,grain,g1,mineral,shore,bois);
        if(q){
          bande=borne(abs(q))*(1-cour)*lisse(shore/29);
          teinte=dessin.rampe[q<0?4:5];
        }
      }
      if(d.etage===10){
        const r=hypot((x+2270)/1.44,y+1190);
        const plaine=lisse((1230-r)/300)*(1-penteForte)*(1-cour)*lisse(shore/50);
        if(plaine>0){
          const u=(y-.17*x+1130+sin(x/360)*67+g1*8)/84;
          const v=u-floor(u),i=floor(u);
          const j=floor((x+.16*y+1210+sin(i)*43)/162);
          const actif=hache(i,j,10)%5;
          teinte=v<.08?[248,219,179]:actif===0?[174,89,55]:actif<3?[171,169,66]:[85,132,52];
          bande=plaine*(.58+sin(v*PI*17)*.09+grain*.08);
        }
      }
      if(d.etage===36){
        // Les graines occupent le versant éclairé du pli. Le fin liseré
        // change de couleur dans les creux sans peindre d'eau sous la prairie.
        const ang=plis(x,y);
        const lit=ang+g1*.51+.22*grain+.44*noise(x/194,y/124);
        const pic=1-abs(sin(.5*(lit+.13)));
        const duvet=lisse(1.33-abs(sin(lit*1.65))*2.2);
        const cote=min(1,lisse(pic*1.45-.17)+duvet*.15);
        teinte=cote>.64?[249,246,217]:cote>.37?[187,213,181]:[63,135,118];
        bande=lisse((hypot(x-300,y+400)-300)/215)*(.21+.36*pic+.19*duvet)*(1-bois)*(1-cour)*(.88+.25*grain)*(.29+.78*lisse(.55+noise(x/531,y/314)));
      }
      if(d.etage===47){
        const dist=hypot(x,y-2230),colline=lisse((965-dist)/330)*lisse((dist-32)/52);
        let q=dist/74+noise(x/410,y/320)*2.1+noise(x/130,y/160)*.36+grain*.32;
        const rang=floor(q);
        teinte=[[240,99,124],[244,177,70],[255,243,210],[88,139,220],[203,103,198]][rang%5]||[233,137,168];
        const coupe=lisse((noise(x/360+11,y/350-7)+noise(x/100,y/160)*.42+.37)*1.45);
        bande=colline*(1-pierre)*lisse((.39-abs(q-rang-.5))/.29+grain*.6)*.86*coupe;
      }
      for(let c=0;c<3;c++){
        let col=melange(melange(src[mat+c],dest[mat+c],h),melange(src[b+c],dest[b+c],h),terrain);
        if(d.etage===100){
          const q=max(abs(x)-320,abs(y)-320,(abs(x)+abs(y)-489)*.7071);
          const ombre=lisse((q-24)/18)*lisse((140-q)/19);
          col=melange(col,[39,27,42][c],.8*ombre);
        }
        if(bande)col=melange(col,teinte[c],bande);
        col=melange(col,[237,222,167][c],sable*.77);
        col=melange(col,[217,190,144][c],cour*.35);
        col=col*l+(1-l)*[4,14,55][c]+grain*(20+terrain*24);
        a[pos+c]=col;
      }
    }
  }
  g.putImageData(im,0,0);
  const {arbres}=require("../../../docs/cartes/lecteur/bocage.js");
  g.setTransform(1/e,0,0,1/e,R/e,R/e);
  if(d.etage===5)require("../../../docs/cartes/lecteur/bocage.js").vestiges(g,d,[-R,-R,R,R]);
  arbres(g,d,semis,[-R,-R,R,R],false,(a,b)=>createCanvas(a,b));
  // Une seule lumière sur le sol et les frondaisons. Les ombres des nuages
  // suivent un champ indépendant de la géologie et du semis.
  const mat=g.getImageData(0,0,P,P),b=mat.data;
  for(let j=0;j<P;j++) for(let i=0;i<P;i++){
    const u=(i+.5)*(N-1)/P,v=(j+.5)*(N-1)/P,ix=floor(u),iy=floor(v);
    const k=ix+iy*N,m=(j*P+i)*4;
    if(!b[m+3])continue;
    const nuages=noise(u/83+8,v/69)*.56+noise(u/39,v/44)*.3+noise(u/15,v/17)*.14;
    const mix=t=>melange(melange(t[k],t[k+1],u-ix),melange(t[k+N],t[k+N+1],u-ix),v-iy);
    const canopee=mix(densite),t=(mix(texture)-.49)*canopee*2.35;
    const fraicheur=borne(-nuages+.09);
    const soleilLocal=(mix(soleil)-1)*(.46+canopee*.66);
    const l=borne(1.02+soleilLocal+.17*nuages+t*.14,.55,1.32);
    for(let c=0;c<3;c++){
      b[m+c]=b[m+c]*l+[4,12,39][c]*fraicheur+[13,7,-4][c]*t+1;
    }
  }
  g.putImageData(mat,0,0);
  const img=canvas.toBuffer("image/webp",82);
  fs.writeFileSync(path.join(out,"paysage.js"),'window.PAYSAGE="data:image/webp;base64,'+img.toString("base64")+'";\n');
  console.log("Paysage",P,"px",img.length,"octets");
}

// Le relief du lavis est exagéré pour l'ombrage. La grille utilisable, au
// centimètre, tient compte de l'ordre de grandeur de 100 m sous la dalle.
// Ni cette normalisation ni les niveaux d'eau ne sont des relevés.
function altimetrie(d,ch){
  const {R,N,z,eau}=ch;
  const haut=d.etage===100?83:d.etage===6||d.etage===55?96:d.etage===8?65:86;
  let pic=1;
  for(let k=0;k<z.length;k++)if(((k%N)*10-R)**2+(floor(k/N)*10-R)**2<=R*R)pic=max(pic,z[k]);
  for(let k=0;k<z.length;k++)z[k]=1+(z[k]-1)*min(1,(haut-1)/max(pic-1,1));
  if(d.etage===65)for(const p of d.sites.filter(q=>q.dessin==="cour")){
    // Conserver les cotes choisies pour le bâti malgré l'arrondi du paysage.
    const bas={haute:48,moyenne:30,basse:12}[p.id];
    for(let k=0;k<z.length;k++){
      const bord=max(abs(k%N*10-R-p.x),abs(floor(k/N)*10-R-p.y))-p.rayon;
      if(bord<=13)z[k]=melange(bas,63,lisse((bord+18)/30));
    }
  }
  function palier(x,y,cible,plat,raccord,ville=false){
    const c=plat+raccord;
    const i0=max(0,floor((x-c+R)/10)),i1=min(N-1,ceil((x+c+R)/10));
    for(let j=max(0,floor((y-c+R)/10));j<=min(N-1,ceil((y+c+R)/10));j++)
      for(let i=i0;i<=i1;i++){
        const k=i+j*N,dist=hypot(i*10-R-x,j*10-R-y);
        if(dist>c||eau[k]<0)continue;
        const f=lisse((c-dist)/raccord);
        const paroi=d.etage===4&&cible>=36&&cible<=40;
        const rive=1+lisse(eau[k]/(paroi?13:min(68,6+abs(cible)*1.3)))*(cible-1);
        z[k]=melange(z[k],rive,f*(ville?.78:1));
      }
  }
  for(const v of d.villes){
    const k=round((v.x+R)/10)+round((v.y+R)/10)*N;
    palier(v.x,v.y,min(59,z[k]),v.r*.81,v.r*.62+60,true);
  }
  for(const p of d.sites)if(["tour","palais","chateau","fort","bastion","arene","colisee"].includes(p.dessin)){
    const k=round((p.x+R)/10)+round((p.y+R)/10)*N;
    palier(p.x,p.y,min(65,z[k]),p.rayon,p.rayon*.46+50);
  }
  if(d.esquisse)for(const p of d.sites){
    if(!["phare","moulin","auberge","maison","forge","boutique","grenier","temple","hangar","ferme","kiosque","chalet","ecurie","hotel","eglise","dome"].includes(p.dessin))continue;
    const k=round((p.x+R)/10)+round((p.y+R)/10)*N;
    palier(p.x,p.y,z[k],p.rayon*4.2+29,44);
  }
  for(const t of d.paliers)palier(...t);
  // Relier les paliers d'une montée au fil du trajet. L'altitude s'interpole
  // suivant l'abscisse curviligne. Les abords se fondent dans le relief naturel.
  for(const {troncon,portee,z:alt} of d.rampes){
    const v=d.voies[troncon-1],s=[0],ancrages=[0],ligne=v.trace;
    for(let i=1;i<ligne.length;i++){
      const [x,y]=ligne[i],[u,b]=ligne[i-1];
      s.push(s[i-1]+hypot(x-u,y-b));
      const cible=v.points[ancrages.length];
      if(cible&&x===cible[0]&&y===cible[1])ancrages.push(i);
    }
    if(ancrages.length!==alt.length)throw Error("Rampe incomplète "+troncon);
    const proches=new Map();
    for(let j=1;j<ancrages.length;j++)for(let i=ancrages[j-1]+1;i<=ancrages[j];i++){
      const [x,y]=ligne[i-1],[u,b]=ligne[i],dx=u-x,dy=b-y,den=dx*dx+dy*dy||1;
      const i0=max(0,floor((min(u,x)-portee+R)/10)),i1=min(N-1,ceil((max(u,x)+portee+R)/10));
      const j0=max(0,floor((min(b,y)-portee+R)/10)),j1=min(N-1,ceil((max(b,y)+portee+R)/10));
      for(let t=j0;t<=j1;t++)for(let q=i0;q<=i1;q++){
        const k=q+t*N;
        if(eau[k]<0)continue;
        const a=q*10-R-x,c=t*10-R-y;
        const f=borne((a*dx+c*dy)/den),r=hypot(a-f*dx,c-f*dy);
        if(r>=portee||r>=(proches.get(k)?.r??Infinity))continue;
        const d0=s[ancrages[j-1]],d1=s[ancrages[j]],position=melange(s[i-1],s[i],f);
        const cible=melange(alt[j-1],alt[j],(position-d0)/(d1-d0));
        proches.set(k,{r,cible});
      }
    }
    for(const [k,{r,cible}] of proches){
      const f=lisse((portee-r)/(portee-14))*lisse(eau[k]/42);
      z[k]=melange(z[k],cible,f);
    }
  }
  // Le défilé de 3 m et le chenal de 4,6 m sont plus étroits que la maille. Les quatre sommets de
  // chaque cellule traversée gardent le niveau d'eau. Le dessin vectoriel,
  // et lui seul, porte la largeur. L'îlot de départ conserve son pavillon.
  if(d.etage===4){
    for(const canal of d.voies.filter(v=>v.mode==="canal"&&v.largeur<=4.6))for(let i=1;i<canal.trace.length;i++){
      const [x,y]=canal.trace[i-1],[u,b]=canal.trace[i],long=ceil(hypot(u-x,b-y));
      for(let j=0;j<=long;j++){
        const a=floor((R+melange(x,u,j/long))/10),c=floor((R+melange(y,b,j/long))/10);
        for(let v of [0,1,N,N+1])z[a+c*N+v]=1;
      }
    }
  }
}
function terrain(d,out){
  const ch=champ(d);
  altimetrie(d,ch);
  grille(out,ch.z,ch.N,ch.R);
  const donnees=zlib.gzipSync(ch.semis,{level:9}).toString("base64");
  fs.writeFileSync(path.join(out,"semis.js"),'window.SEMIS="'+donnees+'";\n');
  peindre(d,ch,out);
  return ch;
}
module.exports={terrain,bruit};

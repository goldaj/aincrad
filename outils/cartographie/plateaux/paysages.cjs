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
    case "ailerons":{
      const aile=(x,y)=>(x-.4*y-343*cos(y/691)+100*sin(x/918))/343;
      a.relief=(x,y,u)=>14*pic(aile(x,y))**2*lisse(u+.78);
      a.patine=(x,y,t,g,j)=>.64*pic(aile(x,y))**9*(.61+g) - .58*lisse(.61-t+j*.54)*lisse(.6-g);
      break;}
    case "cloches":
      a.eau=[40,163,129];
      a.relief=(x,y,u,v,j,h)=>2.7*sin(h*.72);
      a.patine=(x,y,t,g,j,m,e)=>.45*lisse(1-e/238)-.58*lisse(.46+1.6*j)*lisse(1.6*t-.37);
      break;
    case "eventail":{
      const pli=(x,y)=>.5+.5*cos(30*atan2(y-2280,x+2052)+.55*sin(x/212)+.63*cos(y/345));
      a.relief=(x,y)=>14*pli(x,y)**4*lisse(1.8-abs(x*.79+y*.54)/1720);
      a.patine=(x,y,t,g,j,m)=> .62*pli(x,y)**4*(.42+.64*m)*(.62+j*.47)-.72*lisse(.5+t+j-.34)*lisse(1-abs(y+.12*x+320)/1310);
      break;}
    case "strates":{
      const lits=(x,y)=>x*.0032+y*.00152+sin((y-x)/730)+.6*cos(y/403);
      a.relief=(x,y,u,v)=>12*pic(lits(x,y)+v*.31)**2;
      a.patine=(x,y,t,g,j)=>{const a=lits(x,y)+.12*g;
        return (.46+.54*lisse(.8-t+g))*borne(.5+.18*sin(a*3)+.33*cos(a*7))*(1.1*sin(a*2.7)-.56*cos(a*1.6));};
      break;}
    case "lave":{
      const courant=(x,y)=>abs(y-.63*x-407-226*sin(x/507)),corde=(x,y)=>
        pic((y-1.6*x)/93+1.75*sin((x+y)/163)+.71*sin(y/118));
      a.relief=(x,y,g)=>12*corde(x,y)**2*lisse(1.42-courant(x,y)/985+.58*g);
      a.patine=(x,y,t,g,j,m)=>.55*corde(x,y)**4*m-.8*lisse(courant(x,y)/1002-1+g)*(.72+j*.36);
      break;}
    case "verreries":
      a.eau=[100,214,177];
      a.relief=(x,y,u,v,j)=>7*pic(y/69-x/130+u*2)**3;
      a.patine=(x,y,t,g,j,m,e)=>-.52*lisse(.59+j*.6)*(1-.68*m)+.57*(.6*g+.4)*lisse(1-e/357);
      break;
    case "loess":{
      const cour=(x,y,j)=>{x+=132*sin(y/682);y-=118*cos(x/742);
        let l=floor(x/481),i=floor(y/530);
        if(soleil(l,i)<.78)return 0;
        return lisse(9*(.3-max(abs(frac(x/481)-.5),abs(frac(y/530)-.5)))+.2*j);};
      a.relief=(x,y,u)=>-19*cour(x,y,u);
      a.patine=(x,y,t,g,j)=>.35*cour(x,y,j)-.37*pic((x+y+g*97)/138)**4;
      break;}
    case "boulins":{
      const haie=(x,y,g)=>lisse((.059-min(abs(frac((x+.4*y+116*cos(y/443)+.000073*x*y)/401+.042*g)-.5),
        abs(frac((y-.4*x+131*sin(x/626)) /369+.035*g)-.5)))*21);
      a.relief=(x,y,u)=>3*haie(x,y,u);
      a.patine=(x,y,t,g,j)=>-.55*haie(x,y,j)*lisse(1.3*t+j*.9+.17)+.17*pic((x+y)/47)*cos(y/360);
      break;}
    case "ressac":
      a.relief=(x,y,u,v)=>18*pic((x+y*.3)/88+v*1.25)**4*lisse(.61+u);
      a.patine=(x,y,t,g,j)=>-.49*lisse(hypot(x,y)/R*5-3.85)+.53*lisse(g*1.5+j*.7-.25);
      break;
    case "prisme":{
      const eclat=(x,y)=>min(pic((y+.93*x)/233),pic((y-.52*x)/109));
      a.relief=(x,y,u,v)=>33*eclat(x,y)*lisse(u+.44);
      a.patine=(x,y,t,g,j)=>{const a=eclat(x,y);
        return (a*.47+.68+.28*(t-.5))*lisse(1.7-abs(y+.7*x-120)/630)*(lisse(.6-(x-y)/923+g*.6)*1.69-.86);};
      break;}
    case "serrures":{
      const cours=(x,y)=>{const u=(x-.26*y+81*sin(y/312))/236,v=(y+.32*x+129*cos(x/548))/225;
        return max(abs(frac(u+.36*sin(floor(v)))-.5),abs(frac(v)-.5));};
      a.relief=(x,y)=>5*lisse(10*cours(x,y)-2.5)*lisse(2-hypot(x,y)/1452);
      a.patine=(x,y,t,g,j)=>(.56*lisse(2.8-9*cours(x,y))-.53*lisse(11*cours(x,y)-4.5)*(g+.69))*lisse(1.75-(hypot(x,y)/1660)+j*.66);
      break;}
    case "frondes":{
      const nervure=(x,y)=>{const a=abs(x*.94+y*.34),b=y-.4*x;
        return max(proche(a,32),pic((b+a*.8-.000135*a*a)/88)**4)*lisse(3.2-a*.0014-abs(b)*.00061);};
      a.relief=(x,y)=>7*nervure(x,y);
      a.patine=(x,y,t,g,j)=>.7*nervure(x,y)-.43*lisse(.69*t+.36*j+g*.53);
      break;}
    case "rempart":{
      const murs=d.formes.filter(([m])=>m==="rempart").flatMap(([,,p])=>p.slice(1).map(([x,y],i)=>{
        let [u,v]=p[i],a=x-u,b=y-v;
        return [u,v,a,b,1/(a*a+b*b)];
      }));
      const pied=(x,y)=>{
        let h=90*90;
        for(const [u,v,a,b,l] of murs){let dx=x-u,dy=y-v,t=borne((a*dx+b*dy)*l);
          h=min(h,(dx-a*t)**2+(dy-b*t)**2);}
        return lisse(1-h/8100);
      };
      a.relief=(x,y,u,v)=>9*pic((x-y*.45)/61+1.5*u)**3*lisse(1.3+v);
      a.patine=(x,y,t,g,j,m)=>.61*lisse(1.2-t*1.5+g)-.68*lisse(j*1.7+.17)*(.5+t*.72)-.87*pied(x,y);
      break;}
    case "forains":{
      const coeurs=[["ville",834],["lait",447],["drap",366],["soir",588]].map(([id,r])=>[d.sites.find(p=>p.id===id),r]);
      a.patine=(x,y,t,g,j)=>{
        let c=.22*sin(x/156)*sin(y/106+.31*j);
        for(let [{x:u,y:v},r] of coeurs){let dst=hypot(x-u,y-v)/r;
          c+=lisse(1.7-dst)*(.69*pic(dst*14+cos(8*atan2(y-v,x-u)))**3-.35);}
        return c;
      };
      break;}
    case "feuilles":{
      const feuilles=(x,y)=>{
        const u=(x-.2*y)/412,v=(y+.2*x)/420,t=floor(u),k=floor(v);
        const a=frac(u)-.42-.16*soleil(t,k),b=frac(v)-.51;
        const dst=hypot(a,b),angle=atan2(b,a)+12*soleil(t,k);
        return (dst-.36+.054*cos(5*angle)+.13*lisse((cos(angle)-.9)*11));};
      a.relief=(x,y,u)=>5*lisse(2.4-abs(feuilles(x,y))*15)*lisse(1.1+u);
      a.patine=(x,y,t,g,j)=>.61*lisse(1-feuilles(x,y)*18)*lisse(t+.21+j*.66)-.51*lisse(.8-abs(feuilles(x,y))*15);
      break;}
    case "epave":{
      const quille=(x,y)=>{const u=(x+152)*.72+(y-12)*.694,v=y*.72-x*.694-102;
        const cote=(.44-.000000135*u*u)*1270;
        return [v,cote,u];};
      a.relief=(x,y)=>{let [v,c,u]=quille(x,y);return 13*proche(abs(v)-c,71)+12*lisse(c/133)*proche(v,82);};
      a.patine=(x,y,t,g,j)=>{let [v,c,u]=quille(x,y);
        return lisse(.6+(c-abs(v))/86)*(.98*pic(u/68-.31*sin(v/260))**2-.38)+.47*proche(abs(v)-c,66);};
      break;}
    case "bornes":{
      const cairn=(x,y)=>hypot(x,y)/R+.017*sin(7*atan2(y,x))+.026*cos(y/459);
      a.relief=(x,y,u)=>18*lisse((.96-cairn(x,y))*15)*(.86+.14*u);
      a.patine=(x,y,t,g,j)=>.51*lisse((cairn(x,y)-.86)*7)-.36*lisse(.63+j+g);
      break;}
    case "nenuphars":{
      // Deux anses dissymétriques et une pointe, sans appui métrique dans le jeu dérivé.
      a.eau=[26,159,171];
      a.casier=(x,y,k,eau,ids,route,terre)=>{
        const u=(x-.048*y)/(.54*R);
        if(abs(u)>1.3||abs(y)>R*.77)return;
        const v=(y-.162*R)/(.416*R)+.71*sqrt(abs(u));
        const grain=noise(x/128,y/127)*.018+noise(x/304+2,y/384)*.038+.024*sin(y/57+u);
        const dst=(hypot(u,v)-1+grain)*R*.433;
        eau[k]=min(eau[k],max(dst,14-terre));
      };
      a.patine=(x,y,t,g,j,m,e)=>-.43*lisse(.8-e/199)+.54*lisse(.78+j*1.35)*lisse(t+.26*g);
      break;}
    case "pluie":{
      const bas=(x,y)=>max(abs(x+1003),abs(y+739));
      a.eau=[55,166,224];
      a.casier=(x,y,k,eau,ids,route,terre)=>{
        eau[k]=min(eau[k],max(hypot(x+932,y+788)-31,10-route));
      };
      a.relief=(x,y,g)=>min(floor(bas(x,y)/90),6)*4-17+6*pic(x/68+y/72+g)**2;
      a.patine=(x,y,t,g,j)=>-.61*pic(bas(x,y)*.033)**5*lisse(2.2-bas(x,y)/342)
        +.57*lisse(j*1.4+g+.34);
      break;}
    case "tresses":{
      const brins=(x,y)=>(y*1.14+sin(x/289)*189+43*sin(y/68)+.58*x)/171;
      a.relief=(x,y,g)=>6*pic(brins(x,y))**3;
      a.patine=(x,y,t,g,j)=>.76*pic(brins(x,y)+.16*j)**4-.68*pic(brins(x,y)+.4+.2*sin(x/51))**4;
      break;}
    case "verglas":
      a.eau=[69,150,197];
      a.relief=(x,y,u)=>11*pic(x/83+y/233+u*1.71)**4;
      a.patine=(x,y,t,g,j,m,e,b)=>.63*lisse(1-e/172)+.51*lisse(j*2.7+.1)-.83*lisse(5*(g-.28))*lisse(.42+b);
      break;
    case "luth":{
      const cote=(x,y,g)=>pic((x-.46*y+g*43)/144);
      a.relief=(x,y,g)=>15*cote(x,y,g)**3*lisse(2.4-abs(y+x*.46)/720);
      a.patine=(x,y,t,g,j)=>.38*cote(x,y,j)**8-.65*lisse(sin((x-.45*y)/142)*2.1-.12+g)*lisse(t+.37);
      break;}
    case "indigo":{
      const ruban=(x,y,j)=>sin((x-.6*y+136*cos(y/272)+67*cos((x+.86*y)/365))/53+.6*j);
      a.relief=(x,y,u,v)=>10*lisse(ruban(x,y,v)*4-.6)*proche(x-y,1650);
      a.patine=(x,y,t,g,j)=>.56*lisse(ruban(x,y,j*1.6)*2.8-.58)*lisse(1.05+j-.32*g)-.55*lisse(1.5-t*1.6+j*.92);
      break;}
    case "voiles":{
      a.eau=[60,197,166];
      const chenal=(x,y)=>x+.845*y+246;
      a.relief=(x,y,u,v)=>15*lisse((147-abs(chenal(x,y)))/52)+7*pic(x/53+y/119+v)**3;
      a.patine=(x,y,t,g,j,m,e)=>.9*proche(chenal(x,y),87)+.33*lisse(1-e/102)-.49*lisse(t*2-.45+j+.31*g);
      break;}
    case "safran":{
      const voile=(x,y)=>pic((x-.8*y+67*cos(x/201)+52*sin(y/93))/139);
      a.relief=(x,y)=>22*voile(x,y)**2*lisse(.59+y/1183);
      a.patine=(x,y,t,g,j,m,e)=>-.77*lisse(1.2-e/79)+.57*lisse(.64+j*.86)*(.48+voile(x,y));
      a.eau=[51,132,169];
      break;}
    case "mycelium":{
      const ondes=(x,y,f)=>{const a=hypot(x+482,y+264),b=hypot(x+242,y-714),c=hypot(x-1412,y-443);
        return max(proche(a,719)*pic(a/57+f*.79)**3,proche(b,1151)*pic(b/73+f*.67)**4,proche(c,912)*pic(c/66-f)**3);};
      a.relief=(x,y,u,v)=>7*ondes(x,y,v);
      a.patine=(x,y,t,g,j)=>1.15*(.47+g*.86)*ondes(x,y,j)*(y<-211||x>837?1:-1)+.26*pic(j*2.7)**5;
      break;}
    case "sourdine":{
      const poche=(x,y)=>{const u=(x-.22*y+68*cos(y/282)+39*sin((x+y)/109))/119,v=(y+.27*x+35*sin(x/131)+39*cos(y/149))/115;
        const c=soleil(floor(u),floor(v));return lisse((c*.37-hypot(frac(u)-.36-.27*soleil(floor(v),floor(u)),frac(v)-.51+.105*sin(c*12)))*13);};
      a.relief=(x,y,u)=>-12*poche(x,y)*lisse(.77+u);
      a.patine=(x,y,t,g,j)=>-.36*poche(x,y)+.41*lisse(t+.42*g)*pic(x/87+j*1.5)**3;
      break;}
    case "tesselles":{
      const dessin=(x,y,f)=>{
        const u=floor((x+.21*y)/48),v=floor((y-.21*x)/48);
        return sin(hypot(u,v)*.62+2*f+cos(6*atan2(v,u))*.82)+soleil(u,v)-.5;};
      a.relief=(x,y,u)=>3*dessin(x,y,u)*lisse(1.9-hypot(x,y)/920);
      a.patine=(x,y,t,g,j)=>.62*dessin(x,y,j*.21)*lisse(1.53-hypot(x,y)/1063+j*.24);
      break;}
    case "mica":{
      const strie=(x,y,j)=>pic((x-.53*y+66*sin(y/267+j*.3))/44+j);
      a.relief=(x,y,u,v)=>8*strie(x,y,v)**3+7*pic(x/99-y/189+v*.6);
      a.patine=(x,y,t,g,j)=>1.54*strie(x,y,j)**4*(.8+g)*(.23+.91*t)*(sin(x/263+y/348)>0?1:-1);
      a.eau=[63,162,200];
      break;}
    case "carpes":{
      const vent=(x,y,g)=>sin(y/59+sin(x/427)*3+sin(y/349)*1.6+g*1.1);
      a.relief=(x,y,u,v)=>12*vent(x,y,v)*lisse(.58-x/1489);
      a.patine=(x,y,t,g,j,m,e,b)=>.42*vent(x,y,j)*lisse(t+.82*g+b*.5)+.28*lisse(.33+j);
      break;}
    case "oreille":{
      const repli=(x,y,j)=>{const a=hypot(x-710,y-154);return pic(a/72+j)*proche(a,965);};
      a.relief=(x,y,u,v)=>27*repli(x,y,v)**2+15*pic((x-y*.38+98*cos(y/196))/98+u);
      a.patine=(x,y,t,g,j)=>.66*repli(x,y,j)*(.48+t)*(.95+g)-.4*lisse(.21-t+j*.98);
      break;}
    case "marteaux":{
      a.eau=[44,147,198];
      a.relief=(x,y,u,v)=>9*pic((x-.71*y)/88+v*1.39)**2;
      a.patine=(x,y,t,g,j,m,e)=>{
        const froid=lisse(.55-x/564-.47*j-t*.16);
        return (1-2*froid)*(.25+.35*g+.28*sin(y/87+j*5)**2+.29*lisse(1-e/155));};
      break;}
    case "pendules":{
      const arcs=(x,y,v)=>{const r=hypot(x+368,y+1916);return pic((r+62*v)/71)*lisse((y+490)/511-v*.63);};
      a.relief=(x,y,u,v)=>13*arcs(x,y,v)**2;
      a.patine=(x,y,t,g,j)=>.75*arcs(x,y,j)**2*lisse(.43+g+.32*j)-.23*lisse(.47+t+j);
      break;}
    case "mirage":{
      const plume=(x,y,g)=>{
        const u=(x-.61*y+48*sin(y/252))/647,v=(y+.56*x)/501;
        return sin(v*4+10*abs(sin(u*PI))+g*.86);};
      a.relief=(x,y,u,v)=>12*plume(x,y,v)*lisse(1.2-x/1435);
      a.patine=(x,y,t,g,j)=>.43*plume(x,y,j)*(.71+t+g*.4)+.42*lisse(.15+x/997+j-.7*t);
      break;}
    case "feuillets":{
      const etage=(x,y,j)=>((y+x*.24+74*sin(x/390))/141+j*.65);
      a.relief=(x,y,u,v)=>18*(lisse(frac(etage(x,y,v))*1.12)-.5);
      a.patine=(x,y,t,g,j)=>lisse((.32+g)*2)*(.73*pic(etage(x,y,j)*PI)**3-.41*pic(etage(x,y,j)*1.59+1.4)**2);
      break;}
    case "berceaux":{
      a.eau=[26,91,125];
      const gradin=(x,y,j)=>pic((x-.48*y-103*sin(y/580)+41*j)/67);
      a.relief=(x,y,u,v)=>12*gradin(x,y,v)**2*proche(x+520,768);
      a.patine=(x,y,t,g,j,m,e)=>.73*gradin(x,y,j)**3*lisse(1-e/283)-.45*lisse(.61+j+g*.39);
      break;}
    case "graine":{
      const fibre=(x,y,u)=>hypot(x+259*sin(y/324)+94*u,y*.52);
      a.relief=(x,y,u,v)=>15*pic(fibre(x,y,v)/74+v)**.6;
      a.patine=(x,y,t,g,j)=>.85*pic(fibre(x,y,j)/39)**2*lisse(.42+j+g*1.35)-.41*lisse(.93-t*.8-j);
      break;}
    case "lampes":{
      a.eau=[57,88,107];
      a.relief=(x,y,u,v)=>12*proche(hypot(x,y*1.34)-1044,211);
      a.patine=(x,y,t,g,j,m,e)=>lisse(1-e/140)*(.72*pic((x-y*.49)/91+j)*(.39+t+g*1.3)-.44);
      break;}
    case "agrafe":{
      const ligne=(x,y,j)=>{const u=(y+360*cos(x/488)+125*sin(x/208)+76*j)/314;
        return proche(u-round(u),.165)*lisse(1+cos(3*x/265+u)+.62*j);};
      a.relief=(x,y,u,v)=>-11*ligne(x,y,v);
      a.patine=(x,y,t,g,j)=>-.99*ligne(x,y,j)*lisse(.73+g*2.9)+.36*pic((x-y*.69)/64+j)**4;
      break;}
    case "galets":{
      const gravier=(x,y,u)=>{
        const k=1+lisse(.43-y/1781)*2.1,X=x/52/k+u*.14,Y=-y/61/k-u*.21,i=floor(X),j=floor(Y),c=soleil(i,j),
          z=hypot(frac(X)-.28-.45*soleil(j,i+2),frac(Y)-.28-.42*c);
        return (k*.28)*lisse((.47-z)*4)*(2*soleil(i-73,j)-1);};
      a.relief=(x,y,u,v)=>27*abs(gravier(x,y,v));
      a.patine=(x,y,t,g,j)=>1.41*gravier(x,y,j)*(.79+g);
      break;}
    case "incrustes":{
      a.eau=[22,54,76];
      const nerf=(x,y,j)=>pic(y/43+1.6*sin(x/239+j*.7)+x/75+j);
      a.relief=(x,y,u,v)=>8*nerf(x,y,v)**3;
      a.patine=(x,y,t,g,j,m,e)=>.99*lisse((87-e)/71)*lisse(g*3.1+j-.21)-.47*nerf(x,y,j)**2;
      break;}
    case "jumelles":{
      const bleu=[68,198,236],or=[253,182,54];
      a.courant=x=>x>0?bleu:or;
      a.relief=(x,y,u,v)=>6*pic(x/49+.7*v+y/530)**3*proche(x,714);
      a.patine=(x,y,t,g,j,m,e)=>.83*(x>0?-1:1)*(.64*proche(e,127)+lisse(.34+j+g)*.72);
      break;}
    case "vergerhaut":{
      const motte=(x,y,f)=>{const a=x/178+.41*sin(y/417),b=y/149+.58*cos(x/311);
        return lisse((.28+.29*soleil(floor(a),floor(b))-hypot(frac(a)-.49,frac(b)-.48)+.07*f)*10);};
      a.relief=(x,y,u,v)=>4*motte(x,y,v);
      a.patine=(x,y,t,g,j)=>.48*pic(x/77+.4*sin(y/64)+j*.47)**2*(1-motte(x,y,j))-.68*lisse(3.2*g-.13)*motte(x,y,j);
      break;}
    case "email":{
      const nervure=(x,y,f)=>pic((x-.94*y+86*cos(y/161)+67*f)/91)*proche(x+y,1477);
      a.relief=(x,y,u,v)=>8*nervure(x,y,v);
      a.patine=(x,y,t,g,j)=>.93*nervure(x,y,j)**3-.57*lisse(g*1.72+j)*proche(x-y,791);
      break;}
    case "spirale":{
      // R = 1 027 m au départ. Le rayon diminue de 306 m par tour.
      const spire=(x,y)=>frac((1027-hypot(x,y))/305.54-atan2(y,x)/(2*PI)+38/360);
      a.relief=(x,y,u,v,f,t)=>{
        const r=hypot(x,y),b=spire(x,y);
        return lisse((1146-r)/155)*lisse(r/138)*(11+r*.067-t+(b-lisse((b-.42)*6))*19);};
      a.patine=(x,y,t,g,j)=>{const u=abs(spire(x,y)-.5);
        return lisse((1161-hypot(x,y))/157)*(.94*proche(u-.083,.031)-.62*proche(u,.232))+.29*pic(x/39+y/87+2*j)**4;};
      break;}
    case "chaine":{
      const faille=(x,y,j)=>{
        const a=x-398-72*sin((y+112)/422)+52*j+14*sin(y/41);
        const b=y-.48*x-317+65*sin(x/184)+41*j;
        return max(proche(a,77)*lisse((849-abs(y-96))/99),proche(b,66)*lisse((311-x)/346));};
      a.relief=(x,y,u,v)=>-19*faille(x,y,v);
      a.patine=(x,y,t,g,j)=>{const h=faille(x,y,j*.34);
        return h>.74?-.97:.93*lisse((h-.056)*4)+.09*pic(x/185+2*j);};
      break;}
    case "marque":{
      const lisiere=(x,y,j)=>lisse((y-.2*x+49*j)/192+.55);
      a.relief=(x,y,u,v)=>8*pic(x/99+y/127+v)**2;
      a.patine=(x,y,t,g,j,m,e)=>.48*lisiere(x,y,j)*lisse(.49+t+g+j)+.48*proche(e,92)
        -.84*proche(y-x*.94+723,16)*proche(x-374,231);
      a.eau=[116,221,214];
      break;}
    case "ambre":{
      const alveole=(x,y,j)=>{
        const u=(x-.7*y+58*sin(x/212)+44*cos(y/183))/162+j*.23,
          v=(y+.56*x+37*cos(x/167)+31*sin(y/175))/138+floor(u)*.5;
        const a=floor(u),b=floor(v);
        return proche(hypot(frac(u)-.46-.11*soleil(b,a),frac(v)-.48-.08*soleil(a+5,b))-(.12+.26*soleil(a,b)),.117)
          *lisse(.64+.49*sin(x/374)+.29*sin(y/107)+.42*j);};
      a.relief=(x,y,u,v)=>11*alveole(x,y,v);
      a.patine=(x,y,t,g,j)=>.85*alveole(x,y,j)*lisse(.58-y/771+j*.33)-.77*lisse(.81+j)*proche(x-y*.32,641)*lisse(.49+y/413);
      break;}
    case "orgue":{
      const lame=(x,y,v)=>{const u=(x+y*.6+41*v)/114;return lisse((.08-abs(frac(u)-.5))*19)*proche(y,752);};
      a.relief=(x,y,u,v)=>lame(x,y,v)*9;
      a.patine=(x,y,t,g,j)=>lame(x,y,j*.35)*.67-.59*lisse(j*2.7+.3)*lisse(g+.21);
      break;}
    case "veilleuse":{
      const paliers=(x,y)=>hypot(x-138,y*1.14+92)/153;
      a.relief=(x,y,u,v)=>14*(lisse(frac(paliers(x,y))/.88)-.5);
      a.patine=(x,y,t,g,j)=>.95*lisse(g*4-1.09)*proche(paliers(x,y)-3.4,4)-.52*proche(frac(paliers(x,y))-.13,.15);
      break;}
    case "visees":{
      // L’horizontale des regards doit rester libre du remblai à la troisième porte.
      a.relief=(x,y,u,v)=>7*pic((y+.34*x)/91+v)**3;
      a.patine=(x,y,t,g,j)=>.53*pic((y+.34*x)/32+.47*j)**2*lisse(.48+t-g)-.48*lisse(j+g)*proche(y-x*.64,290);
      break;}
    case "couronne":{
      const courbe=(x,y,f)=>{const h=hypot(x,y);return proche(h-781+12*f,123)*pic(36*atan2(y,x)+.63*f);};
      a.relief=(x,y,u,v)=>12*proche(hypot(x,y)-852,173)+6*courbe(x,y,v);
      a.patine=(x,y,t,g,j)=>.89*courbe(x,y,j)-.54*pic((hypot(x,y)-645)/121+.43*j)**3*lisse(t+g);
      break;}
  }
  return a;
}
module.exports=couleur;

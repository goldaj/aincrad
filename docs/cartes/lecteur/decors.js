/* Dessins originaux des quatre cartes sur indices locaux et des 63 créations.
   Échelle du sol en mètres, lumière venant du nord-ouest. */
"use strict";
function DecorsLibres(g,d,s,options,vue,P,segment){
  const {min,max,sin,cos,abs,hypot,floor,PI}=Math,T=2*PI;
  const {alea,hache}=Geo;
  const {disc,poly,box,at,end,grad,ellipse,line,toit,dome}=P.outil(g,137*d.etage);
  const ivoire="#fff2cb",ombre="#17253f85",fer="#233244",encre="#162441",or="#e6b153",feu="#ffdb83";
  const n=d.etage,soir=options.soir,site=id=>d.sites.find(p=>p.id===id);
  function sur(id,portee,f){
    const p=site(id);
    if(!vue(p.x,p.y,portee))return;
    if(p.origine==="fans"&&options.fans===false)return;
    at(p.x,p.y);f();end();
  }
  function lueur(x,y,r,c="#ffbe56bd"){
    if(soir)disc(x,y,r,grad(x,y,r,[c,"#ffb54500"],0,0));
  }
  function reflet(w,couleurs){
    const k=g.createLinearGradient(-w/2,0,w/2,0);
    couleurs.forEach((v,i)=>k.addColorStop(i/(couleurs.length-1),v));return k;
  }
  // 010 · La teinture. Le rouge revient devant les terres, au-dessus de
  // la rue puis dans les reflets des bains. Les cadres ont une emprise étroite.
  function cultures(){
    sur("racines",147,()=>{
      const h=alea(1075);
      g.rotate(.12);
      for(const j of [-3,-2,-1,1,2,3]){
        const v=24*j,w=98-abs(j)*7;
        for(const c of [-1,1]){
          const x=c<0?-w-8:11;
          box(x,v-10,w,20,j%2?"#9b5836":"#b97046");
          for(let i=0;i<8;i++){
            const y=v-9+i*2.35;
            line(x,y+.9,x+w,y+.9,"#783e2f",.7);
            line(x,y,x+w,y,j===2&&c===1?"#e99e64":"#88a346",1.3);
            if(s>1.8)for(let k=x+1;k<x+w;k+=1.3){
              const off=h(-.31,.31);
              if(j===2&&c===1)continue;
              ellipse(k,y+off,.92,.6,"#345329",-.6);
              ellipse(k-.23,y+off-.2,.56,.47,h()<.55?"#a7c44d":"#799e3b",.45);
            }
          }
          box(x,v+9,w,2.4,ombre);box(x,v+9,w,1.3,"#f0d7a4");
          if(s>1.2)for(let i=0;i<w-1;i+=1.5)box(x+i,v+9,.16,1.3,"#906456");
        }
      }
      if(s>1.4)for(let j=0;j<4;j++){
        at(10+j*1.7,-9+.23*sin(j));
        disc(.26,.26,.81,ombre);disc(0,0,.72,"#c89453");disc(0,0,.57,"#764432");
        for(let i=0;i<12;i++){
          g.rotate(i*.77);
          segment([[0,.04],[h(-.2,.2),-.26],[h(-.18,.18),h(-.89,-.42)]],i%2?"#e56532":"#972a1d",.1);
        }
        end();
      }
    });
    sur("sechoirs",370,()=>{
      const h=alea(848);
      for(let j=-5;j<=5;j++){
        const pts=[];
        for(let i=-12;i<=12;i++)pts.push([i*21,j*19+sin(i*.33)*8]);
        segment(pts,"#8e633c65",16);segment(pts,"#fae09e96",14);
      }
      if(s>.18)for(let j=0;j<90;j++){
        const x=h(-255,254),y=h(-124,117);
        ellipse(x,y,h(1,6),.82,"#fbf2ad77",.04);
      }
    });
    sur("cuves",29,()=>{
      box(-12,-13,24,26,"#804638");
      for(let i=0;i<21;i++)for(let j=0;j<25;j++)
        box(-12+(j%2)*.5+i*1.1,-13+j,1.03,.96,(i+j)%3?"#c67654":"#ab553d");
      for(let c of [-1,1]){
        box(c*10.4-1,-12,2,24,fer);
        box(c*10.4-.7,-12,1,24,"#72aeaf");
      }
    });
  }
  function atelier(m,x,y,w,b,a,seed){
    if(m==="metier"){
      at(x,y,a);
      const h=alea(seed),t=w/2;
      box(-t+2,1,w+1,7,ombre);
      line(-t,0,t,0,"#562c26",2.4);
      // Le tissu en surplomb n'est pas une emprise de bâtiment.
      for(let i=0;i<4;i++){
        const x0=-t+7.13*i+.62,haut=h(3.1,7.3);
        poly([[x0,-1],[x0+6.6,-1],[x0+7.56,haut],[x0+.8,haut+.26]],i%2?"#b21826":"#df2d25");
        if(s>.28){
          line(x0+.1,-.82,x0+6.55,-.82,"#ffa280",.33);
          line(x0+2.35,-.3,x0+3.1,haut,"#ff826e83",.63);
          line(x0+5,-1,x0+6,haut,"#69082972",.61);
        }
      }
      for(let i of [-t,0,t]){disc(i,0,.75,"#562b24");disc(i-.1,-.1,.42,ivoire);}
      end();return true;
    }
    if(m==="cuve"){
      const r=w/2;
      at(x,y);disc(.46,.79,r+.11,ombre);disc(0,0,r,"#502819");
      disc(0,0,r*.95,"#d48141",.17);disc(0,0,r*.83,"#341924");
      disc(0,0,r*.78,grad(0,0,r,["#fd6434","#9e1028","#470f1f"]));
      if(s>1)for(let j=0;j<13;j++){
        g.rotate(.48);box(r*.75,-.12,.39,.2,"#ce915f");
        if(j%3)disc(0,0,r*.65,"#ffae768f",.088,.32,.49);
      }
      end();return true;
    }
    if(m==="poteau"){
      box(x-.17,y-.1,.85,1.2,ombre);box(x-.29,y-.29,.58,.58,"#704130");return true;
    }
    if(m==="echoppe"){
      at(x,y);box(-1.9,-1,4.7,2.7,ombre);box(-2.3,-1.2,4.6,2.4,"#5b2b30");
      box(-2.15,-1,4.3,2.06,"#82334e");
      for(let j=0;j<4;j++){
        const v=.75-j*.49;
        line(-1.52,v,1.7-j*.25,v,j?"#342538":"#dfecfc",.18);
        line(-1.73,v,-1.21,v,or,.15);line(-1.18,v-.18,-1.18,v+.18,ivoire,.09);
        line(-1.08,v-.05,1.67-j*.25,v-.05,j?"#b57956":"#ffffff",.054);
      }
      for(let i=-3;i<=3;i++){
        box(i*.68-.34,-2,.68,1.35,i%2?"#eed4ac":"#fff7dd");
        disc(i*.68,-.68,.34,ivoire);
      }
      end();return true;
    }
    return false;
  }
  function teintures(){
    sur("ville",363,()=>{
      for(let i=-9;i<=9;i++){
        if(!i||i===2||i===5)continue;
        at(33*i,0);
        line(1,-11,1,11,ombre,1.5);
        for(let j of [-1,1]){
          line(2*j,-11,2*j,11,"#422a2699",.23);
          poly([[j*2,-9],[j*2-1.6,-1],[j*2,9],[j*2+2,9],[j*2+.24,-1],[j*2+2,-9]],j===1?"#cf2a26":"#981029");
          segment([[j*2,-9],[j*2-1.6,-1],[j*2,9]],"#ff9274",.26);
          disc(2*j,9,.48,ivoire);disc(2*j,-9,.48,ivoire);lueur(0,9*j,13);
        }
        end();
      }
    });
    sur("cuves",23,()=>{
      line(-9,-10,9,-10,"#653826",.91);
      line(5,-11,5,-6,or,.23);
      box(3.62,-10,2.64,4.17,"#d6232d");box(4,-10,.28,4.4,"#ff9b67");
      disc(5,-10,.44,ivoire);
      for(let x of [-9,0,9])lueur(x,-8,13);
    });
  }
  // 036 · Les trois rues ouvrent la place sur deux vallées et le nord.
  function prairie(){
    sur("orgues",172,()=>{
      const h=alea(362);
      const ligne=[[-133,17],[-103,0],[-84,-2],[-39,-17],[5,-26],[79,-44],[124,-48],[164,-75]];
      for(const [w,c] of [[37,ombre],[31,"#ae9b7a"],[27,"#ddceac"],[17,"#f7edd1"]])segment(ligne,c,w);
      for(let j=0;j<142;j++){
        const x=h(-82,100),y=-24-x*.23+h(-16,10);
        ellipse(x,y,h(1,4),h(.4,2),j%3?"#fffae7":"#bc997978",-.23);
      }
    });
    sur("herbes",414,()=>{
      // Les rangs se courbent selon le relief et s'ouvrent devant le sentier.
      const h=alea(893);
      for(let j=-13;j<=13;j++){
        const u=[];
        for(let i=-16;i<=16;i++){
          const x=i*21,y=j*18+35*sin(x/87+j*.07)+x*.19;
          u.push([x,y]);
        }
        segment(u,j%3===0?"#355f5669":"#7395496e",8);
        segment(u,"#fff9ce7a",3.3);
        if(s<.6)continue;
        for(let i=0;i<251;i++){
          const x=h(-334,334),y=j*18+35*sin(x/87+j*.07)+x*.19+h(-4,4);
          if(!vue(x-670,y+830,13))continue;
          line(x,y,x-5,y-2.4,"#5d7826a8",.54);
          ellipse(x-4,y-2,2,.52,["#ffffde","#dceabd","#fbf2bf"][i%3],.47);
        }
      }
    });
    sur("ecope",97,()=>{
      const axe=[[-70,58],[-36,38],[0,0],[26,-41],[49,-93]];
      for(const [c,w] of [[ombre,67],["#a2957f",59],["#fff6de",55],["#75a3b4",38],["#ced8c3",33]])segment(axe,c,w);
    });
  }
  function cuivre(m,x,y,w,b,a){
    if(m==="tuyau"){
      const r=w/2;
      at(x,y);
      const h=16+(x-1671)*.38;
      poly([[-r+.1,0],[.51*h-r,h],[.51*h+r,h],[r,0]],"#1f294d5c");
      ellipse(.51*h,h,r,.83*r,"#23345963");
      disc(0,0,r,"#765632");
      disc(0,0,r*.91,grad(0,0,r,["#f9eb98","#a06232","#e6a14a"]));
      ellipse(0,-r*.08,.84*r,.69*r,"#ffe9a8",-.25);
      ellipse(0,-r*.08,.7*r,.55*r,grad(0,0,r,["#1b262b","#5a3c30","#f5b053"]),-.25);
      disc(0,0,r*.97,ivoire,r*.077,PI,T*.94);
      end();return true;
    }
    if(m==="nervure"){
      at(x,y,a);box(-w/2,-b/2,w,b,"#624b3b");box(-w/2+.1,-b/2+.1,w-.2,b-.4,reflet(w,["#b98133","#fce2a4","#b97131"]));end();return true;
    }
    if(m==="loge"){
      toit(x,y,w,b,a,P.bleu,true);box(x-w/2,y+2.6,w,2.1,"#e3ce9c");
      for(let i=-3;i<=3;i++)disc(x+i*2.35,y+4.4,.51,ivoire);
      return true;
    }
    return false;
  }
  function laiton(){
    sur("place",188,()=>{
      const tri=[[0,-101],[91,60],[-91,60]];
      const contour=k=>tri.map(([x,y])=>[x*k,y*k]);
      poly(contour(.985),"#dfcdb0");poly(contour(.98),"#fff0cc");
      if(s>.5){
        g.save();Geo.chemin(g,contour(.96),true);g.clip();
        for(let i=-28;i<28;i++)for(let j=-27;j<16;j++){
          box(i*4+.041,j*4+.044,3.8,3.8,hache(i,j,36)%4?"#ead8b9":"#eee5ce");
        }
        g.restore();
      }
      for(const [i,t] of tri.entries()){
        const [u,v]=tri[(i+1)%3];
        for(let j=0;j<=6;j++){
          const f=j/6,x=t[0]*(1-f)+u*f,y=t[1]*(1-f)+v*f;
          line(0,-13,x*.91,y*.91,"#aa722e",j%3===0?.81:.38);
          line(0,-13,x*.91,y*.91,ivoire,.17);
          disc(x*.91,y*.91,1.3,"#a76d2d");disc(x*.91,y*.91,.77,ivoire);
        }
        for(let j=1;j<16;j++){
          const f=j/16,x=t[0]*(1-f)+u*f,y=t[1]*(1-f)+v*f;
          disc(x+.77,y+1.9,1.89,ombre);disc(x,y,1.78,"#956a44");disc(x,y,1.31,ivoire);
          if(!(j%3))lueur(x,y,17);
        }
      }
      for(const i of [.92,.88,.39,.33,.23])poly(contour(i),"#b7893f",i===.92?1.31:.56);
      // Cavité lumineuse et deux montants. Aucune reprise du banc du 039.
      disc(0,-13,15,grad(0,-13,15,["#6cded8bc","#70f7fb00"],0,0));
      box(-5,-14,10,2,"#39d1cb");box(-5,-13.6,10,.79,"#f1ffff");
      for(const i of [-1,1]){
        at(i*4.84,-13,-i*.25);
        box(-1.35,-1.7,2.7,3.4,"#234955");box(-1.1,-1.43,2.2,2.83,"#498987");
        box(-1.1,-1.35,2.2,.57,"#e9fff0");end();
      }
    });
    sur("ecope",86,()=>{
      for(let i=0;i<6;i++){
        const y=(i-2.5)*11,x=-.7*y;
        const t=[[x-23,y-9],[x-8,y-6],[x+10,y],[x+23,y+9]];
        segment(t.map(([x,y])=>[x+3,y+3]),ombre,3.6);
        segment(t,"#6b472b",2.4);segment(t,"#dea14a",1.82);segment(t,"#ffe6a4",.7);
        for(let j of [-1,1])lueur(x+j*23,y+j*9,13);
      }
    });
    sur("coteau",159,()=>{
      const h=alea(85);
      for(let i=0;i<80;i++){
        const x=h(-147,147),y=h(-120,128);
        if(hypot(x,y)>150||abs(x-y*.29)<24||abs(y+x*.46)<24)continue;
        ellipse(x+4,y+3,10,8,ombre);
        ellipse(x,y,10,7,"#35574a");ellipse(x-2,y-2,8,5,"#84a353");
      }
    });
  }
  // 065 · Trois fonds ouverts. Les parements sont vus dans l'axe du
  // zénith. Les ombres É et S bordent les vides sans les fermer.
  function cours(){
    const mousse=alea(650);
    // Talus de l'enceinte. Les ailes couvrent les traversées souterraines.
    const bord=d.formes.find(([k])=>k==="rempart")[2];
    poly(bord,"#28413e98");segment(bord,"#23293585",45);
    for(const [m,w,p] of d.formes){
      if(m!=="aile")continue;
      segment(p.map(([x,y])=>[x+14,y+23]),ombre,w*1.14);
      for(let j=1;j<p.length;j++){
        const [x,y]=p[j-1],[u,v]=p[j],a=Math.atan2(v-y,u-x),l=hypot(u-x,v-y);
        if(!vue((x+u)/2,(y+v)/2,l/2+w))continue;
        at((x+u)/2,(y+v)/2,a);
        box(-l/2,-w/2,l,w,"#1d292f");box(-l/2,-w/2,l,w*.46,"#425155");
        line(-l/2,0,l/2,0,"#b7b28d",1.3);
        line(-l/2,-w/2,l/2,-w/2,"#bba678",1.7);
        for(let i=11;i<l;i+=23){
          const X=i-l/2;
          box(X-4,-w*.49,9,7,"#938776");box(X-2.7,-w*.47,5.6,4.6,"#353949");
          box(X-4,w*.34,9,7,"#5f5853");box(X-3,w*.37,6,3,"#d4ac73");
          if(s>.18)for(let k=-13;k<14;k++)line(X-10.5,k*w/28,X+11,k*w/28,"#97b4ab3d",.35);
          if(mousse()<.45)for(let k=0;k<11;k++)disc(X+mousse(-7,7),w/2+mousse(-5,9),mousse(1,5),k%2?"#89273d":"#a64238");
        }
        end();
      }
    }
    for(const [x,y] of [[-1042,-636],[-401,-631],[-401,6],[174,337],[726,337],[726,-203],[-762,26],[435,337]]){
      if(!vue(x,y,65))continue;
      disc(x+14,y+21,28,ombre);disc(x,y,26,"#b7af8d");disc(x,y,23,fer);
      for(let k=0;k<10;k++){
        at(x,y,k*T/10);box(-2.9,-28,5.8,6.6,"#cdc49f");end();
      }
      dome(x,y,17,P.fer,10);
    }

    for(const [j,id] of ["haute","moyenne","basse"].entries()){
      const r=site(id).rayon;
      sur(id,r*1.72,()=>{
        const h=alea(j+573);
        const dalle=(a,c)=>box(-a,-a,a*2,a*2,c);
        dalle(r+46,"#283136");dalle(r+37,"#8d947c");
        dalle(r+31,"#354447");dalle(r+24,"#768072");dalle(r+20,"#c0be99");
        dalle(r+16,"#141e28");dalle(r+10,"#384748");dalle(r+3,"#1d3035");
        dalle(r-13,["#776d63","#5e6158","#414e51"][j]);
        const l=(2*r-26)/24;
        if(s>.18)for(let i=0;i<24;i++)for(let k=0;k<24;k++){
          box(l*i-r+13,l*k-r+13,l-.42,l-.42,i%4===0||k%4===0?"#d1c2a025":"#ffeecd12");
        }
        // Un quadrilatère d'ombre à mesure que le puits s'approfondit.
        const b=r-14,u=12+j*23;
        poly([[-b,-b],[b,-b],[b,-b+u],[-b+u,-b+u],[-b+u,b],[-b,b]],"#11243880");
        for(let cote=0;cote<4;cote++){
          at(0,0,cote*PI/2);
          const nb=floor(r/8),pas=(2*r-14)/nb;
          for(let i=0;i<nb;i++){
            const t=7-r+i*pas;
            box(t,-r-15,pas-1,31,"#273136");box(t,-r-15,pas-1,4,["#9e9f8c","#a39972","#aaaa94"][i%3]);
            box(t+1,-r-6,pas-2,19,"#101a23");
            box(t-2,-r-13,4,32,"#717568");box(t-2,-r-13,1.3,30,"#e1c4a0");
            if(s>.3){
              ellipse(t+pas/2,-r-7,pas*.42,4.7,"#121c27");
              if(h()<.3){
                const x=t+pas*.52;
                for(let y=-r-25;y<-r+23;y+=2)disc(x+h(-4,4),y,h(.9,3.8),h()>.43?"#9c2d35":"#c1473d");
              }
            }
          }
          if(!j)for(let k=0;k<5;k++){
            const x=(k-2)*r*.35;
            if(cote%2)continue;
            disc(x,-r+18,2,feu);lueur(x,-r+18,27);
          }
          end();
        }
        if(j===1)for(let i=0;i<14;i++){
          const x=h(-r+22,r-22),y=h(-r+22,r-22);
          segment([[x,y],[x*.65+35,y*.65-22],[x*.3+68,y*.4-78],[r-29,-r+33]],"#d4cab381",1.3);
        }
        if(j===2)for(let i=0;i<56;i++){
          const x=h(-r+47,r-47),y=h(-r+47,r-47);
          ellipse(x,y,h(36,80),h(11,38),grad(x,y,65,["#ced8df42","#e0e6f100"]),-.14);
        }
      });
    }
    sur("soupiraux",80,()=>{
      for(let i=-1;i<=1;i++)disc(28*i,-17-7*i,11,"#3340378a");
    });
    sur("margelle",40,()=>{
      // Les cinq marches sont distinctes du profil à pas de 10 m.
      box(-22,-16,45,32,"#4a564d");
      for(let i=0;i<5;i++){
        box(-19+i*2,-9,2,18,"#b2aa87");box(-19+i*2,-9,.82,18,"#786954");
      }
    });
  }
  function pierres(m,x,y,w,b,a,seed){
    const r=w/2;
    if(m==="poivriere"){
      at(x,y);
      const h=alea(seed);
      poly([[-r*.67,r*.5],[r*.67,-r*.51],[r*2.7,r*3.86]],"#13223591");
      disc(0,0,r,"#b0a585");
      const pts=Array.from({length:10},(_,i)=>[r*.9*cos(i*T/10),r*.9*sin(i*T/10)]);
      for(let j=0;j<10;j++)poly([[0,0],pts[j],pts[(j+1)%10]],["#1b2434","#203345","#3f4a52","#42434a","#52605f","#5d696b","#869091","#566371","#3f4a4b","#233445"][j]);
      disc(0,0,1.48,h()>.5?ivoire:or);end();return true;
    }
    if(m==="merlon"||m==="piedroit"){
      box(x-r+2,y-b/2+3,w,b,ombre);box(x-r,y-b/2,w,b,"#354344");
      box(x-r+1,y-b/2+1,w-2,b-2,"#869080");box(x-r,y-b/2,w,1.32,"#dac9ac");
      if((seed&3)===0)box(x-r+1,y-b/2+1,w-6,2.4,"#9f463c");
      return true;
    }
    if(m==="soupirail"){
      disc(x,y,r+1.4,"#4e4a46");disc(x,y,r+.38,"#1c2531");
      disc(x,y,r,grad(x,y,r,["#ffed93","#ed8b2d","#623529"]));
      for(let i=-3;i<=3;i++){
        const d=1.69*i,u=Math.sqrt(r*r-d*d);
        line(x+d,y-u,x+d,y+u,fer,.66);line(x-u,y+d,x+u,y+d,fer,.66);
      }
      disc(x,y,r+.3,"#bab5a0",.47);lueur(x,y,24,"#ffb94268");return true;
    }
    if(m==="tour"){
      cage(x,y,r);return true;
    }
    return false;
  }
  // Motif des deux seuils et du contrepoids.
  function larmes(x,y,r,c=ivoire){
    for(const [u,v] of [[0,-.43],[-.51,.25],[.51,.25]]){
      const a=x+r*u,b=y+r*v;
      disc(a,b,r*.26,c);poly([[a-r*.25,b],[a,b-r*.5],[a+r*.25,b]],c);
    }
  }
  function cage(x,y,r){
    at(x,y);
    for(let i=0;i<4;i++){
      const b=r*(.96-.19*i);
      box(-b,-b,b*2,b*2,["#31353d","#171e29","#080f23","#373d48"][i]);
      box(-b,-b,b*2,1.1,"#a3a289");
      g.rotate(.5*PI);
      for(let k=0;k<23;k++){
        box(-r*.76,-r*.72+k*.058*r,.12*r,.053*r,"#bcb497");
        box(-r*.76,-r*.72+k*.058*r,.013*r,.054*r,ivoire);
      }
    }
    box(-r*.26,-r*.26,r*.52,r*.52,"#282730");larmes(0,0,r*.26);
    for(let i of [-1,1])for(let j of [-1,1]){disc(r*i*.8,r*j*.8,1.5,feu);lueur(r*i*.8,r*j*.8,21);}
    end();
  }
  function lierre(){
    sur("margelle",33,()=>{
      for(let j=0;j<5;j++){
        box(-20+2*j,-8,2,16,"#bda687");box(-20+2*j,-8,.65,16,"#645851");
        box(-20+2*j,-8,.28,16,ivoire);
      }
      for(let i of [-1,1]){
        lueur(-8,i*9,13);disc(-8,i*9,.74,feu);
        for(let j=-5;j<=6;j++)disc(j,.78*sin(j*.73)+i*13,1.2,j%2?"#ae3f34":"#6c2c32");
      }
      box(-2.2,-11,6,22,"#394344");line(-2.2,-11,-2.2,11,"#ada893",.45);
      at(0,0,PI/2);larmes(0,-.32,2.64);end();
    });
    sur("revers",106,()=>{
      // Des traits minces donnent la trace du voûtement enfoui.
      g.save();g.setLineDash([6,3]);
      for(let i of [-28,0,28])segment([[-78,i-60],[-33,i-60],[-33,i],[66,i]],"#c1c8b3c9",1.84);
      g.restore();
    });
  }
  // 066 · Les grandes nefs et les arcades sont les mêmes tracés que ceux du
  // relevé. Les ardoises suivent le berceau sous une nervure de pierre claire.
  function nefs(){
    const h=alea(662);
    for(let i=0;i<630;i++){
      const x=h(-2550,2550),y=h(-2490,2490),r=h(65,293);
      if(!vue(x,y,r))continue;
      ellipse(x,y,r,r*.63,grad(x,y,r,["#ecdde568","#ccd9fb25","#e6f3ff00"],0,0),-.4);
    }
    const liste=d.formes.filter(a=>a[0]==="voute");
    for(const [j,[,w,[[x,y],[u,v]]]] of liste.entries()){
      const a=Math.atan2(v-y,u-x),l=hypot(u-x,v-y);
      if(!vue((x+u)/2,(y+v)/2,l/2+w))continue;
      at((x+u)/2,(y+v)/2,a-PI/2);
      const r=w/2,t=l/2;
      const palette=[
        ["#152243","#2d405f","#6579a1","#425477","#2d3e60","#17203b"],
        ["#1d334a","#4a6486","#7a86ab","#505979","#323e61","#202642"],
        ["#28273e","#4f5773","#8f99b2","#625e88","#393659","#20203a"]
      ][j%3];
      box(-r+10,-t+12,w,l,"#15182a70");
      box(-r,-t,w,l,reflet(w,palette));
      const pas=l/Math.max(3,Math.round(l/112));
      // Rentrer les angles des deux extrémités pour ménager des noues
      // entre les nervures et les petites croupes de pierre.
      if(s>.18){
        g.save();g.beginPath();g.rect(-r,-t,w,l);g.clip();
        for(let i=-21;i<=21;i++){
          const x=r*sin(i*PI/42);
          line(x,-t,x,t,i%2?"#131a395c":"#aebef256",max(.34,.98*cos(i*PI/42)));
        }
        for(let k=1;k<l/11;k++){
          line(-r,-t+k*11,r,-t+k*11,"#1f274734",.96);
        }
        if(s>1.3){
          const rng=alea(j+71);
          for(let k=0;k<l/3.6;k++){
            const Y=k*3.6-t;
            if(!vue((x+u)/2+cos(a)*Y,(y+v)/2+sin(a)*Y,r+7))continue;
            for(let i=-45;i<45;i++){
              const d=(i+.5*(k%2))*PI/90,X=r*sin(d),b=r*(sin(d+PI/90)-sin(d));
              box(X,Y,b-.1,3.39,rng()>.57?"#1a25422a":"#d1def02c");
              line(X,Y+3.47,X+b,Y+3.47,"#0e203583",.28);
            }
          }
        }
        g.restore();
      }
      for(let k=0;k<=l/pas+.01;k++){
        const Y=k*pas-t;
        box(-r,Y+2,w,6,"#13233f80");box(-r,Y-2.8,w,5.6,"#806f66");
        box(-r,Y-2.4,w,3.87,"#c0bdba");box(-r,Y-2.1,w,1.71,"#fff4d8");
        if(s>.35)for(let q=-14;q<=14;q++){
          const dx=Math.sin(q*PI/28)*r;
          line(dx,Y-2.8,dx,Y+2.8,"#5f635f",.52);
        }
        for(const sig of [-1,1]){
          const X=(r-3.1)*sig;
          box(X-3.4,Y-5,8,11,"#596272");box(X-3.8,Y-6,7,9,ivoire);disc(X-.2,Y-1.6,2.4,fer);
        }
      }
      for(let i of [-1,1]){
        box(i*(r-5)-2,-t,4,l,"#d4c197");box(i*(r-5)+1,-t,2,l,"#8c7869");
      }
      box(-5,-t,10,l,"#bab5a6");box(-2.2,-t,4.4,l,"#f0d7b8");box(2.2,-t,2.2,l,"#744c44");
      // Pignons à pans coupés. La croupe en éventail est contenue dans
      // l'emprise du berceau, y compris au contact d'une nef transversale.
      const fl=min(t*.47,r*.72);
      for(let sign of [-1,1]){
        at(0,sign*t,sign>0?PI:0);
        const rang=Array.from({length:9},(_,i)=>[-r*cos(i*PI/8),fl*(1-sin(i*PI/8))]);
        const pied=[0,fl];
        for(let i=0;i<8;i++){
          poly([pied,rang[i],rang[i+1]],palette[sign<0?min(5,i):max(0,5-i)]);
          segment([pied,rang[i]],"#bcbbbc",1.55);
        }
        segment(rang,"#ddd0ae",3.42);segment([pied,[0,0]],"#eee0b3",2.32);
        for(const [X,Y] of rang.filter((_,i)=>!(i%2))){
          const q=min(8,r*.078);
          disc(X+4,Y+7,q*1.2,ombre);disc(X,Y,q,"#cfccba");disc(X,Y,q*.77,fer);
          disc(X-1.11,Y-1.2,q*.49,"#a3b8c5");
        }
        end();
      }
      const nb=Math.floor(l/150);
      for(let i=1;i<nb;i++){
        const y0=l*i/nb-t;
        if(abs(y0)>=t-fl)continue;
        for(let c of [-1,1]){
          const x0=c*(r*.69);
          box(x0-10,y0-7,25,21,ombre);
          box(x0-13,y0-10,23,19,"#b9a98b");
          poly([[x0-14,y0-9],[x0+11,y0-9],[x0-1,y0+12]],"#36435c");
          box(x0-8,y0+5,16,2,soir?feu:"#d9cdb7");
          if(soir)lueur(x0,y0+6,21);
        }
      }
      end();
    }
    for(const [m,w,p] of d.formes){
      if(m!=="arc")continue;
      segment(p.map(([x,y])=>[x+20,y+26]),"#1b1b3377",w*1.15);
      segment(p,"#4f4f65",w*1.34);segment(p,"#dfd0ab",w*1.16);segment(p,"#655f6d",w*.86);
      if(s>.19){
        g.save();g.lineCap="butt";g.setLineDash([.57,6.12]);segment(p,"#2e3448a1",w*1.16);g.restore();
      }
    }
  }
  function toitures(m,x,y,w,b,a){
    if(m==="lucarne"){
      at(x,y,a);
      box(-w*.5,0,w,b*.79,"#594338");
      for(let j of [-1,1]){
        box(j*1.22-.92,b*.5,1.85,.85,soir?"#ffcf6a":"#cca871");
        box(j*1.22-.1,b*.5,.2,.85,"#654942");
      }
      toit(0,0,b,w,PI/2,P.ardoise,true);
      if(s>.3)lueur(0,3,7);
      end();return true;
    }
    if(m==="pinacle"){
      const r=w/2;
      poly([[x-r,y+r],[x+r,y-r],[x+2.8*r,y+4.4*r]],ombre);
      disc(x,y,r,"#99917e");disc(x-.19*r,y-.25*r,.77*r,ivoire);disc(x,y,.32*r,or);
      return true;
    }
    if(m==="contrefort"){
      box(x-w/2+3,y-b/2+8,w,b,ombre);box(x-w/2,y-b/2,w,b,"#73695d");
      box(x-w/2,y-b/2,w*.78,b*.96,"#e2d1bd");box(x-w/2,y-b/2,w*.37,b*.96,ivoire);
      return true;
    }
    if(m==="portail"){cage(x,y,15);return true;}
    return false;
  }
  function vitrail(){
    sur("rose",228,()=>{
      const halo=g.createLinearGradient(0,0,0,190);
      halo.addColorStop(0,"#ff3e4799");halo.addColorStop(.8,"#ef2a6254");halo.addColorStop(1,"#e92c3800");
      poly([[-10,0],[10,0],[5,192],[-5,192]],halo);
      box(-14,-8,28,15,"#393342");
      box(-13,-7,26,12,"#9f203e");box(-13,-6.8,26,1.43,"#ffb980");
      for(let i=-6;i<=6;i++){
        box(1.81*i-.41,-6,.82,10,i%2?"#dc5c42":"#70203c");
        box(1.81*i-.11,-6,.22,10,"#ffc465");
      }
      line(-16,-9,16,-9,ivoire,1.67);line(-16,6.4,16,6.4,"#e99e6e",1.58);
      larmes(0,1.3,4.18);lueur(0,2,63,"#ff463d96");
      if(s>.5)for(let i=0;i<16;i++){
        const y=9+i*5.7;
        line(-3,y,4,y,"#ffa5899e",1.17);
      }
    });
    sur("plombs",172,()=>{
      for(let j of [-1,1]){
        line(6*j,2.3,160*j,2.3,"#8a452e",.94);
        line(6*j,2.13,160*j,2.13,"#ffcb71",.54);
        for(let k=1;k<6;k++)lueur(12*k*j,-7,8);
      }
    });
    sur("ardoises",62,()=>{
      for(const i of [-1,1]){
        at(0,14*i,i*.32);
        box(-6,-9,12,18,"#412420");
        for(let j=-4;j<=4;j++){
          box(-5,j*1.87-.8,10,1.57,"#96512a");box(-5,j*1.87-.8,10,.4,"#ffb265");
        }
        end();
      }
    });
    sur("chateau",41,()=>{
      for(let i of [-1,1]){
        box(-24,i*11-4,48,8,"#baa692");box(-24,i*11-2,48,3,ivoire);
        for(let j=-3;j<=3;j++){disc(j*7.75,i*11,2.3,fer);disc(j*7.75-.55,i*11-.59,1.95,ivoire);}
      }
    });
  }
  // Miniatures des propositions. Elles suivent le mètre de la carte. Les
  // décors en élévation sont projetés au sol, sans ajouter de bâtiment au CSV.
  function ornements(haut){
    if(!d.esquisse||!options.terrain||options.invention===false)return;
    const h=alea(n*973+11),vert="#71ab66",blanc="#fff8d9",eau="#4cbac9",chene="#865034",
      brique="#ae4240",bleu="#245790",orPale="#ffdfa1",nuit="#253456",argent="#b3c4d2";
    function autour(id,r,f,angle=0){
      const p=site(id);
      if(!p||p.origine==="fans"&&options.fans===false||!vue(p.x,p.y,r))return;
      at(p.x,p.y,angle);f(p);end();
    }
    function entre(a,b,f){
      const p=site(a),q=site(b);
      if(!p||!q||!options.fans&&(p.origine==="fans"||q.origine==="fans"))return;
      const l=hypot(q.x-p.x,q.y-p.y);
      if(!vue((p.x+q.x)/2,(p.y+q.y)/2,l/2+128))return;
      at(p.x,p.y,Math.atan2(q.y-p.y,q.x-p.x));f(l);end();
    }
    function roue(x,y,r,rayons=12,c=chene){
      at(x,y);disc(1.6,2.4,r,ombre);disc(0,0,r,c,r*.22);disc(0,0,r*.86,orPale,r*.052);
      for(let j=0;j<rayons;j++){
        at(0,0,j*T/rayons);line(0,0,0,r,c,r*.093);box(-.078*r,r*.85,.156*r,.26*r,or);end();
      }
      disc(0,0,.24*r,nuit);disc(-.04*r,-.04*r,.16*r,or);end();
    }
    function bourgeon(x,y,r,c,a=0,k=7){
      at(x,y,a);disc(.09*r,.19*r,r,ombre);
      for(let j=0;j<k;j++){
        const b=T*j/k;
        ellipse(r*.51*cos(b),r*.51*sin(b),r*.57,r*.23,c,b);
        line(0,0,.79*r*cos(b),.79*r*sin(b),ivoire,.04*r);
      }
      disc(0,0,r*.26,or);disc(-r*.06,-r*.05,r*.15,blanc);end();
    }
    function refletEau(x,y,r,clair=eau){
      disc(x+2,y+2,r,ombre);disc(x,y,r,ivoire);disc(x,y,r*.92,chene);
      disc(x,y,r*.85,grad(x,y,r,[encre,clair,ivoire],.26,.26));
      for(let i=0;i<5;i++){const u=x+r*.3*sin(i*31),v=y+r*(i-2)*.21;line(u-r*.27,v,u+r*.31,v,"#fffde6aa",r*.03);}
    }
    function cretes(x,y,r,a,c,k=9){
      at(x,y,a);
      for(let i=0;i<k;i++){
        const t=i/(k-1),f=r*(.54+.46*sin(t*PI));
        poly([[.81*t*r,0],[.81*t*r+.33*r,-f],[.81*t*r+.43*r,-f-.29*r],[.81*t*r-.12*r,-f]],ombre);
        poly([[.81*t*r,0],[.81*t*r+.12*r,-f],[.81*t*r+.32*r,-f-.31*r],[.81*t*r+.41*r,-.42*f]],i%2?c:argent);
        line(.81*t*r,0,.81*t*r+.32*r,-f-.31*r,ivoire,1.1);
      }
      end();
    }
    function coque(x,y,w,b,a,c){
      at(x,y,a);ellipse(3,5,w,b,ombre);ellipse(0,0,w,b,chene);ellipse(0,0,w*.93,b*.89,c);
      line(-w,0,w,0,or,.9);
      for(let j=-4;j<=4;j++){const v=b*.9*Math.sqrt(1-j*j/25);line(j*w/5,-v,j*w/5,v,ivoire,1.4);}
      end();
    }
    function corde(t,ep=3,c=ivoire){
      segment(t,ombre,ep+2.6);segment(t,c,ep);
    }
    function velum(x,y,r,c,a=0){
      at(x,y,a);poly([[1,-r+4],[r+1,4],[1,r+4],[1-r,4]],ombre);
      for(let i=0;i<4;i++){at(0,0,PI*i/2);poly([[0,0],[r,0],[0,r]],i%2?c:ivoire);line(0,0,0,r,or,.8);end();}
      disc(0,0,1.4,or);end();
    }
    function orbe(x,y,r,c){
      disc(x+r*.16,y+r*.25,r,ombre);disc(x,y,r,grad(x,y,r,[blanc,c,nuit],-.25,-.34));
      disc(x-.34*r,y-.38*r,r*.14,"#fffff799");lueur(x,y,r*1.7);
    }
    if(!haut)switch(n){
      case 12:
        autour("vannes",115,()=>{
          for(let j=-2;j<=2;j++){
            const t=j*24;box(-21,t-10,42,19,j%2?"#bb8484":"#60909a");box(-19,t-8,38,15,fer);
            line(-16,t,16,t,argent,6);for(let i=-16;i<18;i+=4)line(i,t-4,i+2,t+4,ivoire,1);
            roue(24,t,8,7);
          }
        },.37);break;
      case 13:
        autour("lande",201,()=>{
          for(let j=0;j<35;j++){
            const a=j*2.39,r=34+21*Math.sqrt(j);
            bourgeon(r*cos(a),r*sin(a),h(4,13),j%3?"#6592e5":"#5650a7",a,10);
          }
        });break;
      case 14:
        autour("roues",134,()=>{
          for(let j=-2;j<=2;j++){const x=43*j;
            box(x-17,-27,34,54,ombre);line(x,-31,x,31,chene,7);roue(x,j%2?11:-11,18,14);
          }
          line(-113,0,113,0,or,4);
        },-.51);break;
      case 15:
        autour("cercle",128,()=>{
          for(let j=0;j<58;j++){const a=T*j/60;
            at(0,0,a);box(-2,73,4,j%5===0?36:24,orPale);box(-1,74,2,21,chene);end();
          }
          disc(0,0,62,nuit,7);disc(0,0,58,or,2);line(0,0,47,-78,or,7);
          orbe(0,0,15,or);
        });break;
      case 16:
        autour("gradins",172,()=>{
          for(let j=0;j<7;j++){
            const x=j*33-98,y=43*sin(j*.77);refletEau(x,y,46-3*j,j%2?eau:"#98acdf");
            ellipse(x-7,y+16,31,15,"#ecfbff74",-.41);
          }
        },-.66);break;
      case 17:
        autour("nef",195,()=>{
          for(let i=-4;i<=4;i++)for(const c of [-1,1]){
            const x=i*31,y=c*(37-12*cos(i*.61));disc(x,y,19,"#224449");
            for(let j=0;j<9;j++){const a=j*T/9;disc(x+10*cos(a),y+9*sin(a),7,j%2?"#71a498":"#91beb6");}
            bourgeon(x,y,11,"#3260b9",i);
          }
        },.25);break;
      case 18:
        autour("trois",110,()=>{
          for(let j=0;j<3;j++){at(0,0,j*T/3);
            box(-18,20,36,32,"#b09a6b");box(-22,27,44,12,nuit);
            for(const x of [-18,18])orbe(x,32,8,vert);line(-12,33,12,33,or,4);
            end();
          }
          disc(0,0,17,ivoire);roue(0,0,14,9,vert);
        });break;
      case 21:
        autour("voiles",180,()=>{
          for(let i=0;i<4;i++){
            at(i*59-94,41*sin(i*1.63),-.44+i*.14);
            poly([[-21,-42],[21,-36],[23,40],[-24,41]],"#e6f4f9a4");
            for(let j=-6;j<=6;j++)line(-23,j*6,22,j*6+4,blanc,.62);
            for(const c of [-1,1]){line(c*22,-46,c*22,44,chene,2.3);orbe(c*22,-45,3.8,eau);}
            end();
          }
        });break;
      case 23:
        autour("feu",164,()=>{
          for(let j=0;j<13;j++){
            const x=38*sin(j*.51),y=(j-6)*19;
            at(x,y,.51*cos(j*.51));box(-14,-9,28,18,chene);
            disc(0,0,10,brique);disc(0,0,7,fer);disc(0,0,5,"#f78a36");lueur(0,0,24);end();
          }
        },.39);break;
      case 24:
        autour("nasses",157,()=>{
          for(let k=0;k<4;k++)for(const c of [-1,1]){
            const x=k*17-4,y=(5+k*18)*c;
            corde([[x,y],[x+17,y+18*c],[x-24,y+18*c]],3.5,chene);
            for(let i=0;i<6;i++)line(x-i*4,y+i*3*c,x+17-i*7,y+18*c,ivoire,.67);
          }
        },-.35);break;
      case 26:
        autour("fossile",175,()=>{
          const p=[];
          for(let j=0;j<=217;j++){
            const a=j*.088,r=5+120*(j/217)**1.92;
            const x=r*cos(a),y=r*sin(a);p.push([x,y]);
            if(j%4===0)line(x,y,(r*1.26+2)*cos(a+.12),(r*1.26+2)*sin(a+.12),"#b8996a",3.1);
          }
          corde(p,8,orPale);
        });break;
      case 29:
        autour("piste",164,()=>{
          for(let j=-2;j<=2;j++){
            at(j*48,j*j*16-27,j*.26);
            poly([[-18,-23],[-3,-7],[0,-30],[3,-7],[18,-23],[14,12],[0,26],[-14,12]],j%2?ivoire:"#edbf85");
            for(let i=-3;i<=3;i++)line(0,23,i*5,i?-12:-31,chene,1);end();
          }
        });break;
      case 30:
        autour("cloche",161,()=>{
          for(let j=-2;j<=2;j++){const x=j*51,y=18*sin(j),r=24-abs(j)*4;
            disc(x+4,y+11,r+3,ombre);disc(x,y,r+3,or);disc(x,y,r,fer);
            orbe(x,y,r-3,"#aa6234");roue(x,y,r*.34,6);
            line(x,y-r*.57,x,y-1.6*r,or,1.9);orbe(x,y-1.63*r,3,eau);
          }
        },-.21);break;
      case 31:
        autour("breche",115,()=>{
          for(let j=-9;j<=9;j++){
            at(0,0,j*.123);poly([[0,0],[-5,82],[0,j%2?97:84],[5,82]],j%2?brique:"#eb7144");line(0,0,0,83,or,.95);end();
          }
          orbe(0,0,12,or);
        },2.71);break;
      case 32:
        autour("bleu",116,()=>{
          for(let r=96;r>8;r-=10)ellipse(0,(96-r)*.18,r,r*.75,["#3b5dad","#526bc6","#9cafd7"][floor(r/10)%3],-.4);
          ellipse(0,15,21,12,nuit,-.4);roue(39,-24,14);
        });break;
      case 33:
        autour("corde",169,()=>{
          for(let j=-4;j<=4;j++){
            const p=[];for(let i=-24;i<=24;i++)p.push([5*i,j*9+5*sin(j*.42+i*.56)]);
            segment(p,"#522b28",7);segment(p,j%2?"#dc7442":"#efac56",2.4);
          }
        },-.92);break;
      case 34:
        autour("canne",116,()=>{
          for(const j of [-3,-2,-1,1,2,3]){
            const y=j*19;
            line(-78,y,62,y,fer,1.9);
            for(let i=0;i<=6;i++)orbe(i*19-67,y+5*sin(i*.58),h(4,8),i%2?"#3fc2a1":"#479867");
          }
        },.25);break;
      case 37:
        autour("fumee",150,()=>{
          for(const j of [-1,1]){
            at(j*64,j*31,.34);box(-29,-26,58,50,orPale);box(-24,-21,48,41,chene);box(-19,-16,38,31,encre);
            for(let k=0;k<8;k++)box(3,14-k*3,15,2.4,"#c28b4d");
            orbe(-12,-4,4,brique);
            for(let i=0;i<9;i++)disc(-12+i*4,-4-i*5,4+i*1.3,"#f7eedd38");end();
          }
        });break;
      case 38:
        autour("roue",91,()=>{
          for(let j=0;j<36;j++){at(0,0,j*T/36);
            box(-3,24,6,9,ivoire);disc(0,29,1.37,encre);end();}
          line(0,0,-36,-13,chene,4.2);line(0,0,-36,-13,or,1.4);
        });break;
      case 41:
        autour("grotte",145,()=>{
          for(let j=0;j<100;j++){
            const a=j*2.39,r=10+Math.sqrt(j)*11.5,x=r*cos(a),y=r*sin(a)*.69;
            ellipse(x,y,5,8,fer,.28);orbe(x,y,4.2,j%2?"#609bed":"#47bab8");
            line(x+1.5,y-7,x+5,y-17,"#d1fff1bc",1.3);
          }
        });break;
      case 42:
        autour("rose",159,()=>{
          for(let k=-3;k<=3;k++)cretes(k*27,31*sin(k),32+16*cos(k*.78),-.4,"#de7ba6",6);
        },.86);
        autour("bleu",95,()=>cretes(-47,30,51,.1,"#3692cb",14));break;
      case 43:
        autour("cle",90,()=>{
          for(let j=0;j<5;j++){
            at(0,0,j*T/5);const c=[or,bleu,brique,vert,ivoire][j];
            disc(0,-47,12,nuit);disc(0,-47,9,c,3);
            line(0,-40,0,-14,c,4);box(0,-19,8,3,c);end();
          }
        });break;
      case 44:
        autour("fronde",182,()=>{
          line(0,-135,0,124,ivoire,7);
          for(let j=-5;j<=5;j++)for(const c of [-1,1]){
            const u=27+77*cos(j*.27);at(0,j*21,-c*.45);
            ellipse(c*u*.55,0,u*.5,13,ombre);ellipse(c*u*.55,-3,u*.49,11,j%2?vert:"#397b52");
            line(0,0,c*u,-4,orPale,2);end();
          }
        },-.74);break;
      case 45:{
        const pans=d.formes.filter(f=>f[0]==="rempart");
        for(const [,,p] of pans){
          for(let j=1;j<p.length;j++){
            const [x,y]=p[j-1],[u,v]=p[j],L=hypot(u-x,v-y);
            at(x,y,Math.atan2(v-y,u-x));
            for(let k=45;k<L-28;k+=86){
              box(k-22,-26,44,52,chene);
              for(let i=0;i<6;i++)box(k-20+i*7,-24,5.9,48,["#bd5360","#b58652",vert,nuit][i%4]);
              line(k-21,-11,k+21,-11,orPale,2.5);
            }
            end();
          }
        }
        break;}
      case 51:
        autour("haut",144,()=>{
          for(let j=0;j<4;j++)for(let k=0;k<7;k++){
            at(0,0,j*T/4);const x=(k-3)*27,c=[brique,"#425592","#18817b","#b77a21"][j];
            velum(x,107,13,c,.74);orbe(x,83,4.2,or);end();
          }
        });break;
      case 52:
        autour("ombre",193,()=>{
          for(let i=0;i<36;i++){
            const a=i*2.43,r=27+Math.sqrt(i)*20;at(r*cos(a),r*sin(a),a);
            ellipse(8,15,43,22,ombre,.27);ellipse(0,0,43,22,i%2?"#306940":"#82a740",.27);
            line(-39,-11,40,11,orPale,1.22);end();
          }
        });break;
      case 53:{
        const contour=d.formes.find(f=>f[0]==="rempart")[2];
        poly(contour,"#8e48355c");
        const pts=contour.map(([x,y])=>[x+14,y+23]);segment(pts,ombre,21);
        const surBord=(a,b,t)=>a.map((v,k)=>v+(b[k]-v)*t);
        for(let j=0;j<3;j++)for(let i=0;i<10;i++){
          const a=surBord(contour[j],contour[j+1],i/10);
          const b=surBord(contour[6-j],contour[5-j],i/10);
          corde([a,b],10,i%3?chene:"#ba7956");segment([a,b],orPale,1.8);
        }
        corde([contour[0],contour[3]],22,chene);segment([contour[0],contour[3]],or,4);
        autour("vitre",120,()=>refletEau(0,0,72,"#c47a39"));break;}
      case 54:
        autour("rond",117,()=>{
          for(let j=0;j<28;j++){
            const a=j*T/28;at(0,0,a);
            ellipse(0,67,6,11,nuit,h(-.21,.21));
            ellipse(0,65,4.5,9,[argent,"#b35b45",ivoire][j%3],.19);end();
          }
          bourgeon(0,0,19,brique,0,11);
        });break;
      case 58:
        autour("fleurs",211,()=>{
          for(let j=0;j<65;j++){
            const a=2.4*j,r=36+Math.sqrt(j)*16,x=r*cos(a),y=r*sin(a);
            disc(x+3,y+3,17,ombre);disc(x,y,16,"#33846a",0,a+.31,a+T-.08);
            if(j%3!==0)bourgeon(x-2,y-2,9,j%2?blanc:"#ffe3db",a,10);
          }
        });break;
      case 60:
        autour("puits",240,()=>{
          for(let j=9;j>=1;j--){
            const r=20*j;disc(j*4,0,r,j%2?"#bb7650":"#d48859");disc(j*4,0,r,nuit,2.2);
            disc(j*4,0,r*.97,orPale,2.3,.25,.84*PI);
          }
          refletEau(3,0,19);
        });break;
      case 62:
        autour("voute",153,()=>{
          for(let i=0;i<7;i++){
            const trace=[];
            for(let j=-49;j<=49;j++){
              const x=j*2.8,y=(i-3)*18+10*sin(j*.21+i);
              trace.push([x,y]);if(!(j%4))bourgeon(x,y+3,6,j%3?blanc:"#ffb7bb",i,5);
            }
            segment(trace,"#334d30",6);segment(trace,vert,3.8);
          }
        },-.41);break;
      case 63:
        autour("glace",180,()=>{
          for(let i=0;i<75;i++){
            const a=i*2.42,u=18+14*Math.sqrt(i);at(u*cos(a),u*sin(a),a);
            disc(1,3,14,"#13376789");disc(0,0,12,"#b2d8e6");
            for(let j=0;j<6;j++){at(0,0,j*T/6);line(0,0,0,16,blanc,1.2);line(0,8,4,12,blanc,.86);end();}
            end();
          }
        });break;
      case 64:
        autour("col",185,()=>{
          for(const x of [-94,94])box(x-11,-64,22,128,chene);
          for(let j=-6;j<6;j++){
            const y=j*9+4;line(-94,y,94,y,ombre,3);line(-94,y,94,y,j%2?or:argent,1.5);
            for(const x of [-94,94])disc(x,y,3,fer);
          }
        },.41);break;
      case 67:
        autour("lin",223,()=>{
          for(let j=-4;j<=4;j++)for(let i=-6;i<=6;i++){
            const t=j*24+i*2.7;
            poly([[22*i,t],[22*i+17,t+3],[22*i+16,t+15],[22*i-1,t+12]],j>1?bleu:j>0?"#8da1dc":blanc);
            line(i*22,t,i*22+22,t+3.1,chene,.91);
          }
        },.6);break;
      case 68:{
        const cours=d.formes.find(([k])=>k==="arcade")[2];
        segment(cours,"#dff1d0",34);segment(cours,"#204758",29);segment(cours,"#54ddd8",23);
        segment(cours,"#478baa",12);
        autour("jet",91,()=>{for(let j=0;j<93;j++){
          const a=h(0,T),r=h(3,77);ellipse(r*cos(a),r*sin(a),h(2,7),3,"#ddfffc95",a);
        }});
        break;}
      case 69:
        autour("coupes",173,()=>{
          for(let i=0;i<5;i++)for(let j=-3;j<=3;j++){
            const x=j*27,y=84+i*26;
            if(i%2&&j%2)continue;
            disc(x+2,y+5,11,ombre);disc(x,y,11,bleu);disc(x,y,9,or);
            for(let u=0;u<11;u++)line(x+h(-7,1),y+h(-7,6),x+h(2,7),y+h(-6,6),u%2?brique:orPale,.87);
          }
        },-.47);break;
      case 70:
        autour("rond",238,()=>{
          for(let k=0;k<4;k++)for(let i=0;i<33+12*k;i++){
            const a=T*i/(33+12*k),r=43+46*k+h(-7,7),x=r*cos(a),y=r*sin(a);
            const c=["#58ffaf","#57e3f7","#a2b9f4",or][k];
            disc(x,y,14,grad(x,y,14,[c+"ab",c+"00"],0,0));orbe(x,y,h(2,5),c);
          }
        });break;
      case 71:
        autour("cor",138,()=>{
          at(0,0,-.7);poly([[-88,-4],[38,-14],[76,-38],[76,38],[38,14],[-88,4]],chene);
          poly([[-88,-2],[42,-9],[76,-21],[67,7],[-88,1]],or);
          ellipse(75,0,9,39,or);ellipse(77,0,7,33,nuit);line(9,-12,9,12,blanc,5);end();
        });break;
      case 73:
        autour("place",188,()=>{
          for(let i=-16;i<=16;i++)for(let j=-16;j<=16;j++){
            const r=hypot(i,j),t=max(abs(i),abs(j));
            if(r>16||i+j*.69<0&&h()<.087*r)continue;
            const c=t%5===0?or:i===j||i+j===0?ivoire:t%3?bleu:brique;
            box(i*9,j*9,8.3,8.3,c);
          }
        },.19);break;
      case 76:
        autour("bassin",119,()=>{
          disc(0,0,97,ivoire,7);disc(0,0,29,fer);disc(0,0,26,ivoire);
          for(let j=0;j<36;j++){at(0,0,T*j/36);line(0,95,0,j%3?103:108,or,2);end();}
        });
        autour("mine",116,()=>{for(let j=-2;j<=2;j++)cretes(-17+j*26,44,43,j*.14,"#7ddacf",7);});
        break;
      case 77:
        autour("treuil",78,()=>roue(-32,3,18,14));break;
      case 78:
        autour("fond",108,()=>{
          disc(0,0,94,ombre);disc(0,0,78,fer);disc(0,0,72,nuit);
          for(let i=0;i<7;i++)disc(0,0,14+i*10,i%2?orPale:argent,2,-1.34,.86);
          disc(13,10,26,grad(13,10,26,["#fffadd","#fff6d003"],0,0));
        },.66);break;
      case 79:
        autour("marteau",110,()=>{
          for(let i=-3;i<=3;i++){
            const x=i*23;box(x-5,-43,12,73,chene);box(x-8,-42,19,17,fer);
            line(x-7,-39,x+9,-39,argent,3);disc(x,0,5,or);lueur(x,-35,19);
          }
          roue(-16,36,19,12,fer);roue(28,36,19,12,fer);
        },.07);break;
      case 80:
        autour("poids",137,()=>{
          disc(0,0,93,ombre);disc(0,0,83,nuit);disc(0,0,77,or,2);
          for(let j=0;j<60;j++){at(0,0,j*T/60);line(0,62,0,j%5?69:75,ivoire,j%5?1:2.5);end();}
          line(0,0,27,42,or,2);orbe(27,42,14,or);
        });break;
      case 81:
        entre("visee","tour",L=>{
          for(let j=0;j<6;j++){
            const x=54*j;box(x-6,-24,18,47,ombre);
            for(const t of [-1,1]){box(x-6,t*12-6,13,12,nuit);orbe(x,t*12,4,orPale);}
          }
          line(0,0,L-31,0,"#fff4d4ad",1.3);
        });break;
      case 82:
        autour("vis",96,()=>{
          disc(0,0,57,nuit);disc(0,0,54,or,3.8);
          for(let j=0;j<36;j++){at(0,0,T*j/36);
            poly([[-2,11],[2,11],[4,50],[-4,50]],["#eab461","#9b6629",orPale][floor(j/12)]);
            end();
          }
        });autour("cristal",90,()=>cretes(-27,12,42,.53,"#cef4fc",9));break;
      case 83:
        autour("quai",207,()=>{
          for(let j=0;j<3;j++){
            const x=68+j*41,y=-13+j*27;
            coque(x,y,55-j*7,16,1.39,["#ddac47","#4d8284","#ac7846"][j]);
            line(x-11,y-42,x+8,y+42,nuit,2);orbe(x,y,3,blanc);
          }
          corde([[0,0],[44,-12],[67,-14]],6,chene);
        });
        autour("cale",90,()=>coque(0,0,57,14,.32,"#b48952"));break;
      case 84:
        autour("graine",147,()=>{
          ellipse(0,0,123,54,ombre,-.76);
          at(0,0,-.76);
          for(let j=-4;j<=4;j++){
            const t=[];
            for(let i=0;i<36;i++)t.push([6*i-106,12*j*sin(PI*i/35)]);
            segment(t,chene,9);segment(t,j%2?orPale:"#e7984f",5);
          }
          end();
        });
        autour("cime",98,()=>bourgeon(16,-11,52,ivoire,.43,17));break;
      case 85:{
        for(const [idx,c] of [[0,blanc],[1,or],[2,vert]]){
          const t=d.voies[idx].trace;
          let prec=null;
          for(const [x,y] of t){
            if(prec&&hypot(x-prec[0],y-prec[1])<77)continue;
            prec=[x,y];if(!vue(x,y,28))continue;
            disc(x+8,y+5,5,nuit);disc(x+8,y+5,3.8,c);
            disc(x+8,y+5,soir?26:14,grad(x+8,y+5,soir?26:14,[c+"ce",c+"00"],0,0));
          }
        }
        break;}
      case 86:
        autour("joint",152,()=>{
          for(let i=-3;i<=3;i++){
            const t=i*30;line(-31,t,31,t+5,fer,9);
            poly([[-31,t-12],[0,t-3],[31,t-10],[31,t+14],[0,t+4],[-31,t+11]],blanc);
          }
        },.31);
        autour("champ",163,()=>{
          for(let i=0;i<122;i++)bourgeon(h(-114,115),h(-78,78),h(2,7),"#ce3929",i,5);
        },.15);break;
      case 87:
        entre("plage","oeuf",L=>{
          for(let j=0;j<53;j++){
            const r=2+(j/52)**2*28;
            orbe(L*j/53,(j%2?1:-1)*h(44,82),r,[orPale,"#a588c4","#8ac5ad",argent][j%4]);
          }
        });break;
      case 88:
        autour("arches",156,()=>{
          disc(0,0,105,"#132738b0",19,.3,1.67*PI);
          for(let j=1;j<17;j++){
            const a=j*T/20;at(0,0,a);
            disc(0,105,14,chene);disc(0,105,11,ivoire);
            bourgeon(0,106,13,vert,a,7);end();
          }
          for(let i=0;i<65;i++)disc(h(-114,105),h(-79,87),h(1.7,3.2),or);
        });break;
      case 89:
        entre("haute","tour",L=>{
          box(0,-12,L,24,ombre);box(0,-8,L,16,chene);box(0,-4,L,8,orPale);
          for(let x=28;x<L-22;x+=16)line(x,-9,x,9,or,2.4);
        });break;
      case 90:
        autour("portail",263,()=>{
          for(let j=0;j<13;j++){
            const a=j*2.39,x=(79+j*12)*cos(a),y=(79+j*12)*sin(a);
            at(x,y,j);const r=h(27,48);
            ellipse(-2,16,r,r*.79,ombre);ellipse(0,2,r,r*.85,chene);
            ellipse(0,-3,r,r*.79,"#add66b");disc(-4,0,r*.58,"#42703d");
            for(let i=0;i<8;i++)disc(h(-13,10),h(-12,10),2.95,"#df422f");end();
          }
        });break;
      case 91:
        autour("fontaine",99,()=>{
          for(let j=0;j<4;j++){at(0,0,j*T/4);
            refletEau(0,37,23,"#8cb8f7");bourgeon(0,37,13,blanc,.4,5);
            line(0,0,0,36,blanc,2.7);end();
          }
        });break;
      case 92:{
        const t=d.voies[0].trace;let prev=[Infinity,Infinity];
        for(let i=1;i<t.length-2;i++){
          const [x,y]=t[i];if(hypot(x-prev[0],y-prev[1])<72||hypot(x,y)<101)continue;
          prev=[x,y];if(!vue(x,y,63))continue;
          at(x,y,Math.atan2(t[i+1][1]-y,t[i+1][0]-x));
          for(let j=0;j<3;j++){box(j*19-23,-26,17,14,j%2?"#9e314a":"#ae3f38");box(j*19-23,-13,17,2,or);}
          line(-25,-8,31,-8,ivoire,2);end();
        }
        break;}
      case 93:
        autour("pont",189,()=>{
          for(let j=-4;j<4;j++){
            const t=j*31;corde([[-82,t],[74,t+31]],2.5,orPale);
            corde([[-82,t],[74,t-31]],2.6,chene);
          }
          for(const c of [-1,1])line(c*77,-144,c*77,111,fer,5);
        },-.08);break;
      case 94:
        entre("oeil","porte",L=>{
          for(let i=0;i<11;i++){
            const x=i*L/11;disc(x,0,10,"#1d3343");disc(x,0,6,"#d33526");
            line(x,0,x+L/11,0,"#dc352fcd",2.5);
          }
        });
        autour("chute",119,()=>{
          for(let j=0;j<78;j++){const a=j*.053-.6;
            orbe((42+h(-9,6))*cos(a),36*sin(a),h(1.4,6),blanc);}
        });break;
      case 95:
        autour("surplomb",157,()=>{
          for(let j=-3;j<=3;j++){const x=j*29,y=21*sin(j*.76);
            ellipse(x+4,y,15,32,chene,.29);ellipse(x,y-2,11,26,or,.29);
            line(x-4,y+12,x+5,y-23,orPale,3);
          }
        },.57);break;
      case 96:
        entre("pre","ville",L=>{
          for(let j=0;j<13;j++)for(let c of [-1,1]){
            at(L*(j+.5)/15,c*(32+j*.89),c*PI/2);
            poly([[-4,0],[-4,-27],[0,-39],[4,-27],[4,0]],fer);line(0,-36,0,0,argent,2);
            line(-11,0,11,0,or,3.5);line(0,0,0,9,brique,3);disc(0,9,3,orPale);end();
          }
        });break;
      case 97:
        autour("voute",119,()=>{
          disc(0,0,97,"#13263cb3");disc(0,0,94,"#ab865c",3);
          for(let j=0;j<166;j++){
            const a=h(0,T),r=91*Math.sqrt(h()),x=r*cos(a),y=r*sin(a);
            disc(x,y,h(.37,1.65),j%3?blanc:or);lueur(x,y,7);
          }
        });break;
      case 98:
        for(const id of ["deux","trois"])autour(id,54,()=>{
          disc(0,0,23,ivoire);disc(0,0,21,brique,2);
          for(const t of ["une","deuxieme","dos"]){
            const u=site(t).x-site(id).x,v=site(t).y-site(id).y,a=Math.atan2(v,u);
            line(0,0,43*cos(a),43*sin(a),brique,1.6);
          }
        });break;
      case 99:
        autour("cour",576,()=>{
          poly([[-209,-248],[209,-248],[209,105],[104,318],[-104,318],[-209,105]],"#efdec1ba");
          for(let j=0;j<99;j++){
            const k=(j-49)/49;
            segment([[194*k,-244],[193*k,78],[76*k,303],[23*k,535]],
              [or,"#55a9bb",brique,"#8d5697","#77b88a",bleu,ivoire][j%7],.97);
          }
          for(let i=0;i<19;i++){const w=71-i;
            box(-w,439+6*i,w*2,5,i%2?orPale:or);
          }
        });break;
    }
    if(!haut)return;
    if(n===77)autour("pointe",288,()=>{
      for(let j=0;j<7;j++){
        const x=-45-22*j,y=-51-38*sin(j*2.21);
        line(1,1,x,y,ivoire,.79);at(x,y,-.57+j*.13,.67+.26*cos(j));
        const c=[brique,bleu,or][j%3];
        poly([[3,-4],[38,-14],[31,0],[38,14],[3,4]],c);
        ellipse(-7,0,24,11,c);disc(-20,0,4,blanc);disc(-21,0,2,nuit);
        for(let i=0;i<5;i++)line(-11+i*5,-6,-7+i*5,6,orPale,1);end();
      }
    });
    if(n===99)entre("cour","tour",L=>{
      for(const x of [-1,1])for(let i=0;i<7;i++){
        const a=L*.66+i*29;
        line(a,x*77,a,x*93,fer,2);poly([[a,x*79],[a-38,x*91],[a-25,x*83],[a-49,x*82]],brique);
      }
    });
  }
  function sol(){
    if(d.esquisse)ornements(false);
    if(n===66)nefs();
    if(n===65)cours();
    if(n===36)prairie();
    if(n===10)cultures();
  }
  function objet(...args){
    if(n===66)return toitures(...args);
    if(n===65)return pierres(...args);
    if(n===36)return cuivre(...args);
    if(n===10)return atelier(...args);
    return false;
  }
  function dessus(){
    if(d.esquisse)ornements(true);
    if(n===66)vitrail();
    if(n===65)lierre();
    if(n===36)laiton();
    if(n===10)teintures();
  }
  return {sol,objet,dessus};
}

/* Aménagements de rue dans le repère du disque. Tous les détails ajoutés
   ici sont des choix de dessin. Les appuis se lisent sur les fiches. */
"use strict";
const Bourgs=(()=>{
  const {min,max,sin,cos,PI,hypot,sqrt,floor,atan2,abs}=Math;
  const {alea,hache,courbe}=Geo;
  const T=2*PI,ombre="#1d2c4099",pierre="#bca987",miel="#ffe0a2",lait="#fff7db",nuit="#253343";
  const tissus=[["#662a30","#c64735","#ffa76a"],["#244756","#36778b","#8bd6d6"],
                ["#704434","#dd8e37","#ffdc82"],["#642245","#af3960","#f6998e"]];
  function quartier(g,d,s,options,vue,P,segment){
    const n=d.etage,{disc,poly,box,at,end,grad,ellipse,line,toit,step,tree}=P.outil(g,106*n);
    const soir=options.soir;
    const dans=(x,y,r)=>vue(x,y,r);
    function pave(x,y,w,b,c,taille=2){
      box(x,y,w,b,c);
      if(s*taille<3.75||w*b>14000)return;
      g.save();g.beginPath();g.rect(x,y,w,b);g.clip();
      const p=taille*.64;
      for(let j=0;j<b/p;j++){
        const decal=j%2?.5:0;
        for(let i=0;i<w/taille+1;i++){
          const a=hache(x+i,y+j,n);
          box(x+(i-decal)*taille+.05,y+p*j+.035,taille-.10,p-.07,a%3?"#fffae43a":"#82563c17");
        }
      }
      g.restore();
    }
    function fond(){
      const centres={4:"rovia",6:"suribus",48:"lindarth",75:"collinia"};
      const v=d.villes.find(p=>p.id===centres[n]);if(!v||!dans(v.x,v.y,v.r*1.52))return;
      const {x,y,r,carre}=v;
      g.save();g.beginPath();
      if(carre)g.rect(x-r,y-r,2*r,2*r);
      else g.arc(x,y,r,0,T);
      g.clip();
      const brun=n===48?"#9c9566a3":n===6?"#c5a475cd":n===4?"#e9dcc0f7":"#eddebcf0";
      box(x-r,y-r,2*r,2*r,brun);
      // Encadrements en calcaire, sols des cours et des îlots.
      if(n===4||n===75){
        const pas=n===4?154:66,k=2*r/pas;
        for(let j=0;j<k;j++)for(let i=0;i<k;i++){
          const h=alea(hache(i,j,n)),u=x-r+i*pas,z=y-r+j*pas,ret=n===4?19:h(4.5,9),w=pas-2*ret;
          if(!dans(u+pas/2,z+pas/2,pas*.74))continue;
          box(u+ret-1,z+ret-1,w+2,w+2,"#bca6899b");
          pave(u+ret,z+ret,w,w,h()<.33?"#dac8a6":"#e7d5b6",3.4);
          box(u+pas*.255,z+pas*.255,pas*.49,pas*.49,h()<.7?"#aabe74c9":"#c993664a");
        }
      }
      const cours=[...d.rivieres,...d.voies.filter(b=>b.mode==="canal").map(b=>[b.largeur,b.points])];
      for(const [w,p] of cours){
        if(!p.some(q=>hypot(q[0]-x,q[1]-y)<r*2.9))continue;
        const t=courbe(p,6);
        for(let [m,c] of [[15,"#6e665584"],[13,n===48?"#92aa58":"#e8d4a9"],[5,"#fef4d4"],[2.4,"#7e725d"],[0,"#42abaa"],[-3,"#218595"]])
          if(w+m>1)segment(t,c,w+m);
        if(s>.72){
          g.save();g.lineCap="butt";g.setLineDash([.18,3]);
          segment(t,"#6d534638",w+11);g.setLineDash([]);segment(t,"#60c3bf",w);segment(t,"#267b92",w*.86);
          g.restore();
        }
      }
      g.restore();
    }
    function voie(v){
      const p=v.trace,w=v.largeur;
      if(p.length===2){
        if(!dans((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2,hypot(p[0][0]-p[1][0],p[0][1]-p[1][1])/2+7))return;
      }else if(!p.some(u=>dans(...u,112)))return;
      const quai=v.mode==="quai";
      g.save();g.lineCap="butt";
      segment(p,quai?"#8b7c63":"#71604b9f",w+(quai?1.5:.66));
      segment(p,quai?"#fffcdd":n===50?"#dfba91":"#f6e6c6",w);
      if(s>.90){
        segment(p,quai?"#ddcdac":n===50?"#ba9978":"#dfcca9",w*.68);
        if(s>2.65){
          g.setLineDash([.11,quai?1.25:1.55]);segment(p,"#4c454552",w-.2);g.setLineDash([]);
          segment(p,"#fff4bf3a",w*.28);
        }
      }
      g.restore();
    }
    function pont(v,principal=true){
      const {trace:p,largeur:w}=v;
      if(!p.some(q=>dans(...q,90)))return;
      const width=max(w,(principal?.95:.53)/s);
      g.save();g.lineCap="butt";
      const dur=!principal||[4,6,47,48,55,75].includes(n);
      g.save();g.translate(1.9,3.8);segment(p,ombre,width*1.22);g.restore();
      segment(p,dur?"#555361":"#59402f",width*1.26);
      segment(p,dur?lait:"#f8cb86",width*1.18);
      segment(p,dur?"#97887e":"#775842",width*.99);
      segment(p,dur?"#d9cdb5":"#e5af6d",width*.91);
      if(s>.53){
        g.setLineDash([.11,dur?1.35:.82]);segment(p,"#573f3588",width*.88);g.setLineDash([]);
        for(const [a,b] of [[p[0],p[1]],[p.at(-1),p.at(-2)]]){
          const dx=b[0]-a[0],dy=b[1]-a[1];
          at(...a,atan2(dy,dx));
          for(let signe of [-1,1]){
            const u=width*.56*signe,t=min(2.2,max(1.2,.22*width));
            box(.64,u+.51-t/2,t,t,ombre);box(0,u-t/2,t,t,dur?pierre:"#6c412e");
            box(-.11,u-t/2-.15,t,t*.69,lait);disc(.46*t,u-.18,t*.24,"#736357");
          }
          end();
        }
      }
      g.restore();
    }

    function barque(x,y,a,long,col){
      if(s*long<3)return;
      at(x,y,a,long/8);
      const coque=[[0,-4],[-.83,-2],[-1.11,1],[-.68,3],[0,4],[.63,3],[1.13,1],[.85,-2]];
      poly(coque.map(([u,v])=>[u+.49,v+.33]),ombre);
      poly(coque,"#503027");poly(coque,"#eabe85",.19);
      line(-.83,1.34,.83,1.34,"#c6a674",.31);line(-.71,-1.98,.71,-1.98,"#c6a674",.32);
      box(-.84,-1.2,1.68,1.98,col);box(-.16,-1.2,.41,1.98,miel);
      for(let k of [-1,1]){disc(0,k*3.1,.38,"#b24a1f");disc(0,k*3.1,.26,"#ffdf6e");}
      end();
    }
    function placeRovia(){
      at(1040,-2920);
      box(-33,-33,70,72,ombre);
      box(-34,-34,68,68,"#9f8975");
      pave(-32.8,-32.8,65.6,65.6,"#eee3c5",2.4);
      for(let i=0;i<4;i++){
        at(0,0,i*PI/2);
        // Une avancée par quai. La place elle-même couvre la croix d'eau.
        for(let cote of [-1,1]){
          line(cote*7,-31,cote*30,-31,pierre,.51);
          line(cote*15,-14,cote*30,-30,"#bc9571",.64);
          line(cote*15,-11,cote*30,-26,"#fefad6",.92);
          disc(26*cote,-26,2.1,ombre);disc(26*cote,-26,1.7,"#fbf2cc");
          disc(26*cote,-26,1.36,i%2?"#cb5b31":"#389aab");
        }
        step(0,-36,10,4,5);
        const lon=i%2?7.2:13.6;
        for(let cote of [-1,1]){
          const x=cote*4.5;
          box(x-1.6,-35-lon,3.8,lon+1,ombre);box(x-1.55,-36-lon,3,lon+.4,"#9d6747");
          for(let j=0;j<lon;j+=.55)box(x-1.45,-36-lon+j,2.8,.46,j%1<.5?"#dab072":"#e8c38b");
          for(let j=0;j<=1;j++){
            disc(x,-36.2-lon*j,.35,"#684432");disc(x,-36.2-lon*j,.22,miel);
          }
        }
        barque(i%2?-1.8:0,-36-lon*.63,0,i%2?6.6:11.5,i%2?"#b4343d":"#327a97");
        if(!(i%2))barque(4,-107,i===0?.01:PI,10.8,"#365c95");
        end();
      }
      const etoile=[];
      for(let i=0;i<16;i++)etoile.push([cos(i*PI/8)*(i%2?9:17),sin(i*PI/8)*(i%2?9:17)]);
      poly(etoile,"#547e84");poly(etoile,miel,.67);disc(0,0,9,"#fbefc2");disc(0,0,7,"#458595");
      disc(0,0,6,"#c7ebe6");disc(0,0,4.7,"#87cfc6");
      end();
    }
    function devantures(){
      if(n===4&&dans(1040,-2920,470)){
        placeRovia();
        // La cale descend depuis le chantier au sud-ouest.
        if(dans(963,-2683,60)){
          at(963,-2683);
          pave(-14,-14,28,30,"#c09672");
          box(-4,-73,8,73,"#776150");box(-3.6,-73,7.2,73,"#f1e3c3");
          box(-2.3,-73,4.6,73,"#48adad");box(-1.75,-73,3.5,73,"#257a97");
          for(let i of [-1,1]){
            box(i*3.1-.34,-28,.68,22,"#895137");
            for(let j=0;j<5;j++){
              disc(i*3.1,-28+j*4,.58,"#633824");
              disc(i*3.1,-28+j*4,.44,"#f1c47f");
            }
          }
          barque(-.29,-18,.023,7.6,"#c3643d");
          end();
        }
      }
      if(n===6&&dans(707,-2760,70)){
        // Toit de l'étage supérieur, indication du passage sous la maison.
        at(707,-2760);
        box(-12.5,-3,25,6,"#5b463e");
        box(-10.7,-2.62,21.4,5.24,"#f4dbb9");
        for(let i of [-12.5,12.5])for(let j of [-3,3]){disc(i,j,1.12,"#735a4e");disc(i,j,.83,lait);}
        toit(0,0,23.5,5.7,0,P.rouge,s>1);
        for(let x of [-7,-2,3,8]){
          box(x-.8,.6,1.7,1.74,"#6b4a39");box(x-.73,.52,1.56,1.39,lait);
          box(x-.58,1.26,1.18,.54,soir?"#ffcd56":"#3f6983");
          poly([[x-1,1.28],[x,.21],[x+1,1.28]],"#974736");
        }
        step(11,3.3,1.82,5.4,10);
        if(s>1.3){
          g.save();g.setLineDash([.46,.75]);line(-13,0,13,0,"#301c2bd0",.39);line(-13,0,13,0,lait,.22);g.restore();
        }
        end();
      }
      if(n===48&&dans(69,189,60)){
        box(53,173,32,12.6,"#779444");box(54,174,30,9,"#abc868");
        pave(65.5,172.5,7,11.4,"#e3cfb2",1.33);
        const h=alea(348);
        for(let i of [55.6,82.4])for(let j=0;j<7;j++){
          disc(i,175+j,1.05,"#3d7238");
          for(let q=0;q<5;q++)disc(h(i-.87,i+.87),h(174.6,175.4)+j,h(.09,.26),q%2?"#f2785c":"#ffd973");
        }
      }
    }
    function verriere(x,y,w,b,a,k){
      at(x,y,a);
      // Toiles rayées au-dessus des étals, sans texte ni marque.
      const [fonce,c,clair]=tissus[k%tissus.length];
      box(-w/2+.63,.57,w,b,ombre);box(-w/2,0,w,b,fonce);
      for(let j=0;j<9;j++){
        const u=(j/9-.5)*w;
        box(u,.04,w/9,b-.24,j%2?c:clair);
        ellipse(u+w/18,b-.24,w/18,.33,j%2?fonce:c);
      }
      line(-w/2,0,w/2,0,lait,.12);
      end();
    }
    function marche(){
      if(n===50&&s>.22&&dans(0,0,740)){
        const h=alea(1050);
        for(let i=0;i<4;i++)for(let cote of [-1,1]){
          const a=i*PI/2;
          for(let x=51;x<689;x+=h(8.7,15.3)){
            const w=h(5.2,8.5),b=h(2,3.4),teinte=h(),y=cote*10.8;
            const px=cos(a)*x-sin(a)*y,py=sin(a)*x+cos(a)*y;
            if(!dans(px,py,20)||teinte<.21)continue;
            if(i%2===0&&[103,218,254,315,415,506].some(u=>abs(u-x)<9)||i%2===1&&[230,460].some(u=>abs(u-x)<9))continue;
            verriere(px,py,w,b,a+(cote===1?PI:0),teinte<.64?0:floor(teinte*13));
            if(s<1.6)continue;
            at(0,0,a);
            if(cote===1&&teinte<.48){
              const d=sin(x)*6;
              g.beginPath();g.moveTo(x,14);g.quadraticCurveTo(x-1,0,x+d,-14);g.strokeStyle="#342a35d0";g.lineWidth=.105;g.stroke();
              line(x+3,14,x-2,-14,"#554642",.072);
              for(let j=-2;j<=2;j++){
                const v=4*j,u=x+(14-v)/28*d-.44;
                disc(u,v,.47,"#663827");disc(u,v,.36,"#fda844");disc(u-.1,v-.1,.22,lait);
              }
            }
            box(x+w/2+.4,y-.6,1.4,1.1,nuit);box(x+w/2+.44,y-.56,1.3,.7,teinte<.59?"#ffbe41":"#56d8ca");
            end();
          }
        }
      }
      if(n===50&&dans(254,163,36)&&s>1){
        // Tonneaux en retrait de la venelle, à l'angle des tuyaux.
        for(let i=0;i<6;i++){
          const x=260+(i%2)*1.12,y=162+floor(i/2)*1.23;
          disc(x+.29,y+.56,.61,ombre);disc(x,y,.54,"#392a2b");disc(x,y,.46,pierre);disc(x,y,.34,"#a2623d");
          line(x-.33,y,x+.33,y,"#573629",.073);
        }
        line(260.4,150,260.4,160,"#695958",.65);line(260.25,150,260.25,160,"#decca4",.22);
      }
    }

    function theatre(r){
      // Quartier du nord-est. L'ouverture de la cavea et les allées sont
      // déduites du plan de projet, sans orientation imposée par L010.
      disc(0,0,r,"#96af62");
      for(let j=0;j<13;j++){
        const a=.1*PI+j*.8*PI/12;
        tree(r*.87*cos(a),r*.85*sin(a),4.4,j%3);
      }
      at(0,6);
      disc(2,2,r*.81,ombre,0,PI,T);
      for(let i=0;i<16;i++)disc(0,0,r*(.83-i*.035),i%2?"#baa183":lait,0,PI,T);
      for(let i=0;i<=6;i++){
        const a=PI+i*PI/6;
        line(r*.27*cos(a),r*.27*sin(a),r*.84*cos(a),r*.84*sin(a),pierre,1.22);
      }
      disc(0,0,.26*r,"#d4ad71",0,PI,T);
      pave(-21,-.5,42,11,"#efcc95",1.3);
      for(let i of [-20,-15,15,20])disc(i,7,1.41,lait);
      end();
    }
    function colisee(r){
      ellipse(5,9,r,r*.79,ombre);
      ellipse(0,0,r,r*.79,"#94826c");
      for(let i=0;i<32;i++){
        const z=1-i*.012;
        ellipse(0,0,z*r,z*r*.78,i%2?"#bba587":lait);
      }
      for(let i=0;i<48;i++){
        const a=i*T/48,dx=cos(a),dy=sin(a)*.78;
        if(i%3===0)line(dx*r*.64,dy*r*.64,dx*r*.94,dy*r*.94,"#96846b",2);
        at(dx*r*.956,dy*r*.956,a);box(-2.2,-4.5,4.4,9,"#7e756a");
        box(-2.9,-4.9,4.3,9,lait);box(-1.6,-4.6,2.4,6.8,pierre);end();
      }
      ellipse(0,0,r*.63,r*.465,"#674f45");
      ellipse(0,0,r*.605,r*.442,"#d38b52");
      ellipse(0,0,r*.558,r*.405,"#eab16d");
      for(let cote of [-1,1]){
        at(cote*r,0,cote<0?PI:0);
        box(-r*.418,-8,r*.442,16,"#625046");
        box(-r*.39,-5.7,r*.395,11.4,"#9f7756");
        for(let i=0;i<7;i++)box(-r*.25+i*3,-5.7,1.9,11.4,"#47342f");
        for(let i of [-1,1])box(-r*.37,i*7.3-1.6,r*.36,3.2,lait);
        end();
      }
      if(s>1.3){
        const h=alea(751);
        for(let i=0;i<1150;i++){
          const a=h(0,T),b=sqrt(h());
          disc(67*b*cos(a),49*b*sin(a),h(.05,.46),i%3?"#fff0c446":"#94453845");
        }
      }
    }
    function boutique(x,y,r){
      if(n===48){
        // Trois tables du café. La vue reste libre vers la branche sud.
        at(x,y);
        for(let i=-1;i<2;i++){
          const u=i*3;
          for(let cote of [-1,1])box(u-.34,8.7+cote*1.17-.37,.69,.74,"#714a31");
          disc(u+.37,9.3,.99,ombre);disc(u,8.7,.86,lait);
          for(let q=0;q<8;q++)disc(u,8.7,.78,q%2?"#df5932":miel,0,q*T/8,(q+1)*T/8);
        }
        end();
      }
      if(n===50&&x<0){
        at(x,y);
        verriere(0,r*.68,2*r*.94,1.8,0,y<0?0:3);
        box(r+.5,r*.5,1.78,1.4,"#512e1d");box(r+.7,r*.5+.17,1.35,.96,"#f3bb64");
        if(y<0)for(let i=0;i<3;i++){
          const b=r*.77-2*i;
          box(-r-1.76,b,1.52,1.4,"#815540");box(-r-1.63,b+.14,1.21,1.11,"#e0ad6b");
          line(-r-1.55,b+.21,-r-.48,b+1.23,"#855734",.14);
        }
        end();
      }
    }
    function marchéDeJour(r){
      pave(-r,-r,r*2,r*2,"#e4ceaf",2.5);
      for(let i=-3;i<=3;i++)for(let j of [-3,-2,-1,1,2,3]){
        if(!i||!j||(i+j)%9===5)continue;
        at(i*11.4,j*11.6);
        box(-3,-2,7.8,7.8,ombre);box(-3.9,-2.9,7.8,5.8,"#9c7352");
        verriere(0,-3.3,8.8,6.6,0,abs(7*i+j));end();
      }
    }
    // Le sommet. L003 donne le vert du pourtour et ses traces pâles.
    // Les allées, les buis taillés et leur floraison sont proposés.
    const couleursFleurs=["#f8eaca","#e27174","#fec465","#b54461","#d8b8ea","#ffedb2"];
    function ruban(points){
      if(!dans(points[0][0],points[0][1],177))return;
      segment(points,ombre,6,true);poly(points,"#37684a");poly(points,"#e3cf9b",2);
      at(0,0);
      g.beginPath();points.forEach(([x,y],j)=>j?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.clip();
      const h=alea(494);
      if(points[0][0]<0)g.scale(-1,1);
      const feuille=new Path2D("M0 -21 C-13 -6 -11 9 0 21 C11 9 13 -6 0 -21Z");
      const rosace=(x,y,j)=>{
        at(x,y,j*PI*.06);
        for(let i=0;i<6;i++){
          at(0,0,T*i/6);g.translate(0,-20);
          g.fillStyle=couleursFleurs[(i+j)%6];g.fill(feuille);
          g.strokeStyle="#b7c84c";g.lineWidth=1.2;g.stroke(feuille);
          if(s>.66)for(let k=0;k<52;k++){
            const v=h(-17,17);
            disc(h(-5.4,5.4)*(1-abs(v)/20),v,h(.28,.92),k%2?"#fff0c164":"#a226445e");
          }
          end();
        }
        disc(0,0,9,"#f4ce91");disc(0,0,7,"#46754c");disc(0,0,4,"#fff1c8");end();
      };
      rosace(50,742,1);rosace(57,810,2);end();
      for(const [x,y] of points){
        disc(x+1.6,y+3,4.7,ombre);disc(x,y,4.2,grad(x,y,4.2,["#dddb66","#638539","#255745"]));
      }
    }
    function jardins(id){
      const h=alea(id==="haies"?239:id==="rosier"?281:480);
      function buis(u,v,t){
        disc(u+t*.47,v+t*.75,t*1.14,ombre);disc(u,v,t,grad(u,v,t,["#c8d95b","#87a343","#326244"]));
      }
      function bouton(u,v,t,c){
        disc(u+.2*t,v+.34*t,t*1.28,"#6630595e");disc(u,v,t,c);
        if(t*s>2.2)disc(u-.24*t,v-.3*t,.44*t,"#fff8dd8a");
      }
      if(id==="rosier"){
        at(0,0,Math.atan2(19,84));
        disc(1.7,3.8,62.2,ombre);disc(0,0,62,"#e4d3a6");disc(0,0,59,"#578342");
        disc(0,0,50,"#d4c695",4);disc(0,0,20,"#dbcb9e");
        box(-64,-2.35,128,4.7,"#e8dcb8");box(-2.35,-62,4.7,124,"#e8dcb8");
        for(let i=0;i<56;i++)if(i%14!==0)buis(58*cos(i*T/56),58*sin(i*T/56),2.65);
        for(let i=0;i<12;i++){
          at(0,0,T*(i+.5)/12);
          const feuille=new Path2D("M0 -47 C12 -39 7 -27 0 -22 C-7 -27 -12 -39 0 -47Z");
          g.fillStyle=i%2?"#a73552":"#eb7b87";g.fill(feuille);
          g.strokeStyle="#c0ca60";g.lineWidth=1.18;g.stroke(feuille);
          if(s>.36)for(let j=0;j<68;j++){
            const v=h(-44,-25),u=h(-5.6,5.6)*sin(PI*(v+46)/23);
            bouton(u,v,h(.41,1.14),["#d94459","#a43151","#fff3d4","#f69baf"][j%4]);
          }
          end();
        }
        disc(1,2,12,ombre);disc(0,0,12,"#fff3c9");
        disc(0,0,10,grad(0,0,10,["#93dfd4","#28909b","#1a606f"]));
        disc(0,0,7.5,"#dbffef",.55);disc(0,0,5,"#dbffef",.44);
        disc(0,0,2.4,"#f4d0a6");end();
      }else if(id==="parterre"){
        // Trois paires de carrés de plus en plus petits vers le pavillon de l'aube.
        at(0,0,-.46365);box(-68,-2,130,4,"#f5e1b5");box(-2,-61,4,117,"#f4e3ba");
        for(const [i,x,y,t] of [[0,-40,24,18],[1,21,24,15],[2,54,24,12]]){
          for(let signe of [-1,1]){
            at(x,y*signe,0);box(-t,-t,2*t,2*t,"#255d49");
            box(-t+2,-t+2,2*t-4,2*t-4,"#779846");
            for(let a of [-1,1])for(let b of [-1,1])buis(a*(t-1),b*(t-1),2.45);
            for(let j=0;j<4;j++){
              at(0,0,j*T/4);
              ellipse(0,-t*.54,t*.29,t*.36,couleursFleurs[(2*i+(signe===1?0:1))%6]);
              if(s>.45)for(let k=0;k<35;k++){
                const v=h(-1,1),u=h(-1,1)*sqrt(1-v*v);
                bouton(u*t*.23,(v*.29-.54)*t,h(.29,.83),couleursFleurs[(k+i)%6]);
              }
              end();
            }
            buis(0,0,t*.23);end();
          }
        }
        for(const x of [-60,-39,-18,6,26,47])for(const y of [-45,45]){
          buis(x,y,3.4);
          for(let i of [1,3,5])disc(x+2*sin(i),y+1.46*cos(i),.64,"#f39939");
        }
        end();
      }else{
        at(0,0,Math.atan2(-10,73));
        for(let j of [-1,0,1]){
          const v=j*32;
          for(let i=0;i<33;i++){
            const x=-53+i*3.9-abs(j)*4,y=v*(1-i/32);
            box(x-1.6,y-1.28,3.2,2.54,i%2?"#d2c49c":"#f6e2b9");
          }
        }
        for(let a of [-1,1])for(let j=0;j<2;j++){
          at(0,0);g.scale(1,a);
          g.beginPath();
          if(j===0){
            g.moveTo(-44,40);
            g.bezierCurveTo(-31,27,6,46,40,19);
          }else{
            g.moveTo(-49,13);
            g.bezierCurveTo(-31,24,-3,4,27,6);
          }
          g.lineWidth=j===1?6:7;g.strokeStyle="#20523c";g.stroke();
          g.lineWidth=j===1?3:4;g.strokeStyle="#98b946";g.stroke();end();
        }
        for(let i=0;i<11;i++)for(let a of [-1,1]){
          const x=-39+7*i,y=50-1.4*i;
          buis(x,y*a,5.3-i*.24);
        }
        end();
      }
    }
    // La flèche est seule à cette hauteur. Les deux tours basses ferment
    // les pignons, à l'est. Le toit est lu en plan, sans les fractures d'AJ14.
    function palais(){
      at(5,51);
      toit(122,6,121,42,PI/2,P.rouge,s>.44);
      for(let j=0;j<3;j++){
        toit(135,-22+27*j,37,22,0,P.rouge,s>.52);
        line(120,-22+27*j,151,-22+27*j,"#ffdd9f",.98);
      }
      for(const y of [-51,62]){
        at(122,y,.074);
        box(-12,-12,32,40,ombre);box(-16,-16,32,32,"#5a3842");box(-15,-15,30,30,"#fad299");
        poly([[-14,-14],[14,-14],[14,14],[-14,14]],"#b7432e");
        poly([[-14,-14],[14,-14],[1,-1],[-4,-3]],"#de7550");
        poly([[14,-14],[14,14],[1,-1]],"#753048");
        poly([[14,14],[-14,14],[1,-1]],"#8e2c32");
        for(let i of [-1,1])for(let j of [-1,1])line(14*i,14*j,0,0,"#ffc778",1.3);
        disc(0,0,2,"#fbd287");end();
      }
      for(let j=0;j<5;j++)toit(-67+j*31,32,27,19,PI/2,P.rouge,s>.72);
      end();
      const oct=(k,r)=>[cos(PI/8+k*PI/4)*r,sin(PI/8+k*PI/4)*r];
      const base=(r)=>Array.from({length:8},(_,k)=>oct(k,r));
      const teintes=["#702438","#6e2739","#872f32","#a03a26","#db6838","#ec8851","#c15134","#9b382c"];
      at(17,21);poly(base(105),"#201c306a");end();
      at(7,11);poly(base(105),"#221c3489");end();
      for(const [j,t] of [105,74,45,21].entries()){
        const dessous=t*.84,larg=t*.39;
        poly(base(t),"#402130");poly(base(t),"#f6d29e",1.6);
        for(let i=0;i<8;i++){
          poly([oct(i,t-1),oct(i+1,t-1),oct(i+1,dessous),oct(i,dessous)],teintes[i]);
          at(0,0,i*PI/4);
          if(t>29)for(let k=-4;k<=4;k++){
            const x=k*t*.073;
            line(x,-t*.918,x*.82,-t*.786,"#ffd28d91",.7);
          }
          box(-larg,-t*.917,2*larg,.98,"#ffb35a");
          end();
        }
        poly(base(dessous),"#7e302b");poly(base(dessous),"#fbc78c",1.25);
        if(t>35)for(let i=0;i<8;i++){
          at(0,0,i*PI/4);
          for(let k=-2;k<3;k++){
            box(k*t*.102-1.6,-t*.757,3.2,t*.058,"#462239");
            box(k*t*.102-1.4,-t*.757,2.7,.67,"#ffe5a0");
          }
          end();
        }
        if(j<3){at(t*.048,t*.051);poly(base(t*.78),"#1d122864");end();}
      }
      for(let j=0;j<8;j++){
        const [u,v]=oct(j,16);
        poly([[0,0],[u,v],oct(j+1,16)],teintes[j]);
        line(0,0,u,v,"#ffdeb4",1.2);
      }
      disc(0,0,4.4,"#ffe7a0");disc(0,0,2.9,"#f49b4c");
    }
    function chaussée(orient){
      at(0,0,orient?PI/2:0);
      const b=orient?3.5:6.5;
      box(2-b,333,b*2+9,137,"#23162677");
      pave(-b,332,b*2,134,"#e1c49a",1.76);
      for(const signe of [-1,1]){
        const u=(b-.3)*signe;
        line(u,332,u,466,"#78514b",1.8);
        line(u-.31,332,u-.31,466,"#fffad9",.66);
        for(let i=0;i<11;i++){
          const y=334+13*i;
          box(u-1,y-.5,3.3,3.7,"#725344a1");box(u-1.09,y-1.09,2.18,2.18,"#ffeac5");
          disc(u,y,.75,"#9f5732");disc(u-.18,y-.18,.44,"#fee57a");
        }
      }
      for(let i=0;i<7;i++){
        at(0,338+20*i,PI/4);const l=orient?1.1:2.26;
        box(-l,-l,2*l,2*l,"#864441");box(-.77*l,-.77*l,1.54*l,1.54*l,"#ecc477");
        box(-.49*l,-.49*l,.98*l,.98*l,"#ad6538");end();
      }
      end();
    }
    function allumerPalais(){
      const lampe=(x,y,r,c)=>{
        if(!dans(x,y,r))return;
        disc(x,y,r,grad(x,y,r,[c+"ce",c+"71",c+"22",c+"00"],0,0));
        disc(x,y,min(1.65,r*.11),"#ffe9a7");
      };
      for(let j=0;j<60;j++){
        const a=T*j/60;
        lampe(192*sin(a),192*cos(a),15,j%3?"#ff8b27":"#ffba3a");
      }
      for(let j=0;j<16;j++){
        const a=T*j/16;
        lampe(95*sin(a),-51+91*cos(a),12,"#ff6023");
      }
      for(let j=0;j<11;j++)for(let cote of [-1,1]){
        lampe(cote*6.2,334+j*13,8,"#ffa733");lampe(-334-j*13,cote*3.2,5,"#f7a353");
      }
      for(let j=0;j<20;j++)for(const cote of [-1,1]){
        if(abs(477+21*j-677)>=10)lampe(9.4*cote,477+21*j,12,"#ffa235");
      }
      for(const [x,y] of [[0,-51],[127,-51],[127,62],[-31,315],[31,315]])
        lampe(x,y,x===0?38:22,"#ff9730");
      for(let j=0;j<6;j++)lampe(19+j*10.4,82,9,"#79efff");
    }
    function soirSurLeau(){
      // Une lumière chaude sur la pierre, un trait brisé sur le courant.
      // L012 au 004 et L021 au 006. Les distances rythment le dessin.
      if(s<.28)return;
      function lanterne(x,y,dx,dy,i){
        if(!dans(x,y,22))return;
        const bleu=n===4&&i%4===0,pourpre=n===4&&i%5===0;
        const c=bleu?"#69f4ff":pourpre?"#f27893":"#ff9730";
        disc(x,y,9,grad(x,y,9,[c+"f2",c+"33",c+"00"],0,0));
        disc(x,y,.91,miel);disc(x,y,.49,"#fff9e6");
        if(s<.64)return;
        at(x,y,atan2(dy,dx));
        for(let j=0;j<20;j++){
          const a=hache(i,j,n),f=(a%14)*.14-.98;
          const u=4.5+j*.35;
          line(u,f-.35,u,f+.46+(a%9)*.148,c+(j%3?"71":"cd"),.18+(a%4)*.06);
        }
        end();
      }
      if(n===4&&dans(1040,-2920,470)){
        for(let i=0;i<2;i++)for(let cote of [-1,1]){
          for(let j=-15;j<=15;j++){
            if(abs(j)<=2||abs(abs(j)-8)<=1||abs(j)===4)continue;
            if(i)lanterne(1040+j*19,-2920+cote*10.4,0,-cote,j+3*cote);
            else lanterne(1040+cote*10.4,-2920+j*19,-cote,0,j-2*cote);
          }
        }
      }
      if(n===6&&dans(707,-2760,275)){
        for(const v of d.rues)if(v.mode==="quai"){
          for(let i=0;i<v.trace.length;i+=5){
            const [x,y]=v.trace[i];
            if([-2871,-2814,-2760,-2688,-2616].some(b=>abs(y-b)<9))continue;
            const bord=x>710?-1:1;
            lanterne(x+5*bord,y,bord,0,i);
          }
        }
      }
      if(n===50&&dans(0,0,752)){
        for(let j=-690;j<=690;j+=18)for(let cote of [-1,1]){
          if(abs(j)<46)continue;
          for(let [x,y] of [[j,7.8*cote],[7.8*cote,j]])if(dans(x,y,10)){
            const c=hache(x,y,n)%3?"#ff8e27":"#f33335";
            disc(x,y,6,grad(x,y,6,[c+"a1",c+"00"],0,0));disc(x,y,.41,miel);
          }
        }
      }
    }
    function nuitTombee(){
      g.fillStyle="#71255539";g.fillRect(-d.rayon,-d.rayon,d.rayon*2,d.rayon*2);
      const halo=g.createLinearGradient(-d.rayon,0,d.rayon,d.rayon*.2);
      halo.addColorStop(0,"#ffbe6354");halo.addColorStop(.55,"#322d6660");halo.addColorStop(1,"#122a5092");
      g.fillStyle=halo;g.fillRect(-d.rayon,-d.rayon,d.rayon*2,d.rayon*2);
      const ville=d.villes.find(v=>[4,6,48,50,75].includes(n)&&["rovia","suribus","lindarth","algade","collinia"].includes(v.id));
      if(ville){
        const {x,y,r}=ville,ray=r*1.78;
        disc(x,y,ray,grad(x,y,ray,["#071f4c82","#0d244f75","#11295452","#11295400"],0,0));
      }
      if(n===100&&dans(0,0,534))disc(0,0,533,grad(0,0,533,["#38133635","#35173f5e","#25153b8c","#2d1f4600"],0,0));
      g.globalCompositeOperation="screen";
      for(let [m,x,y,w,b,rot] of d.objets){
        if(!dans(x,y,max(65,w))||["arbre","tente","roche","pilier","puits","fleche","pignons","galerie"].includes(m))continue;
        if(!options.fans&&d.sites.some(p=>p.origine==="fans"&&hypot(p.x-x,p.y-y)<p.rayon))continue;
        const t=hache(9*x,17*y,n);
        if(t%5===0&&m==="toit")continue;
        const a=rot*PI/180,py=cos(a)*b*.52,px=-sin(a)*b*.52;
        const c=t%9?"#ffa733":"#ff6436",r=min(16,max(7,w*.69));
        disc(x+px,y+py,r,grad(x+px,y+py,r,[c+"b8",c+"4d",c+"00"],0,0));
        if(w*s<14||!["toit","chalet","auberge","maison","hotel","boutique","forge"].includes(m))continue;
        at(x,y,a);
        for(let i=0;i<3;i++)if((t>>(i+6))%3){
          const u=(i-1)*.28*w;box(u-.69,b*.48,1.38,.49,"#ffec84");
          box(u-.12,b*.49,.22,.47,"#fffbdd");
        }
        end();
      }
      if(n===100)allumerPalais();
      soirSurLeau();
    }
    return {fond,voie,pont,ruban,jardins,palais,chaussée,devantures,marche,nuitTombee,theatre,colisee,boutique,marchéDeJour};
  }
  return quartier;
})();

/* Dessin à l'échelle du paysage et de la rue. Unités locales en mètres. */
"use strict";
const Peinture=(()=>{
  const {min,max,sin,cos,sqrt,PI,hypot,floor,ceil,atan2,abs}=Math;
  const {cent,hache,alea,chemin,borne}=Geo;
  const P=Pinceaux({Path2D}),T=2*PI;
  const toitures={
    terre:[P.rouge,P.rouge,P.pots,P.ardoise,P.pailles],
    chaume:[P.pailles,P.pailles,P.pots,P.fer,P.ardoise],
    tuile:[P.rouge,P.pots,P.rouge,P.rouge,P.ardoise],
    bleue:[P.bleu,P.ardoise,P.pale,P.bleu,P.pale],
    cuivre:[P.pots,P.rouge,P.fer,P.bleu,P.fer],
    fer:[P.fer,P.ardoise,P.fer,P.bleu,P.pale],
    neige:[P.pale,P.pale,P.ardoise,P.rouge,P.pale],
    rubis:[P.rouge,P.rouge,P.pots,P.rouge,P.pale]
  };
  const make=(w,h)=>{const a=document.createElement("canvas");a.width=w;a.height=h;return a;};
  let grain;
  function poussiere(){
    if(!grain){
      grain=make(512,512);
      const g=grain.getContext("2d"),h=alea(321);
      for(let i=0;i<13000;i++){
        g.fillStyle=h()<.55?"#fff1c966":"#302f4766";
        g.fillRect(h(0,512),h(0,512),h(.5,3),h(.5,1.8));
      }
    }
    return grain;
  }
  function peindre(g,d,decor,rect,s,options={}){
    const R=d.rayon,[x0,y0,x1,y1]=rect;
    const vue=(x,y,r)=>x+r>x0&&x-r<x1&&y+r>y0&&y-r<y1;
    const {disc,poly,box,at,end,grad,ellipse,line,tree,toit,step,dome,stone,eauVive}=P.outil(g,112*d.etage);
    const ombre="#19304b88",clair="#fff5ce",mur="#dfc798",pierre="#776c62",ardoise="#4f5965";
    const teintes=toitures[d.sol.toits]||toitures.terre;
    const polygone=(x,y,r,n,a=-PI/2)=>Array.from({length:n},(_,i)=>[x+cos(i*T/n+a)*r,y+sin(i*T/n+a)*r]);
    const segment=(pts,c,w,ferme=false)=>{
      chemin(g,pts,ferme);g.strokeStyle=c;g.lineWidth=w;g.stroke();
    };
    const tour=(x,y,r,rose=false)=>{
      disc(x+r*.27,y+r*.38,r*1.1,ombre);
      disc(x,y,r,rose?"#a23a36":"#334958");
      disc(x,y,.94*r,"#d4c695");disc(x,y,.88*r,"#443f4a");
      const facettes=d.etage%3===0?16:12;
      for(let j=0;j<facettes;j++){
        at(x,y,j*T/facettes);
        box(-r*.11,-r,.22*r,.15*r,clair);
        box(-r*.09,-r*.97,.18*r,.10*r,rose?"#9f3c38":"#968876");
        box(-r*.045,-r*.78,.09*r,.19*r,"#151f35");
        end();
      }
      dome(x,y,r*.54,rose?P.rouge:P.fer,facettes);
      disc(x,y,r*.22,clair,r*.015);
      disc(x,y,r*.065,"#ffe595");
    };
    const couronne=(x,y,r,n,angle=0)=>{
      const p=polygone(x,y,r,n,angle);
      poly(p,ombre,min(6,r*.16));poly(p,mur,min(4,r*.10));poly(p,clair,min(1,r*.04));
      for(const [u,v] of p)disc(u,v,min(3,r*.075),clair);
    };
    const dalle=(x,y,r,c=clair)=>{
      disc(x+.4,y+.7,r+.65,ombre);
      disc(x,y,r,c);disc(x,y,r*.84,"#b09a78",r*.04);
      disc(x,y,r*.62,"#e2cb9e",r*.08);
      for(let i=0;i<12;i++){
        const a=i*T/12;
        line(x+r*.66*cos(a),y+r*.66*sin(a),x+r*.98*cos(a),y+r*.98*sin(a),"#aa89709a",r*.013);
      }
    };
    g.save();
    g.beginPath();g.arc(0,0,R,0,T);g.clip();
    g.lineJoin="round";g.lineCap="round";
    if(!options.terrain){
      disc(0,0,R,"#e6e1d3");
      for(let i=-R;i<R;i+=500){line(i,-R,i,R,"#99836544",1/s);line(-R,i,R,i,"#99836544",1/s);}
      for(const [mode,x,y,a,b,theta] of d.lacs){
        ellipse(x,y,a,b,mode.startsWith("ile")?"#e6e1d3":"#7bbec5a1",theta*PI/180);
      }
      if(!d.proposition)for(const [w,p] of d.rivieres) segment(Geo.courbe(p,22),"#719fac9c",max(.9/s,w));
      g.restore();return;
    }
    g.drawImage(decor.fond,-R,-R,2*R,2*R);
    if(s>.72){
      // La forme des couronnes ne dépend pas du point où l'on commence à zoomer.
      g.globalAlpha=borne((s-.72)*.75);
      if(d.etage===5)Bocage.vestiges(g,d,rect);
      Bocage.arbres(g,d,decor.semis,rect,true,make);
      g.globalAlpha=1;
      const grain=poussiere(),p=128;
      g.globalAlpha=borne((s-.72)*.26,0,.49);
      for(let i=floor(x0/p);i<=x1/p;i++)for(let j=floor(y0/p);j<=y1/p;j++)g.drawImage(grain,i*p,j*p,p,p);
      g.globalAlpha=1;
    }
    const bourg=Bourgs(g,d,s,options,vue,P,segment);
    bourg.fond();
    const decorLibre=d.proposition?DecorsLibres(g,d,s,options,vue,P,segment):null;
    decorLibre?.sol();
    // Les filets d'eau plus fins que deux mailles sont repris à leur largeur
    // de dessin. Les raccords exacts restent lisibles à l'échelle d'un quai.
    for(const [w,p] of [...d.rivieres,...d.voies.filter(v=>v.mode==="canal").map(v=>[v.largeur,v.points])]){
      if(w>30||s<.19)continue;
      let t=Geo.courbe(p,6);
      if(!t.some(q=>vue(...q,56)))continue;
      const ambre=d.etage===89&&p[0][0]<0;
      segment(t,ambre?"#fbe399":"#b6ead5",w*1.1);segment(t,ambre?"#e5ac50":"#4cbbba",w);
      segment(t,ambre?"#cc862c":"#2796aa",w*.77);segment(t,ambre?"#bb7223":"#237f9e",w*.54);
    }
    for(let {x,y,r,carre,style,seuil,enclos,rot} of d.villes){
      if(!vue(x,y,r*1.5))continue;
      at(x,y,rot);
      const murs=style==="citadelle"?"#726672":"#b3a68a";
      function enceinte(q,c,w=0){
        if(carre)poly([[-q,-q],[q,-q],[q,q],[-q,q]],c,w);
        else disc(0,0,q,c,w);
      }
      if(d.etage===55&&style==="citadelle"){
        enceinte(r,"#536677");
        if(s>.72){
          g.save();g.beginPath();g.arc(0,0,r,0,T);g.clip();
          for(let a=-380;a<380;a+=10)for(let b=-380;b<380;b+=10){
            box(a+.10,b+.10,9.78,9.78,hache(a,b,55)%3?"#727e89":"#697682");
            disc(a+1,b+1,.32,"#b2bcc3");disc(a+9,b+9,.32,"#434f58");
          }
          g.restore();
        }
      }else if(style!=="triangle"&&style!=="port"&&style!=="quais"&&d.etage!==48){
        enceinte(r,style==="souterraine"?"#75685c":"#c3b991bd");
        enceinte(r*.97,"#e4d7ac42");
      }
      if(enclos){
        enceinte(r,ombre,10);enceinte(r,murs,7);enceinte(r-2,clair,1.6);
        for(let i=0;i<16;i++){
          const a=i*T/16,rad=carre?r/max(abs(cos(a)),abs(sin(a))):r;
          const u=rad*cos(a),v=rad*sin(a);
          disc(u+3,v+4,7,ombre);disc(u,v,6.6,clair);disc(u,v,5,murs);
        }
      }
      end();
    }
    for(const v of d.rues)if(v.mode!=="passerelle")bourg.voie(v);
    for(const v of d.villes)if(vue(v.x,v.y,v.r*1.25)){
      if(v.style==="damier"){
        at(v.x,v.y);
        box(-25,-25,50,50,"#8a6f5c");
        for(let i=0;i<10;i++)for(let j=0;j<10;j++)
          box(-24.9+i*5,-24.9+j*5,4.76,4.76,(i+j)%2?"#f0d7b3":"#ccb7a2");
        end();
      }else if(d.etage===36&&v.style==="triangle")continue;
      else if(d.etage===6&&v.id==="galey"){
        at(v.x,v.y);
        for(let i of [-1,1]){
          toit(i*70,0,23,90,0,P.pots,true);
          dome(i*70,45,13,P.pots,9);
          for(let q=0;q<5;q++)disc(i*55,-32+q*17,2,clair);
        }
        toit(0,-71,112,22,0,P.pots,true);
        for(let i of [-1,1])dome(i*60,-57,16,P.pots,10);
        dalle(0,0,27);eauVive(0,0,15);
        end();
      }else if(v.id!=="rovia")dalle(v.x,v.y,v.seuil);
    }
    if(d.etage===74&&vue(-1150,-180,498)){
      const h=alea(74);
      for(let j=0;j<3200;j++){
        const a=j*2.39,b=h(.03,1),x=-1160+406*b*cos(a),y=-180+436*b*sin(a);
        const t=h(.85,3.5);
        if(!vue(x,y,8)||abs(y+180)<6)continue;
        disc(x,y,t,j%2?"#78d2f3":"#3389d3");
        if(s>.7)for(let k=0;k<6;k++)disc(x+cos(k)*t,y+sin(k)*t,t*.24,"#a3dffd");
      }
    }
    if(d.etage===100&&vue(0,0,490)){
      const socle=[[-332,-177],[-177,-332],[177,-332],[332,-177],[332,177],[177,332],[-177,332],[-332,177]];
      poly(socle,"#e2cbad");poly(socle,"#4c4352",6);poly(socle,"#ffefc9",2.4);
      disc(5,9,198,"#675260");
      for(let j=0;j<4;j++)disc(0,0,198-4*j,["#eddebf","#745657","#f4e3b8","#cec0ac"][j]);
      for(let j=0;j<60;j++){
        at(0,0,T*j/60);
        box(-6,185,12,11,"#70566a");box(-6,188,12,8,"#3c344a");
        box(7,184,6,12,"#fff8d8");
        end();
      }
      for(const [type,x,y,w,b,a] of d.objets)if(type==="galerie")
        toit(x,y,w,b,a*PI/180,abs(a)>1&&abs(a)<80?P.pots:P.rouge,s>.65);
      for(let i of [-1,1]){
        for(let j of [-1,1])dome(i*168,j*70,15,P.rouge,10,true);
        for(let j of [-1,1])dome(i*119,j*215,14,P.rouge,8);
        for(let j of [-1,1])dome(i*147,j*300,13,P.rouge,10);
        dome(i*31,315,14,P.rouge,8);
      }
      box(14,79,63,38,"#908068");box(15,80,61,36,"#fcf2d5");box(17,82,57,32,"#76b6ba");
      box(18,83,55,30,"#46878e");
      box(18,108,55,4,"#9ad1bd");
      step(0,143,39,39,19);
      step(0,278,34,32,14);
    }
    if(d.etage===59&&vue(481,46,90)){
      const h=alea(591);
      ellipse(482,46,47,38,"#89b047",-.24);
      ellipse(484,42,37,29,"#9dc848",-.24);
      for(let i=0;i<870;i++){
        const a=i*2.39,b=h(.12,1),x=484+41*b*cos(a),y=45+33*b*sin(a);
        disc(x,y,h(.06,.32),i%3===0?"#fffce7":i%2?"#b8e563":"#638f33");
      }
    }
    if(d.etage===57&&vue(594,264,128)){
      at(594,264);
      box(-77,-54,154,108,"#eeead9");
      for(let x of [-47,0,47])for(let y of [-25,25]){
        box(x-20,y-20,40,40,"#739455");
        box(x-18,y-18,36,36,"#91ab65");
        const h=alea(hache(x,y,57));
        for(let i=0;i<50;i++)disc(x+h(-18,18),y+h(-18,18),h(.2,.6),h()<.5?"#c5c05c":"#cee3aa");
      }
      for(let i of [-1,1])for(let j of [-1,1])line(i*74,j*52,0,0,"#eeead9",5);
      poly(polygone(0,0,19,8,PI/8),"#aaa8a1");
      poly(polygone(0,0,17,8,PI/8),"#efe3c9");
      end();
    }
    if(d.etage===35){
      if(vue(230,1080,110)){
        box(201,1008,58,144,"#93857b");
        box(202,1009,56,142,"#dfc5a1");
        if(s>.72){
          g.globalAlpha=.52;
          for(let j=0;j<71;j++)for(let i=0;i<14;i++)box(202.12+4*i,1009.1+j*2,3.8,1.81,(j+i)%2?"#cda786":"#daa87c");
          g.globalAlpha=1;
        }
      }
      if(options.mode==="routes"||options.mode==="plans"){
        // Un instant du bois à cases. Il n'y a pas de route permanente.
        g.save();g.setLineDash([6/s,6/s]);
        for(let i=0;i<=11;i++)line(-1200+i*200,-230,-1200+i*200,-2230,"#ecf4d284",1/s);
        for(let i=0;i<=10;i++)line(-1200,-230-i*200,1000,-230-i*200,"#ecf4d284",1/s);
        g.restore();
      }
    }
    if(d.etage===5){
      // La corde à l'arrière du demi-cercle rejoint exactement les deux bords.
      // Les galeries de la voie basse interrompent les parois, puis le chemin
      // de ronde passe sur les murs à une autre hauteur.
      const {x,y,rayon:r}=d.sites.find(p=>p.id==="dedale");
      if(vue(x,y,r+18)){
        const a=atan2(y,x)+PI/2,h=alea(hache(x,y,d.etage)),pas=r/14;
        at(x,y);
        for(let i=2;i<=14;i++){
          const q=pas*i,nb=i===14?1:3+floor(i*.56);
          for(let j=0;j<nb;j++){
            const u=a+PI*j/nb,b=a+PI*(j+1)/nb,f=i===14?b:b-12/q;
            disc(1.7,2.4,q,"#534544",i===14?12:8,u,f);
            disc(0,0,q,"#ead1a2",i===14?8:4,u,f);
            const e=h(u+.03,f-.03);
            line(q*cos(e),q*sin(e),(q-pas)*cos(e),(q-pas)*sin(e),"#6d5851",7);
            line(q*cos(e),q*sin(e),(q-pas)*cos(e),(q-pas)*sin(e),"#dbc796",4);
            if(i%3===0)disc(q*cos(e),q*sin(e),3.7,"#fbdfb2");
          }
        }
        end();
      }
    }
    for(const v of d.voies){
      if(v.mode==="combiné")continue;
      const p=v.trace,w=v.largeur;
      if(!p.some(q=>vue(...q,48)))continue;
      if(["barque","canal","nage","souterrain","variable"].includes(v.mode)){
        g.save();
        const bateau=["barque","canal","nage"].includes(v.mode);
        g.setLineDash([6/s,4/s]);
        segment(p,bateau?"#135675a9":"#49344cba",3/s);
        segment(p,bateau?"#d3fffb":"#f5cb92",1.33/s);
        g.restore();continue;
      }
      const chaussée=v.mode==="rue"||v.mode==="dalles", fin=v.mode==="sentier";
      const lw=max(w,(fin?1.18:2.08)*(options.impression||1)/s);
      if(d.etage===5&&v.etapes.includes("haut")){
        const mur=d.sites.find(p=>p.id==="mur"),i=p.findIndex(([x,y])=>x===mur.x&&y===mur.y);
        if(i!==-1){
          const eleve=p.slice(i);
          segment(eleve.map(([x,y])=>[x+4.5,y+5.5]),"#3c2938a1",lw*2.7);
          segment(eleve,"#544857",lw*2.4);segment(eleve,"#f1c697",lw*1.93);
          if(s>.5){g.setLineDash([.7,2]);segment(eleve,"#5a4347",lw*2.24);g.setLineDash([]);}
        }
      }
      segment(p,"#4f3d37a8",lw*1.48);
      segment(p,chaussée?"#bba894":fin?"#c19a61":"#d49c59",lw*1.21);
      const brique=chaussée&&(d.etage===47||d.etage===56&&v.titre.includes("brique"));
      segment(p,brique?"#da7751":chaussée?"#f4ead1":fin?"#ecce8d":"#ffdc90",lw*.88);
      if(s>.5){
        segment(p,"#ffefcc99",lw*.48);
        if(chaussée&&s>1.5){
          g.save();g.lineCap="butt";g.setLineDash([.15,1.6]);segment(p,"#7254365c",lw*.84);g.restore();
        }
      }
    }
    for(const pont of d.ponts)bourg.pont(pont);
    if(d.etage===8&&vue(0,-320,465)){
      disc(2,-317,450,ombre,10);
      disc(0,-320,450,"#7f735d",8);
      disc(0,-320,450,clair,5.2);
      for(let j=0;j<24;j++){
        const a=j*T/24;
        if(j!==6)dome(450*cos(a),-320+450*sin(a),12,P.bleu,9);
      }
    }
    for(let [mode,w,p] of d.formes){
      if(d.etage===66&&["voute","arc"].includes(mode)||d.etage===65&&mode==="aile")continue;
      if(mode==="parterre"&&d.etage===100){bourg.ruban(p);continue;}
      if(mode==="passerelle"&&d.etage===100){bourg.chaussée(p[0][0]<0);continue;}
      if(mode==="champ"||mode==="parterre"){
        poly(p,mode==="champ"?"#d4aa52bb":"#bf586dcd");poly(p,clair,w);continue;
      }
      if(mode==="dalle"||mode==="socle"){poly(p,mode==="socle"?"#9e7d79":"#c9b894");poly(p,clair,w);continue;}
      const styles={haie:["#335447","#9cbd51"],mur:["#796958","#e1ccac"],cloture:["#563c36","#b98b53"],
        canal:["#f7d39f","#269ab0"],ponton:["#81543a","#d9a85d"],arcade:["#7a6765","#f9f2d9"],passerelle:["#968268","#f2deac"],
        voie:["#b2875d","#eed398"],rempart:["#654851","#b5a183"],gradin:["#77695f","#eee1c5"]};
      let c=styles[mode];
      if(!c)throw Error("Trait absent "+mode);
      segment(p,ombre,w*1.58);segment(p,c[0],w*1.31);segment(p,c[1],w);
      if(mode==="cloture"||mode==="arcade"||mode==="rempart"){
        g.save();g.lineCap="butt";g.setLineDash([w,w*1.4]);segment(p,clair,w*1.3);g.restore();
      }
    }
    for(const v of d.rues)if(v.mode==="passerelle")bourg.pont(v,false);
    bourg.devantures();
    if(d.etage===47){
      if(vue(0,-242,70)){
        box(-46,-291,92,104,"#e2cb9a");
        for(let cote of [-1,1]){
          const t=[[0,-305],[10*cote,-260],[10*cote,-231],[0,-210],[0,-187]];
          segment(t,"#a14b38",6.4);segment(t,"#da7751",5.5);
        }
        segment([[-43,-243],[43,-243]],"#a14b38",5.3);
        segment([[-43,-243],[43,-243]],"#da7751",4.4);
        for(let cote of [-1,1])for(let dy of [-1,1]){
          const u=cote>0?14:-42,v=dy>0?-230:-290;
          box(u,v,28,36,"#95402d");box(u+.83,v+.83,26.34,34.34,"#62874a");
        }
        const h=alea(47);
        for(let cote of [-1,1])for(let dy of [-1,1]){
          for(let j=0;j<175;j++){
            const x=cote*h(15,41),y=-242+dy*h(13,47);
            disc(x,y,h(.4,1.3),cote*dy>0?(h()<.44?"#3575ce":"#85c5fb"):(h()<.64?"#f9963c":"#ffd46b"));
          }
        }
      }
      if(vue(236,-2080,940)){
        const h=alea(338),tons=["#fd9394","#ffd435","#ecaafa","#f6f7ed","#97d3ff"];
        for(let j=0;j<1600;j++){
          const a=j*2.4,r=h(70,845),x=236+r*cos(a),y=-2080+r*sin(a)*.70;
          const i=floor(h(0,5)),b=h(3,10);
          if(!vue(x,y,16)||!decor.semis[Math.round((x+R)/10)+(R/5+1)*Math.round((y+R)/10)])continue;
          disc(x+2,y+2,b,ombre);
          for(let k=0;k<6;k++)ellipse(x+b*.5*cos(k*PI/3),y+b*.5*sin(k*PI/3),b*.61,b*.31,tons[i],k*PI/3);
          disc(x,y,b*.26,"#e39727");
        }
      }
    }
    for(const p of d.sites){
      const {x,y,rayon:r,dessin:m}=p;
      if(!vue(x,y,r*2)||p.origine==="fans"&&!options.fans)continue;
      const h=alea(hache(x,y,d.etage));
      at(x,y);
      switch(m){
        case "clairiere-ronde":
          disc(0,0,r,"#80ad4b7f");
          for(let j=0;j<90;j++){
            const a=j*2.4,q=r*h(.8,1);
            disc(q*cos(a),q*sin(a),h(.07,.24),h()>.5?"#fff0a1":"#ffeff9");
          }
          break;
        case "banc":
          box(-r,-.33,2*r,.66,"#835432");box(-r,-.32,r*2,.18,"#bf9c64");
          break;
        case "clairiere":{
          for(let j=0;j<20;j++){
            const a=j*2.4,q=r*h(.70,1.08),u=q*cos(a),v=q*sin(a);
            if(abs(v-u*.9)<r*.24)continue;
            disc(u+2,v+3,4,ombre);disc(u,v,3.8,"#b5ac8b");disc(u-.5,v-.6,2.7,"#f0e2b9");
            for(let k=0;k<8;k++)ellipse(u+h(-7,7),v+h(-7,7),1.2,.46,h()<.5?"#557c31":"#9db63c",h(0,T));
          }
          break;
        }
        case "cour-prison":
          box(-16,-11,32,22,"#474151");
          box(-15,-10,30,20,"#aaa39b");
          for(let j=0;j<10;j++)for(let i=0;i<15;i++)box(2*i-14.94,2*j-9.94,1.88,1.88,(i+j)%3?"#a1988f":"#b3a9a0");
          for(let i of [-1,1])for(let j of [-1,1])box(i*8-1.6,j*10.4-1,3.2,2,"#141d2a");
          break;
        case "arbre-nu":{
          function fourche(x,y,a,l,t,j){
            const u=x+l*cos(a),v=y+l*sin(a);
            line(x+.3,y+.5,u+.3,v+.5,ombre,t*1.1);line(x,y,u,v,"#443036",t);
            line(x-.14*t,y-.19*t,u-.14*t,v-.19*t,"#b19b7c",t*.38);
            if(j>0){
              for(let i of [-1,1])fourche(u,v,a+i*h(.18,.79),l*h(.56,.85),t*.6,j-1);
            }
          }
          disc(0,0,r*.78,"#493c4d2b");
          for(let j=0;j<7;j++)fourche(0,0,j*T/7,r*h(.24,.42),r*.16,4);
          break;
        }
        case "eau":
          if(d.etage===11&&p.id==="bassin"){
            disc(0,0,r+2,pierre);disc(0,0,r+1,clair);
            eauVive(0,0,r,"#369d9c");
          }
          break;
        case "rocher":
          disc(2,3,r+1,ombre);disc(0,0,r,"#755845");
          for(let j=0;j<20;j++){
            const a=j*T/20;
            at(0,0,a);
            poly([[0,0],[r*h(.91,1),-r*.15],[r*h(.91,1),r*.15]],h()<.5?"#b09271":"#d4b68f");
            end();
          }
          dalle(0,0,10);
          for(let a of [0,PI*.5,-PI*.5]){
            at(0,0,a);
            box(-1.88,-13.7,3.76,7,"#614736");step(0,-14,2.4,6.8,11);
            end();
          }break;
        case "taverne":
          disc(0,0,1.08,"#654337");disc(0,0,.59,"#ffca69");break;
        case "fondation":
          poly([[-r,-r],[r,-r],[r,r],[-r,r]],"#564638",.4);
          for(const [x,y] of [[-r,-r],[r,-r],[-r,r]])disc(x,y,.23,clair);
          break;
        case "place":
          if(d.etage===3){
            disc(2,3,r+2,ombre);
            g.save();g.beginPath();g.arc(0,0,r,0,T);g.clip();
            box(-r,-r,r*2,r*2,"#a3784c");
            for(let j=-r;j<=r;j+=1.15){
              for(let i=-r-h(0,9);i<r;){
                const w=h(6.6,13.2);
                box(i,j,w-.06,1.08,["#ddbc8b","#e2bf8e","#cfa877","#eccb95"][floor(h(0,4))]);
                if(s>2){
                  line(i+.4,j+.18,i+w*.82,j+.19,"#fff0c994",.065);
                  line(i+w*.15,j+.8,i+w*.96,j+.87,"#8c5f3d71",.09);
                }
                i+=w;
              }
            }
            for(let v of [10,12,16,56,57,76,77])disc(0,0,v,"#755331a1",.5);
            for(let i=0;i<32;i++){
              const a=T*i/32;
              disc(cos(a)*14,sin(a)*14,.7,"#ffde87");
              if(abs(sin(a))<.32||abs(cos(a))<.32)continue;
              const u=cos(a)*75,v=sin(a)*75;
              tree(u,v,3.8,3,"jaune");
              if(i%3===0){at(cos(a)*60,sin(a)*60,a);box(-.6,-2.3,1.2,4.6,"#775235");end();}
            }
            g.restore();
          }else dalle(0,0,r,"#e7d4a0");
          break;
        case "ilot":
          disc(0,0,15,"#729951");disc(0,0,14.4,"#9cbe63");
          step(0,3,3,11,12);dalle(0,0,6);
          for(let j=0;j<8;j++)disc(cos(j*T/8)*5,sin(j*T/8)*5,.48,clair);
          break;
        case "radeaux":
          for(let j=0;j<12;j++){
            at(0,0,T*j/12);
            box(0,-1,r*.72,2.1,"#e9b880");
            for(let k=0;k<14;k++)box(r*.72-6+k*.88,-7.2,.82,14.4,k%2?"#ac774c":"#ce9e63");
            end();
          }
          box(-11,-9,22,18,"#c28f5c");break;
        case "camp":case "tentes":
          disc(0,0,r,"#b28b6175");
          disc(0,0,r,pierre,1.45,-1.38*PI,.36*PI);disc(0,0,r-.5,"#dbb876",.7,-1.38*PI,.36*PI);
          disc(0,0,2,"#713931");disc(0,0,1.3,"#ffc54d");break;
        case "ruine":case "colonnes":case "dolmen":
          for(let j=0;j<3;j++){
            const a=T*j/3,v=r*(j===0?.37:.55);
            at(v*cos(a),v*sin(a),j*.81);
            disc(0,0,r*.26,ombre,max(1,r*.07),.1,4.76);
            disc(-.8,-1,r*.26,"#d3bc96",max(.9,r*.048),.06,4.65);
            for(let k=0;k<8;k++){
              const b=k*.7;stone(cos(b)*r*.26-1,sin(b)*r*.26-1,r*.072+1.2,r*.082+1.4);
            }
            end();
          }
          break;
        case "fort":case "prison":case "chateau":case "palais":case "bastion":
          const palais=m==="palais",fer=m==="prison";
          if(d.etage===100&&p.id==="sommet"){bourg.palais();break;}
          if(p.id==="yofel"){
            box(-r*.76,-r*.62,1.52*r,1.23*r,"#d7dcba");
            for(const a of [-1,1]){
              toit(a*r*.63,0,.29*r,r*1.05,0,P.ardoise);
              for(const b of [-1,1])dome(a*r*.63,b*r*.54,.165*r,P.ardoise,12,true);
              box(a*r*.26-r*.12,-r*.23,.24*r,.68*r,"#639658");
            }
            toit(0,-r*.49,1.22*r,.32*r,0,P.ardoise);
            step(0,r*.34,r*.26,r*.38,14);
            break;
          }
          const color=teintes[0];
          const nb=fer?4:palais?12:m==="fort"?6:8;
          poly(polygone(0,0,r,nb,PI/4),"#c3ac84");
          couronne(0,0,r,nb,PI/4);
          for(let j=0;j<nb;j++){
            const a=j*T/nb+PI/4;
            if(j%2===0||fer)dome(r*cos(a),r*sin(a),r*.109,color,8);
            at(0,0,a+PI/nb);
            if(j!==1)toit(r*.69,0,r*.21,r*(fer?.79:.41),0,teintes[(j+1)%teintes.length],s>.7);
            end();
          }
          if(!fer)tour(0,-r*.13,r*.38,palais);
          if(palais){
            for(let i of [-1,1])dome(i*.36*r,r*.23,r*.14,P.rouge,10,true);
          }
          break;
        case "arene":case "colisee":
          if(d.etage===4&&p.id==="theatre"){bourg.theatre(r);break;}
          if(d.etage===75&&p.id==="colisee"){bourg.colisee(r);break;}
          ellipse(0,0,r,r*.79,ombre);
          for(let i=0;i<9;i++){
            const q=r*(.985-i*.052);
            ellipse(0,0,q,q*.78,i%2?mur:clair);
          }
          ellipse(0,0,r*.54,r*.38,"#c58854");
          for(let i=0;i<36;i++)disc(cos(i*T/36)*r*.89,sin(i*T/36)*r*.69,r*.034,pierre);
          break;
        case "grotte":case "gorge":case "mine":case "puits-noir":
          if(d.etage===55&&p.id==="puits"){
            disc(0,0,r+1.1,"#e1e9fb");disc(0,0,r,"#755988");disc(.36,.43,r-.72,"#121c3a");
            break;
          }
          for(let j=0;j<17;j++){
            const a=j/16*PI*1.56-.28*PI;
            ellipse(r*cos(a)*.69,-r*sin(a)*.75,r*h(.22,.37),r*.18,"#514c51",a);
            ellipse(r*cos(a)*.69-r*.045,-r*sin(a)*.75-r*.04,r*.24,r*.15,"#a59781",a);
          }
          if(m!=="gorge"){
            ellipse(0,-r*.2,r*.54,r*.36,"#253341");
            ellipse(0,-r*.14,r*.34,r*.17,"#182338");disc(-r*.23,-r*.16,r*.05,"#95ddc7");
          }
          break;
        case "source":case "bassin":case "thermes":
          for(let i=0;i<3;i++){
            const a=i*2.15;
            eauVive(r*.44*cos(a),r*.43*sin(a),max(1,r*(.31-i*.045)),"#54bdb3");
          }
          break;
        case "chute":
          for(let i=0;i<13;i++)ellipse(h(-r*.62,r*.62),h(-r*.51,r*.51),r*.27,r*h(.36,.9),"#edfdf5ab",.2);
          break;
        case "jardin":case "roses":case "champ":
          if(d.etage===100&&["rosier","parterre","haies"].includes(p.id)){bourg.jardins(p.id);break;}
          if(d.etage===48&&p.id==="cour")break;
          couronne(0,0,r,8);
          for(let i=0;i<8;i++){
            at(0,0,i*PI/4);box(-.17*r,-.85*r,.34*r,.52*r,"#497741");
            const col=["#bf597d","#e9aed4","#ee9e56","#feeed8"][i%4];
            for(let j=0;j<24;j++)disc(h(-.14,.14)*r,h(-.81,-.38)*r,r*.04,col);
            end();
          }
          eauVive(0,0,r*.13);break;
        case "pont":case "balcon":case "jetee":case "escalier":
          if(m==="pont"&&d.ponts.some(b=>b.trace.some(q=>hypot(q[0]-x,q[1]-y)<r+15)))break;
          if(m==="balcon")dalle(0,0,r);
          else step(0,-r,r*.55,2*r,min(120,ceil(r*.7)));
          break;
        case "borne":case "croix":case "dalle":
          stone(-r*.36,-r*.26,r*.72,r*.52);
          if(m==="croix"){box(-r*.07,-r*.68,r*.14,r,ardoise);box(-r*.35,-r*.47,r*.7,r*.13,ardoise);}
          break;
        case "seuil":
          dalle(0,0,r);
          step(0,-r*.9,r*.63,r*1.62,13);break;
        case "marche-couvert":
          if(d.etage===4&&p.id==="marche"){bourg.marchéDeJour(r);break;}
          if(d.etage===49){
            for(let k=0;k<16;k++){
              const a=k*T/16;
              if(abs(sin(a))<.32||abs(cos(a))<.27)continue;
              toit(46*cos(a),46*sin(a),10,7,a+PI/2,P.pailles);
            }
            break;
          }
          for(let i=-2;i<=2;i++)for(let j of [-1,1])toit(i*r*.34,j*r*.45,r*.29,r*.3,0,i%2?P.rouge:P.pale);
          break;
        case "mur":
          if(d.etage===5){
            at(0,0,.71);
            for(let i=0;i<3;i++){
              box(-r,-4+i*2.7,r*2,2.7,"#685758");
              for(let j=0;j<10;j++){
                const u=-r+3.1*j+i%2;
                box(u,-3.9+i*2.7,2.97,2.47,i===0?"#fae3b5":"#ccb687");
                if(i===2){
                  const v=u+.5+h(.2,1.3);
                  disc(v,4.7,.45,"#532f24");disc(v,4.35,.42,"#ffe7bb");
                }
              }
            }
            end();break;
          }
          segment([[-r,-.44*r],[0,0],[.62*r,.71*r]],"#594d53",9);
          segment([[-r,-.44*r],[0,0],[.62*r,.71*r]],"#d0bb92",6);
          break;
        case "labyrinthe":
          if(d.etage===5)break;
          for(let i=1;i<=9;i++){
            const a=h(0,T),q=r*i/10;
            disc(0,0,q,"#534544",r*.052,a,a+T-.24);
            disc(-.008*r,-.01*r,q,"#d0b38b",r*.031,a,a+T-.24);
          }break;
        case "ossements":
          for(let i=-5;i<=5;i++){
            const z=sqrt(1-(i/6)**2);
            line(i*r*.16,0,i*r*.16-r*.06,.51*z*r,clair,r*.046);
            line(i*r*.16,0,i*r*.16-r*.11,-.57*z*r,clair,r*.046);
          }
          line(-r,0,r,0,clair,r*.083);break;
        case "moulin-eau":case "roue":
          disc(0,0,r,pierre,1.3);disc(0,0,r*.88,mur,1);
          for(let i=0;i<12;i++)line(0,0,r*cos(i*T/12),r*sin(i*T/12),pierre,.55);break;
        case "cristal":
          for(let i=0;i<8;i++){
            at(h(-r*.6,r*.6),h(-r*.6,r*.6),h(0,PI));
            poly([[0,-r*.43],[r*.1,0],[0,r*.38],[-r*.21,0]],d.etage===55?"#a890ec":"#beeefd");
            line(0,-r*.43,0,r*.38,"#f3ffff",r*.035);end();
          }break;
      }
      end();
    }
    for(let i=0;i<d.objets.length;i++){
      const [m,x,y,w,b,rot]=d.objets[i];
      if(!vue(x,y,w*1.6)||w*s<.55)continue;
      if(d.etage===100&&["fleche","pignons","galerie"].includes(m))continue;
      if(!options.fans&&d.sites.some(p=>p.origine==="fans"&&hypot(p.x-x,p.y-y)<p.rayon))continue;
      const r=w/2,a=rot*PI/180,seed=hache(x*13,y*11,d.etage);
      const q=P.outil(g,seed),col=teintes[seed%teintes.length];
      if(decorLibre?.objet(m,x,y,w,b,a,seed))continue;
      switch(m){
        case "tour":
          if(d.etage===6){
            poly(polygone(x+2,y+4,r,5),ombre);
            poly(polygone(x,y,r,5),ardoise);
            couronne(x,y,r,5,-PI*.5);
            dome(x,y,r*.47,P.fer,5);
          }else if(d.etage===5){
            // Chambre supérieure vue en coupe, à l'intérieur du fût étroit.
            disc(x+2.8,y+4.8,r+.6,ombre);disc(x,y,r,"#bdb9ac");disc(x,y,15,"#26303b");
            disc(x,y,14.4,"#121c2c");disc(x,y,13.8,"#7794a1",.18);
            for(let q of [2.4,6,9.65,10,10.35,12.5])disc(x,y,q,"#72a2b3",q===10?.24:.08);
            for(let i=0;i<16;i++){
              at(x,y,i*T/16);
              line(0,-2.4,0,-13.8,i%2?"#7d92ac":"#9de9ef",.12);
              if(i%2===0)box(-.48,-12,.96,.96,"#e4faff");end();
            }
            step(x-1.5,y-1.6,1.9,3.2,9);
            disc(x+1.5,y,1.3,"#b6abba");disc(x+1.5,y,.28,pierre);
            for(let i=0;i<12;i++){
              at(x+1.5,y,i*T/12);line(0,.3,0,1.3,"#675451",.09);end();
            }
          }else if(d.etage===74)tour(x,y,r,true);
          else if(d.etage===75){
            disc(x+r*.22,y+r*.24,r,ombre);disc(x,y,r,"#101a2d");
            for(let j=0;j<22;j++)disc(x,y,(1-.035*j)*r,j%3?"#434160":"#636582",r*.012);
            dome(x,y,r*.54,P.fer,18);
          }else tour(x,y,r);
          if(d.etage===3){disc(x,y,r*.54,"#132434a1");disc(x,y,r*.16,"#efe6c0",r*.023);}
          break;
        case "tronc":
          at(x,y);
          for(let j=0;j<14;j++){
            const angle=j*T/14;
            at(0,0,angle);
            const q=r*(1.4+.23*sin(j*6.8+seed));
            poly([[0,-r*.19],[q*.76,-r*.07],[q,0],[q*.79,r*.09],[0,r*.12]],"#69452b");
            line(r*.6,0,q*.97,0,"#ce9156",r*.06);
            end();
          }
          disc(r*.16,r*.22,r,ombre);disc(0,0,r,"#503f30");disc(0,0,r*.91,"#98643c");
          for(let j=1;j<=7;j++)disc(0,0,r*.115*j,"#d4a669",r*.034);
          for(let j=0;j<12;j++){
            const angle=j*T/12;
            disc(r*.84*cos(angle),r*.84*sin(angle),r*.087,clair);
          }
          for(let j=0;j<7;j++)q.tree(cos(j*T/7)*r*.77,sin(j*T/7)*r*.77,r*.36,2);
          dome(0,0,r*.24,d.etage===3&&x>2500?P.bleu:P.pailles,9);
          if(d.etage===3&&x>700&&x<900){
            g.rotate(atan2(1840-y,780-x)-PI/2);step(0,r*.74,r*.35,r*.5,12);
            box(-2,r*.70,4,1.15,"#633519");
          }
          end();break;
        case "arbre":q.tree(x,y,r,0);break;
        case "fontaine":case "puits":
          eauVive(x,y,r,"#5cc7bc");disc(x,y,r*.35,clair);break;
        case "dome":case "kiosque":case "tente":
          if(m==="tente"){
            poly(polygone(x+.6,y+.8,r,9),ombre);
            const c=polygone(x,y,r,10);
            poly(c,"#6e3754");
            for(let j=0;j<10;j++)poly([[x,y],c[j],c[(j+1)%10]],j%2?"#834158":"#b0647b");
            disc(x,y,.4,clair);
          }else dome(x,y,r,col,9);break;
        case "colombier":
          ellipse(x+r*.51,y+1.23*r,r*1.25,1.51*r,"#1b243b73",-.39);
          disc(x,y,r,clair);disc(x,y,r*.91,"#bdb79f");
          dome(x,y-r*.36,r*.93,["#87cfeb",seed%2?"#316ea6":"#204e7c","#173458"],11);
          disc(x,y-r*.36,1.2,"#f1bc58");
          if(s*r>=4)for(let j=-1;j<2;j++)disc(x+j*r*.29,y+.71*r,r*.069,"#1c344f");
          break;
        case "pied-dore":
          box(x-w/2,y-b/2,w,b,"#632b43");
          box(x-w/2+.9,y-b/2+.9,w-1.8,b-1.8,"#f2dfb6");
          box(x-w/2+1.5,y-b/2+1.5,w*.29,b-3,"#d69d42");
          box(x+w/2-3,y-b/2+.8,2.1,b-1.6,"#fff4cf");
          break;
        case "portail":
          at(x,y,a);
          for(let j of [-1,1]){stone(j*r-1,-b/2,2,b);disc(j*r,0,1.3,clair);}
          line(-r,0,r,0,"#578c9b",1.3);line(-r,-.15,r,-.15,"#c0f8ff",.52);
          end();break;
        case "pilier":case "statue":case "horloge":case "phare":
          dalle(x,y,r);dome(x,y,r*.64,col,8,true);break;
        case "moulin":
          dome(x,y,r*.65,P.pailles,10);
          at(x,y,a+.4);
          for(let k=0;k<4;k++){
            g.rotate(PI*.5);
            box(-r*.08,-r,r*.18,r*.82,"#efe7c8");
            line(0,0,0,-r,"#624b3d",.6);
          }
          end();break;
        case "cellule":
          at(x,y,a);box(-r,-b/2,w,b,"#392f34");
          box(-r+.67,-b/2+.63,w-1.6,b-1.9,"#79645b");
          box(-r+1,-b/2+1.6,w-2,b-2.8,"#af8e6e");box(-.96,b*.5-1.22,1.92,1.6,"#efcc8d");
          end();break;
        case "chalet":
          if(d.etage===22&&w<16){
            at(x,y);box(-5.3,b*.49,10.6,1.5,"#c49765");
            q.toit(0,0,w,b,0,P.ardoise,true);
            q.toit(-2.2,b*.45,3,3.8,PI/2,P.ardoise,true);
            box(2,-2,.92,.92,ardoise);box(2,-2,.73,.68,clair);
            for(let u of [.8,3.3]){box(u-.75,b*.50,1.5,.4,"#517737");for(let j=0;j<5;j++)disc(u-.58+j*.29,b*.5+.2,.08,"#ed6a58");}
            end();
          }else q.toit(x,y,w,b,a,col,w*s>13);
          break;
        case "boutique":
          q.toit(x,y,w,b,a,col,w*s>13);
          if((d.etage===48&&x===-34)||(d.etage===50&&x<0))bourg.boutique(x,y,r);
          break;
        default:q.toit(x,y,w,b,a,col,w*s>13);break;
      }
    }
    if(d.etage===100&&vue(0,674,228)){
      for(let j=0;j<20;j++)for(const cote of [-1,1]){
        const x=9.4*cote,y=477+21*j;
        if(Math.abs(y-677)<10)continue;
        disc(x+.72,y+1.4,1.52,ombre);disc(x,y,1.34,"#755848");disc(x,y,.91,"#ffe591");
      }
    }
    bourg.marche();
    decorLibre?.dessus();
    if(d.etage===61&&vue(0,-201,250)){
      for(let j=0;j<20;j++)for(let cote of [-1,1]){
        const x=7.6*cote,y=-45-j*18.5;
        disc(x+.7,y+1.1,1.1,ombre);disc(x,y,.94,"#473a37");disc(x,y,.66,"#ffdd8d");
        if(options.soir)disc(x,y,8,grad(x,y,8,["#ffd362cf","#ffcd5300"],0,0));
      }
    }
    if(d.etage===49&&s>.4&&vue(-32,-135,80)){
      at(-32,-135);
      const h=alea(49);
      for(let i=0;i<8;i++){
        const a=(i+.5)*T/8;
        const t=[[44*cos(a),44*sin(a)],[11*cos(a+.2),11*sin(a+.2)]];
        segment(t,"#685356",.28);
        for(let j=0;j<20;j++){
          const x=t[0][0]+j*(t[1][0]-t[0][0])/20,y=t[0][1]+j*(t[1][1]-t[0][1])/20;
          disc(x,y,.76,"#48c5d164");disc(x,y,.31,"#dbfff9");
        }
      }
      for(let j=0;j<136;j++){
        const a=j*2.39,b=h(.4,9.7),u=b*cos(a),v=b*sin(a);
        disc(u,v,.70,"#fdb12166");disc(u,v,.22,"#fff0a5");
      }
      end();
    }
    if(d.etage===50&&s>.36&&vue(0,0,800)){
      const h=alea(50);
      for(let i=0;i<4;i++){
        at(0,0,i*PI/2);
        for(let j=0;j<15;j++){
          if(!j)continue;
          for(let bord of [-1,1])for(let k=0;k<4;k++){
            const x=j*46+6+9*k, y=bord*h(7.5,10),rouge=h()<.71,w=h(4,8);
            box(x,y-1.6,w,3.8,ombre);
            box(x,y-1.6,w,3,rouge?"#b7362a":"#eedac0");
            box(x,y-1.5,w,.53,rouge?"#f9684b":"#fff3c6");disc(x+w,y,1,"#ffcf74");
          }
          if(s>1)for(let k=0;k<5;k++)line(46*j+h(4,42),-16,46*j+h(4,42),16,"#332b37ac",.16);
        }
        end();
      }
    }
    if(d.etage===27&&s>.94){
      const p=d.sites.find(p=>p.id==="salle");
      if(p&&vue(p.x,p.y,25)){
        at(p.x,p.y);
        box(-15,-12,30,24,"#254555");
        const h=alea(319);
        for(let i=0;i<6;i++)for(let j=0;j<6;j++){
          box(i*4.8-14.4,j*3.8-11.4,4.7,3.7,["#88ddd5","#93e8d9","#b3fff5"][floor(h(0,3))]);
        }
        box(-1.5,-1,3,2,"#49392e");box(-1.3,-1,2.6,.59,"#c9ac71");end();
      }
    }
    if(options.soir)bourg.nuitTombee();
    g.restore();
  }
  // Les courbes suivent les triangles SW-NE des carrés de la grille de 10 m.
  function courbes(g,d,decor,rect,s,pas){
    const R=d.rayon,N=R/5+1,tab=decor.raw;
    const i0=max(0,floor((rect[0]+R)/10)),i1=min(N-1,ceil((rect[2]+R)/10));
    const j0=max(0,floor((rect[1]+R)/10)),j1=min(N-1,ceil((rect[3]+R)/10));
    g.save();
    const cache=new Map();
    function triangle(x,y,a,b,c,k){
      if(!a||!b||!c)return;
      const hi=max(a,b,c),lo=min(a,b,c);
      const delta=pas*100;
      for(let v=floor((lo-6400)/delta)*delta+6400+delta;v<=hi;v+=delta){
        const pts=[];
        if((a<v)!==(b<v))pts.push([x+k*(v-a)/(b-a),y]);
        if((a<v)!==(c<v))pts.push([x,y+k*(v-a)/(c-a)]);
        if((b<v)!==(c<v))pts.push([x+k*(c-v)/(c-b),y+k*(v-b)/(c-b)]);
        if(pts.length!==2)continue;
        const id=(v-6400)/100;
        if(!cache.has(id))cache.set(id,new Path2D());
        const p=cache.get(id);p.moveTo(...pts[0]);p.lineTo(...pts[1]);
      }
    }
    for(let j=j0;j<j1;j++)for(let i=i0;i<i1;i++){
      const k=i+j*N,x=i*10-R,y=j*10-R;
      triangle(x,y,tab[k],tab[k+1],tab[k+N],10);
      triangle(x+10,y+10,tab[k+1+N],tab[k+N],tab[k+1],-10);
    }
    for(let [v,p] of cache){
      g.lineWidth=(v%(pas*5)===0?1.64:.73)/s;
      g.strokeStyle=v%(pas*5)===0?"#3b253ecb":"#38283ca8";g.stroke(p);
    }
    g.restore();
  }
  return {peindre,courbes};
})();

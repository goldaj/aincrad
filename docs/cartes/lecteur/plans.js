/* Études de détail du plan retenu. Les dimensions non renseignées sont des partis
   de dessin. Les attaches renvoient aux lieux du registre de chaque édition. */
"use strict";
const Planches=(()=>{
  const {PI,sin,cos,min,max,round}=Math;
  const fond="#0c2532",encre="#eef1de",vert="#77d7be",ciel="#9ed7ed",or="#f1c47b",rose="#ed9388",
        mauve="#dfb5f6",pale="#a8c0c8",mur="#78929a",ombre="#071b26",eau="#235977",roc="#334e5a",
        bois="#72523c",pres="#214c43",acier="#233e4a",sol="url(#pavement)",jardin="url(#herbe)",
        lac="url(#eau)",pierre="url(#strates)",parquet="url(#bois)",vide="none";
  const plans=[];
  const ins=(n,id,titre,type,appui,choix,rep,executer)=>{
    const points=rep.map(([lieu,x,y,nom,appui])=>({lieu,x,y,nom,appui}));
    plans.push({n,id,titre,type,appui,choix,points,executer});
  };
  const rep=(n,archive=!!globalThis.ANCIEN58)=>plans.filter(p=>p.n===n&&
    (n!==58||!plans.some(q=>q.n===58&&q.id!=="hypothese")||(p.id==="hypothese")===archive));
  const ech=v=>String(v).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
  const dec=n=>round(n*100)/100;
  const sym={œuvre:vert,fans:mauve,projet:or,invention:"#ffa3a7"};
  const code=n=>String(n).padStart(3,"0");
  const TAU=2*PI;
  let doc=[];
  const add=s=>doc.push(s);
  function att(c=or,f=vide,w=2,d=""){return ' fill="'+f+'" stroke="'+c+'" stroke-width="'+dec(w)+'"'+(d?' stroke-dasharray="'+d+'"':"");}
  function tr(d,c=or,w=2,f=vide,t=""){add('<path d="'+d+'"'+att(c,f,w,t)+'/>' );}
  function l(x,y,u,v,c=or,w=2,t=""){tr("M"+dec(x)+" "+dec(y)+"L"+dec(u)+" "+dec(v),c,w,vide,t);}
  function r(x,y,a,b,f=sol,c=encre,s=2,h=0){add('<rect x="'+dec(x)+'" y="'+dec(y)+'" width="'+dec(a)+'" height="'+dec(b)+'" rx="'+h+'"'+att(c,f,s)+'/>' );}
  function e(x,y,a,b,f=vide,c=vert,w=2){add('<ellipse cx="'+dec(x)+'" cy="'+dec(y)+'" rx="'+dec(a)+'" ry="'+dec(b)+'"'+att(c,f,w)+'/>' );}
  function o(x,y,a,f=vide,c=vert,w=2){e(x,y,a,a,f,c,w);}
  function txt(x,y,t,col=encre,taille=18,poids=500,align="middle",serif=false){
    add('<text x="'+dec(x)+'" y="'+dec(y)+'" font-size="'+taille+'" font-weight="'+poids+'" fill="'+col+'" text-anchor="'+align+'" stroke="none"'+(serif?' font-family="Georgia, serif"':"")+'>'+ech(t)+'</text>');
  }
  function passage(cmd,t,fn){
    add('<g data-act="'+cmd+'" tabindex="0" role="link" aria-label="'+ech(t)+'" style="cursor:pointer"><title>'+ech(t)+'</title>');
    fn();add('</g>');
  }
  function tag(x,y,t,c=encre,taille=17,mini=0){
    const w=max(mini,Array.from(t).length*taille*.54+18);
    r(x-w/2,y-taille+1,w,taille+8,fond,c,.68,4);txt(x,y,t,c,taille,560);
  }
  function groupe(x,y,a,fn){
    add('<g transform="translate('+dec(x)+' '+dec(y)+') rotate('+dec(a)+')">');fn();add('</g>');
  }
  function suite(n,fn){for(let i=0;i<n;i++)fn(i);}
  function tour(x,y,rayon,n=8){
    o(x,y,rayon,acier,or,3);o(x,y,rayon*.79,fond,or,2);
    suite(n,j=>groupe(x,y,360*j/n,()=>r(-rayon*.11,-rayon-1,rayon*.22,rayon*.14,or,or,1)));
  }
  function toit(x,y,w,b,col=bois){
    r(x,y,w,b,col,or,2);l(x+min(w*.25,b*.31),y+b*.5,x+w-min(w*.25,b*.31),y+b*.5,or,2);
    for(let i of [0,1])for(let j of [0,1])l(x+w*i,y+b*j,x+w*i+(1-2*i)*min(w*.25,b*.31),y+b*.5,or,1.3);
  }
  function voie(d,w=18,c=or,f=bois){
    tr(d,fond,w+7);tr(d,c,w+3);tr(d,f,w);
  }
  function eauVive(d,w=55){tr(d,ciel,w+3);tr(d,eau,w);tr(d,"#508eab",1.3,vide,"20 18");}
  function arbre(x,y,a=20,teinte=vert){
    e(x+a*.24,y+a*.32,a,a*.91,ombre,ombre,1);o(x,y,a,pres,teinte,1.7);
    suite(7,j=>o(x+a*.57*cos(TAU*j/7),y+a*.57*sin(TAU*j/7),a*.43,pres,teinte,.84));
    o(x,y,a*.3,pres,teinte,1.3);
  }
  function foret(x,y,w,b,n=8,m=4,taille=15){
    suite(n,j=>suite(m,i=>arbre(x+j*w/n+sin(i*7+j)*6,y+i*b/m+cos(j*8+i*14)*7,taille*(.78+.23*cos(i*170+j*17)))));
  }
  function escal(x,y,w,h,n=12){
    r(x,y,w,h,acier,or,2);suite(n-1,j=>l(x,y+h*(1+j)/n,x+w,y+h*(1+j)/n,or,1.1));
    tr("M"+(x+w/2)+" "+(y+h-4)+"v-"+(h-10),encre,2);
    tr("M"+(x+w/2-5)+" "+(y+14)+"l5 -9 5 9",encre,2);
  }
  function spirale(x,y,r,n=18){
    o(x,y,r,acier,or,2);
    suite(n,i=>groupe(x,y,i*318/n,()=>l(0,-r*.23,0,-r,or,1.3)));
    o(x,y,r*.2,fond,or,2);
  }
  function table(x,y,w,b,n=3){
    r(x,y,w,b,bois,or,2,4);
    suite(n,i=>{for(let j of [y-10,y+b+10])r(x+w*(i+.5)/n-8,j-7,16,14,acier,or,1.3,3);});
  }
  function lit(x,y,w,b){
    r(x,y,w,b,acier,vert,2,3);r(x+4,y+4,w-8,b*.24,pres,vert,1.3,5);
    r(x+2,y+b*.34,w-4,b*.64,pres,vert,1.3);
    l(x+3,y+b*.42,x+w-3,y+b*.42,vert,1.1);
  }
  function baie(x,y,w,a=0){groupe(x,y,a,()=>{r(-w*.5,-4,w,8,eau,ciel,1);l(-w*.5,0,w*.5,0,encre,1);});}
  function porte(x,y,w,a=0){groupe(x,y,a,()=>{l(-w*.5,0,w*.5,0,fond,7);
    tr("M"+(-w*.5)+" 0v-"+w+"a"+w+" "+w+" 0 0 1 "+w+" "+w,or,1.6,vide,"4 3");l(-w*.5,0,-w*.5,-w,or,2.4);});}
  function cote(x,y,u,v,t){
    const a=Math.atan2(v-y,u-x),b=Math.hypot(u-x,v-y);
    groupe(x,y,a*180/PI,()=>{l(0,0,b,0,ciel,1.4);for(let i of [0,b])l(i,-9,i,9,ciel,2);tag(b/2,4,t,ciel,16);});
  }
  function trace(d,c=or,w=3){tr(d,ombre,w+3);tr(d,c,w,vide,"10 7");}
  function fleche(x,y,a=0,c=or){
    groupe(x,y,a,()=>tr("M-8 -7L2 0L-8 7",c,3));
  }
  function nord(x=756,y=40){
    txt(x,y-10,"N",encre,16,650);
    tr("M"+x+" "+y+"l-10 33 10 -7 10 7Z",or,1.6,bois);l(x,y,x,y+26,or,1.2);
  }
  function nuages(x,y,w,u,n=7){
    suite(n,i=>tr("M"+x+" "+(y+10*i)+"q"+(w*.22)+" "+(u-i*2)+" "+(w*.48)+" 3t"+(w*.52)+" -7",mur,.95));
  }
  function pin(x,y,texte,couleur){
    o(x+1.5,y+2,15,ombre,ombre,2);o(x,y,15,fond,couleur,2);
    txt(x,y+5.9,texte,couleur,17,720);
  }
  function lignes(s,limite){
    const res=[""];
    for(const mot of s.split(" ")){
      if((res.at(-1)+" "+mot).length>limite)res.push(mot);
      else res[res.length-1]=(res.at(-1)+" "+mot).trim();
    }
    return res;
  }
  function svg(d,p,z){
    doc=[];
    const titre=code(d.etage)+" · "+p.titre;
    add('<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="880" viewBox="0 0 1240 880" role="img" aria-label="'+ech(titre)+'" font-family="Segoe UI, Arial, sans-serif" stroke-linecap="round" stroke-linejoin="round" stroke="none"><title>'+ech(titre)+'</title>');
    add('<defs>');
    for(let [nom,w,b,f,pat,c] of [
      ["quadrille",32,32,fond,"M0 32V0H32","#1e3d4c"],["pavement",36,22,"#1d3d4c","M0 22V0H36M0 11H36M18 11V22","#315260"],
      ["herbe",19,23,pres,"M3 19l-1 -5m1 5 3 -6m7 -7 -1 -4m1 4 3 -4","#38695e"],["strates",11,11,roc,"M0 11L11 0","#537381"],
      ["bois",73,13,"#563f35","M0 13H73M50 0V13","#8d6650"],["eau",48,17,eau,"M0 7Q8 3 16 7T32 7T48 7","#377795"]]){
      add('<pattern id="'+nom+'" width="'+w+'" height="'+b+'" patternUnits="userSpaceOnUse">');
      r(0,0,w,b,f,vide,0);tr(pat,c,.9);add('</pattern>');
    }
    add('<clipPath id="dessin"><rect width="800" height="566" rx="8"/></clipPath></defs>');
    r(0,0,1240,880,fond,vide,0);
    r(14,14,1212,852,vide,"#8d805e",1);
    txt(43,54,"A I N C R A D     /     "+(d.horsSerie?"HORS SÉRIE":"PLATEAU")+"  "+code(d.etage),or,16,640,"start");
    txt(42,99,p.titre,encre,p.titre.length>42?32:38,600,"start",true);
    txt(1190,57,p.type.toUpperCase(),or,16,700,"end");
    txt(1190,92,"Géométrie de projet",pale,18,500,"end");
    groupe(42,126,0,()=>{
      r(0,0,800,566,"url(#quadrille)",mur,1,8);
      add('<g clip-path="url(#dessin)">');
      p.executer(d,z);
      add('</g>');
      r(0,0,800,566,vide,mur,1,8);
    });
    const tags=[];
    const base=167;
    txt(880,base-13,"REPÈRES",pale,16,650,"start");
    l(880,base,1191,base,mur,1);
    p.points.forEach(({lieu,x,y,nom,appui},i)=>{
      const s=d.sites.find(q=>q.id===lieu);
      if(!s)throw Error(titre+" · repère absent "+lieu);
      const c=sym[appui||s.origine];tags.push(...s.lectures,...s.cotes,...s.fans);
      const step=Math.min(68,442/p.points.length),v=base+step*(i+.5);
      passage("lieu:"+lieu,(i+1)+" · "+nom+" · "+s.titre,()=>{
        pin(x+42,y+126,i+1,c);
        pin(898,v,i+1,c);txt(927,v+6,nom,encre,nom.length>24?16:18,560,"start");
      });
    });
    l(880,629,1191,629,mur,1);
    for(let [i,t,c] of [[0,"Motif des œuvres",vert],[1,"Apport de lecteurs",mauve],[2,"Extrapolation",or]]){
      const vx=i===1?1043:877,vy=i===2?683:656;
      o(vx+6,vy-5,4,c,c,1);txt(vx+18,vy,t,c,15,520,"start");
    }
    const ids=[...new Set(tags)];
    if(d.proposition){
      r(1045,674,8,8,sym.invention,sym.invention,1);
      txt(1061,683,"Invention",sym.invention,15,520,"start");
    }else txt(1192,683,ids.length?ids.length+" appui"+(ids.length>1?"s":""):"Dessin libre",pale,15,500,"end");
    l(42,716,1194,716,"#5b746f",1.2);
    for(let [i,t,c,v] of [[0,d.horsSerie?"Ancien témoin":"Appuis",vert,p.appui],[1,"Dessin proposé",or,p.choix]]){
      const x=42+i*584;
      txt(x,752,t,c,22,650,"start",true);
      lignes(v,60).forEach((q,j)=>txt(x,781+j*24,q,encre,17,450,"start"));
    }
    add('</svg>');return doc.join("");
  }
  // Chaque nouvelle étude choisit ses relations et ses points de lecture.

  ins(3,"zumfut","Les trois arbres de Zumfut","Plan de la place",
    "Trois arbres habités d’environ 30 m de diamètre. Depuis la place, le tronc du sud-est donne accès à un atelier au troisième niveau.",
    "Les centres suivent le plan du plateau. Les cernes, le nombre d’échoppes et le dessin des passerelles sont proposés. Le détail déplie l’étage de l’atelier.",
    [["zumfut",285,276,"Portail"],["tronc-n",253,75,"Tronc du nord"],["tronc-so",93,427,"Échoppes"],["escalier",417,330,"Pied des marches"],["tronc-se",718,348,"Galerie du niveau 3"]],()=>{
      groupe(0,16,0,()=>{
      foret(5,18,512,570,11,10,19);o(285,260,246,parquet,or,2);
      for(const path of ["M90 270H0","M285 481V566","M285 44V-20"])voie(path,22);
      const points=[[285,62],[100.5,377],[469.5,377]];
      for(let i=0;i<3;i++)groupe(...points[i],i===0?90:i===1?-31:-149,()=>{
        o(0,0,67.5,bois,or,4);suite(6,j=>o(0,0,58-j*7,vide,"#bc8761",1));
        suite(9,j=>groupe(0,0,32+j*37,()=>toit(42,-10,17,20)));
        spirale(0,0,22);trace("M26 0H82",encre,2.1);
      });
      for(const a of ["M243 100L127 307","M327 100L447 308"])tr(a,or,4,vide,"6 6");
      o(285,260,26,acier,ciel,2);o(285,260,19,roc,vert,2);tag(285,220,"Place de bois");
      cote(33,471,168,471,"≈ 30 m");
      });l(555,38,555,533,mur,1,"6 8");tag(674,128,"Atelier · N3",or);
      o(674,263,104,parquet,encre,3);o(674,263,76,vide,or,2);
      suite(7,j=>groupe(674,263,j*45,()=>l(0,-75,0,-103,or,1.8)));
      spirale(674,263,40);o(747,237,7,pres,ciel,2);
      trace("M675 219Q718 215 732 244L748 237",vert);fleche(748,237,-21,vert);
      tag(675,411,"Oculus",ciel);l(756,254,758,383,ciel,1,"4 4");nord();
    });
  ins(3,"camp","Le camp derrière les bannières","Plan et détail de tente",
    "La brume tombe devant une ouverture d’environ 5 m. Le camp rond réunit près de vingt tentes. La plus grande est au fond, les bains voisins des repas.",
    "Dix-neuf emprises reprises de la carte. Les murets suivent la roche. Dans la tente des bains, je dessine un mât, un poêle et un tapis circulaire.",
    [["brume",52,280,"Entrée des bannières"],["camp-sud",280,234,"Cour ronde"],["camp-sud",440,283,"Grande toile"],["bains",377,173,"Bains"],["bains",310,112,"Repas à côté"]],d=>{
      r(0,0,800,566,pierre,mur,1);o(280,280,225,jardin,or,3);
      r(-5,257.5,108,45,jardin,vide,0);for(const y of [257.5,302.5]){
        l(0,y,56,y,encre,2);r(42,y-7,13,14,ombre,encre,1);
      }
      trace("M0 280H278Q353 280 394 280");
      for(const [k,x,y,w] of d.objets){
        if(k!=="tente"||Math.hypot(x-2096,y-2920)>25)continue;
        groupe(280+(x-2096)*9,280+(y-2920)*9,0,()=>{
          o(0,0,4.5*w,"#572d45",rose,2);
          suite(9,j=>l(0,0,4.5*w*cos(TAU*j/9),4.5*w*sin(TAU*j/9),"#d58f96",1));
          o(0,0,3,or,or,1);
        });
      }
      cote(55,528,505,528,"≈ 50 m");tag(90,337,"≈ 5 m",ciel);
      r(522,23,260,520,fond,mur,1,7);txt(652,102,"Sous la toile",or,22,650,"middle",true);
      o(652,264,111,"#572d45",rose,3);o(652,264,97,bois,or,1.4);
      suite(14,i=>groupe(652,264,i*360/14,()=>l(0,0,0,-109,rose,1)));
      o(652,264,10,acier,or,2);r(626,288,52,36,acier,or,2,7);o(652,306,9,rose,or,1);
      tag(652,208,"Mât central");tag(652,354,"Poêle",or);
      cote(541,419,763,419,"≈ 8 m");nord(746,43);
    });

  ins(3,"racines","D’un seuil à l’autre sous les arbres","Élévations et coupe",
    "L’arrivée du 002 présente un relief de troncs anciens, puis de la mousse, une lumière dorée et un chemin de pierre. À l’autre bout du plateau, un colimaçon s’élève de la salle terminale.",
    "Une ouverture voûtée et trois vieux troncs sculptés répondent au sous-bois. La hauteur du seuil et les tours de la spirale sont libres. Les deux vues sont indépendantes.",
    [["seuil",251,311,"Porte du bois"],["seuil",120,428,"Pierres moussues"],["futaie",55,169,"Arbres du bois d’entrée"],["tour",600,444,"Salle de la tour sombre"],["tour",679,242,"Dernier colimaçon"]],()=>{
      const dorure="#d9ca86";
      l(417,18,417,536,mur,1,"7 7");
      txt(208,44,"À la sortie du 002",or,23,560,"middle",true);
      txt(611,44,"En montant au 004",or,23,560,"middle",true);
      r(15,76,377,338,pres,mur,1.3,5);
      for(let x of [19,69,301,341]){
        tr("M"+x+" 400q22 -161 6 -318h19q-6 166 4 318Z",mur,1,bois);
      }
      tr("M19 226L164 77H180L18 287ZM32 395L214 76H250L68 401Z",vide,0,"#fbdc7929");
      tr("M91 397V229A111 112 0 0 1 314 229V397Z",encre,2.4,pierre);
      tr("M111 397V229A91 91 0 0 1 293 229V397Z",or,3,parquet);
      suite(9,j=>groupe(202,229,-80+j*20,()=>l(0,-92,0,-109,encre,1.2)));
      for(const x of [154,200,246])groupe(x,365,0,()=>{
        tr("M-21 7Q-5 -19 -9 -91L-25 -135L-6 -121L0 -176L8 -130L24 -148L10 -91Q7 -18 23 6L0 0Z",dorure,2,bois);
        tr("M-12 3Q4 -55 -2 -82T0 -136M14 6Q-3 -38 5 -72L3 -106",dorure,1.1);
        e(0,-93,4,8,vide,dorure,1.4);
      });
      suite(4,j=>{r(102-j*13,397+j*14,201+26*j,14,sol,encre,1.3);
        suite(4,i=>o(111-9*j+64*i,408+j*14,5,pres,vert,.8));});
      for(let x of [50,70,347,328])for(let i=0;i<3;i++)arbre(x+i*7,395-i*21,17);
      passage("ancien:2","Revenir au 002",()=>tag(209,508,"002 → 003",vert));
      r(461,94,313,22,pierre,encre,2);r(461,410,313,25,pierre,encre,2);
      r(461,116,29,294,sol,mur,1.5);r(743,116,31,294,sol,mur,1.5);
      r(560,89,108,32,fond,vide,0);
      tr("M612 89V410",or,7);
      suite(47,j=>{
        const a=TAU*j/22,x=612+63*cos(a),y=404-6.65*j;
        l(612,y,x,y,sin(a)<0?mur:or,4);
        l(x,y,x,y-17,sin(a)<0?mur:or,1);
        l(x,y-17,612+63*cos(a+TAU/22),y-23.65,sin(a)<0?mur:or,1.6);
      });
      r(501,303,16,107,pierre,mur,1);r(714,303,16,107,pierre,mur,1);
      tr("M502 302Q520 273 546 277M730 302Q704 270 686 277",mur,3.8);
      trace("M522 380V165Q521 140 550 136",vert,2.5);
      fleche(550,136,0,vert);passage("autreplan:4:ilot","Monter sur l’îlot du 004",()=>tag(615,508,"003 → 004",vert));
    });
  // Le plan de quartier réemploie le cadastre et les rubans de rue du disque.
  // Les légendes et les grossissements de détail gardent l'unité de la planche.
  function quartier(d,cx,cy,dx,dy,s,w,h){
    const X=x=>dx+(x-cx)*s,Y=y=>dy+(y-cy)*s;
    const dans=(x,y,r=0)=>Math.abs(x-cx)<w+r&&Math.abs(y-cy)<h+r;
    const chemin=p=>p.map(([x,y],i)=>(i?"L":"M")+dec(X(x))+" "+dec(Y(y))).join("");
    for(let v of d.rues){
      if(v.mode==="passerelle"||!v.trace.some(q=>dans(...q,450)))continue;
      tr(chemin(v.trace),v.mode==="quai"?"#738888":"#4d6265",v.largeur*s);
    }
    for(let v of d.rues)if(v.mode==="passerelle"&&v.trace.some(q=>dans(...q,45))){
      const p=chemin(v.trace);
      tr(p,ombre,v.largeur*s+2.6);tr(p,or,v.largeur*s+1);
      tr(p,bois,v.largeur*s-.5);
    }
    for(const [t,x,y,a,b,rot] of d.objets){
      if(!dans(x,y,5)||!["toit","kiosque","arbre","auberge","forge"].includes(t))continue;
      const u=X(x),v=Y(y),l=a*s,m=b*s;
      if(t==="arbre"){o(u,v,l*.45,pres,vert,.74);continue;}
      groupe(u,v,rot,()=>{
        r(-l/2,-m/2,l,m,t==="toit"?roc:bois,t==="toit"?mur:or,.76);
        tr("M"+dec(-.42*l)+" 0h"+dec(.84*l),t==="toit"?"#bdb99e":or,.82);
        if(l>12)tr("M"+dec(-.49*l)+" "+dec(-.48*m)+"l"+dec(.19*l)+" "+dec(.48*m)+" -"+dec(.19*l)+" "+dec(.48*m),mur,.65);
      });
    }
  }
  ins(4,"rovia","Rovia au croisement des canaux","Plan des quartiers",
    "Quatre quartiers s’organisent autour de la croix d’eau. Les quais publics desservent le nord et le sud. Un chenal d’environ 4,6 m passe dans le chantier.",
    "Le tour des quartiers en tirets et les passerelles sont proposés. Le détail de la cale agrandit le passage sous la maison, sans mesurer la longueur du bief.",
    [["quai-n",400,24,"Quai nord"],["logis",216,104,"Logis"],["theatre",584,95,"Théâtre et parc"],["rovia",400,283,"Place sur l’eau"],["marche",584,463,"Marché de jour"],["auberge",215,463,"Auberges"],["chantier",338,475,"Chantier naval"],["porte",400,542,"Sortie vers les rapides"]],d=>{
      r(0,0,800,566,lac,ciel,1);r(150,33,500,500,sol,encre,5);
      for(const x of [275,525])eauVive("M"+x+" 36V530",8);
      for(const y of [158,408])eauVive("M153 "+y+"H647",8);
      eauVive("M400 0V566",15);eauVive("M150 283H650",15);
      eauVive("M337.5 408V478",4);
      quartier(d,1040,-2920,400,283,500/616,308,308);
      // Place carrée et jetées des quatre orientations.
      r(372.4,255.4,55.2,55.2,sol,encre,2.4);
      for(let j=0;j<4;j++)groupe(400,283,j*90,()=>{
        for(let cote of [-1,1])r(cote*5-1.6,-(j%2?36:41),3.2,j%2?8:13,parquet,or,.9);
        l(-13,-23,13,-23,or,1);
      });
      o(584,95,42,jardin,vert,1.3);
      for(let i=0;i<6;i++)tr("M"+(551+i*4)+" 100a"+(33-i*4)+" "+(33-i*4)+" 0 0 1 "+(66-i*8)+" 0",or,2.8);
      r(563,100,42,10,bois,or,1);
      suite(5,i=>suite(5,j=>{if(i!==2&&j!==2)r(553+i*14,434+j*13,9,10,i%2?bois:pres,or,1);}));
      trace("M400 263V158H525V408H275V158H400",ciel,2);
      fleche(472,158,0,ciel);fleche(525,347,90,ciel);fleche(416,408,180,ciel);fleche(275,217,-90,ciel);
      r(12,82,124,170,fond,mur,1,7);txt(74,114,"En barque",ciel,17,600);
      tr("M74 130Q39 172 74 217Q109 172 74 130Z",or,1.6,bois);
      r(63,157,22,32,roc,or,1.5);l(64,171,84,171,or,2);o(74,145,3.8,or,or,1);o(74,204,3.8,or,or,1);
      passage("trajet:20","Suivre le tour des quatre quartiers",()=>tag(74,240,"Le tour →",ciel,16));
      l(23,446,104.17,446,encre,3);for(let x of [23,63.58,104.17])l(x,441,x,451,encre,1.3);
      txt(64,477,"100 m",encre,17,600);nord(739,41);
      r(667,180,120,278,fond,mur,1,5);
      txt(727,213,"La cale",or,18,600);
      r(678,239,98,148,pierre,encre,1.6);r(704,236,46,153,lac,ciel,1.5);
      for(let x of [693,761])for(let y of [249,284,319,355,378])o(x,y,4.7,bois,or,1.2);
      for(let y of [259,343])l(693,y,761,y,or,3.3);
      tr("M728 274Q702 306 728 338Q754 306 728 274Z",or,1.7,bois);
      cote(704,401,750,401,"4,6 m");
      passage("trajet:21","Voir le chenal du chantier",()=>tag(727,441,"Chenal →",ciel,15));
    });
  ins(4,"yofel","Les ailes du château de Yofel","Plan et élévation",
    "Une jetée arrive par le sud. Le château compte quatre tours et cinq niveaux. Salle à manger à l’ouest au deuxième, séjour à l’est au quatrième.",
    "Je tourne le U vers le lac. L’ouverture haute est reportée en élévation. Les pièces ne sont pas toutes au même niveau et la saillie des appuis reste incertaine.",
    [["jetee",237,502,"Jetée de la lanterne"],["yofel",71,218,"Salle à manger · N2"],["yofel",397,216,"Séjour · N4"],["yofel",238,167,"Cour en U"],["yofel",592,183,"Ouverture · N5"]],()=>{
      r(0,0,478,566,jardin,vert,1);foret(12,26,500,401,13,5,16);
      tr("M0 457Q148 410 221 433T476 417V566H0Z",ciel,2,lac);
      r(115,119,229,290,sol,mur,1);r(188,401,97,62,sol,encre,3);
      r(224,456,26,108,parquet,or,2);o(259,472,6,ciel,ciel,1);
      for(const x of [40,355]){toit(x,70,78,300,roc);suite(4,i=>baie(x+39,109+70*i,39));}
      toit(112,60,249,75,roc);
      for(const x of [78,393])for(const y of [77,366])tour(x,y,42,10);
      trace("M237 560V360Q251 322 277 303L346 254",or);
      for(let x of [138,330])suite(5,j=>arbre(x,169+j*44,14));
      tag(236,245,"Vue sur le lac",ciel);nord(305,46);
      r(478,0,322,566,fond,mur,1);txt(638,59,"Cinq niveaux",or,22,620,"middle",true);
      tr("M508 152L601 84L694 152Z",or,2,roc);r(513,152,176,302,sol,encre,3);
      for(let j=0;j<5;j++){
        l(513,151+60*j,689,151+60*j,mur,2);
        for(let i of [541,596,651])tr("M"+(i-11)+" "+(199+j*60)+"v-26a11 11 0 0 1 22 0v26Z",or,1.6,bois);
      }
      r(516,455,197,17,pierre,encre,1);cote(731,181,731,455,"≈ 15 m");
      tag(631,516,"Rebords à vérifier",or);
    });


  ins(4,"ilot","La porte à la barque et le premier chenal","Pavillon, détail et coupe",
    "Un feuillu au nord, le pavillon ouvert et la pente au sud se partagent la butte de 30 m. L’eau arrive du sud-ouest. Elle contourne l’îlot et repart au sud-est.",
    "Le plan approche les deux passes pour comparer les courants. La porte coulisse en deux parties. Je retiens environ 3 m de haut d’après les 10 pieds du texte anglais.",
    [["seuil",202,297,"Pavillon ouvert"],["arbre",192,145,"Grand feuillu au nord"],["entree",74,406,"Entrée des eaux"],["goulet",364,417,"Passe de sortie"],["seuil",662,144,"Embarcation sculptée"],["seuil",581,446,"Sable blanc"]],()=>{
      l(436,18,436,545,mur,1,"6 6");
      o(214,265,185,lac,ciel,2);
      eauVive("M36 484L98 395",55);eauVive("M324 399Q359 408 372 445T409 483",24);
      o(214,265,120,jardin,encre,2.4);o(214,265,116,vide,vert,1.3);
      suite(13,i=>{const a=TAU*(i+.54)/13;o(214+101*cos(a),265+101*sin(a),3,vert,pres,1);});
      escal(202,304,24,76,15);
      o(214,265,47,sol,or,1.8);
      suite(8,i=>o(214+40*cos(TAU*i/8),265+40*sin(TAU*i/8),4.4,pierre,encre,1));
      l(190,267,238,267,ciel,3);spirale(214,251,16);
      arbre(214,185,31);arbre(201,184,18);
      cote(94,57,334,57,"Ø 30 m");nord(387,40);
      trace("M45 475L86 413Q133 414 181 425T309 406L351 422T400 481",ciel);
      fleche(85,417,-43,ciel);fleche(290,412,-16,ciel);fleche(399,480,28,ciel);
      tr("M406 439L379 444",or,1.4);tag(343,512,"≈ 3 m",ciel,16);
      tag(162,519,"Courant de surface",vert,16);
      r(507,51,218,206,pierre,encre,2.3);r(520,65,191,191,sol,ciel,2.8);
      r(528,75,84,171,acier,mur,2);r(618,75,84,171,acier,mur,2);
      for(let x of [542,687])for(let y of [88,230])o(x,y,4,or,bois,1.4);
      tr("M553 159Q611 175 678 152L655 182H576Z",ciel,2.1,roc);
      tr("M615 105V164M608 112L575 151H608ZM623 117L656 147L623 157Z",ciel,2,roc);
      l(615,84,615,230,ombre,3);l(548,205,485,205,or,2);fleche(485,205,180);l(682,205,742,205,or,2);fleche(742,205);
      cote(763,65,763,256,"10 pieds");
      passage("autreplan:3:racines","Revenir aux deux portes du 003",()=>tag(616,291,"En arrivant du 003",or));
      r(469,353,310,132,lac,ciel,1.2);
      tr("M467 482Q556 459 620 460Q692 457 700 409L722 328H776V495H467Z",encre,2,pierre);
      tr("M468 479Q556 456 620 457Q692 454 698 408","#eeeaca",5);
      cote(512,353,512,469,"≥ 2 m");tag(643,385,"Rive sud",vert,16);
      txt(629,534,"Le fond vu de la pente",pale,17,540);
    });
  ins(4,"dix","Deux ouvertures dans la pierre","Tour · niveaux 10 et 18",
    "Le refuge central s’ouvre sur la gauche à mi-galerie. Au 18ᵉ, le relevé place une petite salle à 3 m au plus du passage connu et signale un pilier en saillie.",
    "Le nord est en haut des deux plans. J’ai retenu 2 m entre les pièces du second détail. Le ressaut est agrandi à part. La salle de droite communique avec le 007.",
    [["tour",301,354,"Galerie droite"],["tour",222,260,"Ouverture à gauche"],["tour",114,207,"Refuge central"],["tour",545,324,"Pilier saillant"],["tour",649,235,"Petite salle"],["tour",627,174,"Liaison avec le 007"]],()=>{
      l(393,26,393,539,mur,1,"6 6");
      txt(197,44,"10  ·  Le refuge",or,25,580,"middle",true);
      txt(590,44,"18  ·  La salle cachée",or,25,580,"middle",true);
      r(253,139,52,260,sol,encre,2.4);
      tr("M253 139l60 -60h75M305 139l53 -52M253 399l61 85h60M305 399l47 65h27",encre,2);
      r(38,184.5,169,169,sol,encre,2.4);r(203,245,54,48,sol,vide,0);
      for(const y of [245,293])l(207,y,253,y,encre,2);
      for(const y of [203,337])for(const x of [51,182])o(x,y,6,roc,or,1.3);
      r(62,223,12,91,parquet,or,1,3);r(171,224,13,16,parquet,or,1);r(171,298,13,16,parquet,or,1);
      o(117,268,22,acier,vert,1.6);o(117,268,15,pres,vert,1);
      trace("M333 477L279 399V139L327 87",or,2.6);fleche(279,172,-90);
      trace("M279 269H151",vert,3);fleche(149,269,180,vert);
      cote(349,139,349,399,"≈ 20 m");nord(86,85);
      tag(123,387,"Au centre du fût",vert,16);tag(197,526,"Sens de montée ↑",or);
      r(458,74,56,315,sol,encre,2);
      tr("M458 389v20h56v-20M458 74v-6h56v6",encre,2);
      r(542,137,140,154,sol,encre,2.4);
      r(511,193,35,42,sol,vide,0);l(514,193,542,193,encre,2);l(514,235,542,235,encre,2);
      r(511.9,240,3,14,or,or,1);
      trace("M486 389V80",or,2.8);fleche(486,80,-90);
      trace("M486 214H584",mauve,2.6);fleche(584,214,0,mauve);
      passage("autreplan:7:froid","Franchir le passage vers la tour du 007",()=>{
        o(612,214,21,acier,mauve,2);o(612,214,15,fond,mauve,1);
        tr("M612 202l9 12 -9 12 -9 -12Z",mauve,1.7);
        tag(633,99,"Vers le 007",mauve);
      });
      l(514,247,585,366,or,1.2,"4 4");
      r(580,335,168,181,ombre,mur,1,5);
      tr("M676 348v42h-30v50h30v62h57V348Z",encre,1.2,pierre);
      r(646,390,30,50,bois,or,2);
      l(645,449,645,477,ciel,1);l(676,449,676,477,ciel,1);
      cote(645,474,676,474,"≈ 15 cm");tag(656,369,"Détail",or,16);
      l(514,124,514,167,ciel,1);l(542,124,542,167,ciel,1);cote(514,144,542,144,"2 m");
      tag(480,452,"≤ 3 m",ciel);txt(483,491,"au relevé",pale,16);
      txt(483,514,"des couloirs",pale,16);
    });

  ins(4,"granit","Au-dessus de la cascade","Tour · niveau 20",
    "Un hall rond avec clôture précède la chambre aveugle en granit. L’eau passe par la porte et retombe vers le 19ᵉ. En face, une autre spirale rejoint le plateau 005.",
    "Je retiens 50 m de profondeur et 38 m de large. Les piliers clairs, le dessin de la grille et le niveau de la nappe donnent une lecture possible du passage.",
    [["tour",242,466,"Montée du 19ᵉ"],["tour",146,398,"Clôture"],["tour",214,318,"Deux battants"],["tour",161,142,"Piliers lumineux"],["tour",555,343,"Écoulement"],["tour",237,86,"Colimaçon vers le 005"]],()=>{
      l(407,25,407,541,mur,1,"6 6");nord(349,54);
      r(111,42,198,260,sol,encre,3);o(210,390,88,sol,encre,2.8);
      r(192,295,36,14,acier,vide,0);l(192,302,228,302,ciel,3);
      for(let j=0;j<5;j++)for(let x of [136,284]){
        const v=77+j*47;o(x,v,9,eau,ciel,2);o(x,v,4,encre,ciel,1.2);
      }
      tr("M193 302l-12 -14M227 302l12 -14",or,4);
      spirale(210,75,18);spirale(210,457,17);
      trace("M210 437V96",or,2);fleche(210,112,-90);
      tr("M166 424Q210 397 254 424",vert,3);
      suite(9,j=>o(166+j*11,424-13.5*sin(PI*j/8),2.6,pres,vert,1.5));
      for(let x of [196,223]){tr("M"+x+" 250q-5 40 0 64t0 59t0 55",ciel,2.1,vide,"8 6");fleche(x,430,90,ciel);}
      cote(74,42,74,302,"≈ 50 m");
      tag(210,515,"Hall et chambre · plan",or);
      tag(605,62,"Deux escaliers · coupe",or);
      r(441,131,330,21,pierre,encre,2);r(441,275,111,20,pierre,encre,2);r(631,275,140,20,pierre,encre,2);
      r(441,275,18,168,pierre,encre,1.7);r(445,436,326,15,pierre,mur,1.6);
      r(444,274,18,25,fond,vide,0);
      for(let i=0;i<20;i++){
        const a=i/20*TAU*1.35;
        l(729+21*cos(a),274-i*6.4,729,274-i*6.4,or,3.8);
      }
      l(729,153,729,275,or,3);tr("M703 152h48",fond,23);
      r(659,198,13,76,roc,ciel,2);o(665.5,199,8,ciel,encre,1.5);
      r(641,238,58,35,lac,ciel,1);r(524,258,118,16,lac,ciel,1);
      r(636,153,12,84,pierre,mur,1);
      tr("M557 259Q582 270 575 310T591 396L617 415V262Z",ciel,1.2,lac);
      for(let j=0;j<13;j++){
        r(611-5*j,282+12*j,24,7,bois,or,1.3);
      }
      for(let x of [535,541,547])l(x,247,x,274,vert,1.4);
      for(let i=0;i<3;i++){tr("M"+(561+9*i)+" 277q8 11 5 35t-6 44",ciel,2);fleche(560+9*i,356,90,ciel);}
      txt(514,200,"Hall",vert,18,590);txt(510,410,"19",encre,18,620);txt(485,254,"20",encre,18,620);
      passage("saut:5:seuil","Monter au 005",()=>tag(721,102,"005",or,16));tag(610,513,"L’eau descend vers le 19ᵉ",ciel,17);
    });
  ins(5,"souterrain","De Karluin à Mananarena","Coupe dépliée",
    "Trois niveaux de catacombes explorés, une chapelle sous une demeure, puis un tunnel et un puits vertical. Le trajet est donné pour environ trois miles.",
    "La coupe rapproche le puits de l’entrée pour montrer les gradins. Les hauteurs des salles et la pente des galeries restent libres. Le trajet en plan mesure 4,71 km.",
    [["karluin",125,110,"Quartier habité"],["catacombes",60,191,"Volée des statues"],["chapelle",207,262,"Chapelle enfouie"],["remontee",484,334,"Puits de remontée"],["mananarena",648,317,"Cuvette en gradins"]],()=>{
      tr("M0 148H530V178H560V209H591V240H622V271H682V240H715V209H745V178H773V148H800V566H0Z",mur,2,pierre);
      const maison=(x,y,w,b)=>{
        r(x,y,w,b,sol,encre,2);tr("M"+(x-3)+" "+y+"l"+(w*.5+3)+" -24 "+(w*.5+3)+" 24Z",or,2,bois);
        r(x+w*.38,y+b*.45,w*.25,b*.55,bois,or,1);
      };
      for(let x of [105,162,219,314])maison(x,87,48,61);
      for(let i=0;i<4;i++){maison(534+i*31,149+i*31,21,29);maison(747-i*31,149+i*31,21,29);}
      for(const [x,y,w,b] of [[37,150,44,124],[46,243,243,41],[144,212,125,70],[250,278,33,83],[115,333,168,41],[116,368,38,77],[124,419,389,39],[462,140,51,302]])r(x,y,w,b,fond,vide,0);
      tr("M0 147H37V284H249V333H115V458H513V147H530",encre,2);
      tr("M81 147V242H144V212H269V242H289V374H154V419H462V147H405",encre,2);
      for(let y of [159,183,207])l(39,y,79,y+22,or,2);
      for(const x of [169,203,237])for(const y of [232,259])r(x,y,18,8,bois,or,1);
      escal(252,290,27,42,6);escal(119,375,31,42,7);
      trace("M59 142V264H265V350H136V439H486V149H520",vert);
      for(const x of [475,495])l(x,151,x,423,ciel,2);
      suite(19,i=>l(475,158+i*14,495,158+i*14,ciel,1.3));
      for(const y of [215,352,442])tag(27,y+3,"N"+(y<300?1:y<400?2:3),or,15);
      tag(603,86,"Mananarena");tag(337,395,"Galerie étroite",ciel);
      tag(315,511,"≈ 3 mi selon le récit",or);tag(654,453,"Mine distincte");
    });

  ins(5,"cristal","Deux escaliers dans le cristal noir","Tour · coupe et sommet",
    "Le fût mesure 300 pieds dans la traduction anglaise. La salle de 30 m sur 15 m s’illumine en cercles. Un colimaçon descend du plafond à environ 3 m de l’autre accès.",
    "La coupe rapproche les deux façades. Le plan réunit deux instants de la traversée. Pour ce dessin, je mesure les 3 m entre les axes des deux escaliers.",
    [["bas",128,445,"Grande porte"],["haut",245,382,"Porte du chemin de ronde"],["tour",435,291,"Cercles de lumière"],["tour",511,260,"Montée par le sol"],["tour",577,206,"Spirale vers le 006"],["tour",339,488,"Couloir de marbre noir"]],()=>{
      const nuit="#0a1422",reflet="#c0ebff",bleuF="#436987";
      l(290,28,290,538,mur,1,"6 6");
      r(101,63,134,402,nuit,encre,2.5);
      r(101,129,13,335,pierre,mur,1.3);r(222,129,13,335,pierre,mur,1.3);
      tr("M101 465v-39h12v39M223 390v-23h12v23",or,2,bois);
      r(235,390,40,74,pierre,mur,1.5);l(234,390,277,390,or,2.5);
      tr("M78 466H276",encre,2);l(101,128,235,128,ciel,2);
      for(let x of [146,168,190])l(x,168,x,353,mur,1.3,"3 10");
      for(let h of [212,222,286,296])l(136,h,201,h,mur,1);
      l(168,63,168,128,or,2);
      suite(14,j=>l(168,68+j*4.4,168+12*cos(j*.72),68+j*4.4,or,2.6));
      l(122,111,135,111,ciel,2);l(197,111,213,111,ciel,2);
      cote(51,63,51,465,"300 pi · 91,44 m");cote(102,507,235,507,"≈ 30,48 m");
      passage("saut:6:seuil","Monter au 006",()=>tag(174,35,"006",vert,16));l(235,63,487,63,ciel,1,"5 6");l(235,128,393,128,ciel,1,"5 6");
      o(528,220,168,nuit,encre,3.3);
      for(let i=0;i<20;i++)groupe(528,220,i*18,()=>{
        tr("M0 -34V-65L14 -79V-111L-11 -137V-160",i%2?bleuF:acier,1.4);
      });
      for(let v of [60,85,110,115,126,150])o(528,220,v,vide,v===110||v===115?reflet:bleuF,1.3);
      escal(500.6,202.1,21.3,35.8,9);spirale(544.8,220,14.56);
      l(511.2,155,511.2,198,ciel,1,"3 4");l(544.8,155,544.8,202,ciel,1,"3 4");cote(511.2,166,544.8,166,"3 m");
      cote(361,25,695,25,"Ø ≈ 30 m");
      groupe(738,216,90,()=>tag(0,0,"Hauteur ≈ 15 m",ciel,17));
      tag(526,357,"À environ 10 m",ciel,16);
      r(317,423,452,105,nuit,mur,1.6);
      for(let i=0;i<6;i++)for(let y of [431,501]){
        const x=356+i*46;r(x,y,21,19,roc,mur,1.2);
        tr("M"+(x+3)+" "+(y+5)+"h15m-15 4h15m-15 4h15",or,.85);
      }
      groupe(667,476,90,()=>escal(-32,-61,64,126,16));
      trace("M360 476H711",vert,2.6);fleche(711,476,0,vert);
      txt(542,553,"Depuis la galerie aux inscriptions",encre,16);
    });
  ins(6,"stachion","Le pavement de Stachion","Plan et détail de sol",
    "La place carrée de 50 m est revêtue de dalles de 20 cm. Des joints forts dessinent des groupes de neuf sur neuf. La grille du centre cède la place au portail.",
    "Je conserve les 27 groupes suggérés par le souvenir de la bêta. Une bordure rattrape le reliquat. Les chiffres de l’agrandissement forment un exemple.",
    [["stachion",245,258,"Portail au centre"],["stachion",393,119,"Groupe agrandi"],["stachion",614,354,"Dalle chiffrée"]],()=>{
      r(20,33,450,450,sol,encre,4);
      suite(28,i=>{
        const t=26.3+16.2*i;
        l(t,39.3,t,476.7,mur,1);l(26.3,t,463.7,t,mur,1);
      });
      for(let i=0;i<27;i++)for(let j=0;j<27;j++)if((i*7+j*3)%10<2)r(27.5+i*16.2,40.5+j*16.2,13,13,acier,vide);
      r(236.9,249.9,16.2,16.2,pres,vert,2);
      r(382.7,104.1,16.2,16.2,bois,or,2);l(399,104,519,144,or,1,"7 5");l(399,120,519,396,or,1,"7 5");
      cote(20,519,470,519,"50 m");tag(646,112,"9 × 9 dalles",or);nord(745,46);
      r(519,144,252,252,roc,or,3);
      suite(9,i=>suite(9,j=>{
        const x=519+i*28,y=144+j*28;
        r(x+1.5,y+1.5,25,25,acier,mur,1);
        if((i*11+j*19+i*j*6)%8<2)txt(x+14,y+20,1+(i*4+j*5)%9,encre,17,620);
      }));
      r(632.5,341.5,25,25,vide,vert,2.4,2);
      cote(519,429,771,429,"1,80 m hors joints");tag(645,496,"20 cm par dalle",ciel);
    });
  ins(6,"galey","La cour de Galey","Plan de la forteresse",
    "Les trois ailes en grès suivent le nord de la muraille. Une source d’environ 30 m entoure le grand arbre. Le pont aborde la porte monolithe au sud.",
    "L’enceinte suit un cercle idéalisé. La distance d’environ 80 m à l’eau est une estimation. Le découpage des pièces et des arcs de galerie est proposé.",
    [["galey",372,59,"Aile nord"],["arbre",372,192,"Source du grand arbre"],["galey",208,259,"Cour de mosaïque"],["porte",372,440,"Porte du sud"],["passage",372,529,"Pont de grès"]],()=>{
      r(0,0,800,566,pierre,mur,1);
      tr("M0 380Q255 439 335 463T800 373V550Q530 543 337 517T0 560Z",mur,2,fond);
      o(372,238,215,sol,encre,5);o(372,238,207,vide,or,2);
      for(let j=0;j<18;j++)groupe(372,238,j*10,()=>{
        tr("M-197 0A197 197 0 0 1 -194 -34L-153 -27A155 155 0 0 0 -155 0Z",or,1.6,bois);
        l(-181,-11,-181,-24,encre,2);
      });
      tr("M175 238A197 197 0 0 1 569 238",or,3,vide,"8 5");
      tr("M217 238A155 155 0 0 1 527 238",or,3,vide,"8 5");
      o(372,238,31,lac,ciel,2);arbre(372,238,20);
      r(350,410,44,165,sol,encre,3);r(326,420,92,42,parquet,or,3);escal(294,373,32,55,7);
      trace("M372 566V440H311V355Q251 284 331 246");
      cote(404,241,575,241,"≈ 80 m");cote(340,291,404,291,"≈ 30 m");
      tag(657,130,"Galerie nord",or);l(578,135,518,110,or,1);
      tag(150,379,"Escalier ouest",or);l(236,376,289,391,or,1);
      tag(597,492,"Faille sèche",pale);nord();
    });

  ins(6,"pentagone","Une étoile au-dessus du désert","Tour · niveau 10",
    "Le récit part d’une hypothèse de hauteur de 100 m. La grande salle gris-bleu est un pentagone régulier. Une étoile se détache au plafond. Les angles restent sombres.",
    "Pour une diagonale choisie de 50 m, le calcul donne 30,90 m par côté. Le rayon du cercle passant par les sommets vaut 26,29 m. Le décor et les seuils sont proposés.",
    [["tour",78,189,"Paroi pentagonale"],["tour",330,170,"Étoile du plafond"],["tour",269,329,"Dalles gris-bleu"],["tour",669,185,"Silhouette du fût"],["tour",652,378,"Seuil proposé"]],()=>{
      const centre=246,base=284,rayon=220;
      const pts=Array.from({length:5},(_,i)=>[centre+rayon*sin(TAU*i/5),base-rayon*cos(TAU*i/5)]);
      const poly=(arr,f,c,w)=>tr("M"+arr.map(p=>p.map(dec).join(" ")).join("L")+"Z",c,w,f);
      const coeur=[centre,base],reduit=(p,k)=>p.map((a,i)=>coeur[i]+(a-coeur[i])*k);
      o(centre,base,rayon,vide,mur,1);poly(pts,ombre,ciel,3);
      poly(pts.map(q=>reduit(q,.91)),sol,mur,1.3);
      poly(pts.map(q=>reduit(q,.60)),acier,mur,1.2);
      for(const q of pts)l(...reduit(q,.08),...q,"#7394a1",1.3);
      const etoile=[0,2,4,1,3].map(i=>reduit(pts[i],.78));
      poly(etoile,vide,ciel,2.1);poly(etoile.map(q=>reduit(q,.78)),vide,ciel,1.4);
      o(centre,base,14,acier,vert,1.8);o(centre,base,7,vert,vert,1);
      const y=pts[1][1];
      l(pts[4][0],y,pts[4][0],42,mur,1,"5 5");l(pts[1][0],y,pts[1][0],42,mur,1,"5 5");
      cote(pts[4][0],42,pts[1][0],42,"Diagonale ≈ 50 m");
      cote(pts[3][0],506,pts[2][0],506,"Côté ≈ 30,90 m");
      l(pts[3][0],pts[3][1],pts[3][0],506,mur,1);l(pts[2][0],pts[2][1],pts[2][0],506,mur,1);
      tag(246,393,"Plafond",ciel);
      l(488,22,488,539,mur,1,"4 6");
      tr("M543 426V78L590 55H698L726 78V426L697 446H590Z",encre,2.4,acier);
      tr("M543 426V78L590 92V446Z",mur,1.4,ombre);
      tr("M698 446V92L726 78V426Z",mur,1.4,roc);
      tr("M543 78L590 92H698L726 78M542 128L590 143H698L726 128",ciel,2.4);
      suite(7,i=>r(602,164+i*32,83,22,sol,mur,.8));
      r(623,401,42,45,bois,or,1.5);l(644,401,644,445,or,1);
      cote(761,78,761,445,"≈ 100 m supposés");
      tag(637,110,"10",vert,16);tag(647,500,"Élévation",or,17);txt(646,534,"Largeur ≈ ½ hauteur",pale,16,500);
    });
  ins(7,"casino","Le Grand Casino de Volupta","Trois parcours intérieurs",
    "Le hall octogonal distribue trois grandes portes. La cour de service et l’écurie sont au nord. Au niveau 3, salon et vestiaire précèdent les bains sans fenêtre.",
    "Les trois plans sont à des échelles différentes. Je choisis la largeur de la cour, la disposition de l’hôtel et le partage des eaux. Les sous-sols restent à part.",
    [["casino",196,295,"Hall octogonal"],["casino",194,135,"Trois grandes portes"],["cour",575,157,"Aire de service"],["ecurie",583,64,"Écurie en bois"],["casino",447,394,"Salon de l’hôtel"],["casino",693,398,"Bains · N3"]],()=>{
      txt(192,53,"Entrée publique",or,22,650,"middle",true);
      tr("M111 132H274L354 212V364L274 444H111L31 364V212Z",encre,4,sol);
      for(let x of [141,193,245])porte(x,132,34,180);
      escal(301,239,35,104,11);groupe(85,343,180,()=>escal(0,0,35,104,11));
      tag(67,376,"Bas");tag(304,376,"Haut");porte(193,444,55);
      trace("M193 503V173M193 250H290M193 250H98");tag(193,533,"Accueil",vert);
      l(379,18,379,551,mur,1,"6 6");
      r(406,37,353,197,sol,encre,2);r(438,40,287,49,parquet,or,2);
      suite(11,i=>l(451+i*25,48,451+i*25,80,or,1));
      for(let x of [447,714])porte(x,234,25);
      l(536,234,621,234,fond,8);for(let x of [536,621])r(x-4,216,8,29,bois,or,2);
      tag(578,262,"Voitures",or);nord(781,32);
      l(401,291,786,291,mur,1);txt(579,323,"Hôtel · N3",or,22,630,"middle",true);
      r(411,348,357,165,sol,encre,3);r(601,348,167,165,pierre,encre,3);
      r(677,356,82,149,lac,ciel,2,12);
      for(let i=0;i<4;i++){r(427+32*(i%2),366+68*(i>>1),24,43,bois,or,1,6);o(643,379+34*i,7,bois,or,1.3);}
      l(507,348,507,513,encre,3);suite(4,i=>r(520+i*17,356,16,23,bois,or,1));
      for(const x of [411,507,601])porte(x,417,26,90);
      trace("M399 417H619V476H692",or);tag(557,494,"Vestiaire",encre,14);arbre(741,490,11);
    });
  ins(7,"harin","Harin au creux de l’arbre","Plan et sous-sol",
    "Quatre trouées se rejoignent sur une plateforme. Le tronc mesure environ 50 m de diamètre. La porte principale s’ouvre au sud, entre les racines.",
    "Les deux vues n’ont pas la même échelle. Sous le palais, je dessine seulement les relations connues entre portes, escalier et couloirs du deuxième sous-sol.",
    [["harin",239,183,"Tronc du palais"],["piliers",332,373,"Derniers piliers"],["harin",242,287,"Porte sud"],["harin",606,143,"Fenêtre à grille"],["harin",650,402,"Montée au sud"]],()=>{
      r(0,0,477,566,lac,mur,1);
      for(let i=0;i<13;i++)for(let j=0;j<16;j++){
        const x=i*38+8+(j%2)*18,y=j*35+4;
        if(Math.abs(x-240)>54&&Math.abs(y-190)>35)o(x,y,13,pierre,vert,1.6);
      }
      for(const t of ["M240 0V566","M0 190H478"]){tr(t,vert,64);tr(t,eau,53);}
      o(240,190,126,sol,or,3);o(240,190,98,parquet,or,3);o(240,190,74,pres,vert,2);
      suite(12,j=>groupe(240,190,j*30+15,()=>tr("M-12 -91L0 -120L12 -91",or,2,bois)));
      for(const s of [-1,1])suite(5,j=>o(240+s*(66+28*(j%2)),336+47*j,12,acier,vert,2));
      porte(240,285,28);trace("M240 566V224",encre);cote(142,347,338,347,"≈ 50 m");nord(442,42);
      txt(640,73,"Deuxième sous-sol",or,21,650,"middle",true);
      tr("M500 258H565V172H737V258H799V312H737V458H565V312H500Z",encre,3,parquet);
      for(let x of [646,694])porte(x,172,26,180);baie(606,172,32);
      suite(6,i=>l(590+i*6,166,590+i*6,178,or,1.6));
      escal(617,359,65,84,11);trace("M493 285H649V354M649 285H794M649 285V199");
      tag(648,242,"Noyau");tag(644,501,"Emprise inconnue",pale);
    });

  ins(7,"froid","La porte froide de la tour de l’ouest","Plan du passage",
    "Un couloir courbe s’étend sur une cinquantaine de mètres. Après un coude, une porte fondue dans la pierre mène au dispositif de liaison avec le niveau 18 du 004.",
    "Le rayon du coude et les deux pièces sont dessinés pour la lecture. Le rang de ce niveau du 007 reste inconnu. La montée vers le 008 est ailleurs.",
    [["tour",143,389,"Salle protégée"],["tour",248,108,"Galerie courbe"],["tour",428,314,"Coude"],["tour",552,258,"Porte dissimulée"],["tour",692,260,"Vers la tour du 004"]],()=>{
      const bleu="#739eb2";
      r(41,312,169,139,sol,encre,2.5);
      for(const x of [65,186])for(const y of [333,430])r(x-7,y-7,14,14,pierre,mur,1.6);
      r(158,353,17,51,parquet,or,1.8);
      voie("M68 348V268A180 180 0 0 1 428 268V290H549",36,encre,acier);
      r(572,198,177,177,sol,encre,2.4);
      voie("M551 290h48",32,encre,acier);
      for(let j=0;j<13;j++){
        groupe(248,268,180+j*15,()=>r(196,-6,9,12,pierre,bleu,1));
      }
      trace("M117 368H68V268A180 180 0 0 1 428 268V290H538",or,2.5);
      fleche(247,88);fleche(513,290);
      tr("M89 269A159 159 0 0 1 407 269",ciel,1.4,vide,"5 6");
      tag(248,174,"≈ 50 m le long de l’arc",ciel);
      tag(244,235,"Air froid et sec",vert,16);nuages(154,260,173,-9,3);
      r(540,272,18,36,pierre,mur,.8);
      trace("M560 290H619",mauve,2.3);fleche(620,290,0,mauve);
      passage("autreplan:4:dix","Franchir le passage vers le niveau 18 de la tour du 004",()=>{
        o(664,289,34,acier,mauve,2.5);o(664,289,25,fond,mauve,1.3);
        tr("M664 269l16 20 -16 20 -16 -20Z",mauve,2);
        tag(628,125,"Vers le niveau 18",mauve);tag(629,157,"du 004",mauve,15);
      });
      for(let x of [595,725])for(let y of [217,355])o(x,y,6,roc,bleu,1.4);
      tag(130,496,"Salle d’abri",vert);l(662,166,662,207,mauve,1.5,"5 5");
      r(272,372,278,141,sol,encre,2);
      r(372,402,90,111,sol,"#5a7178",1.3);
      l(351,513,481,513,encre,2);l(547,316,467,368,mur,1.7,"4 4");
      for(let i=0;i<5;i++)l(280+i*50,393,322+i*50,393,ombre,1.6);
      tag(414,540,"Joint presque invisible",or,16);
      txt(669,452,"Seuil distinct",encre,19,600);txt(670,479,"de la montée",pale,17);
      txt(670,505,"au plateau 008",pale,17);
    });
  ins(8,"friben","Les descentes de Friben","Sommet, coupe et taverne",
    "Sur le rocher de 50 m, le portail occupe le sud de la place nue. Trois escaliers plongent dans la roche. La petite taverne se trouve au niveau intérieur 12.",
    "À droite, l’itinéraire de l’est est déplié. Les paliers d’un même numéro ne communiquent pas toujours. Seul le mobilier de la salle est figuré en plan.",
    [["friben",192,244,"Portail au sud"],["friben",320,190,"Descente de l’est"],["friben",598,183,"Couloir courbe"],["taverne",577,378,"Porte brune"],["taverne",713,462,"Table de bois"]],()=>{
      o(193,186,165,pierre,mur,2);o(193,186,110,sol,encre,3);
      for(const a of [-90,0,90])groupe(193,186,a,()=>escal(-19,-147,38,61,9));
      r(163,219,60,54,sol,or,2);o(193,241,16,eau,vert,2);escal(176,207,34,16,3);
      cote(83,370,303,370,"≈ 20 m");cote(28,418,358,418,"≈ 30 m");
      tag(194,489,"Sommet dégagé",vert,17,170);nord(343,45);
      l(391,13,391,546,mur,1,"6 6");txt(593,44,"Depuis l’est",or,23,620,"middle",true);
      tr("M411 96H484L540 149H610L687 257L734 214H787V298H409Z",mur,2,pierre);
      trace("M428 87H487L548 141H615L689 244L732 202H785",ciel);
      fleche(781,202,0,ciel);tag(654,114,"Descendre",ciel);tag(729,278,"Remonter",ciel);
      txt(590,338,"Taverne au niveau 12",or,22,640,"middle",true);
      r(430,377,331,153,parquet,encre,3,12);porte(577,377,35,180);
      r(464,392,25,120,bois,or,2,5);
      for(const y of [416,454,492])o(510,y,12,acier,or,2);
      tr("M744 404A52 52 0 0 0 744 508Z",or,2,bois);
      for(const a of [-.86,0,.86])o(744-73*cos(a),456+73*sin(a),12,acier,or,2);
    });
  ins(9,"bains","Le regard depuis les bains royaux","Coupe de paysage",
    "Le château possède une salle de bains très haute avec vue sur le plateau. Un autre passage situe un lac navigable près de la capitale.",
    "Je place le château en retrait et tourne les baies vers le lac. Le panorama relie deux indications différentes. La hauteur du palais et la distance au lac restent libres.",
    [["palais",143,257,"Château royal"],["bains",205,130,"Bains en hauteur"],["capitale",349,358,"Faubourg en pente"],["quai",507,421,"Quai de bois"],["lac",665,469,"Lac navigable"]],()=>{
      nuages(357,125,381,-32,5);nuages(224,51,248,-13,4);
      tr("M0 327H257L375 376L506 432Q641 455 729 421L800 393V566H0Z",mur,2,pierre);
      r(0,431,800,135,lac,vide,0);tr("M0 327H257L375 376L506 432L556 566H0Z",mur,2,pierre);
      r(39,112,185,215,sol,encre,2);tr("M25 111L131 47L238 111Z",or,2,roc);
      for(let x of [54,109,164]){
        tr("M"+x+" 180V142a21 21 0 0 1 42 0v38Z",ciel,2,eau);
        suite(3,i=>r(x+9,202+i*39,24,24,bois,or,1.4,6));
      }
      l(40,185,236,185,or,5);r(224,162,20,23,sol,or,1);
      for(let j=0;j<5;j++)groupe(245+j*46,327+19*j,0,()=>{
        r(0,-39,37,45,sol,encre,1.5);tr("M0 6H37V22Z",mur,1,pierre);tr("M-4 -39L18 -64L40 -39Z",or,1.6,roc);
        baie(19,-22,13);
      });
      r(475,417,101,12,parquet,or,2);for(let x of [516,565])l(x,429,x,453,or,4);
      tr("M620 422Q645 450 687 422Z",or,2,bois);l(662,432,644,416,or,2);
      trace("M209 151L780 256M209 151L635 421",ciel);fleche(777,255,10,ciel);fleche(635,421,31,ciel);
      tag(484,226,"Vue depuis les arcades",ciel);tag(214,485,"Éperon proposé",or);
    });
  // 010 · La couleur passe de la terre à la rue.
  const garance="#d74648",ombreRouge="#6e2938";
  ins(10,"etal","L’étal au bord de la grand-rue","Plan et élévation",
    "Tome 2, souvenir de la vente d’armes. Le français indique la ville, l’anglais les rues marchandes. La forme de l’étal reste inconnue.",
    "En haut, je choisis la largeur de la rue et son axe vers l’est. En bas, j’invente la table de 4,60 m, la toile repliable, les lames et le mobilier.",
    [["ville",90,144,"Ville principale"],["mail",640,142,"Rue des marchands"],["etal",312,112,"Étal d’armes"],["etal",158,369,"Toile rabattable","invention"],["etal",555,427,"Présentoir","invention"]],()=>{
      r(17,17,766,226,sol,roc,1,6);nord(759,44);
      for(const y of [24,177])for(let i=0;i<6;i++)toit(32+i*119,y,105,47,i%3?bois:acier);
      for(const x of [154,274,392,510,632]){
        l(x,74,x,180,pale,1);
        for(let i of [-1,1])groupe(x+i*7,74,0,()=>{
          tr("M-4 0Q-16 49 -5 102H5Q-4 53 5 0Z",rose,1.3,garance);
        });
      }
      trace("M42 144H755",or);fleche(753,144);
      tag(457,144,"Vers le pont",or,15);
      r(295,82,84,35,parquet,vert,2);r(291,78,92,16,encre,bois,2);
      l(267,239,218,285,mur,1,"5 5");l(389,239,594,285,mur,1,"5 5");
      cote(180,276,620,276,"4,60 m");
      r(179,304,14,202,parquet,or,2);r(607,304,14,202,parquet,or,2);
      for(const x of [186,614]){l(x,413,x+(x<400?68:-68),347,bois,9);o(x,483,3,or,or,1);}
      suite(13,i=>{
        const x=153+i*38;
        tr("M"+(180+i*34)+" 307L"+x+" 345v6q19 19 38 0v-6L"+(214+i*34)+" 307Z","#ba9664",1,i%2?"#dfcbaa":"#fff0cf");
      });
      r(204,446,392,50,ombreRouge,rose,2);
      for(let x of [214,567])r(x,495,16,24,parquet,or,1.5);
      r(203,442,395,9,bois,or,2);
      for(let i=0;i<4;i++)groupe(262,378+i*29,0,()=>{
        tr("M52 -4H245L268 0L245 4H52Z",i===3?ciel:or,1.6,i===3?"#c3e6ee":acier);
        r(44,-10,8,20,bois,or,2,2);r(1,-3,44,6,parquet,or,2);o(0,0,5,or,or,1);
        if(i===3)l(54,0,252,0,"#ffffff",1);
        else l(218,-3,218,3,or,3);
      });
      l(96,520,708,520,mur,2);txt(400,547,"Côté chaussée",pale,17);
    });
  ins(10,"terrasses","De la racine à la toile","Coupe du coteau",
    "Le journal de l’épisode 3 cite le 10ᵉ dans un tableau agricole. Aucune espèce ni scène de culture du plateau n’y est visible.",
    "Parcelles à l’écart de la ville, garance et séchoirs inventés. Le parcours est déplié, les distances resserrées. Les hauteurs sont celles du plan.",
    [["champs",108,138,"Terres cultivées"],["racines",249,130,"Racines de garance"],["sechoirs",416,237,"Grand étendage"],["ville",673,349,"Ville principale"],["cuves",676,465,"Atelier en aval"]],(d,z)=>{
      const h=id=>{const q=d.sites.find(p=>p.id===id);return round(z(q.x,q.y));};
      nuages(287,39,423,26,4);o(709,67,26,"#754537",or,2);
      tr("M19 157H282V216H350V268H524L580 354H732V459H781V525H19Z",mur,2,pierre);
      tr("M20 157H280V209H355M355 268H524L580 354H730",vert,4);
      for(const x of [46,78,142,177,212])groupe(x,153,0,()=>{
        for(let i of [-1,1])for(let j of [0,1])groupe(0,-j*17,i*42,()=>e(0,-14,7,17,pres,vert,1.7));
        tr("M0 0q-10 14 2 24t-4 23m5-26 9 10",garance,3);
      });
      tr("M222 143h44l-9 13h-26Z",or,1.6,bois);tr("M226 141q13-19 35 0",rose,4);
      for(const x of [360,437]){
        for(let i of [0,1])r(x+i*67,105,6,163,parquet,or,1.2);
        l(x-4,115,x+77,115,or,5);
        suite(3,i=>groupe(x+8+i*20,112,0,()=>{
          tr("M0 0h17q-7 58 2 109l-16 4Q-9 60 0 0Z",rose,1.2,i%2?ombreRouge:garance);
          tr("M4 3q-7 54 2 107","#f79279",1);
        }));
      }
      suite(4,i=>groupe(587+i*39,353,0,()=>{
        const a=i===2?89:37+i*7;
        r(0,-a,34,a,sol,encre,1.5);tr("M-4 -"+a+"l21 -31 21 31Z",rose,2,ombreRouge);
        r(10,-a+8,12,16,bois,or,1);
      }));
      for(let i=0;i<3;i++){r(580+i*53,419,45,33,bois,or,1);e(602+i*53,420,22,6,garance,rose,1);}
      for(const [x,y,t] of [[121,68,"racines"],[435,307,"sechoirs"],[607,381,"ville"],[604,488,"cuves"]])tag(x,y,"Z "+h(t)+" m",ciel);
      tag(184,416,"Garance · choix libre",rose);
      txt(400,549,"De l’ouest au fond de la vallée",pale,17);
    });
  ins(10,"cuves","Le bain de garance","Plan d’atelier",
    "La lecture d’AJ03 ne suffit pas à identifier un métier. Ici le quartier de fabrication et tout son outillage relèvent de l’invention.",
    "Trois cuves de 3,8 m de diamètre au nord de l’allée. Le tissu remonte sur la troisième. Le détail de droite déplie cette élévation.",
    [["cuves",97,190,"Bains de bois"],["cuves",332,119,"Barre de levage"],["cuves",193,308,"Allée traversante"],["mail",334,489,"Vers la grand-rue"],["cuves",632,239,"Poulie et drap"]],()=>{
      const k=15.3;
      r(30,79,k*24,k*26,sol,or,2.4);
      for(let i of [-1,1]){
        for(let j of [-1,1])r(210+9*k*i,275+10*k*j,9,9,bois,or,2);
        r(204+10.4*k*i,95,21,366,eau,ciel,1.2);
      }
      l(76,125,351,125,or,5);
      for(const x of [137,214,291]){
        o(x,186,32,parquet,or,2);o(x,186,26,ombreRouge,rose,2);o(x,186,18,garance,rose,1);
        suite(12,j=>groupe(x,186,j*30,()=>l(0,-26,0,-31,or,1.6)));
      }
      r(282,125,19,65,garance,rose,1.2);
      voie("M15 279H216L409 464",18,or,acier);trace("M15 279H216L409 464",encre,2.5);
      fleche(406,462,44);nord(370,46);cote(30,518,397,518,"24 m");
      l(443,48,443,520,mur,1,"5 8");
      for(let i of [491,728])r(i,111,12,354,parquet,or,2);
      r(480,95,270,18,parquet,or,2);o(610,133,18,acier,or,2);o(610,133,6,or,or,1);
      tr("M591 133V365H637L629 133Q611 100 591 133Z",rose,2,garance);
      tr("M601 148Q594 262 612 381M619 148Q613 251 627 361","#ffb298",2);
      tr("M525 362L540 445Q609 471 679 445L695 362Z",or,2,parquet);
      e(610,365,85,16,ombreRouge,or,2);
      tr("M590 380L591 343H636L643 380Q618 387 590 380",rose,1,garance);
      for(let i of [0,1,2])tr("M"+(533+i*27)+" 330q13-13 0-23t0-22",pale,1.4);
      cote(525,499,695,499,"Ø 3,80 m");
      tag(610,61,"Coupe sans échelle",or,16);
    });

  ins(11,"taft","Le bassin de Taft","Plan et front de rue",
    "Le cartouche de l’animé confirme Taft et sa rue courbe au bord d’un bassin. Deux niveaux de fenêtres à croisillons se reflètent dans l’eau.",
    "Je referme le bassin et l’anneau des façades. L’arbre signale l’auberge au nord-ouest. L’adresse de la chambre à fenêtre unique reste incertaine.",
    [["bassin",240,308,"Bassin"],["taft",144,225,"Façades courbes"],["auberge",124,93,"Auberge proposée"],["arbre",150,133,"Arbre du perron"],["portail",370,307,"Portail proposé"]],()=>{
      r(0,0,482,566,sol,mur,1);
      o(240,308,148,vide,or,2);o(240,308,123,vide,mur,2);
      o(240,308,89,roc,encre,2.4);o(240,308,82,lac,ciel,2);
      suite(24,i=>groupe(240,308,15*i,()=>{
        if(i%6&&i!==22){toit(-18,-192,36,43);o(0,-114,4,or,or,1.3);}
        if(i%6===0)tr("M0 -140V-342",mur,10);
      }));
      toit(76,67,92,48);arbre(151,133,26);o(370,307,18,acier,ciel,2);
      trace("M169 115L193 184L159 212Q99 264 122 345T311 414",vert);
      tag(242,532,"Pavés du quai",ciel);nord(432,42);
      txt(634,88,"Sur la rue",or,22,650,"middle",true);
      r(519,169,244,249,sol,encre,2);
      tr("M503 169L548 117H738L777 169Z",or,2,bois);
      for(const x of [532,614,696])for(const y of [190,316]){
        r(x,y,52,77,bois,or,1.8);
        for(let i=1;i<=3;i++)l(x+i*13,y,x+i*13,y+77,or,1.3);
        for(let i=1;i<6;i++)l(x,y+i*13,x+52,y+i*13,or,1.3);
        if(y===190)tr("M"+(x-3)+" 186h58l-9 -9h-41Z",encre,1.6,roc);
      }
      r(512,283,259,10,roc,mur,2);r(500,418,287,43,sol,encre,1.7);
      r(498,462,290,82,lac,ciel,1.1);suite(14,i=>l(518+i*18,468,513+i*18,494+sin(i)*10,or,1.8));
    });
  ins(19,"croix","Le profil de la colline de la Croix","Coupe et plan au sol",
    "Un tronc nu aux deux bras domine une dalle basse et moussue. Des arbres plus minces encadrent la clairière devant des collines prises dans la brume.",
    "Le relief et l’écartement des branches sont proposés. Le plan du pied de l’arbre conserve le léger décalage entre le tronc et la pierre.",
    [["croix",244,181,"Arbre bifurqué"],["dalle",313,352,"Dalle basse"],["brume",432,232,"Collines lointaines"],["croix",658,187,"Racines en plan"],["dalle",678,303,"Dessus de la dalle"]],()=>{
      for(let j=0;j<4;j++)tr("M0 "+(209+42*j)+"q108 -79 226 -16t176 10t115 -30V520H0Z",[mur,ciel,vert,or][j],1.2,["#365964","#334e5a","#284857","#213d45"][j]);
      nuages(8,269,471,11,4);
      tr("M-3 459Q141 378 218 379H357Q439 384 510 473V566H0Z",or,2,pierre);
      const branche=(x,y,j)=>{
        groupe(x,y,j,()=>{
          tr("M-3 5Q-10 -58 5 -118M-3 -58L-27 -82L-31 -103M1 -84L18 -101L28 -129M-20 -76L-42 -86",mur,2.6);
        });
      };
      for(let x of [42,88,421,478])branche(x,x>140?399:411,x%31-13);
      tr("M178 382Q255 359 238 307T234 225L180 188L114 174L69 128L127 160L190 169L230 180L222 107L246 62L240 114L264 174L314 151L385 135L435 82L403 150L333 166L275 205L259 263Q288 305 260 351L301 380L244 367Z",or,2,bois);
      for(const q of ["M147 162L116 127L126 79","M199 177L183 128L150 113","M324 161L338 86L375 48","M387 145L420 147L458 133","M242 115L289 83L304 38"])tr(q,or,2.4);
      r(287,368,73,11,roc,encre,1.7);tr("M287 369q19 -8 42 -2t31 0",vert,3);
      tag(264,481,"Terrain sec",or);
      r(510,0,290,566,fond,mur,1);txt(654,63,"Au sol",or,21,640,"middle",true);nord(766,43);
      for(let j=0;j<8;j++)groupe(657,186,45*j+8,()=>tr("M-8 -8Q-28 -56 10 -99L12 -61L35 -86L7 -36L10 0",or,1.4,bois));
      o(657,186,29,bois,or,2);
      r(641,286,75,34,pierre,encre,2);l(646,289,676,289,vert,4);l(697,319,715,319,vert,4);
      trace("M656 219L676 277",ciel);tag(658,381,"Faible saillie",vert);tag(656,492,"Orientation proposée",pale,15);
    });
  ins(20,"ruelle","La fenêtre sur la ruelle","Plan et visée",
    "Une ruelle sinueuse dessert un petit débit de boissons. De la fenêtre d’une chambre à l’étage de l’auberge on voit la porte et l’enseigne discrète.",
    "Je resserre la voie pavée à 2,60 m entre les perrons. Dans la coupe, le linteau, la hauteur du regard et les baies sont extrapolés.",
    [["ville",66,80,"Rue du marché"],["ruelle",162,301,"Coude de la ruelle"],["auberge",282,177,"Auberge"],["taverne",282,393,"Débit de boissons"],["auberge",556,204,"Fenêtre haute"],["taverne",690,357,"Petite enseigne"]],()=>{
      r(0,0,445,566,sol,mur,1);
      voie("M0 81H445",49,mur,roc);
      tr("M63 81L82 200L154 301L277 279L433 268",mur,34);
      for(const [x,y,w,b] of [[12,128,45,128],[110,118,63,93],[204,121,151,119],[371,117,60,117],[57,350,118,106],[219,324,129,121],[359,342,83,169],[38,483,303,57]])toit(x,y,w,b);
      r(243,239,72,23,sol,encre,1);r(255,296,49,28,sol,encre,1);
      trace("M3 81H63L82 200L154 301L277 279L433 268");
      baie(282,239,33);porte(280,324,23,180);trace("M280 239V324",ciel);tag(372,305,"2,60 m",ciel);
      tag(323,47,"Pavement proposé",or,15);
      txt(626,76,"Entre les façades",or,21,620,"middle",true);
      r(462,132,94,310,sol,encre,3);r(697,281,84,161,sol,encre,3);l(467,254,552,254,or,5);
      baie(556,196,70,90);r(692,376,20,66,bois,or,2);
      tr("M697 339H656V358H682V340",or,2,bois);
      r(554,423,41,20,sol,encre,1.6);r(669,423,29,20,sol,encre,1.6);l(454,444,801,444,encre,3);
      trace("M522 180L665 352M522 180L690 420",ciel,2);
      cote(595,482,669,482,"2,60 m");
    });
  ins(22,"chalet","La maison en rondins","Plan du logement",
    "Le foyer est à l’ouest. La chambre ouvre vers les lacs. Les traductions comptent deux ou trois pièces. Le cellier est au nord, le bain mesure environ 2 m sur 4.",
    "Je garde une cuisine ouverte, un salon et une chambre. Le plan de 12 m sur 8 m est proposé. Terrasse et balcon ont ici des garde-corps distincts.",
    [["chalet",179,258,"Séjour et foyer"],["chalet",278,153,"Cuisine ouverte"],["chalet",157,95,"Cellier"],["chalet",594,103,"Bain et toilette"],["chambre",624,302,"Chambre"],["porche",299,456,"Porche et marches"],["chambre",587,457,"Balcon au sud"]],()=>{
      r(0,0,800,566,jardin,vert,1);foret(31,35,78,515,2,9,20);foret(730,137,70,490,2,8,19);nord();
      r(108,410,364,63,parquet,or,3);r(506,410,180,69,parquet,or,3);
      for(let i=0;i<14;i++)l(512+i*13,470,512+i*13,481,or,2);
      for(let x of [117,154,191,359,397,435])tr("M"+x+" 465l31 14m-31 0l31 -14",or,1.4);
      escal(264,474,64,43,5);
      r(112,38,576,384,parquet,encre,6);
      for(let x of [112,688])for(let y of [38,422]){l(x-23,y,x+23,y,encre,5);l(x,y-23,x,y+23,encre,5);}
      r(112,38,104,121,sol,encre,3);porte(216,112,34,-90);baie(163,38,53);
      r(242,52,182,32,bois,or,1.8);r(357,84,67,42,bois,or,1.8);
      for(let x of [276,310])o(x,68,9,acier,or,1.3);
      r(496,38,192,96,sol,encre,3);r(575,49,96,61,bois,or,2,13);r(581,55,84,49,lac,ciel,1.5,9);
      porte(496,93,35,90);baie(688,84,50,90);tag(587,160,"2 × 4 m",ciel);
      l(464,186,688,186,encre,3);l(464,186,464,422,encre,3);porte(464,284,43,90);
      baie(588,422,132);baie(401,422,69);baie(192,422,71);porte(304,422,49);
      r(123,242,35,89,acier,or,2,4);o(143,288,11,rose,or,2);
      r(228,225,47,114,bois,or,2,8);r(259,225,17,114,acier,or,1.5,4);
      table(324,222,96,58,2);lit(533,203,104,104);r(650,211,26,78,bois,or,1.5);
      for(const x of [368,415]){r(x,431,41,14,pres,vert,1);suite(4,i=>o(x+5+i*10,437,3,i%2?rose:or,or,1));}
      tag(194,383,"Foyer à l’ouest",or,15);tag(573,372,"Vers le lac",ciel);trace("M594 388V535",ciel);fleche(594,535,90,ciel);
      cote(112,538,688,538,"12 m proposés");
    });
  ins(22,"peche","Le ponton hors de Coral","Coupe de la berge",
    "Une trace oblique traverse le talus. La barrière de rondins reste à terre. Le ponton est sans garde-corps et le fond s’abaisse rapidement.",
    "L’emplacement du lac et la profondeur après la cassure sont libres. Les deux barques et la paroi rayée permettent de situer le regard depuis le tablier.",
    [["talus",165,265,"Talus herbeux"],["peche",343,306,"Barrière en retrait"],["peche",477,330,"Ponton de planches"],["pecherie",652,422,"Lac de la prairie"],["pecherie",732,171,"Paroi et conifères"]],()=>{
      nuages(178,90,378,-40,4);
      tr("M460 377L559 284L611 300L690 165L809 122V379Z",mur,1,pierre);
      for(let i=0;i<12;i++)groupe(506+i*24,351-9*cos(i*24),0,()=>{
        tr("M-15 0L-9 -18H-13L-7 -32H-12L0 -66L12 -32H7L13 -18H9L15 0Z",vert,1,pres);
      });
      r(360,367,450,200,lac,ciel,1);
      tr("M0 186Q115 177 236 300T414 346L487 527L581 566H0Z",vert,2,jardin);
      tr("M0 210Q122 214 204 300T401 365",or,7);
      for(let x of [278,304,330])l(x,295,x,353,or,6);l(269,308,341,306,or,4);l(269,331,341,329,or,4);
      r(374,344,184,13,parquet,or,2);suite(14,i=>l(377+i*13,344,377+i*13,357,or,.9));
      for(let x of [407,473,539])l(x,357,x,387,or,5);
      for(let x of [581,687])tr("M"+x+" 351q28 32 67 0Z",or,2,bois);
      trace("M412 359L484 526L558 560",ciel);tag(314,465,"Pente inconnue",ciel);
    });
  ins(25,"giltstein","La sortie de Giltstein","Plan de l’enceinte orientale",
    "Giltstein est une métropole qui possède une auberge. Le terrain labyrinthique gêne la liaison avec la localité suivante. Les fosses se répètent plus loin.",
    "Je dessine une porte à l’est et une terrasse intérieure protégée du brouillard. Les venelles et les pitons de la première gorge sont des choix de raccord.",
    [["giltstein",101,214,"Rue de la métropole"],["place",221,246,"Fontaine carrée"],["auberge",330,216,"Auberge"],["porte",441,361,"Porte du marécage"],["dedale",663,123,"Premières gorges"]],()=>{
      r(0,0,800,566,pierre,mur,1);tr("M0 0H319Q504 222 393 566H0Z",or,6,sol);
      for(let x of [36,145,252])for(let y of [26,107,407,471])toit(x,y,83,47);
      for(let x of [26,89])for(let y of [206,268])toit(x,y,51,43);
      voie("M0 357H460Q521 348 583 255L548 181L625 47L781 125",25,or,bois);
      voie("M68 356L118 346L218 241H384V359",12,mur,roc);
      r(189,210,65,66,sol,encre,2);r(199,220,45,46,lac,ciel,2);
      r(279,157,86,88,jardin,or,2);toit(280,157,87,37);toit(280,192,28,44);table(318,210,33,13,1);
      tour(426,301,38);tour(426,417,38);
      for(let j=0;j<4;j++)l(416+j*7,341,416+j*7,379,encre,2);
      for(let [x,y,a] of [[536,51,36],[498,209,43],[652,195,58],[634,340,49],[540,468,40],[733,275,29],[723,417,42]]){
        o(x,y,a,pierre,mur,2);o(x,y,a*.72,roc,encre,1.3);o(x-5,y-6,a*.45,acier,mur,1.5);
      }
      trace("M30 357H458Q523 348 583 255L548 181L625 47L761 112",vert);
      fleche(763,114,25,vert);tag(631,533,"Relief proposé",pale);nord();
    });
  ins(27,"rombal","Les rues creusées de Rombal","Coupe du front rocheux",
    "Dans un souvenir traduit, les villes du 27ᵉ sont creusées dans la montagne. La richesse minérale attire les visiteurs. Le nom Rombal vient de ce témoignage.",
    "Je superpose les rues et les ateliers dans un même banc. L’auberge et la maison dessinées ici sont inventées. L’auberge du souvenir appartient au 11ᵉ.",
    [["rombal",393,293,"Galerie commerçante"],["maison",172,349,"Logis de la cour"],["auberge",617,250,"Auberge proposée"],["sortie",60,201,"Poterne des rails"]],()=>{
      nuages(470,62,254,-31,5);
      tr("M0 154L100 77L125 109L259 32L346 96L413 51L477 159L638 178L677 299L775 388L814 389V566H0Z",mur,2,pierre);
      for(const path of ["M0 208H476L545 294H642","M136 295H656","M185 393H747","M305 493H864"]){
        tr(path,or,57);tr(path,fond,52);
      }
      for(const [x,y,h] of [[239,180,144],[469,267,154],[370,362,157]]){
        r(x,y,42,h,fond,or,1.5);escal(x+5,y+7,32,h-14,13);
      }
      for(const [x,y] of [[131,336],[562,231],[326,235],[510,432],[96,160],[604,332]]){
        r(x,y,65,56,parquet,or,2);baie(x+21,y+12,21);r(x+39,y+18,18,38,acier,or,1);
      }
      for(let x of [58,125,179,311,363,412])o(x,212,5,or,or,2);
      for(let i=0;i<2;i++)l(0,222+i*8,235,222+i*8,mur,2.4);
      trace("M785 501H393V391H487V290H261V204H0",ciel);
      tag(125,486,"Roche en place",pale);tag(635,143,"Vers le jour",or);
    });
  ins(27,"chambre","La salle au coffre","Plan et détail des baies",
    "Couloirs à angle droit et placage irrégulier. Un vantail orné pivote. Un second panneau monte dans un renfoncement. La même salle change de couleur.",
    "Le coffre est décalé dans l’angle. Les rectangles ne varient pas entre l’éclairage cyan et l’alerte rouge. La destination de la baie levante reste ouverte.",
    [["tour",82,451,"Galerie à retour"],["salle",269,407,"Vantail pivotant"],["salle",337,236,"Coffre"],["salle",447,106,"Baie levante"],["salle",650,416,"Même trame en alerte"]],()=>{
      r(0,0,505,566,pierre,mur,1);
      tr("M-12 508H81V465H266V429",encre,75);tr("M-12 508H81V465H266V429",fond,68);
      for(let x of [115,170,225])r(x,440,33,48,acier,ciel,2);
      tr("M168 151H385V82H472V422H168Z",encre,4,fond);
      function dalles(x,y,c){
        suite(7,j=>suite(6,i=>{
          const u=x+i*47+(j%2?7:0),v=y+j*32;
          r(u,v,43,29,acier,c,1.1);if((i*3+j)%7===0)l(u+6,v+7,u+36,v+7,c,2);
        }));
      }
      dalles(174,158,ciel);r(308,240,56,34,bois,or,2,6);l(308,254,364,254,or,2);r(328,250,15,12,acier,or,1);
      porte(267,421,49);l(394,131,464,131,ciel,4);
      trace("M0 506H81V465H266V317H424V149",or);
      tag(314,530,"Niveau intérieur inconnu",pale,16);
      txt(654,55,"Baie levante",or,21,630,"middle",true);
      r(558,79,195,171,pierre,mur,1);r(589,91,133,159,fond,encre,2);r(591,101,129,75,acier,ciel,2);
      l(655,232,655,128,ciel,3);fleche(655,129,-90,ciel);tag(655,277,"En élévation",ciel);
      add('<g transform="translate(537 342) scale(.8)">');dalles(0,0,rose);add("</g>");
      tag(649,325,"Alerte",rose);
    });
  ins(28,"plaine","Des assises brisées à la rive","Ligne de paysage",
    "Le sentier pâle descend entre les blocs épars et les murs écroulés. Des lumières marquent la rive. Des formes effilées et boisées ferment l’horizon.",
    "Je lis ces silhouettes comme des tables de roche et les lumières comme un port. Les lampes suggèrent une rive habitée. La coupe rassemble plusieurs distances.",
    [["plaine",92,186,"Pente herbeuse"],["vestiges",222,255,"Mur écroulé"],["gravier",361,360,"Trace de gravier"],["lumieres",514,392,"Lumières de la rive"],["tables",676,156,"Tables boisées"]],()=>{
      nuages(173,57,351,-31,6);
      for(let [x,y,w] of [[393,187,86],[571,204,120],[722,108,102],[504,148,63]]){
        groupe(x,y,0,()=>{
          tr("M"+(-w/2)+" 0h"+w+"L20 89L6 234L-12 80Z",mur,2,pierre);
          e(0,0,w/2,13,jardin,vert,1.4);
          for(let t of [-1,0,1])arbre(.2*t*w,-9,9+4*(t+1));
        });
      }
      tr("M202 357Q301 207 428 306T800 245V470H250Z",mur,1,roc);
      r(330,430,480,153,lac,ciel,1);
      tr("M0 178Q147 174 264 280T524 428L668 566H0Z",vert,2,jardin);
      tr("M-6 202Q138 192 245 297T508 431",or,8);
      for(let [x,y,n] of [[28,107,3],[141,183,2],[199,210,3],[242,263,1],[315,318,1]]){
        suite(n,i=>r(x+5*(i%2),y+i*24,46,22,pierre,encre,1.4));
      }
      for(let i=0;i<9;i++){
        const x=456+i*39,y=417-6*sin(i);
        r(x,y,22,12,bois,or,1);tr("M"+(x-3)+" "+y+"l14 -13 14 13Z",or,1.3,roc);
        o(x+11,y+7,4,or,or,1);l(x+11,438,x+10,462+i%4*6,or,1);
      }
      tag(190,450,"Premier plan",vert);tag(679,517,"Plan d’eau",ciel);
    });
  ins(35,"girouette","L’auberge de la Girouette","Deux niveaux à Mishe",
    "En remontant la rue au nord, l’auberge est à droite, près de la boutique d’outils. Deux chambres sont contiguës, avec un lit à gauche en entrant.",
    "Je dessine l’accueil au niveau de la rue et une galerie occidentale à l’étage. Une fenêtre à l’est apporte le soleil du matin à chaque chambre.",
    [["mishe",65,403,"Rue vers le nord"],["outils",221,102,"Boutique d’outils"],["girouette",223,218,"Accueil"],["tables",185,355,"Restaurant"],["girouette",532,315,"Galerie haute"],["girouette",651,176,"Chambre du nord"]],()=>{
      r(36,0,66,566,sol,mur,1);trace("M69 551V55");fleche(69,55,-90);
      r(153,36,204,107,parquet,encre,3);r(176,57,152,23,bois,or,1.3);porte(153,105,23,90);
      r(119,143,269,342,sol,encre,3);
      escal(305,169,56,94,12);porte(119,221,43,90);r(199,195,77,39,bois,or,2,4);
      for(let x of [165,236]){
        r(x,294,39,142,bois,or,2,4);
        for(let i of [x-10,x+43])r(i,300,6,129,parquet,or,1);
        o(x+19,365,6,or,or,1);
      }
      table(303,352,58,42,2);
      for(let y of [318,410])baie(119,y,48,90);
      tag(242,523,"Niveau de la rue",or);nord(423,38);
      l(438,112,438,544,mur,1,"6 6");
      r(490,90,273,394,parquet,encre,3);escal(505,106,38,86,10);l(558,90,558,484,encre,3);l(558,286,763,286,encre,3);
      for(const y of [90,286]){
        porte(558,y+106,38,90);lit(590,y+19,53,71);
        r(688,y+66,39,39,bois,or,2,6);r(696,y+112,23,19,acier,or,1);o(570,y+40,5,or,or,2);
        baie(763,y+109,53,90);tr("M760 "+(y+102)+"l-92 32 92 3Z",or,1,bois);
      }
      tag(628,48,"Chambres",or,17,120);tag(631,523,"Lumière du matin",ciel);
    });
  ins(35,"foret","Les seuils du bois de l’Égarement","Schéma des liaisons",
    "De grands arbres masquent les cases. Les liaisons changent après une minute. En hiver, la limite visible à une cinquantaine de mètres précède le sapin courbé.",
    "Les deux instants illustrent le changement des passages. La taille des cases et les connexions sont proposées. Le contournement par les cultures reste fixe.",
    [["foret",140,180,"Forêt cloisonnée"],["case",282,273,"Seuil visible"],["sapin",135,112,"Sapin courbé"],["lueurs",387,214,"Lueurs au sol"],["lisiere",265,464,"Lisière du sud"]],()=>{
      r(18,34,496,466,jardin,vert,1.6);foret(37,54,500,447,17,14,13);
      for(let i=0;i<5;i++){l(18+124*i,34,18+124*i,500,mauve,1.4,"6 5");l(18,34+116.5*i,514,34+116.5*i,mauve,1.4,"6 5");}
      o(134,111,41,fond,vert,2);tr("M113 136Q114 68 156 85T165 101L152 91L144 131Z",vert,3,pres);
      trace("M267 555V329H204V214H79V111H110",or,4);
      cote(232,267,232,328,"≈ 50 m");tag(375,520,"Sens de lecture",or,15);
      for(let j=0;j<12;j++)o(347+64*sin(j*PI/6),213+42*cos(j*22),3,mauve,mauve,1);
      for(let j of [0,1])groupe(582,69+j*248,0,()=>{
        tag(77,-23,j?"Après une minute":"Premier instant",mauve);
        r(0,0,154,154,pres,mauve,2);
        for(let i=1;i<3;i++){l(i*51,0,i*51,154,mauve,1.3);l(0,i*51,154,i*51,mauve,1.3);}
        trace(j?"M77 143V77H128V25":"M77 143V77H25V25");
        for(let x of [25,77,128])for(let y of [25,77,128])o(x,y,6,fond,vert,1.5);
      });
      tag(659,518,"Exemple variable",pale,15);nord(490,56);
    });
  // 036 · Épaisseur des herbes, galeries et laiton dressé.
  ins(36,"place","Les trois pointes du parvis","Plan de la place",
    "Le rassemblement du 36ᵉ figure dans Hopeful Chant. La chronologie japonaise complète la scène par une place de transfert. La forme n’est pas donnée.",
    "J’ouvre une rue à chaque pointe du triangle. J’invente les toits bleus, les baies en retrait, le dallage, la patine du portail et la loggia.",
    [["place",450,298,"Parvis de transfert"],["portail",401,216,"Portail"],["loggia",248,461,"Loggia des drisses"],["ville",650,463,"Maisons du parvis"],["orgues",712,363,"Départ vers les tuyaux"],["herbes",89,391,"Vers les prés"]],()=>{
      const tri=[[400,73],[635,414],[165,414]];
      const pt=(i,t,k=1)=>{
        const a=tri[i%3],b=tri[(i+1)%3];
        return [400+k*(a[0]*(1-t)+b[0]*t-400),286+k*(a[1]*(1-t)+b[1]*t-286)];
      };
      tr("M400 65L643 418H157Z",or,2,sol);
      for(let i=0;i<3;i++){
        const [x,y]=pt(i,0),[u,v]=pt(i,1);
        voie("M400 268L"+x+" "+y+"L"+(400+(x-400)*1.45)+" "+(286+(y-286)*1.45),14,mur,acier);
        const a=Math.atan2(v-y,u-x)*180/PI;
        for(let j=1;j<=7;j++){
          const [q,z]=pt(i,j/8,1.31);
          groupe(q,z,a,()=>toit(-27,-19,54,38,"#235877"));
        }
        for(let j=0;j<=16;j++){
          const [q,z]=pt(i,j/16,.95);
          l(400,265,q,z,j%4?"#855d39":or,j%4?1:2.7);
          const [e,t]=pt(i,j/16,1.06);
          if(j&&j<16)o(e,t,5,acier,encre,1.75);
        }
        for(let q of [.39,.73,.95,1.06])l(...pt(i,0,q),...pt(i,1,q),q<1?or:encre,q===.95?3:1.6);
      }
      r(365,253,70,23,eau,ciel,2,5);
      l(361,264,438,264,"#7af2e5",5);
      for(let c of [-1,1])groupe(400+38*c,265,14*c,()=>r(-6,-18,12,36,pres,vert,3,2));
      tr("M420 245L241 456L388 282",vert,2,vide,"6 7");
      tag(400,530,"Versant sud · vue de la loggia",vert,16);nord();
    });
  ins(36,"orgues","Les sept bouches","Élévation et plan",
    "La documentation situe la place de transfert. La crête et ses tuyaux sont des inventions du projet sans modèle attesté au 36ᵉ.",
    "Sept fûts de diamètre croissant, coupés en biais. Les cercles reprennent les diamètres du plan. La hauteur et la coupe de chaque lèvre sont libres.",
    [["orgues",260,152,"Sept tuyaux de laiton"],["levre",680,358,"Chemin inférieur"],["orgues",504,447,"Ouvertures en plan"],["herbes",96,388,"Hautes graminées"]],d=>{
      const tubes=d.objets.filter(([m])=>m==="tuyau").sort((a,b)=>a[1]-b[1]);
      const metal="#b9813d";
      nuages(46,45,375,12,6);nuages(493,51,271,21,3);
      tr("M20 375L100 321L167 337L202 305L325 320L382 283L490 309L567 278L674 327L772 352V384H20Z",pale,2,pierre);
      tubes.forEach(([,x,y,w],i)=>{
        const u=155+i*81,Y=238-i*25,b=w*5.58;
        groupe(u,Y,-2,()=>{
          r(-b/2,0,b,312-Y,"#8a502b","#d8aa60",2);
          r(-b*.41,0,b*.25,309-Y,metal,vide,0);
          r(-b*.28,0,b*.095,309-Y,"#ffe7a4",vide,0);
          r(b*.31,0,b*.09,309-Y,"#cf8f45",vide,0);
          for(let j=1;j<=2;j++){
            const t=(311-Y)*j/3;
            r(-b*.52,t,b*1.04,5,bois,or,1.5);
          }
          groupe(0,0,-13,()=>{
            e(0,0,b*.52,12,bois,or,3.8);e(0,0,b*.41,8,ombre,"#ffd78b",1);
          });
        });
        o(u,468,w*3.23,bois,or,2);o(u,468,w*2.7,ombre,metal,2);
        o(u-4,461,w*1.92,vide,or,1);
        txt(u,526,String(dec(w)).replace(".",",")+" m",ciel,15);
      });
      trace("M170 355Q290 373 437 349T748 355",encre,2.4);
      for(let i=0;i<21;i++)groupe(24+5*i,379,0,()=>{
        const h=21+9*sin(i);tr("M0 0q1 -16 -12 -"+round(h),vert,1.5);
        e(-13,-h,5,2,encre,encre,1);
      });
      txt(64,475,"Ø",ciel,24,600);txt(96,294,"Profil",pale,17);
    });
  ins(36,"ecope","Sous les six nervures de l’écope","Coupe et plan",
    "Les prairies vallonnées bordant un bois viennent en partie de la suggestion de hirotani. L’écope elle-même et son implantation au sud sont libres.",
    "Le profil propose un abri ouvert sur l’herbe. En plan, douze pieds soutiennent six nervures. La forme en coquille ménage un passage continu.",
    [["ecope",109,194,"Enveloppe calcaire"],["ecope",288,160,"Nervures de laiton"],["herbes",694,288,"Prairie d’argent"],["ecope",448,456,"Chemin protégé"],["tour",87,496,"Vers la tour"]],()=>{
      tr("M25 295Q14 23 263 36Q423 38 526 123Q338 62 193 142Q121 181 156 295Z",encre,2,pierre);
      tr("M37 294Q29 36 266 48Q402 51 501 113",pale,2);
      for(let i=0;i<6;i++)groupe(i*31,0,0,()=>{
        const h=105+i*4;
        tr("M"+(141+i*10)+" 295 Q"+(61+i*8)+" 79 "+(341+i*4)+" "+h,bois,11);
        tr("M"+(141+i*10)+" 295 Q"+(61+i*8)+" 79 "+(341+i*4)+" "+h,or,4);
      });
      tr("M22 298H419Q555 212 778 242V327H22Z",vert,2,jardin);
      tr("M432 306Q554 181 784 213M466 277Q573 151 759 191",vert,2);
      for(let j=0;j<57;j++){
        const x=464+j*5.35,y=213+75*((x-749)/295)**2;
        tr("M"+x+" "+y+"q9-22 26-28",pale,1);
        e(x+26,y-28,6,2.5,encre,encre,1);
      }
      l(26,351,774,351,mur,1);tag(681,62,"Coupe libre",ciel,16);
      tr("M112 483Q337 330 689 392L676 495Q325 459 149 547Z",pale,2,sol);
      trace("M65 515Q362 394 738 449",or);fleche(112,496,161);
      for(let i=0;i<6;i++)groupe(218+i*78,459-30*sin(i*.36),-21+i*4,()=>{
        r(-4,-48,8,96,bois,or,2);
        for(let s of [-1,1])r(-9,47*s-7,18,14,acier,or,2);
      });
      tag(701,539,"Vue en plan",ciel,16);
    });

  ins(39,"demeure","La demeure près de Nolfret","Plan des deux niveaux",
    "Un portail, une entrée et un hall précèdent l’escalier. Au nord du niveau haut, une pièce d’une dizaine de tatamis possède une fenêtre au sud.",
    "Je ménage une avancée pour ouvrir cette pièce vers le sud. Les dix modules donnent une comparaison de surface. Aucun format de tatami n’est imposé.",
    [["porte",425,274,"Sortie vers les collines"],["maison",215,471,"Portail du jardin"],["maison",210,307,"Hall d’entrée"],["maison",332,194,"Escalier"],["maison",618,107,"Pièce du nord"],["maison",605,198,"Bureau de près de 2 m"]],()=>{
      r(12,65,387,411,jardin,vert,2,8);foret(41,88,364,420,7,5,17);
      voie("M214 566V384",28,mur,roc);voie("M427 560V42L473 10",32,or,bois);
      for(let x of [398,457])tour(x,273,16);
      r(66,131,303,250,parquet,encre,4);r(66,131,115,151,sol,encre,2);
      porte(181,212,37,-90);porte(215,381,42);escal(313,151,39,114,11);
      table(232,198,54,31,2);baie(124,381,61);
      for(let x of [183,245])r(x,460,9,24,bois,or,2);
      trace("M215 550V313H332V237",ciel);tag(208,42,"Depuis le jardin",or);nord(371,31);
      l(482,30,482,535,mur,1,"4 7");txt(640,55,"Niveau haut",or,20,650,"middle",true);
      tr("M520 82H759V476H678V269H520Z",encre,3,parquet);
      suite(5,i=>suite(2,j=>r(526+i*44,90+j*86,42,84,j%2?pres:acier,vert,1.1)));
      l(678,269,759,269,encre,2);porte(721,269,36);
      r(542,179,128,45,bois,or,2,3);r(596,233,27,19,acier,or,1.5,3);
      baie(603,269,109);escal(698,356,42,101,12);
      tag(585,338,"Baie sud",ciel);cote(542,154,670,154,"≈ 2 m");tag(632,522,"Dix modules",vert);
    });
  ins(40,"jaileum","Deux enceintes distinctes","Plan de la porte et de la cour",
    "Les anciennes cellules de Jaileum abritent des commerces. Un dédale mène à une autre prison, dont la cour à ciel ouvert atteint environ 20 m sur 30.",
    "La coupure sépare les deux lieux. La cour est figurée depuis sa grille à l’est. Je réserve deux percées sur chaque côté, sans fixer la suite des tunnels.",
    [["porte",71,275,"Porte ouest"],["cafe",152,209,"Café en terrasse"],["cellules",242,139,"Cellules reconverties"],["dedale",361,289,"Dédale intermédiaire"],["grille",738,289,"Grille levante"],["cour",611,292,"Cour pavée"]],()=>{
      tag(187,62,"Jaileum · à l’est",or);r(65,107,253,343,sol,mur,2);
      for(let y of [116,361])for(let j=0;j<4;j++){
        const x=75+j*60;r(x,y,59,80,pierre,encre,2);
        const cote=y<200?y+80:y;baie(x+20,cote,24);
        for(let t=0;t<4;t++)l(x+10+t*6,cote-7,x+10+t*6,cote+7,or,1.5);
        porte(x+45,cote,18,y<200?0:180);
      }
      for(let x of [116,186,256])table(x,222,39,26,1);
      r(49,205,41,46,pierre,encre,2);r(49,309,41,46,pierre,encre,2);
      suite(7,i=>l(56,255+i*8,84,255+i*8,mur,1.8));
      trace("M312 289H5");fleche(7,289,180);tag(174,501,"Vers l’ouest",or);
      for(let x of [342,382])tr("M"+x+" 18v212l-12 30 24 61 -12 30v197",pale,1.6,vide,"7 7");
      tag(595,62,"La seconde prison",or);
      r(414,162,352,254,pierre,encre,3);r(470,199,270,180,sol,encre,3);
      for(let x of [515,657])for(let y of [161,377])r(x,y,36,39,fond,mur,1);
      r(735,259,76,61,fond,mur,1.6);
      suite(9,i=>l(737,265+6*i,751,265+6*i,or,1.8));
      trace("M791 289H493",ciel);fleche(493,289,180,ciel);
      cote(470,446,740,446,"≈ 30 m");cote(442,199,442,379,"≈ 20 m");
      tag(601,505,"Murs de plus de 10 m",pale);nord(753,36);
    });

  ins(40,"vingttrois","Un passage de six mètres","Tour · niveau 23",
    "Le passage du 23ᵉ niveau est donné pour 6 m de large. Le récit évoque une trentaine de niveaux comme cas courant. Le décompte de cette tour reste ouvert.",
    "La voie passe entre les deux blocs avant de suivre la galerie est. J’ajoute les escaliers, les embranchements et les joints de la voûte. Le niveau de la salle terminale reste inconnu.",
    [["tour",305,291,"Galerie de 6 m"],["tour",153,463,"Escalier bas","projet"],["tour",359,128,"Escalier haut","projet"],["tour",583,221,"Voûte proposée","projet"]],()=>{
      const u=249,v=279;
      o(u,v,235,ombre,mur,2.4);o(u,v,222,pierre,encre,1);
      const majeur="M151 438V392H238V335H289V217H192V166H315V127H364";
      const secondaires="M151 394H99V332H71V235H131V291H184V249M238 393H319V436H358M193 393V334H220V296H181M133 237V145H169M289 290H350V344H403V296H443M349 290V178H394V229H432M191 166V108H244V146M244 107H296M230 216V262M353 345V391H399";
      for(let [c,w] of [[ombre,28],[encre,24],[acier,21.5]]){
        tr(secondaires,c,w);tr(majeur,c,w);
      }
      for(const [x,y,a,b] of [[117,130,33,40],[50,246,41,38],[101,316,32,28],[149,239,53,24],[221,93,30,26],[300,420,39,35],[324,215,51,25],[381,316,45,34],[121,413,58,40],[331,105,46,46]])r(x,y,a,b,sol,encre,1.3);
      spirale(151,432,17);spirale(361,128,15);trace(majeur,or,2.5);
      fleche(275,217,180);fleche(289,271,-90);fleche(240,166);
      r(275,238,28,66,vide,ciel,1.5,4);
      l(305,244,495,196,ciel,1.5,"6 7");l(305,301,497,384,ciel,1.5,"6 7");
      tag(246,541,"Sols proposés · niveau 23",or,16);
      r(490,76,290,407,fond,mur,1.4,6);
      tr("M520 389V251A114 114 0 0 1 748 251V389ZM536 389H732V251A98 98 0 0 0 536 251Z",encre,2,pierre);
      for(let j=0;j<13;j++)groupe(634,251,-90+j*15,()=>l(0,-98,0,-114,mur,1.4));
      for(let x of [520,732])for(let i=0;i<5;i++)l(x,251+i*28,x+16,251+i*28,mur,1);
      r(516,389,237,17,pierre,encre,1.7);cote(536,443,732,443,"6 m");
      tr("M635 157V211M613 219H655L640 243H627Z",or,2,bois);
      o(634,229,6,or,or,1);
      l(558,388,558,331,vert,2);l(551,331,565,331,vert,1.6);tag(601,349,"1,75 m",vert,16);
      txt(634,107,"Coupe libre",ciel,18,560);
      txt(637,526,"Hauteur sans cote",pale,16);
    });
  ins(46,"defile","Les derniers mètres du défilé","Plan et coupe de la gorge",
    "Plusieurs cavités percent la falaise. Les traductions suggèrent environ 30 m avant l’issue étroite. Au-dehors, le sol est gelé et un arbre borde l’herbe sèche.",
    "Je prends le coude comme départ des 30 m et dirige la sortie au sud. La coupe de droite montre une section transversale sans hauteur ni largeur imposée.",
    [["vallee",127,78,"Vallée des Fourmis"],["grottes",295,102,"Bouches de falaise"],["coude",189,194,"Départ du défilé"],["sortie",189,374,"Issue étroite"],["arbre",297,524,"Arbre du dehors"]],()=>{
      r(0,0,456,566,pierre,mur,1);
      tr("M60 0L45 92L118 154L98 203L154 237L130 292L175 366L98 424L0 423V566H456V416L314 382L210 372L239 278L220 202L319 164L318 95L257 44L261 0Z",mur,2,sol);
      tr("M0 427L102 420L189 383L273 394L455 417V566H0Z",ciel,1.3,roc);
      for(let [x,y,a] of [[288,70,35],[318,115,3],[289,181,-45],[139,242,14],[104,169,65]])groupe(x,y,a,()=>{
        tr("M-18 7Q-18 -26 0 -19T18 7Z",mur,1.2,ombre);
      });
      trace("M135 0L162 74L238 139L189 194L188 366L246 430L294 511");
      arbre(297,524,29,vert);
      for(let j=0;j<28;j++)groupe(107+j*9,445+35*sin(j),j*7%25,()=>tr("M-8 -5L0 6L5 -12",or,1.2));
      cote(93,194,93,374,"≈ 30 m");l(103,194,171,194,ciel,1.3,"6 4");l(103,374,171,374,ciel,1.3,"6 4");
      l(105,294,310,294,rose,2,"10 5");tag(337,300,"A",rose);tag(99,518,"Sol gelé",ciel);nord(417,38);
      txt(629,84,"Section A",rose,22,650,"middle",true);
      tr("M476 144L523 169L553 147L585 227L564 292L610 378L673 378L685 300L669 238L711 145L800 121V490H476Z",mur,2,pierre);
      tr("M574 310Q528 267 541 336H587Z",mur,2,ombre);l(614,376,674,376,or,4);
      tag(643,431,"Passage proposé",or,16);tag(632,522,"Largeur inconnue",pale,16);
    });
  function fleurs(x,y,w,b,c){
    r(x,y,w,b,jardin,vert,1.3,6);
    for(let i=8;i<w-3;i+=13)for(let j=8;j<b-3;j+=13){
      o(x+i+2*sin(i*j),y+j,3.8,c,c,1);o(x+i+2*sin(i*j),y+j,1,or,or,1);
    }
  }
  ins(47,"floria","Le jardin de Floria","Place du portail",
    "Deux axes de brique, une cloche dans une travée et des parterres orange et bleus autour de la fontaine. Une grande enceinte à baies cadre les collines.",
    "Je place la vasque sur l’axe qui mène à l’arche. Au sud, la chaussée rejoint la colline des Souvenirs, selon le cap du roman japonais.",
    [["portail",247,165,"Portail sur la place"],["fontaine",247,333,"Fontaine"],["floria",453,239,"Baies de l’enceinte"],["arche",245,478,"Arche des lianes"],["portail",714,127,"Cloche sommitale"]],()=>{
      r(0,0,496,566,jardin,vert,1);
      for(const path of ["M0 165H495","M247 0V566"]){tr(path,or,54);tr(path,"#8a4637",48);}
      o(247,165,53,sol,or,2);o(247,165,24,eau,ciel,3);
      for(const x of [54,295])for(const y of [42,218,341])fleurs(x,y,148,80,(x===54)!==(y===218)?ciel:"#f39750");
      o(247,333,64,sol,encre,2);o(247,333,40,lac,ciel,2);o(247,333,23,roc,encre,2);
      for(let i=0;i<8;i++)groupe(247,333,i*45,()=>tr("M0 -12Q6 -29 0 -35",ciel,1.5));
      for(let x of [27,467])for(let y of [52,94,226,268,310,352,394,436,478]){o(x,y,12,sol,or,2);arbre(x+(x===27?22:-22),y+9,9);}
      for(const x of [196,294]){r(x-7,451,14,39,roc,encre,3);arbre(x,470,18,encre);}
      trace("M247 438V540");fleche(247,540,90);tag(366,532,"Vers la colline",or,15);
      nord(749,42);
      tr("M532 473V295A118 118 0 0 1 768 295V473H731V295A81 81 0 0 0 569 295V473Z",encre,2,sol);
      for(const x of [613,687])r(x,82,12,104,sol,encre,2);
      tr("M602 83Q655 39 710 83Z",encre,2,roc);tr("M641 106Q656 83 671 106L682 155H630Z",or,2,bois);
      o(656,160,6,or,or,1);l(656,94,656,64,or,4);
      for(let x of [551,750])for(let y of [309,370,431])tr("M"+x+" "+y+"q-29 -14 -12 -30t20 4q6 16 -14 11",ciel,2);
      l(507,474,796,474,or,3);tag(653,521,"Élévation proposée",or);
    });
  ins(47,"souvenirs","De l’arche à la clairière","Itinéraire déplié",
    "Une arche fleurie précède la route entre les collines. Après les arbres et le pont, des rubans de fleurs épousent la pente jusqu’à une pierre claire.",
    "La gauche du schéma correspond à Floria, la droite au sud du disque. Le déplié contracte la distance entre l’arche et le pont pour montrer la dernière montée.",
    [["arche",79,251,"Lianes blanches"],["avenue",222,285,"Allée des peupliers"],["pont",366,386,"Pont à murets"],["bandes",523,254,"Rubans en pente"],["souvenirs",671,181,"Clairière du sommet"],["pierre",695,118,"Stèle encochée"]],()=>{
      nuages(70,103,433,-43,6);
      tr("M0 294L286 379L353 510L457 372Q542 182 660 170L800 168V567H0Z",vert,2,jardin);
      tr("M248 492Q347 475 465 492V566H248Z",ciel,2,lac);
      tr("M267 364H450V480H423Q364 333 304 479H280Z",encre,2,sol);l(266,359,455,359,or,5);
      for(let x of [137,179,221,264]){
        const y=293+x*.29;l(x,y,x,y-70,or,4);e(x,y-78,12,52,pres,vert,1.7);
      }
      tr("M31 303V222A40 40 0 0 1 111 222V325",encre,8);
      suite(14,i=>o(70+46*cos(PI+i*PI/13),224+45*sin(PI+i*PI/13),7,pres,encre,1.8));
      for(let j=0;j<4;j++)suite(16,i=>o(466+11*i,381-10*i-26*sin(.18*i)+32*j,5,j%2?rose:or,encre,.7));
      e(691,172,78,15,sol,encre,2);tr("M681 164V94L691 102L705 94V164Z",encre,2,ciel);
      tag(80,425,"Floria",vert);tag(667,421,"Vers le sud",or);l(600,458,742,458,or,3);fleche(742,458);
    });
  ins(48,"forge","La forge du quartier sud","Rez-de-chaussée et logement",
    "Depuis la cour, deux portes successives séparent la rue, la vente et l’atelier. L’axe de la roue traverse le mur arrière. Quatre pièces occupent le niveau haut.",
    "Je garde la meule à l’ouest de l’axe des soufflets. Les cloisons, l’escalier et la répartition des pièces sont des choix de projet.",
    [["cour",252,62,"Cour engazonnée"],["forge",181,155,"Vente et vitrines"],["atelier",212,337,"Poste de frappe"],["roue",424,472,"Roue du bief"],["atelier",122,290,"Meule sur bâti"],["forge",631,199,"Chambres"],["forge",569,393,"Cuisine"]],()=>{
      r(0,0,504,102,jardin,vert,1);r(0,13,504,29,sol,mur,1);r(0,420,504,148,lac,ciel,1);
      r(34,101,460,313,sol,encre,4);l(34,251,494,251,encre,4);
      for(const x of [112,396]){baie(x,101,98);arbre(x,58,18);}
      for(const x of [92,166,320]){r(x,158,29,67,bois,or,2,4);r(x+3,163,23,55,eau,ciel,1,2);}
      escal(424,131,45,98,11);porte(252,101,40,180);porte(252,251,40,180);
      r(50,280,18,98,acier,ciel,2);r(117,352,55,14,bois,or,2);o(145,329,24,roc,ciel,3);
      tr("M274 401V365A29 29 0 0 1 332 365V401Z",or,3,pierre);
      o(303,374,19,rose,or,2);tr("M334 372L375 338L375 396Z",or,2,bois);
      r(205,348,42,19,roc,encre,2,3);
      r(344,431,64,92,bois,or,2,8);suite(8,i=>l(344,436+i*11,408,436+i*11,or,1.3));
      l(376,477,376,361,ciel,8);l(376,477,376,361,acier,3);
      trace("M252 20V310L209 339",vert);tag(158,490,"Canal arrière",ciel);
      tag(416,287,"Soufflets",or,15);l(415,301,378,349,or,1.3);
      txt(654,116,"Quatre pièces",or,22,650,"middle",true);
      r(527,146,244,298,parquet,encre,3);l(527,247,771,247,encre,3);
      l(648,146,648,247,encre,3);l(527,312,771,312,encre,3);l(648,312,648,444,encre,3);
      for(let x of [602,687]){porte(x,247,26);porte(x,312,26,180);}
      lit(554,158,38,64);lit(710,158,38,64);
      escal(730,253,33,53,8);r(541,324,61,23,bois,or,1);
      table(677,362,59,39,2);tag(650,485,"Niveau haut",or);nord();
    });
  ins(48,"roues","Une roue au sud, deux au nord","Coupe et plan d’eau",
    "La roue du petit commerce entraîne les soufflets de la forge par un axe traversant le mur. Le commerce du nord, trois fois plus grand, en possède deux.",
    "Je traduis le facteur trois en surface bâtie. Les deux dessins du haut sont à la même échelle. Sur la coupe, la roue est rabattue de face pour lire les pales. Le débit du bief reste libre.",
    [["forge",161,127,"Bâtiment du sud"],["roue",209,203,"Roue arrière"],["grand",568,151,"Grand commerce"],["roues",473,64,"Première roue"],["aval",664,64,"Seconde roue"],["atelier",227,411,"Soufflets de l’atelier"]],()=>{
      r(21,179,308,47,lac,ciel,1);r(362,24,420,54,lac,ciel,1);
      toit(55,51,200,136);toit(393,68,346.4,235.6);
      for(const [x,y,j] of [[205,207,-1],[476,52,1],[656,52,1]]){
        r(x-17,y-18,34,36,bois,or,2);suite(5,i=>l(x-14,y-14+i*7,x+14,y-14+i*7,or,1.1));l(x,y,x,y+47*j,ciel,3);
      }
      tag(175,257,"Rive sud",or);tag(567,267,"Rive nord",or);
      l(22,321,780,321,mur,1);
      r(22,509,373,38,pierre,mur,1);r(394,489,388,74,lac,ciel,1);r(355,330,40,179,sol,encre,2);
      tr("M129 507V442A56 56 0 0 1 241 442V507Z",or,2,pierre);
      tr("M237 439L314 382V464Z",or,2,bois);
      r(298,414,336,15,acier,ciel,2);
      o(626,423,85,vide,or,5);suite(12,i=>groupe(626,423,i*30,()=>{l(0,-12,0,-84,or,2);r(-12,-88,24,8,bois,or,1.5);}));
      o(626,423,12,acier,ciel,3);tag(375,367,"Mur",encre);tag(462,459,"Axe",ciel);
    });
  ins(49,"myugen","Du marché à l’horloge de Myugen","Plan de deux places",
    "Les chalets du marché d’hiver entourent un grand arbre illuminé. Un bac bas sépare son pied du banc. Une horloge est visible à l’arrivée au portail.",
    "Je distingue deux places reliées par une rue. L’hôtel est dans le prolongement de celle du portail. La flèche de la scène d’hiver reste séparée de l’horloge.",
    [["marche",109,223,"Couronne de chalets"],["arbre",218,260,"Grand arbre d’hiver"],["banc",218,357,"Banc du marché"],["fleche",88,88,"Toit à flèche"],["place",591,261,"Place du portail"],["horloge",647,166,"Horloge"],["hotel",727,108,"Hôtel"]],()=>{
      r(0,0,800,566,sol,mur,1);
      o(218,260,184,pierre,mur,3);o(218,260,149,sol,encre,2);o(591,260,113,roc,encre,2);
      voie("M0 260H800",32,mur,roc);
      for(let i=0;i<16;i++)if(i%4){
        groupe(218,260,i*22.5,()=>{toit(-25,-169,50,37);o(0,-126,5,or,or,2);});
      }
      for(let j=0;j<4;j++)groupe(218,260,j*90+11,()=>{
        tr("M0 -123Q31 -79 68 -94T108 -48",ciel,2);
      });
      arbre(218,260,64,or);suite(19,i=>o(218+54*cos(i*TAU/19),260+52*sin(i*TAU/19),4,or,or,1));
      r(186,336,64,12,jardin,vert,1.6);r(179,355,78,11,bois,or,2);
      tour(87,87,38);o(591,260,32,eau,ciel,3);tour(647,166,26);
      toit(682,63,94,105);r(710,168,38,25,parquet,or,2);
      for(let x of [460,533,606,679]){toit(x,405,52,64);toit(x,481,52,49);}
      for(let x of [435,496,557])toit(x,38,51,60);
      trace("M588 260L736 260V186",vert);tag(216,498,"Marché en hiver",or);nord(382,55);
    });
  ins(50,"echoppe","L’échoppe de la rue ouest","Deux niveaux du commerce",
    "Le comptoir et l’escalier sont en bas. Au-dessus du stock, une table et un fauteuil à bascule meublent le séjour. Le couchage sommaire de l’échoppe est en bas.",
    "Je ménage une alcôve ouverte derrière le stock. La disposition des rayons, les baies sur rue et le retour de la volée intérieure sont proposés.",
    [["boutique",148,315,"Comptoir"],["boutique",102,119,"Couchage du bas"],["boutique",306,166,"Escalier"],["haut",555,290,"Table du séjour"],["haut",663,323,"Fauteuil à bascule"],["rue",420,503,"Rue des enseignes"]],()=>{
      for(let x of [35,445]){
        r(x,84,310,352,parquet,encre,3);baie(x+81,436,86);baie(x+244,436,76);
        escal(x+243,105,47,126,14);
      }
      tag(189,46,"Niveau de vente",or);tag(586,46,"Séjour",or);
      porte(206,436,46);r(56,300,123,27,bois,or,2);
      lit(59,95,58,105);l(35,217,177,217,encre,3);
      for(let x of [161,194])suite(3,i=>r(x,98+36*i,30,31,bois,or,1));
      for(let x of [248,279])suite(3,i=>r(x,265+41*i,25,34,bois,or,1));
      table(508,265,114,64,2);r(478,125,133,30,bois,or,1.5);
      r(650,301,44,55,bois,or,2,8);
      for(let x of [652,695])tr("M"+x+" 290q-16 40 0 77",encre,2);
      trace("M206 429V250H301V131",vert);trace("M711 131V252L646 291",vert);
      r(0,467,800,71,sol,mur,2);l(0,502,800,502,or,2,"10 5");nord(397,43);
    });
  ins(50,"douze","Les douze places de la ville basse","Plan de salle",
    "Deux tables de quatre places et quatre sièges devant le comptoir. Un rideau à enseigne marque l’entrée coulissante. Le sol nu rappelle le béton.",
    "Je place le comptoir à l’est et garde une allée autour des tables. Le retour, les rangements de service et la disposition de la ruelle sont imaginés.",
    [["cantine",273,151,"Première table"],["cantine",273,327,"Deuxième table"],["cantine",511,229,"Comptoir"],["cantine",387,451,"Rideau d’entrée"],["cantine",177,517,"Ruelle d’accès"]],()=>{
      r(65,49,670,400,roc,encre,4);
      for(let y of [114,290])table(193,y,159,74,2);
      r(480,89,55,314,parquet,or,2);suite(4,i=>o(450,132+i*77,19,bois,or,2));
      r(593,72,112,43,bois,or,1.7);r(649,116,56,177,bois,or,1.7);
      suite(3,j=>o(677,142+j*48,16,acier,or,1));
      l(320,449,438,449,fond,9);l(320,446,380,446,ciel,2);l(380,452,438,452,ciel,2);
      for(let j=0;j<6;j++)r(317+j*21,459,19,16,"#853d38",rose,1);
      trace("M383 555V235H411V93",vert);fleche(411,93,-90,vert);
      tag(194,242,"4 + 4",or);tag(595,352,"4",or);
      tag(625,515,"Ville basse",pale);nord(765,57);
    });
  ins(55,"siege","Les deux salles de Granzam","Hall et sommet de la tour",
    "Un hall à pavement de métal mène au grand escalier en spirale. En haut de la tour, une salle vitrée entoure une table en demi-cercle.",
    "Les deux plans ont des échelles distinctes. Le contour circulaire suit la description de la salle. Je propose la trame des plaques et la position des drapeaux.",
    [["siege",191,438,"Entrée de la tour"],["hall",155,295,"Mosaïque métallique"],["hall",192,145,"Grand escalier à vis"],["salle",604,283,"Table en demi-cercle"],["salle",725,170,"Paroi vitrée"]],()=>{
      txt(190,61,"Niveau d’entrée",or,22,650,"middle",true);
      r(37,89,310,363,acier,encre,5);
      suite(10,i=>suite(12,j=>r(44+i*30,95+j*29,28,27,(i+j)%3===1?roc:(i+j)%3?acier:bois,mur,.75)));
      for(const x of [68,316])suite(5,j=>tour(x,147+56*j,12,6));
      spirale(192,168,70,25);porte(192,452,65);
      trace("M192 512V248");fleche(192,248,-90);
      tag(194,536,"Plaques rivetées",or);
      l(396,38,396,530,mur,1,"6 6");
      txt(603,61,"Salle du sommet",or,22,650,"middle",true);
      o(601,277,174,sol,encre,5);
      for(let i=0;i<20;i++)groupe(601,277,-123.5+i*13,()=>baie(0,-173,35));
      tr("M483 286A118 118 0 0 1 719 286H674A73 73 0 0 0 528 286Z",or,2,bois);
      for(let j=0;j<9;j++)groupe(601,286,-83+j*20.75,()=>r(-11,-148,22,17,acier,encre,1.3,4));
      for(let x of [507,655])tr("M"+x+" 338h36v68l-18 -14 -18 14Z",rose,2,"#782e38");
      porte(601,449,41);tag(603,523,"Bannières rouges",rose);
    });
  ins(55,"puits","Le puits de glace","Coupe et plan du fond",
    "Ouverture d’au moins 10 m, profondeur estimée à 80 m et fond presque plat d’environ 10 m de diamètre. Ces trois ordres de grandeur restent provisoires.",
    "J’adopte une lèvre de 12 m sur le sommet proposé à 94 m. La coupe descend à 14 m. La grille de surface représente le sommet et laisse le vide intérieur à cette coupe.",
    [["montagne",133,81,"Sommet enneigé"],["cristaux",305,62,"Cristaux du bord"],["puits",241,110,"Ouverture du puits"],["puits",242,466,"Glace du fond"],["puits",626,310,"Lanterne et éboulis"]],()=>{
      r(0,0,800,48,roc,mur,1);l(0,48,800,48,encre,3);tag(585,31,"Sous-face théorique",pale,15);
      tr("M0 166L87 113L130 105L210 78Q234 232 196 322Q215 376 215 478H265Q254 383 276 297Q294 210 270 78L328 103L443 160V551H0Z",mur,2,pierre);
      tr("M0 166L87 113L130 105L210 78M270 78L328 103L443 160",encre,7);
      for(let [x,y,a] of [[169,96,23],[185,86,30],[153,97,19],[293,91,36],[309,99,29],[326,101,16]])groupe(x,y,0,()=>{
        tr("M-7 0L-5 -"+a+"L0 -"+(a+6)+"L6 -"+a+"L7 0Z",mauve,1.3,"#806499");l(0,-a,3,0,mauve,1);
      });
      l(214,478,266,478,ciel,5);cote(364,78,364,478,"≈ 80 m");
      for(let y of [78,478])l(268,y,367,y,ciel,1,"5 5");
      cote(210,144,270,144,"12 m");cote(215,517,265,517,"≈ 10 m");
      tag(103,308,"Roche",pale);
      txt(616,113,"Fond agrandi",or,22,640,"middle",true);
      o(621,310,143,pierre,mur,2);o(621,310,124,eau,ciel,3);
      suite(17,j=>groupe(621,310,360*j/17,()=>tr("M-17 -126L-12 -105L0 -97L15 -116L12 -134Z",mur,2,roc)));
      o(606,330,52,"#946844",or,1.2);o(606,330,23,bois,or,1.2);o(606,330,6,encre,or,2);
      tag(621,501,"Halo local",or);
    });
  ins(56,"pani","Les faisceaux de Pani","Coupe de la salle",
    "Des pitons clairs serrés, de petites ouvertures presque carrées et un porche irrégulier de plain-pied sur la pelouse. Des faisceaux tombent dans la salle.",
    "J’enfonce la salle dans le premier massif. Les jours sont proposés. Le plan posé sur la table n’identifie aucun accès au bastion et ne donne pas d’échelle.",
    [["pani",511,128,"Pitons creusés"],["gorge",383,148,"Gorge étroite"],["porche",178,370,"Porche rocheux"],["salle",495,346,"Table de roche"],["pre",86,460,"Pelouse au seuil"]],()=>{
      nuages(14,79,359,-32,6);
      tr("M61 428L116 297L189 259L232 98L296 47L339 100L359 237L407 211L462 46L552 37L606 151L617 256L641 163L693 76L758 138L802 420V566H0Z",encre,2,pierre);
      tr("M73 428L135 360L159 309L218 301L263 253L452 201L582 226L694 302L729 428Z",mur,3,ombre);
      for(let [x,y] of [[273,115],[296,168],[238,218],[443,151],[516,77],[530,188],[659,207],[705,142]])r(x,y,22,21,fond,encre,1.5);
      for(let [x,y,a] of [[255,191,56],[444,135,81],[534,199,61]])groupe(x,y,12,()=>{
        tr("M0 0h19L"+a+" "+(401-y)+"H-10Z",ciel,1,"#e3f4db35");
        e(a*.41,401-y,a*.72,9,"#d1e4d640",ciel,1);
      });
      l(107,428,738,428,mur,3);r(418,364,130,14,roc,mur,2);r(433,378,101,49,pierre,mur,2);
      tr("M0 421L145 427L230 465L0 554Z",vert,2,jardin);
      tag(306,476,"Sol continu",vert);tag(613,500,"Coupe proposée",pale);
    });
  ins(57,"marten","Les deux places de Marten","Deux espaces du quartier",
    "Le récit décrit une place circulaire avec une maison de pierre au nord et un café. L’animé montre un jardin rectangulaire à six parterres et une fontaine.",
    "Je réserve deux emplacements à ces compositions. Le jardin se trouve au sud-est du portail. La coupure centrale omet les rues qui les séparent.",
    [["place",201,274,"Place du portail"],["eglise",201,118,"Fenêtre ornée"],["cafe",98,388,"Café de plein air"],["tournant",46,272,"Virage vers l’est"],["fontaine",596,310,"Grande fontaine"],["tours",687,137,"Tours et coupole"]],()=>{
      o(201,272,124,sol,encre,3);voie("M46 0V272H165",19,mur,roc);
      o(201,272,37,acier,vert,2);o(201,272,27,lac,ciel,2);
      r(137,53,128,102,sol,encre,3);baie(201,154,65);escal(146,69,32,55,7);
      for(let i=0;i<4;i++)r(188+(i%2)*37,67+(i>>1)*31,33,27,bois,or,1.3);
      for(let i=0;i<8;i++)groupe(201,272,45+i*16,()=>toit(-15,-174,32,38));
      r(30,348,131,84,parquet,or,2);
      table(47,381,42,22,1);table(106,381,42,22,1);
      trace("M46 46V272H147",or);fleche(147,272);
      tag(205,487,"Place circulaire",or);nord(331,43);
      l(390,20,390,538,mur,1,"6 6");
      r(429,157,332,305,encre,mur,1.5);toit(479,68,227,85,roc);
      tour(482,122,37);tour(705,122,37);o(594,107,43,roc,or,3);
      for(let x of [443,610])for(let y of [170,266,363])r(x,y,138,80,jardin,vert,1.4,8);
      for(let u of [0,1])tr(u?"M432 306H756":"M596 157V460",encre,12);
      tr("M566 242H624L659 277V335L624 370H566L531 335V277Z",or,2,sol);
      o(595,306,51,lac,ciel,2);o(595,306,34,roc,encre,2);o(595,306,16,lac,ciel,2);
      tag(598,505,"Jardin de l’animé",vert);
    });
  function profil(d,z,trace,x0,x1,y0,sy){
    const pts=[];let s=0;
    for(let i=0;i<trace.length;i++){
      const [x,y]=trace[i];
      if(i)s+=Math.hypot(x-trace[i-1][0],y-trace[i-1][1]);
      pts.push({s,h:z(x,y)});
    }
    const px=u=>x0+(x1-x0)*u/s,py=h=>y0-sy*h;
    for(let j=0;j<=4;j++){
      const y=py(j*25);
      l(x0,y,x1,y,mur,1,"5 6");txt(x0-10,y+5,j*25+" m",pale,14,500,"end");
    }
    tr("M"+pts.map(t=>dec(px(t.s))+" "+dec(py(t.h))).join("L")+"V"+y0+"H"+x0+"Z",vert,2,pierre);
    for(let u=0;u<s-100;u+=1000){
      const x=px(u);l(x,y0,x,y0+7,ciel,1);txt(x,y0+29,u/1000+" km",pale,15);
    }
    return {px,py,s,pts};
  }
  ins(58,"hypothese","Une montée hors de la carte retenue","Étude écartée · D107",
    "Une ancienne traduction situe ici la montée enneigée. La réédition japonaise et le manga rattachent la montagne au 55ᵉ. Aucun lieu de ce dessin ne fait référence.",
    "Le profil suit le sol des lacets de l’étude avec une échelle verticale amplifiée. Sens, altitude et route sont fictifs. Le puits reste uniquement au 55ᵉ.",
    [["route",88,385,"Bas de la montée"],["lacets",320,324,"Lacets proposés"],["neige",534,263,"Lisérés de forêt"],["sommet",734,184,"Neige en bordure"]],(d,z)=>{
      tag(400,60,"MONTAGNE RETENUE AU 55ᵉ",rose,22,360);
      const t=d.voies.find(v=>v.mode==="dalles"&&v.etapes.includes("sommet")).trace;
      const {s}=profil(d,z,t,81,750,449,3.2);
      tag(380,528,"Profil du tracé d’étude · "+round(s)+" m",or);
    });
  ins(59,"danac","Le talus de Danac","Plan et vue au couchant",
    "La pente herbeuse est dans le périmètre sûr, près de la place du portail. Au couchant, une clôture accompagne la descente vers les toits et les moulins.",
    "Je dessine le talus à l’ouest de la place. Le bandeau inférieur regarde au-delà des maisons. Les deux appuis du lointain restent des repères de composition.",
    [["place",656,146,"Place du portail"],["talus",459,162,"Talus herbeux"],["arbre",340,125,"Arbre de la sieste"],["muret",216,70,"Petit mur"],["cloture",137,236,"Chemin de la clôture"],["moulins",496,434,"Moulins à vent"],["pilier",142,396,"Pilier du lointain"]],()=>{
      r(0,0,800,308,jardin,vert,1);
      o(654,146,101,sol,encre,2);o(654,146,27,eau,ciel,2);
      voie("M0 287Q188 175 379 235T657 219",24,encre,roc);
      tr("M7 242Q125 170 254 192",or,5);
      for(let j=0;j<12;j++){const x=17+j*20,y=234-j*8+j*j*.35;l(x,y-8,x,y+11,or,4);}
      tr("M160 73L213 65L272 62",mur,12);arbre(341,123,74);
      for(let i=0;i<38;i++)o(457+61*sin(i*7),157+69*cos(i*11),2.7,encre,encre,1);
      trace("M585 210L494 183L358 170",ciel);
      nord(765,36);
      r(0,322,800,244,acier,mur,1);nuages(17,361,760,-18,4);
      for(let x of [142,697])tr("M"+(x-8)+" 322h16l-3 171h-10Z",mur,1,roc);
      tr("M0 489Q151 452 281 500T541 475T800 492V566H0Z",vert,2,jardin);
      for(let i=0;i<5;i++){
        const x=202+46*i,y=455+sin(i)*10+i*8;r(x,y,38,33,sol,mur,1);
        tr("M"+(x-3)+" "+y+"l22 -24 22 24Z",rose,1,"#893732");
      }
      for(let x of [482,579,638])groupe(x,x===482?441:425,0,()=>{
        tr("M-18 65L-11 0L0 -15L12 0L19 65Z",encre,1.3,roc);
        suite(4,i=>groupe(0,0,31+i*90,()=>tr("M0 0V-46H10V-13H0",or,2,bois)));
      });
      tag(88,527,"Couchant",or);
    });
  ins(61,"selmburg","Le palier de Selmburg","Plan du logement de l’est",
    "Un escalier extérieur précède l’entrée. Le séjour sert aux repas et jouxte la vaste cuisine. Les traductions divergent sur le nombre de niveaux de l’immeuble.",
    "Je place la grande baie vers les toits à l’est. La chambre a ses rideaux et la salle d’eau sa petite baignoire. Le plan ne numérote pas le palier.",
    [["est",96,424,"Rue en pente"],["entree",354,431,"Palier à croisillons"],["sejour",490,306,"Séjour et repas"],["cuisine",190,221,"Cuisine"],["chambre",531,133,"Chambre aux rideaux"]],()=>{
      r(89,45,612,345,sol,encre,4);
      r(92,48,180,111,roc,encre,2);r(107,62,70,76,lac,ciel,2,20);
      r(274,46,426,141,parquet,encre,3);r(92,159,181,231,sol,encre,3);
      tr("M100 380V325A52 52 0 0 1 204 325V380Z",or,2,pierre);o(152,331,30,bois,or,2);
      r(100,166,164,34,pres,vert,1.5);suite(6,j=>o(113+28*j,182,7,bois,or,1));
      porte(272,112,35,90);porte(273,264,42,-90);porte(366,187,39);porte(362,390,49);
      lit(431,56,86,115);r(538,61,44,30,pres,vert,1);o(562,73,9,rose,or,1.4);
      baie(701,109,91,90);baie(701,292,151,90);
      table(313,246,112,54,3);r(532,225,47,126,pres,vert,2,7);r(619,234,44,104,bois,or,2,4);
      r(304,392,140,68,parquet,or,2);escal(328,459,83,86,9);o(436,404,9,or,or,2);
      for(let x of [307,336,365,394])tr("M"+x+" 442l26 16m-26 0l26 -16",encre,1.2);
      trace("M370 538V344H482V293H511",or);
      for(let x of [32,96,164,526,606,684])toit(x,462,64,76,roc);
      tag(567,426,"Vue sur la ville",ciel);nord();
    });
  ins(61,"avenue","De la place à l’avenue du nord","Plan de la ville haute",
    "À Selmburg, la place du château reçoit le portail. Une grande rue bordée de réverbères conduit au nord. L’habitation appartient au quartier oriental.",
    "Je fais partir le marché à l’ouest et la rue résidentielle à l’est. Les immeubles, les décrochements de l’avenue et le pourtour du château sont proposés.",
    [["place",369,336,"Place du château"],["chateau",368,482,"Vieux château"],["avenue",369,128,"Avenue des lampes"],["marche",132,326,"Marché de granite"],["est",622,263,"Quartier résidentiel"],["entree",677,216,"Porte verte"]],()=>{
      r(0,0,800,566,sol,mur,1);voie("M369 0V375",45,encre,roc);voie("M0 335H800",26,mur,roc);
      for(let x of [42,138,238,438,534,635]){
        for(let y of [26,101,191,377,461]){
          if((x===238||x===438)&&y>350||x===635&&y===191)continue;
          toit(x,y,74,56,roc);
        }
      }
      for(const x of [334,405])for(let j=0;j<6;j++){o(x,19+j*43,9,bois,or,1.5);o(x,19+j*43,5,or,or,1);}
      r(299,261,142,148,sol,encre,3);o(369,336,39,lac,ciel,2.4);
      toit(245,425,245,101,roc);
      for(const x of [249,489])for(const y of [429,519])tour(x,y,25);
      for(let x of [40,110,180,250])r(x,262,54,28,bois,or,1.3);
      toit(630,177,93,76,pres);r(653,249,42,18,parquet,or,1.3);escal(662,268,22,32,5);
      trace("M370 293V115");fleche(370,114,-90);
      tag(534,286,"Vers l’est",vert);nord();
    });
  // 065 et 066 · Les trois ajours relient le seuil, les poids et la rose.
  function gouttes(x,y,k=1){
    for(const [u,v] of [[0,-24],[-25,12],[25,12]])groupe(x+k*u,y+k*v,0,()=>{
      const a=15*k;
      tr("M0 "+(-a*1.95)+"Q"+(a*1.9)+" "+(a*.54)+" 0 "+a+"Q"+(-a*1.9)+" "+(a*.54)+" 0 "+(-a*1.95)+"Z",or,1.9,ombre);
      tr("M0 "+(-a*1.36)+"Q"+a+" "+(a*.45)+" 0 "+(a*.69)+"Q"+(-a)+" "+(a*.45)+" 0 "+(-a*1.36)+"Z",pale,1,encre);
    });
  }
  ins(65,"cours","Sous la lande, trois cours","Plan et coupe dépliée",
    "Le tome 2 rapproche les deux étages dans le souvenir d’un vieux château labyrinthique. Ni le nombre des cours ni leur profondeur ne sont donnés.",
    "Les trois carrés et leurs fonds suivent la géométrie proposée. La coupe rapproche les descentes. Les passages sous les murs restent à dimensionner.",
    [["chateau",65,226,"Vue sur le château"],["margelle",97,119,"Portail bas"],["haute",199,142,"Cour des lanternes"],["moyenne",404,202,"Cour des veines"],["basse",585,271,"Cour sans écho"],["revers",728,276,"Galeries du revers"]],(d,z)=>{
      const centres=[],tab=["haute","moyenne","basse"].map(k=>d.sites.find(q=>q.id===k));
      const X=x=>428+x*.295,Y=y=>221+y*.295;
      for(let [m,w,pts] of d.formes.filter(([m])=>["aile","rempart"].includes(m))){
        tr("M"+pts.map(([x,y])=>dec(X(x))+" "+dec(Y(y))).join("L"),m==="aile"?mur:or,w*.295);
      }
      for(const [i,p] of tab.entries()){
        const x=X(p.x),y=Y(p.y),a=p.rayon*.295;
        centres.push(x);
        r(x-a-10,y-a-10,a*2+20,a*2+20,pierre,mur,2);
        r(x-a,y-a,a*2,a*2,i===2?acier:sol,encre,2.4);
        for(let j of [-1,1])for(let q of [-1,1])tour(x+j*(a+8),y+q*(a+8),9,6);
        for(let j=0;j<4;j++)groupe(x,y,j*90,()=>{
          for(let k=1;k<11;k++)r(-a+.18*k*a,-a-8,5,8,acier,mur,1);
        });
      }
      trace("M99 127H299V174H485V239H561V337H617V359H696V312",rose,2.8);
      fleche(696,312,-90,rose);nord();
      tag(601,51,"Vers les galeries",rose);
      l(24,373,774,373,mur,1.2);
      const points=[[24,410],[98,410]];
      for(const [i,p] of tab.entries()){
        const h=round(z(p.x,p.y)),x=centres[i],y=540-2.1*h;
        points.push([x-62,y],[x+61,y]);
        l(x-62,391,x-62,y,pale,1,"3 5");
        l(x+61,391,x+61,y,pale,1,"3 5");
        tag(x,y-18,"Z "+h+" m",ciel);
      }
      points.push([687,434],[775,434]);
      const chemin="M"+points.map(q=>q.join(" ")).join("L");
      tr(chemin+"V550H24Z",mur,2,pierre);tr(chemin,or,3.2);
      txt(725,414,"Revers",pale,16);
    });
  ins(65,"margelle","La porte au ras des herbes","Élévation et plan",
    "La rétrospective du château laisse son seuil hors champ. Rien ne situe des soupiraux au 65ᵉ. Leur présence traduit l’idée d’un vaste sous-sol.",
    "Une arche basse encadre cinq marches. Les trois ajours se répètent sur le contrepoids et dans la rose du 066. Les grilles sont à un autre endroit de la lande.",
    [["margelle",123,147,"Entrée du château"],["margelle",331,194,"Ajours","invention"],["margelle",252,377,"Cinq marches","invention"],["soupiraux",436,498,"Prises de jour"],["biais",711,485,"Vers la tour inclinée"]],()=>{
      tr("M18 146Q140 174 260 111T532 118T780 91V394H18Z",vert,2,pierre);
      tr("M35 173Q156 150 263 120T547 128T768 93",pres,10);
      tr("M119 358V248Q136 106 388 33Q626 102 657 248V358Z",pale,3,roc);
      for(let i=0;i<5;i++){
        const a=139+21*i,b=637-21*i,y=46+i*18;
        tr("M"+a+" 353V259Q"+a+" 166 388 "+y+"Q"+b+" 166 "+b+" 259V353",i===4?encre:mur,i===4?3:2,i===4?ombre:vide);
      }
      r(220,207,335,19,pierre,or,2);gouttes(389,171,.94);
      for(let j of [-1,1])groupe(388+j*203,0,0,()=>{
        r(-14,257,28,44,bois,or,2,6);r(-9,264,18,24,or,encre,2);
        tr("M-17 257L0 237L17 257Z",or,2,acier);
        l(0,217,0,235,or,3);
      });
      suite(5,k=>r(235-k*11,324+k*12,307+k*22,12,acier,pale,1.6));
      for(let j of [-1,1])for(let i=0;i<7;i++)groupe(389+j*(168+13*i),128+11*i,0,()=>{
        tr("M0 0q-20 23 0 57",rose,1.7);
        suite(5,k=>groupe(-9+6*cos(k*8),k*13,55+100*(k%2),()=>e(0,0,4.7,9,garance,rose,.7)));
      });
      l(23,412,778,412,mur,1.2);
      tag(129,491,"Ailleurs en plan",ciel,16);
      for(let i=0;i<3;i++)groupe(295+i*123,500-13*i,-12,()=>{
        o(0,0,42,acier,or,2);o(0,0,35,bois,rose,1.4);
        for(let j=-3;j<=3;j++){
          const w=34*Math.sqrt(1-(j/4)**2);
          l(j*8.4,-w,j*8.4,w,or,2);l(-w,j*8.4,w,j*8.4,or,2);
        }
      });
      trace("M604 471l90 -12",or,2);fleche(694,459,-10);
    });
  ins(65,"cage","La montée du contrepoids","Coupe de liaison",
    "Les traductions associent le 065 et le 066 au vieux château. Rien ne prouve que les deux dédales communiquent de la manière dessinée.",
    "Même aplomb aux deux seuils. Les paliers et la gaine sont inventés. Le dessin ne fixe ni le nombre total de volées ni l’épaisseur de la dalle.",
    [["revers",90,475,"Depuis les galeries"],["cage",509,327,"Bloc aux trois gouttes"],["cage",240,366,"Volées droites"],["tour",387,150,"Gaine de montée"],["tour",508,85,"Sous la dalle"]],()=>{
      for(let i of [118,591])r(i,88,84,397,pierre,mur,2);
      r(202,77,389,411,ombre,mur,1.4);
      for(let j=0;j<4;j++){
        const y=432-j*80,x=j%2?375:231;
        groupe(x,y,0,()=>{
          for(let i=0;i<16;i++){
            const t=i*(j%2?-1:1)*9.6;
            r(t,-5*i,13,9,acier,or,1.4);
            if(!(i%4))l(t+6,-5*i,t+6,-5*i-23,pale,1.4);
          }
          l(6,-23,6+15*(j%2?-1:1)*9.6,-98,pale,2.1);
        });
        r(j%2?368:198,y,46,16,sol,pale,2);
      }
      r(202,112,139,10,sol,or,2);
      r(18,446,214,21,sol,or,2);l(207,430,207,451,or,2);
      trace("M35 427H198",or);fleche(194,427);
      for(let x of [461,560])for(let i=0;i<25;i++){
        e(x,81+i*10,i%2?3:5.7,8,vide,i%2?mur:or,2.4);
      }
      r(447,319,126,97,roc,encre,2.8,5);
      tr("M447 319l9 -15H561L573 319Z",pale,1.5,acier);gouttes(509,377,.86);
      r(26,42,265,54,pierre,pale,2);r(415,42,353,54,pierre,pale,2);
      tr("M291 42L312 15H391L415 42",vert,2);tr("M342 113V27",vert,4);fleche(342,26,-90,vert);
      tr("M202 445V500H590V445",mur,2);l(416,100,416,476,mur,1,"6 6");
      passage("autreplan:66:palier","Déboucher sur les toits du 066",()=>tag(618,49,"Vers le 066  ↑",vert,19,179));
      txt(396,541,"Aplomb commun   ·   1 260 m est   /   1 200 m sud",ciel,17);
    });

  ins(66,"palier","La sortie au-dessus des voûtes","Coupe et plan de la liaison",
    "Le château est commun au souvenir des deux étages. Le toit et la sortie unique de l’escalier sont une manière de distribuer les volumes.",
    "La coupe montre la face supérieure de la dalle. Le plan du bas replace la sortie par rapport à la rue du faîte. La distance verticale entre les cartes reste libre.",
    [["seuil",264,166,"Arrivée du 065"],["capuchon",464,135,"Treuil et capuchon"],["chateau",650,207,"Le vieux château"],["chateau",249,386,"Loggia haute","invention"],["plombs",95,418,"Vers les lucarnes"]],()=>{
      nuages(449,65,278,27,6);
      tr("M14 212H164V238H28M264 212H480V238H264",pale,2,pierre);
      tr("M28 211V85L253 23L474 85V210",encre,4);
      tr("M28 85H476M60 210V91L246 209L433 91V210M252 26V93",or,6);
      tr("M31 85L255 24L472 85",bois,13);tr("M31 79L255 18L472 79",or,3);
      for(let x of [133,164,304,432]){
        l(x,90,x,211,mur,6);l(x+2,91,x+2,211,bois,2);
      }
      tr("M343 245V125H415V245",or,2.4);o(379,125,33,bois,or,4);
      suite(10,i=>groupe(379,125,36*i,()=>l(0,7,0,31,or,2)));o(379,125,6,acier,encre,2);
      escal(181,159,61,97,9);trace("M212 294V143H280",vert);fleche(280,143,0,vert);
      tr("M477 244Q540 69 603 244Q691 20 780 244",pale,10);
      tr("M477 230Q540 55 603 230Q691 6 780 230",or,2.4);
      tr("M538 147Q581 232 690 107",encre,4);
      for(let x of [537,690])tr("M"+x+" 150v-61l-7 11 7-30 7 30-7-11",or,2,acier);
      l(30,320,771,320,mur,1);
      r(37,355,565,92,acier,mur,1.4);
      suite(9,i=>{l(68+63*i,356,68+63*i,446,pale,2.3);l(71+63*i,356,71+63*i,446,roc,1.3);});
      voie("M50 403H512V520",17,or,sol);
      trace("M512 525V403H53",vert);
      r(480,489,64,61,pierre,encre,1.8);r(488,496,48,46,ombre,or,1.8);
      escal(495,497,32,43,6);
      tag(310,510,"Sous le palier",pale,16);
      passage("autreplan:65:cage","Redescendre dans la cage du 065",()=>tag(652,526,"↓  Vers le 065",vert,19,179));
      nord(740,375);
    });
  ins(66,"rose","Le pont de la rose grenat","Élévation depuis le pont",
    "Le tome 2 n’attribue aucun vitrail au 066. L’axe du pont, la couleur du verre et les trois gouttes prolongent ici le dessin du seuil inférieur.",
    "La face du vitrail regarde le sud. Douze pétales, trois baies et deux contreforts encadrent la porte. La perspective est libre.",
    [["rose",574,131,"Couronne de verre"],["rose",296,303,"Trois gouttes"],["passerelle",436,500,"Lumière sur le pont"],["choeur",122,359,"Accès par les combles"],["chemin",678,362,"Coursive de cuivre"]],()=>{
      const grenat="#8a2440",bordeaux="#431f36";
      o(398,188,171,"#292538",vide,0);
      for(let j of [-1,1]){
        groupe(400,0,0,()=>{
          tr("M"+(j*180)+" 138Q"+(j*235)+" 261 "+(j*377)+" 178L"+(j*377)+" 205Q"+(j*257)+" 183 "+(j*180)+" 324Z",pale,2,pierre);
          tr("M"+(j*182)+" 111L"+(j*212)+" 357H"+(j*155)+"Z",encre,2,roc);
          for(let k=0;k<4;k++){
            const x=j*(225+47*k),a=165+17*k;
            tr("M"+x+" "+a+"v-36l-7 8 7-43 7 43-7-8",or,1.4,acier);
          }
        });
      }
      tr("M242 391V161Q242 69 400 14Q558 69 558 161V391Z",encre,3,pierre);
      o(400,164,116,ombre,or,3.8);o(400,164,108,bordeaux,rose,2);
      for(let i=0;i<12;i++)groupe(400,164,i*30,()=>{
        tr("M0 -26Q-37 -72 0 -105Q37 -72 0 -26Z",or,2,grenat);
        tr("M0 -39Q-15 -57 0 -84Q15 -57 0 -39Z",rose,1.6,"#d13a45");
        tr("M0 -27V-102M-14 -73Q0 -62 14 -73",or,1.5);
        o(0,-90,4,or,or,1.3);
      });
      o(400,164,29,grenat,or,3);
      suite(8,i=>groupe(400,164,45*i,()=>e(0,-14,5,11,or,rose,1.3)));
      o(400,164,8,encre,or,2);
      for(let x of [285,515])for(let i=0;i<3;i++)r(x-6-i*5,293+i*30,12+i*10,30,roc,mur,1.3);
      tr("M333 392V346Q336 303 400 284Q464 303 467 346V392Z",encre,2.3,bordeaux);
      gouttes(400,334,.84);
      tr("M369 394Q366 352 401 353Q434 353 431 394Z",or,2,ombre);
      tr("M315 392H485L743 552H57Z",encre,2,sol);
      tr("M354 393H450L528 552H288Z",rose,1.4,grenat);
      for(let i=1;i<6;i++)l(400-(47+12*i),393+4*i*i,400+(48+12*i),393+4*i*i,rose,1.6);
      for(let i of [-1,1]){
        l(400+i*85,372,400+i*367,491,encre,6);
        for(let k=0;k<=7;k++){
          const x=400+i*(87+38*k),y=372+16*k;
          l(x,y,x,y+21+6*k,mur,6);o(x,y,3.4,or,or,1);
        }
      }
    });
  ins(66,"lucarnes","Les rues sur les berceaux","Coupe et détail de toiture",
    "Le souvenir du vieux château ne précise pas les formes de sa toiture. Les voûtes, la rue en hauteur, le joint de cuivre et les volets sont inventés.",
    "Trois nefs en coupe et un extrait de rue en plan. Les 10 lucarnes longent le côté nord de la rue des plombs. Les parapets et les nervures protègent le passage.",
    [["chateau",162,142,"Voûtes du château","invention"],["entrelacs",298,248,"Palier intermédiaire"],["plombs",470,127,"Faîte habité"],["plombs",544,375,"Lucarnes au nord"],["ardoises",149,471,"Abat-vent du pignon"]],()=>{
      nuages(78,74,650,13,5);
      const nefs=[[139,147,111],[400,114,141],[657,157,102]];
      for(const [x,y,a] of nefs){
        groupe(x,y,0,()=>{
          tr("M-"+a+" 169V114A"+a+" 114 0 0 1 "+a+" 114V169",encre,3,acier);
          const b=a-14;
          tr("M-"+b+" 156V115A"+b+" 98 0 0 1 "+b+" 115V156",or,2,ombre);
          for(let i=1;i<16;i++){
            const c=cos(i*PI/16),s=sin(i*PI/16);
            l(a*c,114-114*s,(a-14)*c,115-98*s,pale,1.6);
          }
          r(-31,-10,62,11,pierre,or,1.7);
          for(let i of [-1,1]){l(i*31,-10,i*31,-32,pale,3);o(i*31,-33,3,or,or,1);}
        });
      }
      tr("M168 147Q224 228 369 114L369 134Q238 229 248 292",pale,5);
      tr("M431 114Q490 163 626 157L626 175Q522 170 539 280",pale,5);
      r(258,222,77,13,parquet,or,1.7);trace("M199 221H324",vert);
      r(30,329,740,211,acier,mur,1);
      for(let j=0;j<14;j++)l(30+j*55,330,30+j*55,539,roc,2);
      for(let i of [-1,1])for(let j=1;j<=5;j++){
        const x=460+48*i*j;
        toit(x-12,382,24,16,"#3e5b7f");baie(x,398,16);
      }
      voie("M184 422H748",22,pale,sol);l(190,431,744,431,or,3.5);
      for(let c of [1,-1])groupe(154,420+c*27,c*17,()=>{
        r(-15,-19,30,38,parquet,or,1.5);suite(6,j=>l(-14,-16+j*6,14,-16+j*6,or,1));
      });
      tag(465,491,"Rigole de cuivre",or);nord(741,363);
      txt(52,37,"Coupe de principe",pale,17,520,"start");
      txt(48,355,"Plan local",pale,16,520,"start");
    });

  ins(72,"terrasse","Ce que l’on voit depuis Ozmalt","Coupe topographique réelle du dessin",
    "Depuis le café en plein air, la tour s’aperçoit à peine au loin. Les sources ne donnent ni l’azimut ni la distance. La forêt d’Agarla est un autre repère.",
    "Coupe de la grille de projet du café vers l’est. Ligne du regard à 1,60 m, sommet testé à 95 m et hauteurs amplifiées. Les toits et les arbres ne sont pas calculés.",
    [["terrasse",119,273,"Terrasse du café"],["trouee",395,333,"Prés de la trouée"],["tour",728,143,"Haut du fût"]],(d,z)=>{
      const a=d.sites.find(p=>p.id==="terrasse"),b=d.sites.find(p=>p.id==="tour");
      const t=Array.from({length:401},(_,i)=>[a.x+(b.x-a.x)*i/400,a.y]);
      const {py,s}=profil(d,z,t,90,732,437,3.15);
      r(712,py(95),40,py(z(b.x,b.y))-py(95),sol,encre,2);
      r(79,py(z(a.x,a.y))-14,20,13,bois,or,1.5);
      l(119,273,91,py(z(a.x,a.y))-14,vert,1.8);
      trace("M90 "+py(z(a.x,a.y)+1.6)+"L732 "+py(95),or,3);
      nuages(467,158,310,-27,4);tag(406,237,"Ligne de visée",or);
      cote(90,506,732,506,round(s).toLocaleString("fr-FR")+" m");
      tag(402,57,"Ouest   →   Est",ciel);
    });
  ins(74,"talus","Le talus sous les arbres","Coupe du bord de piste",
    "Un petit relief borde le sentier. Les traductions donnent un retour sur le chemin d’environ 3 m plus bas. Le buisson est décrit par comparaison avec une personne.",
    "Je place le talus au nord de la piste. La coupe agrandit le ressaut local entre les points à 29 et 26 m de la grille du projet. Les troncs sont proposés.",
    [["sousbois",116,107,"Sous-bois dense"],["talus",319,260,"Poste du talus"],["piste",595,413,"Piste en contrebas"]],()=>{
      for(let x of [51,110,197,684,758])groupe(x,x<300?274:427,0,()=>{
        tr("M-16 0Q-31 -172 -14 -373H23Q7 -137 27 0Z",mur,2,bois);
        for(let i=0;i<3;i++)l(-11+i*13,-281,-10+i*12,-8,mur,1);
        for(let y of [65,110,169])l(4,-y,-63,-y-79,mur,6);
      });
      tr("M-1 264Q154 283 331 264L385 280L436 391L505 411H718L801 390V566H0Z",vert,3,pierre);
      tr("M0 257Q145 274 331 256L385 272L443 383L502 401L724 402L800 381",vert,9);
      tr("M493 412H723",or,17);
      for(let i=0;i<7;i++)arbre(297+12*i,210+21*sin(1.7*i),24,vert);
      foret(18,9,800,110,18,3,33);
      trace("M309 188L669 375",ciel);fleche(666,375,28,ciel);
      l(336,265,641,265,or,1,"7 7");cote(639,265,639,410,"≈ 3 m");
      tag(174,338,"29 m · replat",vert);tag(594,477,"26 m · piste",or);
      tag(194,519,"Nord",pale);tag(602,519,"Sud",pale);
    });
  ins(74,"salle","De la galerie à la salle bleue","Plan du niveau supérieur",
    "Un couloir bleu bordé de deux files de piliers mène à une porte à deux battants. Une seconde grande porte s’ouvre dans un coin de la salle rectangulaire.",
    "Je place la galerie et la montée dans l’axe de l’est et du nord-ouest du dessin. Les longueurs et le nombre de piliers sont proposés. Le repos est plus bas.",
    [["galerie",598,284,"Double file de piliers"],["salle",405,309,"Porte de fer"],["salle",223,298,"Salle rectangulaire"],["salle",91,128,"Sortie vers le 75ᵉ"]],()=>{
      r(37,121,370,353,sol,ciel,4);
      for(let j=0;j<7;j++)for(let i=0;i<6;i++)r(45+i*59,128+j*48,56,45,eau,mur,.9);
      for(let y of [162,428])for(let x of [67,366]){o(x,y,13,acier,ciel,2);o(x,y,6,ciel,ciel,1);}
      r(406,204,409,192,lac,ciel,4);
      for(let x=459;x<785;x+=60)for(const y of [239,362]){o(x,y,16,acier,ciel,2);o(x,y,10,roc,mur,1);}
      for(const y of [279,321])porte(406,y,42,-90);
      escal(61,14,72,109,14);porte(96,122,46,180);
      trace("M800 302H228Q101 302 101 168V23",or);fleche(101,23,-90);
      passage("saut:75:seuil","Monter au 075",()=>tag(276,72,"Vers le 75ᵉ",or));tag(571,168,"Mince nappe d’eau",ciel);
      tag(597,451,"Depuis la montée",vert);tag(221,516,"Sol de grandes dalles",ciel);
    });
  ins(75,"colisee","Le colisée de Collinia","Plan de la ville antique",
    "Le colisée se dresse devant le portail de transfert. La piste ocre et les gradins sont à ciel ouvert. Une galerie de service passe derrière les grilles.",
    "Je tourne les accès vers l’ouest et l’est. Le portail est au sud de l’anneau. La largeur et le tracé des canaux relèvent du dessin. La tour est ailleurs.",
    [["portail",267,453,"Place du portail"],["colisee",267,88,"Gradins en plein air"],["piste",267,215,"Piste ocre"],["galerie",108,215,"Galerie grillée"],["canaux",698,321,"Canaux de la ville"]],d=>{
      r(0,0,800,566,sol,mur,1);eauVive("M698 0V566",58);
      eauVive("M0 22H800",58);
      quartier(d,-410,0,267,453,1.45,385,312);
      tr("M0 453H800",pale,14);tr("M267 453V331",or,9);
      for(let cote of [-1,1]){
        const x=267+cote*86;
        l(x,379,x,432,mur,9);
        suite(5,i=>o(x,380+i*13,4.2,encre,or,1.2));
      }
      o(267,453,66.7,sol,encre,3);o(267,453,27,roc,or,1.7);o(267,453,22,lac,ciel,2);
      e(267,215,180,142,roc,encre,4);
      for(let i=0;i<12;i++)e(267,215,173-i*6,135-i*5,vide,i%2?or:encre,1.5);
      suite(32,i=>{const a=i*TAU/32;l(267+109*cos(a),215+80*sin(a),267+173*cos(a),215+135*sin(a),mur,2.2);});
      for(let x of [79,374]){
        r(x,203,81,24,sol,or,1.8);
        for(let j=0;j<6;j++)l(x+31+3*j,203,x+31+3*j,227,or,1.1);
      }
      e(267,215,109,80,bois,or,4);e(267,215,100,74,vide,"#e3bf88",1);
      trace("M75 215H158M455 215H374",ciel);
      l(267,145,267,287,or,1,"5 5");
      r(480,339,160,63,fond,mur,1.4,4);
      l(497,360,569.5,360,encre,3);for(let x of [497,569.5])l(x,355,x,365,encre,1.3);
      txt(560,389,"50 m",encre,17,600);
      r(725,58,66,85,fond,mur,1.4,4);nord(758,88);
      tag(270,547,"Portail au sud",or,16);
    });
  ins(75,"dome","Au sommet de la tour d’obsidienne","Plan et coupe du dôme",
    "Le roman compare la largeur de la salle à celle de la piste en ville. L’animé montre un sol porté, des supports évasés, des marches et un motif au sommet.",
    "Je dessine cinq petites dalles sans liaison visible. Leur nombre, leurs hauteurs et le profil du pied restent libres. La porte haute ne situe pas le 076.",
    [["colonnes",115,180,"Grande galerie"],["dome",329,180,"Double porte"],["dome",465,174,"Plateforme centrale"],["volee",588,177,"Escalier axial"],["tour",585,400,"Paroi à bandes"],["dome",537,80,"Petite dalle"],["dome",427,386,"Motif de voûte"]],()=>{
      r(0,97,360,166,ombre,mur,2);o(463,179,149,ombre,encre,4);o(463,179,142,vide,mur,1.2);
      for(let x of [37,98,159,220,281])for(let y of [126,234]){
        o(x,y,19,acier,mur,2.5);o(x,y,13,ombre,encre,1);o(x+24,y,5,or,or,1.3);
      }
      r(318,157,63,42,sol,encre,1.6);
      o(463,179,99,roc,encre,2.2);o(463,179,95,vide,mur,1);
      for(const [x,y,a] of [[387,83,17],[459,54,12],[537,80,16],[408,287,17],[537,276,15]]){
        o(x,y,a,acier,ciel,2);o(x,y,a-5,vide,mur,1);
      }
      for(let y of [157,198])porte(321,y,41,90);
      groupe(560,199,-90,()=>escal(0,0,40,47,10));
      trace("M0 180H552",or);fleche(551,180);
      tag(690,182,"En plan",ciel);l(25,345,777,345,mur,1,"7 6");
      tr("M227 521Q253 358 465 362Q677 358 702 521",encre,3,acier);
      for(const signe of [-1,1]){
        for(let i=0;i<3;i++){
          const x=465+signe*(86+i*59),dx=signe*(14+i*18);
          tr("M"+x+" 518Q"+(x-dx)+" 414 "+(465+signe*(24+i*24))+" "+(367+i*2)+"Q"+x+" 415 "+(x+signe*20)+" 518Z",bois,1,"#67494c");
        }
      }
      e(465,368,21,5,pale,ciel,1.2);
      tr("M335 471Q399 483 407 546H523Q531 483 595 471Z",mur,2,roc);
      for(let j=0;j<6;j++)l(374+j*7,488+j*10,556-j*7,488+j*10,mur,.8);
      r(335,463,260,8,acier,encre,1.5);
      l(235,463,335,463,or,2);
      tr("M595 463h11v-7h11v-7h11v-7h11v-7h11v-7h11",or,3);
      tr("M644 428V407q8 -11 17 0V428Z",mur,1.4,ombre);l(652,405,652,428,mur,1);
      for(const [x,y] of [[291,425],[317,505],[633,500]]){
        tr("M"+(x-22)+" "+y+"q18 5 19 43h6q1 -38 19 -43Z",mur,1.4,roc);
        e(x,y,22,4,ciel,encre,1);
      }
      tag(109,412,"En coupe",ciel);tag(110,486,"Hauteurs libres",pale);
    });
  ins(100,"sommet","Le palais et la dernière couronne","Plan et élévation",
    "Le survol japonais donne le vert et la coupure sombre. À 19 min 10 dans AJ14, la flèche et l’aile dominent le cylindre. Les grandes arcades occupent le bas.",
    "Le plan reprend les deux ponts et les chemins du disque. Je restitue les deux registres avant la rupture. Leur hauteur, les jardins et les passages sont proposés.",
    [["couronne",117,375,"Couronne de jardins"],["rupture",270,331,"Coupure sombre"],
     ["terrasse",179,312,"Terre-plein"],["passage",212,352,"Pont du sud"],
     ["rosier",122,174,"Clos des roses"],["haies",334,212,"Jardin des courbes"],
     ["parterre",301,388,"Carrés de l’orangerie"],["sommet",557,180,"Tour et flèche"],
     ["aile",700,328,"Aile à pignons"],["aiguilles",714,236,"Proportion des pointes"],
     ["arcades",636,452,"Deux registres"]],d=>{
      const x=212,y=273,u=202/d.rayon;
      const blanc="#f9edcb",vin="#823143",rouge="#ac493c",brun="#512a39",metal="#c2825d";
      const plan=(pts,close=false)=>pts.map(([a,b],i)=>(i?"L":"M")+dec(x+a*u)+" "+dec(y+b*u)).join("")+(close?"Z":"");
      function enceinte(q){
        const a=320+q,b=169+(Math.SQRT2-1)*q;
        return plan([[-a,-b],[-b,-a],[b,-a],[a,-b],[a,b],[b,a],[-b,a],[-a,b]],true);
      }
      o(x,y,202,jardin,encre,2.4);
      tr(enceinte(138),mur,1,ombre);tr(enceinte(13),or,1.3,sol);
      o(x,y,198*u,pierre,blanc,2.2);
      for(const v of d.voies)if(v.mode!=="combiné")
        tr(plan(v.trace),encre,Math.max(1.15,v.largeur*u));
      for(const [type,largeur,pts] of d.formes){
        if(type==="parterre")tr(plan(pts,true),or,.9,rose);
        if(type==="passerelle"||type==="rempart"){
          tr(plan(pts),or,Math.max(4,largeur*u));
          tr(plan(pts),type==="rempart"?vin:bois,2);
        }
        if(type==="haie")tr(plan(pts),vert,1.8);
      }
      for(const p of d.sites){
        const a=x+p.x*u,b=y+p.y*u;
        if(p.dessin==="kiosque")toit(a-5,b-4,10,8,vin);
        if(p.dessin==="roses"||p.id==="haies")o(a,b,p.rayon*u,pres,vert,2.4);
      }
      suite(4,i=>{
        const rayon=20-3.85*i;
        const pts=Array.from({length:8},(_,j)=>[cos(TAU*j/8+PI/8)*rayon/u,-51+sin(TAU*j/8+PI/8)*rayon/u]);
        tr(plan(pts,true),rose,1.3,i%2?rouge:vin);
      });
      toit(x+19,y-11,9,24,vin);
      for(const sig of [-1,1])o(x+23.5,y+sig*11,3.8,rouge,or,1);
      r(x+3,y+16,11,6,eau,ciel,1);
      nord(378,31);l(425,22,425,544,mur,1,"5 6");
      txt(212,40,"Le plateau entier",vert,20,600,"middle",true);
      const lg=500*u;
      l(36,516,36+lg,516,ciel,2);
      for(const taux of [0,.5,1])l(36+lg*taux,509,36+lg*taux,523,ciel,2);
      txt(36+lg/2,544,"500 m",ciel,16,600);
      txt(391,522,"Ø 2,08 km",encre,17,600,"end");
      txt(391,545,"diamètre du dessin",pale,15,450,"end");

      // Le profil est redessiné sur les retraits visibles dans AJ14. Les
      // ouvertures et les proportions fines restent des choix d'architecture.
      nuages(451,109,91,-8,3);nuages(660,119,108,14,4);
      nuages(737,248,53,-6,3);nuages(442,228,78,-16,3);
      const fut=(cx,bas,haut,rayon,nb)=>{
        const h=bas-haut;
        groupe(cx,haut,0,()=>{
          r(-rayon,0,rayon*2,h,vin,rose,1.7);
          for(let j=0;j<nb;j++){
            const l0=-rayon*cos(PI*j/nb),l1=-rayon*cos(PI*(j+1)/nb);
            r(l0,2,l1-l0,h-4,j<nb*.44?rouge:j<nb*.67?vin:brun,metal,.88);
            if(l1-l0>=7){
              const centre=(l0+l1)*.5;
              r(centre-1.42,8,2.84,h-17,ombre,or,.7,1.4);
              l(centre,h-14,centre,h-10,blanc,1.2);
            }
          }
          tr("M"+(-rayon-4)+" 1l4 -6h"+(rayon*2)+"l4 6Z",or,1.6,vin);
          l(-rayon-2,h,rayon+2,h,or,2);
          l(-rayon,h-5,rayon,h-5,metal,1.7);
        });
      };
      tr("M565 132L574 26L584 132Z",or,2,vin);l(574,119,574,22,blanc,1.2);
      fut(574,146,101,12,4);o(574,83,4,or,blanc,1.2);
      for(const [y0,y1,r0,k] of [[201,142,24,6],[272,198,45,9],[378,269,69,13]])fut(574,y0,y1,r0,k);
      for(let j=0;j<4;j++)groupe(530+j*30,350,0,()=>{
        tr("M-12 24V-3L0 -18L12 -3V24Z",or,1.1,vin);
        r(-3,-6,6,23,ombre,metal,1);
      });
      r(660,305,91,73,vin,or,1.2);
      for(let i=0;i<7;i++)r(667+12*i,313,4,53,ombre,metal,.8,1.4);
      tr("M644 303L678 275H732L754 303Z",or,2,rouge);
      for(const [xx,yy] of [[675,221],[743,206]]){
        groupe(xx,yy,0,()=>{
          r(-13,10,26,364-yy,vin,or,1.2);r(3,10,10,364-yy,brun,metal,1);
          tr("M-16 9L-6 -19L14 -23L16 9Z",or,1.5,rouge);l(-5,-19,3,8,or,1);
          for(let i of [-8,-2,7])r(i,19,3,43,ombre,metal,.7);
          l(-14,69,14,69,or,1.6);
        });
      }
      for(let j=0;j<3;j++)groupe(657+j*32,337,0,()=>{
        tr("M-16 36V-7L0 -27L16 -7V36Z",or,1.4,vin);
        tr("M-18 -6L0 -30L18 -6",rose,2.7);r(-4,-6,8,32,ombre,metal,1,3);
      });
      r(461,371,318,129,roc,encre,2);
      for(let j=0;j<13;j++){
        const a=620-159*cos(j*PI/13),b=620-159*cos((j+1)*PI/13),w=b-a;
        r(a,374,w,121,j<6?"#765657":j<9?"#624950":"#4e4048",metal,1);
        for(let i=1;i<=3;i++)l(a+w*i/4,381,a+w*i/4,412,i===2?or:metal,i===2?1.2:.81);
        const u=(b-a)*.32;
        groupe((a+b)*.5,486,0,()=>{
          tr("M"+(-u)+" 0V-38a"+u+" 13 0 0 1 "+(2*u)+" 0V0Z",metal,1.2,ombre);
          l(-u+1,-28,-u+1,-2,or,1);
        });
      }
      for(const y of [373,421,488,498])r(457,y-2,326,4,bois,or,1);
      l(450,504,790,504,or,2);
      txt(620,535,"Élévation sans échelle",or,19,540,"middle",true);
    });
  const ajouter=typeof module!=="undefined"?require("./inventions.js"):window.Esquisses;
  ajouter({ins,r,o,e,l,tr,tag,txt,groupe,suite,tour,toit,voie,eauVive,arbre,foret,escal,spirale,table,lit,baie,porte,
    cote,trace,fleche,nord,nuages,fleurs,gouttes,PI,TAU,sin,cos,min,max,round,dec,add,fond,encre,vert,ciel,or,rose,mauve,pale,
    mur,ombre,eau,roc,bois,pres,acier,sol,jardin,lac,pierre,parquet,vide});
  return {rep,svg};
})();
if(typeof module!=="undefined")module.exports=Planches;

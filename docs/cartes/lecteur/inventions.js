"use strict";
/* Plans et coupes des inventions. Unités du cadre de dessin, 800 × 566.
   Une cote décrit la proposition locale, jamais une mesure empruntée à une œuvre. */
function esquisses({ins,r,o,e,l,tr,tag,txt,groupe,suite,tour,toit,voie,eauVive,arbre,foret,escal,spirale,table,lit,baie,porte,
    cote,trace,fleche,nord,nuages,fleurs,gouttes,PI,TAU,sin,cos,min,max,round,dec,add,fond,encre,vert,ciel,or,rose,mauve,pale,
    mur,ombre,eau,roc,bois,pres,acier,sol,jardin,lac,pierre,parquet,vide}){
  function coupe(n,id,titre,appui,choix,points,fn,type="Coupe de principe"){
    ins(n,id,titre,type,appui,choix,points.map(([lieu,x,y,nom])=>[lieu,x,y,nom,"invention"]),fn);
  }
  function roue(x,y,a,k=12,c=or,f=bois){
    o(x,y,a,fond,c,2);o(x,y,a-7,vide,c);
    suite(k,i=>groupe(x,y,i*360/k,()=>{
      l(0,0,0,-a+5,c,2.4);r(-5,-a-6,10,13,f,c,1);
    }));
    o(x,y,a*.18,f,c,2);o(x,y,3,c,c);
  }
  function arcade(x,y,w,h,ep=12,c=or,f=pierre){
    groupe(x,y,0,()=>{
      const u=w/2,v=u-ep,t=h-u;
      tr(`M0 0V-${t}a${u} ${u} 0 0 1 ${w} 0V0h-${ep}V-${t}a${v} ${v} 0 0 0 -${2*v} 0V0Z`,c,2,f);
      suite(9,i=>groupe(u,-t,i*18+18,()=>l(-u,0,-v,0,c,1)));
      l(0,-t,ep,-t,c,1.5);l(w-ep,-t,w,-t,c,1.5);
    });
  }
  function rambarde(x,y,w,n=10,h=30){
    l(x,y-h,x+w,y-h,or,3);l(x,y,x+w,y,or,4);
    suite(n+1,i=>l(x+w*i/n,y-h-3,x+w*i/n,y,or,2.4));
  }
  function toitVue(x,y,w,h,c=bois){
    tr(`M${x} ${y}l${w/2} -${h} ${w/2} ${h}Z`,or,2,c);
    l(x+w*.12,y,x+w*.5,y-h,or,1);l(x+w*.88,y,x+w*.5,y-h,or,1);
  }
  function support(x,y,h=60,w=16){
    r(x-w/2,y,w,h,parquet,or,1.5);r(x-w,y,w*2,7,bois,or,1.5);
  }
  function cime(x,y,h=75,c=vert){
    l(x,y,x,y-h,bois,6);
    for(let i=0;i<3;i++)groupe(x,y-h+i*h*.2,0,()=>{
      let a=h*(.12+i*.046);tr(`M0 0L${-a} ${h*.36}Q0 ${h*.41} ${a} ${h*.36}Z`,c,1.5,pres);
    });
  }
  function soleil(x,y,a,c=or){
    o(x,y,a,c,c);suite(14,i=>groupe(x,y,360*i/14,()=>l(0,a+7,0,a+17,c,2)));
  }
  function reflet(x,y,w,n=4,c=ciel){
    suite(n,j=>{let u=x+6*sin(3*j+1);l(u-w*.5+j*3,y+j*8,u+w*.5-j*3,y+j*8,c,1.2);});
  }
  function pilier(x,y,h,w=30,c=or){
    r(x-w/2,y-h,w,h,pierre,c);for(const v of [y-12,y-h])r(x-w*.77,v,w*1.54,12,acier,c);
  }
  function cielDeFond(points){
    tr(points+" V566 H0Z",mur,1.7,acier);
  }
  function aile(x,y,a=1){
    groupe(x,y,0,()=>tr(`M${-21*a} -${8*a}Q${-5*a} -${12*a} 0 0Q${4*a} -${16*a} ${19*a} -${16*a}`,pale,1.6));
  }
  coupe(12,"vanne","La vis entre deux eaux",
    "Les marais de Nacre sont une invention. L’écart entre les eaux de deux œillets commande la coupe du passage.",
    "Une vis ouvre le pertuis sous les pieds. La promenade longe la crémaillère, en retrait de la barre de manœuvre.",
    [["vannes",102,320,"Bassin amont"],["vannes",313,189,"Poignée tournante"],["vannes",397,362,"Vantail de chêne"],["vannes",656,192,"Sentier sec"]],()=>{
      soleil(156,105,24);nuages(22,136,260,-10,4);
      r(-2,336,390,128,"#a25666",rose);r(405,390,400,74,"#637c7c",ciel);
      reflet(184,351,150,6,rose);reflet(627,400,113,4);
      r(-1,464,802,110,pierre,mur);
      for(const x of [37,212,537,727]){
        support(x,230,234,20);l(x,316,x+(x<400?68:-68),241,or,4);
      }
      r(0,218,800,19,parquet,or);rambarde(0,218,257,6,43);rambarde(521,218,279,7,43);
      for(const x of [296,478])support(x,85,134);
      r(275,67,225,19,bois,or);r(379,50,16,287,bois,or);
      suite(23,i=>l(375,98+10*i,399,91+10*i,encre,2));
      r(309,120,156,9,bois,or);r(368,303,38,119,parquet,or);r(358,321,58,14,bois,or);
      tr("M241 395Q324 450 426 441T568 425",ciel,3,vide,"8 6");fleche(565,425,-11,ciel);
      cote(480,336,480,390,"0,4 m");tag(403,513,"Pertuis sous le platelage",or);
    });
  coupe(13,"oeil","Le troisième bord du triangle",
    "Trois vides guident le regard dans la lande. La brèche du milieu sert d’amer à pied, à défaut de balise.",
    "L’éclat couché à droite laisse un col sec. Depuis ce col, le bord de l’aiguille découpe la pointe de la tour.",
    [["arc",129,310,"Éperon du nord"],["pointe",280,438,"Ligne de visée"],["tour",466,295,"Dernier œil"],["arc",663,419,"Éclat détaché"]],()=>{
      nuages(298,197,362,0,6);soleil(614,113,26);aile(349,156,.7);aile(303,160,.52);
      cielDeFond("M0 320L100 300 299 407 507 359 626 389 810 257");
      tr("M415 382L421 316L435 281L451 316L456 380Z",pale,2,sol);l(435,285,435,249,pale,2);
      tr("M2 472L116 315 264 178 395 106 676 54 593 166 564 302 551 350 502 424 507 327 529 219 549 128 422 212 314 305 221 458Z",or,3,pierre);
      tr("M21 464L219 308 392 164 653 65M539 210L584 164M367 225L316 224M471 127L508 147",mur,2);
      tr("M527 464L562 385 610 350 738 437 775 475Z",or,2,pierre);
      tr("M0 472Q375 413 809 467V569H0Z",vert,2,jardin);
      tr("M129 572Q144 487 295 458L427 372",or,8);
      trace("M219 504L435 276",ciel);tag(197,75,"Paroi vue du col",encre);
    },"Élévation et visée");
  coupe(14,"suspente","Rendre les aubes à la rivière",
    "Une rue franchit la gorge sur une rangée de roues. Sur la rive basse, le moulin des pages reçoit la pâte à papier.",
    "La roue pend entre deux arches et peut être remontée. Les tirants laissent un passage couvert et un chemin de service.",
    [["roues",124,128,"Galerie couverte"],["roues",271,239,"Poutre de levage"],["roues",400,354,"Essieu mobile"],["roues",604,476,"Veine d’eau libre"]],()=>{
      r(0,441,800,125,lac,ciel);
      tr("M0 181L116 222 157 420 133 564H0ZM800 154L695 221 685 335 612 566H805Z",mur,2,pierre);
      for(const x of [98,502])arcade(x,419,200,215,25);
      for(const x of [137,670])cime(x,202,130);
      r(0,180,800,26,parquet,or);
      for(let x=28;x<800;x+=80){support(x,85,95,12);l(x,129,x+40,89,or,3);}
      tr("M-7 89L80 52H752L812 89Z",or,2,bois);rambarde(0,179,800,28,30);
      for(let j=0;j<2;j++){
        const s=j===0?1:-1,x=400-s*112;
        l(x,211,400,360,bois,19);l(x,211,400,360,or,3);
        o(x,209,11,bois,or,2);l(400+40*s,206,400+40*s,357,encre,2);
      }
      roue(400,354,111,20);reflet(395,485,187,6);fleche(568,504,0,ciel);
      tag(394,27,"Étendoir de la galerie",or);
    });
  coupe(15,"oculus","L’ovale de midi",
    "La lumière du haut du plateau est une convention visuelle. Le cadran est conçu pour la lumière proposée à Solance.",
    "Un oculus découpe une tache claire qui rejoint la latte d’incrustation. Une seconde entrée met la ville dans l’axe.",
    [["midi",357,67,"Bague de l’oculus"],["midi",270,220,"Faisceau oblique"],["midi",192,398,"Seuil sur la place"],["midi",618,462,"Laiton au sol"]],()=>{
      tr("M103 220Q124 96 365 52L365 71Q161 112 139 220ZM697 220Q676 96 435 52L435 71Q639 112 661 220Z",or,2,pierre);
      r(359,46,12,30,bois,or);r(429,46,12,30,bois,or);
      for(const i of [118,255,400,545,682])pilier(i,420,203,32);
      for(const i of [134,271,416,561])arcade(i,418,105,170,11,mur,sol);
      r(76,208,647,19,bois,or);r(0,419,800,83,sol,mur);
      tr("M371 51L147 424L262 424L429 51Z",or,.6,"#ffdb8540");
      tr("M123 424L672 449 649 454 110 428Z",or,1,or);
      e(209,424,63,12,encre,or);tag(170,170,"Midi",or);
      cote(299,521,682,521,"12 m de dallage");
    });
  coupe(16,"vasques","La promenade des eaux tièdes",
    "Les bains du jeu dérivé inspirent l’air humide. Les bassins suspendus de Caldrine et leur alimentation sont imaginés.",
    "L’eau descend de lèvre en lèvre. Les marches sèches restent séparées du dépôt calcaire pour ne pas disparaître sous la croûte.",
    [["gradins",89,109,"Arrivée chaude"],["gradins",252,259,"Lèvre naturelle"],["gradins",491,280,"Reposoir sec"],["gradins",709,474,"Trop-plein"]],()=>{
      cime(50,161,139);cime(119,168,113);cime(744,443,219);cime(668,455,162);
      for(let j=0;j<4;j++)groupe(j*202,j*92,0,()=>{
        tr("M-12 198Q87 277 154 199L183 146 202 209V567H-12Z",encre,2,pierre);
        tr("M-12 157H172Q140 275-12 205Z",ciel,2,lac);
        tr("M124 209Q155 194 173 156Q204 162 215 248",ciel,5);
        reflet(85,177,70);nuages(39,93,92,-34,5);
      });
      suite(3,i=>groupe(133+i*202,113+i*92,0,()=>{
        support(46,8,66,9);r(0,0,100,10,parquet,or);rambarde(0,0,102,4,25);
        tr("M101 -25L204 69M101 0L204 94",or,3);
        suite(6,j=>l(102+j*17,j*15.3,119+j*17,j*15.3,or,3));
      }));
      tag(401,39,"Chemin à flanc de pente",or);
    });
  coupe(17,"aubier","Marcher dans le tronc",
    "Les grands arbres d’une autre version suggèrent la futaie. L’hypothèse du passage creux donne un belvédère au ras de l’écorce.",
    "Une terrasse de planches relie deux collets de racines. Depuis le milieu du trajet, trois baies différentes donnent sur le ravin.",
    [["grume",148,203,"Racine d’appui"],["grume",338,206,"Œil sur la gorge"],["grume",483,274,"Plancher léger"],["grume",642,215,"Sortie vers la tour"]],()=>{
      nuages(220,419,385,29);nuages(256,458,263,-29);
      tr("M0 278L150 273 195 348 254 562H0ZM800 248L625 251 589 321 546 565H800Z",vert,2,pierre);
      suite(4,i=>{cime(51+i*35,290,184+68*sin(i*3));cime(670+34*i,255,140+61*sin(i*5));});
      tr("M55 158Q180 102 264 149L351 101 326 172Q497 173 743 114L721 281Q381 331 52 305Z",or,3,parquet);
      tr("M56 202Q363 248 730 165L725 244Q403 297 56 270Z",or,2,fond);
      for(const [x,y,a] of [[244,239,14],[338,236,22],[466,229,26],[561,218,14]])e(x,y,a,a*.77,acier,vert);
      tr("M17 271H332L745 241H798",or,5);trace("M17 254H332L745 224H798",vert);
      tr("M122 295L211 395M648 272L566 382",or,4);
      tag(424,52,"Départ sous la ramure",vert);cote(273,370,547,370,"17 m sans ancrage");
    },"Coupe longitudinale");
  coupe(18,"porches","Un talus, trois issues",
    "Des enceintes proposées par Team Offline, je garde l’idée de routes qui s’enroulent. Les trois portes sont une invention.",
    "Le passage du milieu accepte un chariot haut. Le chemin de traverse et la voie des bêtes de somme se séparent à l’entrée.",
    [["trois",118,337,"Porte du talus"],["trois",404,281,"Voie charretière"],["trois",678,356,"Passage des fardeaux"],["trois",492,120,"Chemin des lanternes"]],()=>{
      tr("M-2 230Q78 83 263 121Q441 76 626 136Q763 160 803 215V441H-2Z",vert,3,jardin);
      tr("M0 254Q212 120 415 144T801 216V440H0Z",mur,2,pierre);
      r(0,435,800,151,sol,mur);
      for(const [x,w,h] of [[39,163,202],[259,282,260],[596,172,184]]){
        const a=x+w/2;
        r(x+14,437-h+w/2-2,w-28,h-w/2,fond,fond);o(a,437-h+w/2,w/2-17,fond,acier);
        arcade(x,436,w,h,24,or,sol);l(a,442,a,557,or,2,"14 12");fleche(a,470,-90);
      }
      suite(7,i=>{l(190+i*63,124,190+i*63,72,or,3);o(190+i*63,69,7,or,bois);});
      cote(302,212,302,435,"5 m");
      roue(387,404,30);roue(450,404,30);r(364,358,112,32,parquet,or);rambarde(359,358,124,5,30);
      tag(387,33,"La ligne de crête",or);
    },"Élévation");
  coupe(21,"goutte","Le filet qui fait boire la ville",
    "La forêt tropicale de 鈴神 (F091) donne le climat. La gorge tire parti des deux escaliers voisins au sud du disque.",
    "Deux mâts tendent la soie au-dessus du gouffre. Le chemin de visite rejoint le bassin de tête à l’abri du filin le plus bas.",
    [["voiles",190,111,"Mât sur la lèvre"],["voiles",396,185,"Mailles de soie"],["voiles",546,353,"Ourlet collecteur"],["voiles",712,436,"Bambou de fuite"]],()=>{
      nuages(-20,110,356,38,8);nuages(435,48,380,-42,6);
      tr("M0 257L185 272 254 456 285 566H0ZM811 286L624 303 551 563H813Z",vert,2,pierre);
      for(const x of [126,680]){cime(x-51,324,169);support(x,49,275,14);o(x,46,8,or,bois);}
      tr("M126 54Q362 178 680 54L682 262Q372 454 126 237Z",ciel,2,"#8acfe24d");
      suite(14,i=>tr(`M126 ${66+i*13}Q363 ${194+18.3*i} 680 ${69+i*14}`,ciel,1));
      suite(18,i=>{let t=i/17,x=126+554*t;
        tr(`M${x} ${54+248*t*(1-t)}q-51 136 0 ${183+25*t+159*t*(1-t)}`,encre,1);
      });
      tr("M124 237Q365 454 681 262",vert,7);voie("M405 350L821 442",12,vert,pres);
      l(130,318,657,384,or,4);l(130,296,657,362,or,2);suite(18,i=>l(130+31*i,296+3.89*i,130+31*i,318+3.89*i,or,1.3));
      suite(9,i=>reflet(352+i*8,385+17*i,50-i*3,2));tag(405,42,"Face au vent humide",ciel);
    },"Élévation");
  coupe(23,"dragon","Une seule flamme remonte la colline",
    "Une plaine et deux localités sont suggérées par le jeu. Le métier est inspiré du quartier artisanal de ジャック@SAO (F107).",
    "Les chambres communiquent de la plus chaude à la plus haute. Les piétons longent le mur froid. Le foyer s’ouvre vers Motte.",
    [["feu",99,395,"Bouche du foyer"],["feu",292,338,"Pile de bols"],["feu",454,201,"Carneau haut"],["feu",699,92,"Tirage final"]],()=>{
      tr("M0 462L143 441L715 177H812V575H0Z",mur,2,pierre);
      for(let j=0;j<4;j++)groupe(79+j*150,451-j*69,0,()=>{
        arcade(0,0,155,147,19,or,sol);r(0,0,150,15,pierre,or);
        for(let i=0;i<3;i++)suite(3,k=>groupe(45+i*34,-4-k*17,0,()=>tr("M-15 -16Q0 14 15 -16Z",or,1.4,j===0?"#ae6437":j===3?"#4479a5":bois)));
        tr("M-6 -38Q38 -175 109 -98T170 -129",rose,3,vide,"8 5");fleche(167,-129,-66,rose);
        l(120,35,162,35,or,4);
      });
      tr("M25 450Q55 395 58 436L85 382Q93 437 74 450Z",or,2,rose);
      r(676,68,33,152,sol,or);r(667,58,51,13,pierre,or);
      tr("M45 514L223 475 704 257",or,4,vide,"9 8");tag(477,464,"Chemin contre le mur froid",or);
      nuages(476,35,207,18,4);
    },"Coupe longitudinale");
  coupe(24,"anche","Un souffle dans les roseaux",
    "Les rives lacustres d’autres mondes inspirent le milieu. Le dessin de la chaussée et les deux niveaux d’eau sont inventés.",
    "Trois longueurs de tige donnent trois registres. Le passage sec reste en haut, au-dessus d’une ouverture de service pour les barques.",
    [["chant",172,198,"Anches hautes"],["chant",342,291,"Clé de la voûte"],["chant",513,396,"Gabarit navigable"],["chant",649,313,"Bec sous le vent"]],()=>{
      r(-2,427,805,140,lac,ciel);
      tr("M0 304H204V506H0ZM799 304H596V506H799Z",or,2,pierre);
      arcade(174,508,452,246,39,mur,pierre);
      tr("M0 238H802V301H525Q391 228 269 301H0Z",mur,2,sol);
      rambarde(0,236,800,22,46);
      for(let i=0;i<9;i++){
        const x=124+i*64,y=53+29*(i%3)+i*4;
        r(x,y,11,237-y,bois,vert,1.5);l(x-4,y,x+14,y+3,vert,3);l(x,y+21,x+11,y+21,vert,2);
        tr(`M${x-12} ${y-15}q15 -20 36 -8`,ciel,1.5);fleche(x+23,y-23,31,ciel);
      }
      tr("M269 397Q403 422 526 397L492 432H320Z",or,2,bois);l(391,432,461,354,or,4);
      reflet(397,453,183,6);tag(405,531,"Une seule arche par passe",ciel);
    });
  coupe(26,"maree","Les balises du lacet",
    "Le passage à marée basse vient d’une piste sur Integral Factor. Ici l’estran est inventé et l’îlot ne porte aucun accès obligatoire.",
    "Le sentier de visite suit le dos du banc. Au-dessus du trait pointillé, attendre au refuge. La route haute garde l’accès à la tour.",
    [["phare",94,158,"Terrasse du refuge"],["fossile",186,295,"Mares du fossile"],["gue",388,442,"Dépression basse"],["sable",653,305,"Dernière balise"]],()=>{
      r(-4,441,810,127,lac,ciel);
      tr("M-4 231L119 224 167 327 238 369Q411 479 611 365L727 225 804 201V566H0Z",or,2,pierre);
      tr("M145 277H696L611 365Q411 479 238 369L167 327Z",ciel,1,"#63b5cf66");
      l(0,276,804,276,ciel,3,"10 5");tag(424,189,"Pleine mer",ciel);
      r(41,148,74,78,sol,or);toitVue(28,148,101,41);rambarde(0,226,126,6,20);
      for(const [x,y] of [[214,360],[300,404],[386,421],[474,411],[574,383],[654,315]]){
        l(x,y,x,250,bois,7);l(x,277,x,254,encre,5);
        tr(`M${x} 256v-24l31 10Z`,rose,1,rose);
      }
      tag(416,499,"Sentier découvert à basse mer",or);soleil(587,80,29);
    },"Coupe de marée");
  coupe(29,"voliere","L’aile au repos",
    "L’intervalle entre les îles de MotherDema (F092) inspire une vue sur le vide. L’atelier et le planeur sont entièrement inventés.",
    "Une coursive permet de voir le collage des nervures sans traverser l’aire de travail. Un grand vantail ouvre la halle sur le pré.",
    [["nervure",95,213,"Galerie haute"],["nervure",240,341,"Nervures libres"],["nervure",562,318,"Peau tendue"],["nervure",394,469,"Sortie vers le pré"]],()=>{
      r(51,62,698,428,sol,or,3);r(82,91,634,365,parquet,mur,2);
      for(const x of [98,696])r(x-16,86,32,388,bois,or);
      r(154,116,494,300,fond,or,2,6);r(143,55,518,12,bois,or);
      suite(10,i=>{l(160+i*54,106,160+i*54,88,or,4);l(160+i*54,432,160+i*54,452,or,4);});
      for(let j of [-1,1])groupe(400,237,0,()=>{
        let a=225*j;
        tr(`M0 -43Q${a*.71} -51 ${a} 49Q${a*.55} 22 0 125Z`,or,2,j<0?fond:eau);
        for(let i=1;i<12;i++){
          let t=i/12,y=-43+92*t*t,b=125-164*t+88*t*t;l(a*t,y,a*t,b,or,2);
        }
      });
      r(390,143,20,252,parquet,or,2,10);porte(400,489,299);trace("M92 443V76H700V247",vert);
      cote(180,32,620,32,"14 m d’envergure");tag(403,529,"Auvent ouvrant sur toute la baie",or,16,314);
    },"Plan de la halle");
  coupe(30,"bourdon","Le niveau à l’oreille",
    "La possibilité de pêcher signalée dans deux index ne fixe aucune rive. Ce dispositif de lecture du lac est une création.",
    "Chaque flotteur soulève un petit battant et change le son de la cloche. À l’étiage, les trois bouches restent sèches.",
    [["cloche",162,185,"Petit bourdon"],["cloche",358,352,"Bras du flotteur"],["cloche",574,423,"Lèvre immergée"],["cloche",739,472,"Chenal libre"]],()=>{
      cielDeFond("M-7 290Q69 143 163 226T426 164Q566 78 812 301");
      tr("M0 278H112V364H347V424H527V512H810V566H0Z",mur,2,pierre);
      for(let j=0;j<3;j++)groupe(143+207*j,97+69*j,0,()=>{
        support(-75,0,263,17);support(75,0,263,17);r(-97,-22,194,22,parquet,or);
        tr("M-55 159Q-27 139-26 69C-26 32 26 32 26 69Q27 139 55 159Z",or,2,"#415e58");
        l(-50,149,50,149,or,3);l(0,0,0,44,or,7);l(-11,155,25,216,or,4);
        o(-9,166,9,or,bois);e(24,213,19,10,bois,or);
      });
      tr("M219 371H810V570H525V420H219Z",ciel,2,"#3687a5a0");
      for(const y of [401,451,498])reflet(673,y,110,4);
      l(0,502,800,502,ciel,2,"8 6");tag(165,508,"Étiage",ciel);
    },"Élévation de rive");
  coupe(31,"persienne","L’éventail du couchant",
    "Les lanternes et fenêtres rouges d’Integral Factor mènent ici à un rideau de bois. L’éventail sert à retrouver la tour depuis la ville.",
    "Le moyeu repose sur la clef du porche. Les lames restent au-dessus de la ligne des épaules. Une fente conserve la vue sur le ciel.",
    [["tour",172,232,"Butée latérale"],["tour",444,92,"Jour entre deux lames"],["tour",400,349,"Moyeu"],["tour",401,480,"Porche libre"]],()=>{
      tr("M0 153L98 211 217 101 246 135 302 35 389 148 551 46 660 170 805 121V510H0Z",mur,2,pierre);
      for(let x of [0,565])suite(3,i=>cime(x+80*i,523,225+75*sin(4*i+x)));
      for(let i=-9;i<=9;i++)groupe(400,350,i*9,()=>{
        tr("M0 -14L-19 -294Q0 -308 19 -294Z",rose,2,i%2?"#b33644":"#7c293c");
        l(0,-29,0,-298,or,2);
      });
      r(281,349,238,167,sol,or);arcade(334,515,132,147,15,or,fond);
      o(400,350,28,bois,or);o(400,350,12,or,rose);r(249,515,303,18,pierre,mur);
      for(const x of [87,644]){r(x,356,64,150,parquet,or);o(x+32,358,16,rose,or);}
    },"Élévation de la porte");
  coupe(32,"faux","L’arcade qui n’a pas d’ombre",
    "Le bourg de passage de mimitab_ (F069) inspire la halte. Le jeu des deux portes appartient aux broyeurs de couleur du projet.",
    "Vu de face le fond peint se confond avec le mur du jardin. De côté le dallage continu et les ombres permettent de choisir la bonne issue.",
    [["halte",175,138,"Voûte peinte"],["halte",320,329,"Table des pigments"],["halte",590,252,"Passage réel"],["halte",450,483,"Regard de biais"]],()=>{
      r(0,101,801,243,sol,or);toitVue(3,102,794,82);
      r(0,345,811,236,pierre,mur);
      for(const x of [180,605]){
        r(x-79,250,158,94,pres,vert);o(x,251,79,pres,vert);
        l(x-78,340,x+7,258,or,4);l(x+79,340,x+44,258,or,4);
        arcade(x-97,345,194,194,18,ciel,x===180?eau:pierre);
        arbre(x-21,248,20);
      }
      tr("M520 343L681 344L745 411L617 403Z",ombre,1,ombre);l(605,276,585,571,or,4);
      r(272,289,184,81,parquet,or);suite(5,i=>o(291+i*36,329,15,[rose,vert,ciel,mauve,or][i],encre));
      trace("M185 284L445 491 612 265",ciel);
      tag(174,392,"Fond plat",ciel);tag(647,456,"Ombre portée",or);
    },"Façade et visées");
  coupe(33,"chaleur","La pierre sous la sole",
    "L’architecture basse évoque le jeu dérivé. Les quatre couches sont une hypothèse locale pour garder les foyers à distance de la marche.",
    "Un mur épais sépare le fournil du conduit chaud. Le banc tourne le dos à la sole. Un soupirail donne sur une cour de service.",
    [["four",149,307,"Banc du fournil"],["four",414,289,"Sole de pierre"],["four",669,216,"Évent sur cour"],["four",502,466,"Fissure profonde"]],()=>{
      r(0,338,802,228,pierre,mur);tr("M0 129L363 38 800 125",or,15);
      support(29,128,210,26);support(751,128,210,26);
      tr("M288 349Q408 187 697 291L735 340Z",mur,2,roc);
      r(256,279,385,68,sol,or);
      arcade(266,281,361,186,45,or,pierre);
      r(323,257,260,21,bois,or);
      for(let j=0;j<4;j++)e(360+j*60,248,27,11,"#cd873d",or);
      tr("M350 577L429 494 416 441 539 381H620V321H346V361H463L382 422 401 489Z",rose,2,"#883832");
      suite(5,i=>tr(`M${352+i*50} 309q22 -16 35 0`,or,2));
      voie("M617 307H680V118",27,mur,acier);r(653,108,52,10,bois,or);
      support(120,286,52,13);support(206,286,52,13);r(94,276,138,12,parquet,or);tag(162,185,"Côté frais",vert);
      tr("M697 485L538 423 478 413",rose,2,vide,"7 6");fleche(476,413,-166,rose);
    });
  coupe(34,"cives","La rue aux soleils verts",
    "カリーシュ donne l’association entre brique et verre (F071). La rue est dessinée pour rendre les changements de lumière perceptibles.",
    "Des disques de verre bullé tournent entre les deux encorbellements. La bande centrale laisse passer les chariots hauts.",
    [["ville",120,178,"Fenêtre en saillie"],["ville",341,239,"Cives sur câble"],["ville",602,159,"Appui de façade"],["ville",461,478,"Lumière au sol"]],()=>{
      soleil(490,55,18);r(0,445,800,128,pierre,mur);
      for(let x of [31,624]){
        r(x,115,142,330,sol,or);toitVue(x-25,116,192,89);
        const u=x===31?x+41:x-64;
        r(u,154,166,135,pres,vert);
        for(let i=0;i<5;i++){r(u+8+31*i,162,25,97,acier,vert);l(u+8+31*i,211,u+33+31*i,211,vert,1);}
        arcade(x+12,446,119,123,17,or,sol);
      }
      for(let i=0;i<13;i++){
        const x=223+i*29,y=145+75*sin(i*PI/12);
        if(i)l(x-29,145+75*sin((i-1)*PI/12),x,y,or,2);
        l(x,y,x,y+34,or,1);o(x,y+47,13,i%2?vert:pres,vert);
        e(x-17+34*sin(i),481+35*cos(3*i),26,9,i%2?vert:pres,vert,1);
      }
      tr("M480 75L296 467M509 78L395 480",vert,2,vide,"6 7");
      cote(242,373,555,373,"7,2 m");
    },"Coupe de rue");
  coupe(37,"poirier","Trois maisons sous un arbre",
    "Le bourg difficile à distinguer de 鮑旭 et l’adresse discrète de なおTEL sont deux apports séparés, F072 et F073.",
    "Dans la cour, trois hauteurs de fenêtres. Seules deux cheminées et la tête du poirier annoncent la présence du quartier depuis l’ouest.",
    [["fumee",122,133,"La steppe"],["rampe",164,273,"Arrivée en galerie"],["ville",429,432,"Cour ouverte"],["table",711,388,"Four et lucarne"]],()=>{
      r(-1,152,299,415,pierre,or);r(545,152,270,415,pierre,or);r(291,452,262,118,pierre,or);
      for(const x of [154,684]){
        r(x,115,22,96,sol,or);r(x-6,106,34,11,bois,or);
        tr(`M${x+12} 103q-44 -24 22 -37t13 -45`,mur,2);
      }
      tr("M0 166L298 292",fond,44);tr("M0 184L298 310",or,2);
      for(let j=0;j<3;j++){
        for(const x of [230,545]){
          r(x-1,211+85*j,78,67,fond,mur);
          arcade(x,279+85*j,74,72,8,or,bois);
        }
      }
      r(610,361,170,87,fond,mur);tr("M565 450Q584 394 616 450Z",rose,2,bois);
      tr("M418 448Q439 337 407 139M423 294L359 224M419 216L486 151",bois,17);
      for(const [x,y,a] of [[425,201,60],[369,174,55],[473,161,53],[416,131,58]])o(x,y,a,jardin,vert);
      suite(10,i=>o(371+i*10,154+sin(i*2)*41,5,or,pres));
      cote(302,511,544,511,"11 m entre galeries");
    },"Coupe sur la cour");
  coupe(38,"pivot","L’échelle des mille nids",
    "Le roman ne donne aucun paysage. De la silhouette possible d’un château, je ne garde que la toiture bleue qui se répète au loin.",
    "Le pivot dessert une couronne de niches sans déplacer les pieds de l’échelle. La visite reste au sol, en dehors de son débattement.",
    [["roue",128,204,"Mur de boulins"],["roue",397,288,"Axe tournant"],["roue",576,313,"Échelle"],["roue",680,434,"Allée de visite"]],()=>{
      toitVue(78,152,645,129,eau);r(113,153,568,327,sol,mur);
      for(let j=0;j<9;j++)for(let i=0;i<14;i++){
        r(133+i*38+5*(j%2),166+j*30,24,21,ombre,or,1,3);
      }
      o(398,66,21,fond,ciel);tr("M384 76L230 480H510L411 77Z",ciel,.4,"#ffeeba24");
      r(386,85,23,395,parquet,or);e(396,475,219,43,vide,rose,2);
      for(const y of [195,414])r(396,y,218,14,bois,or);
      groupe(530,165,-9,()=>{for(const x of [0,41])r(x,0,9,294,bois,or);suite(14,i=>l(6,11+20*i,47,11+20*i,or,3));});
      rambarde(36,478,127,4,36);rambarde(638,478,132,5,36);tag(399,548,"Cercle du pivot au sol",rose);
    });
  coupe(41,"notes","Le clavier de la pluie",
    "Deux récits de lecteurs proposent une grotte humide (F074) et une pinède près du bord (F075). Le raccord sous les arbres est inventé.",
    "La pluie traverse le massif, puis les gouttes tombent à intervalles différents dans la pierre. Le sentier est posé au sec sur des consoles.",
    [["grotte",134,157,"Fissure du haut"],["grotte",315,245,"Pointe d’écoulement"],["grotte",483,402,"Vasque basse"],["grotte",680,320,"Chemin suspendu"]],()=>{
      tr("M0 75Q169 93 305 51T733 105L683 214Q489 182 354 165T-12 249Z",mur,2,pierre);
      cime(598,74,81);cime(305,64,59);
      tr("M120 71L112 109 218 138 201 189",ciel,2);
      r(-3,468,806,130,lac,ciel);
      for(const [x,y,h,w] of [[84,252,385,75],[210,231,324,49],[321,267,429,65],[480,229,407,83],[653,261,380,67]]){
        tr(`M${x-27} ${y-85}l27 85 12 -82`,mur,2,pierre);
        tr(`M${x-22} 488L${x-w} ${h}q${w} 21 ${2*w} 0L${x+27} 488Z`,mur,2,pierre);
        e(x,h,w,12,lac,ciel);o(x,y+24,4,ciel,ciel);o(x,h-13,3,ciel,ciel);reflet(x,507,75);
      }
      tr("M537 281H803M540 313H803",or,4);suite(9,i=>l(541+31*i,274,541+31*i,314,or,2));
      tag(362,123,"Sous la pinède",encre);
    });
  coupe(42,"charge","La levée de la fenêtre bleue",
    "Les deux couleurs de la galerie viennent de Jewelime dans Integral Factor. La taille à ciel ouvert et le treuil sont imaginés.",
    "La cage monte les paniers entre deux joues de quartz. Les paliers desservent une rampe en lacets sur la face opposée à la cage.",
    [["bleu",117,177,"Lèvre rose"],["bleu",254,67,"Poulie de tête"],["bleu",329,375,"Plateau de charge"],["bleu",657,290,"Retour par la paroi"]],()=>{
      tr("M0 90L123 68 205 132 153 300 225 409 199 499H514L602 386 529 312 497 129 742 32 800 52V566H0Z",mur,2,pierre);
      tr("M208 443L327 176L434 120L498 499H201Z",ciel,2,eau);
      tr("M5 310L67 143 163 227 131 385 65 487Z",rose,2,"#88385d");
      tr("M67 143L97 294 65 487M97 294L158 226M0 348L97 294",rose,2);
      for(let x of [242,372])support(x,64,432,13);r(211,43,196,21,bois,or);roue(307,85,30,9);
      for(const x of [277,337])l(x,90,x,352,or,2);
      r(253,351,111,53,parquet,or);l(233,405,383,405,or,5);
      tr("M471 501L727 410 538 315 708 213 550 122",or,7);trace("M474 486L694 409 509 318 678 215 525 122",encre);
      tag(446,528,"Atelier bas",ciel);
    });
  coupe(43,"cours","Cinq portes d’un seul regard",
    "Une porte discrète dans une ruelle du récit de うずつるぎ (F076) inspire l’alignement de la ville. Les cinq jardins sont inventés.",
    "Une ligne claire relie les chambres d’ombre. La venelle décalée passe devant l’atelier avant de retrouver la première cour.",
    [["porte",102,121,"Chambre vacante"],["cle",529,132,"Comptoir du serrurier"],["cour",171,347,"Seuil traversant"],["cour",497,368,"Quatrième jardin"],["tour",748,347,"Guichet en vue"]],()=>{
      r(15,35,764,493,sol,mur);voie("M40 232L340 219L508 184L690 208V304",34,or,pierre);
      r(65,84,115,98,parquet,vert);porte(116,183,30);baie(66,117,25,90);r(94,187,17,19,bois,or);
      r(405,76,151,72,bois,or);r(413,125,94,15,parquet,or);suite(6,i=>{o(427+i*13,91,5,or,bois);l(427+i*13,91,427+i*13,115,or,2);});
      for(let i=0;i<5;i++){
        const x=41+i*132,y=295+(i%2)*18;
        r(x,y-32,136,157,parquet,or);
        r(x+9,y-22,118,134,jardin,vert);
        arbre(x+43,y+8+(i%2)*71,18);r(x+67,y+65,43,12,bois,or);
        porte(x,347,34,90);porte(x+132,347,34,90);
      }
      tour(743,347,33);trace("M0 347H743",ciel);fleche(713,347,0,ciel);tag(393,488,"Axe commun aux cinq baies",ciel);
    },"Plan des cours");
  coupe(44,"pots","Les deux faces du parterre",
    "Les extérieurs et volumes couverts d’Integral Factor orientent la promenade. Le principe des pots traversants vient du dessin.",
    "Les rigoles suivent la file des racines. Un palier sec demeure entre les deux. L’escalier du sud retrouve le niveau de la serre.",
    [["haut",140,127,"Jardin du haut"],["pots",274,217,"Collier en terre"],["pots",478,344,"Racines à l’air"],["pots",632,452,"Passage sec"]],()=>{
      r(-1,180,802,38,jardin,vert);
      for(let i=0;i<6;i++)groupe(75+i*130,163+(i%2)*9,0,()=>{
        tr("M-33 -5L-17 108H16L34 -5Z",or,2,bois);r(-40,-17,80,15,bois,or);
        for(let j=0;j<5;j++){
          groupe(0,-14,31*j-62,()=>tr(`M0 0Q-25 -49 0 -${79+j*5}Q17 -53 0 0Z`,vert,2,pres));
          tr(`M${j*7-14} 108q${(j-2)*13} 57 0 ${106+j*4}`,vert,2);
        }
        o(0,-75,11,or,bois);o(0,244,4,ciel,ciel);
      });
      for(const x of [-15,234,483])arcade(x,476,271,257,21,mur,pierre);
      r(0,476,800,102,sol,mur);for(const x of [49,317,442,684])r(x,476,49,32,lac,ciel);
      cote(27,221,27,475,"7 m");tag(403,543,"Rigoles en retrait du chemin",ciel);
    });
  coupe(45,"page","La tranche de la bibliothèque",
    "La salle sombre de 山石 悠 (F094) et le rempart de Dragon Fang (F095) sont indépendants. Leur réunion est une création du projet.",
    "Depuis le pont, la coupe est visible de face. La salle de lecture se trouve juste au-dessous du couronnement des hêtres.",
    [["parapet",324,107,"Chemin de ronde"],["livre",477,202,"Puits oblique"],["livre",299,359,"Rayons intérieurs"],["pont",467,398,"Seuil du pont"]],()=>{
      for(let j=0;j<5;j++){
        const x=40+j*171;tr(`M${x} 590q54 -86 7 -339`,bois,15);
        for(let i=0;i<3;i++)o(x+37*sin(i*3+j),319+66*cos(i*5+j),68,i%2?bois:"#733945",or);
      }
      r(202,120,396,451,sol,mur);for(const x of [202,555])r(x,69,43,68,pierre,or);
      r(250,218,302,210,ombre,or);arcade(248,412,305,245,21,mur,sol);
      for(const x of [278,456])for(let i=0;i<5;i++){
        const y=246+31*i;r(x,y+24,69,5,bois,or);
        suite(10,j=>{let h=13+10*Math.abs(sin(7*i+j));r(x+7*j,y+24-h,5,h,i%2?bois:pres,or,.7);});
      }
      tr("M475 119L507 119 418 368 373 368Z",or,1,"#eccc8166");r(350,361,85,12,bois,or);support(392,374,47,10);
      tr("M343 421H465L526 566H276Z",or,2,parquet);l(343,416,276,559,or,4);l(465,416,526,559,or,4);
      cote(249,45,554,45,"8 m entre parapets");
    },"Vue depuis le pont");
  coupe(51,"boutique","Les quatre matins de la boutique",
    "Le marché et les barrières de Pit dans Integral Factor donnent une piste d’ambiance. Le mécanisme de foire est une création.",
    "Le carré de vente reste dans la rainure circulaire. Le trottoir public passe hors de la zone de rotation. La carte montre la position de nuit.",
    [["ville",144,238,"Huiles et lanternes"],["ville",230,233,"Pivot du comptoir"],["poids",608,403,"Galets de bronze"],["poids",729,335,"Trottoir fixe"]],()=>{
      r(15,35,426,472,sol,mur);o(226,246,183,pierre,or);o(226,246,167,parquet,or);
      for(const [a,c] of [[0,or],[90,ciel],[180,rose],[270,vert]])groupe(226,246,a,()=>{
        r(-105,-105,210,38,acier,c,2,5);
        suite(5,i=>o(i*32-65,-84,11,c,bois));
        fleche(0,-153,0,c);
      });
      o(226,246,31,bois,or);o(226,246,9,or,bois);trace("M39 486H422V43",vert);
      r(454,375,346,180,sol,mur);r(484,372,206,49,ombre,mur);
      for(const x of [515,660]){support(x,151,188,12);roue(x,397,19,6);}
      r(484,336,205,36,bois,or);r(492,249,193,51,parquet,or);
      toitVue(450,154,264,75);r(575,285,22,157,bois,or);
      tag(224,539,"Plan de nuit",encre);tag(615,496,"Sous le plateau",or);l(446,21,446,543,mur,1);
    },"Plan et coupe");
  coupe(52,"limbe","Les toitures comestibles",
    "L’anneau à l’ombre de 木野下ねっこ (F077) est ouvert pour laisser entrer le jour. Il prend ici la taille d’une rue de marché.",
    "Les grandes feuilles protègent la charrette. La plus basse se replie avant la venelle et vient égoutter son extrémité dans une rigole.",
    [["ombre",210,121,"Lumière filtrée"],["ombre",318,348,"Voie des chariots"],["etal",511,421,"Paniers de feuilles"],["tour",736,426,"Rigole latérale"]],()=>{
      r(0,460,800,110,pierre,mur);
      for(const [x,y,a] of [[90,130,0],[312,70,3],[661,214,11]])groupe(x,y,a,()=>{
        tr("M0 437Q-30 131 0 0",vert,13);
        tr("M-194 92Q-166 -38 0 0Q126 -46 181 86Q123 17 0 39Q-123 10 -194 92Z",vert,3,pres);
        for(let i=-4;i<=4;i++)tr(`M0 4Q${i*26} -12 ${i*38} ${36+i*i}`,vert,1.5);
      });
      r(119,283,125,179,sol,or);toitVue(98,288,165,83);r(158,337,49,124,bois,or);
      r(422,395,179,66,bois,or);for(let i=0;i<5;i++){e(444+31*i,386,18,16,pres,vert);e(444+31*i,386,9,8,vide,vert);}
      r(717,460,75,31,lac,ciel);for(let i=0;i<3;i++)o(749,308+33*i,4,ciel,ciel);
      cote(375,140,375,459,"5 m");
    },"Coupe de rue");
  coupe(53,"cale","Le village sous la quille",
    "Un vaisseau en ruine de la version Integral Factor donne sa forme à cette étude. L’épave habitée et la corderie sont une invention.",
    "Des câbles descendent des membrures jusqu’aux métiers de la rue basse. La visite du haut suit la lisse intérieure en travers du navire.",
    [["nef",400,76,"Quille retournée"],["nef",253,222,"Membrures"],["pont",406,281,"Pont intérieur"],["nef",318,440,"Corderie"]],()=>{
      tr("M0 433L106 407 176 451 652 451 696 402 800 393V581H0Z",vert,2,jardin);
      tr("M126 446Q96 233 389 63H410Q695 243 670 443L638 454Q646 232 400 112Q149 225 160 450Z",or,3,parquet);
      r(369,44,61,73,bois,or);r(177,450,453,36,parquet,or);
      for(let j=0;j<2;j++)groupe(j?800:0,0,0,()=>{
        const s=j?-1:1;
        for(let i=0;i<5;i++)l(399*s,110,(169+i*20)*s,366-47*i,or,1);
        l(166*s,363,320*s,447,bois,9);l(188*s,284,190*s,443,or,5);
      });
      tr("M193 246Q393 333 603 246M193 220Q393 307 603 220",or,3);
      suite(13,i=>{let q=i/12,x=193+410*q,y=246+174*q*(1-q);l(x,y,x,y-28,or,2);});
      for(let x of [267,527])roue(x,415,27,6);for(let j of [407,415,423])l(275,j,511,j,or,2);
      tag(401,527,"Ancien plafond de cale",or);
    },"Coupe au maître-bau");
  coupe(54,"pas","À l’abri du dernier pas",
    "Un arbre près de la limite est suggéré par 剣槍 (F078). L’arbre donne le ton de la marche. Cette coupe concerne un autre arrêt, plus au sud.",
    "Le balcon est évidé côté terre. Même la dernière assise reste dans le disque. Les poches entre les appuis permettent de se croiser.",
    [["balcon",220,307,"Couloir abrité"],["balcon",313,206,"Retombée de roche"],["balcon",414,319,"Parapet"],["balcon",503,452,"Limite du disque"]],()=>{
      nuages(451,248,430,23,11);nuages(416,374,418,-55,9);soleil(629,125,36);aile(470,107,.8);
      tr("M0 69L293 86 486 165 457 229 302 194 176 242 176 374 470 374 470 422 405 463 419 531 386 568H0Z",mur,2,pierre);
      tr("M0 68L298 87 486 163",vert,8);l(177,370,451,370,or,4);
      r(387,296,67,78,sol,or);r(382,290,77,12,bois,or);
      r(174,328,62,42,sol,or);r(169,319,73,12,bois,or);
      l(506,19,506,552,rose,2,"10 5");tag(640,531,"Vide extérieur",rose);
      cote(239,416,387,416,"2,4 m");
    },"Coupe du balcon");
  coupe(58,"lyses","Le marché entre les feuilles",
    "Le jeu Integral Factor inspire seulement la forme générale du lac. Cette proposition de berge écarte la montagne de l’ancien récit (D107).",
    "Les pontons ont chacun une entrée par terre et un côté libre pour les barques. Les fleurs reprennent la forme ronde des fenêtres du rivage.",
    [["ville",141,222,"Portique de marché"],["ville",296,402,"Canot à fond plat"],["fleurs",555,282,"Tapis de feuilles"],["fleurs",657,445,"Ancrage des tiges"]],()=>{
      nuages(305,139,560,26,6);soleil(580,126,37);
      cielDeFond("M238 250L357 181 460 263 593 297 747 197 803 240");
      r(-1,361,803,247,lac,ciel);
      for(const x of [51,257])support(x,176,291,17);
      tr("M0 164Q46 174 148 47Q211 160 299 161Q244 219 148 124Q48 213 0 164Z",or,2,bois);
      r(-4,305,299,31,parquet,or);o(148,185,57,pres,vert);baie(148,185,104);
      tr("M187 316L341 344L393 322 345 370H242Z",or,2,parquet);l(281,347,388,385,or,4);
      for(const [x,y,a] of [[463,404,76],[553,354,93],[737,385,104],[618,449,82]]){
        tr(`M${x} ${y}q-19 57 29 136`,vert,2);e(x,y,a,a*.17,pres,vert);
        for(let i=-3;i<=3;i++)groupe(x,y,-44+i*15,()=>tr(`M0 0q-17 -33 0 -${a*.78}q21 41 0 ${a*.78}Z`,or,.9,encre));
      }
      reflet(225,406,110,4);tag(270,511,"Quai sur pieux",or);
    },"Coupe de berge");
  coupe(60,"collecte","Quand revient la première pluie",
    "La plaine sèche de 剣槍 (F079) se prolonge sur la place de Pluvial. Le grand réservoir sous toile est une construction inventée.",
    "Les huit membrures portent une corolle renversée. L’eau suit le conduit du milieu jusqu’au cuvelage protégé sous la place du marché.",
    [["ville",168,159,"Toile de collecte"],["ville",401,291,"Fût creux"],["ville",603,348,"Marché couvert"],["ville",358,493,"Réserve fraîche"]],()=>{
      nuages(0,51,795,-29,6);suite(18,i=>l(34+43*i,92,24+43*i,121+42*sin(17*i),ciel,1.3));
      r(-2,382,805,190,pierre,mur);r(211,412,385,123,ombre,or,2,15);
      r(227,474,353,52,lac,ciel);r(375,251,48,192,bois,or);l(399,247,399,495,ciel,5);reflet(398,503,168,2);
      for(const x of [116,687])pilier(x,382,240);
      tr("M48 124Q358 266 395 266T751 124L751 146Q457 294 399 294T48 146Z",or,2,parquet);
      tr("M49 120Q437 204 748 120Q481 245 401 263Q333 280 49 120Z",mauve,1.7,"#9472ad76");
      for(const x of [88,246,567,723])l(x,147,399,264,encre,1);
      for(const x of [203,501]){r(x,342,104,41,bois,or);for(let i=0;i<3;i++){o(x+20+i*32,325,15,bois,or);r(x+12+i*32,306,14,9,bois,or);}}
      tag(400,41,"Les eaux du marché",ciel);
    });
  coupe(62,"plessis","L’art de plier les pruniers",
    "Le grenier reprend le contraste de taille imaginé par 鮑旭 (F080). Le treillage est ma façon de dessiner l’approche du grenier.",
    "Deux boutures entraînées en sens opposé font une porte vivante. La charrette passe sous le milieu. Les fossés rejettent les racines sur les côtés.",
    [["voute",132,286,"Tresse de gauche"],["voute",406,95,"Greffe au sommet"],["voute",618,421,"Séparation du fossé"],["voute",430,406,"Passage sous branches"]],()=>{
      r(0,429,800,154,jardin,vert);r(213,429,375,135,sol,mur);
      for(let j=0;j<2;j++)for(let i=0;i<3;i++){
        const s=j?-1:1,u=j?644:156;
        let ligne=`M${u} 507Q${u+s*(i-1)*150} 426 ${u} 360T${u} 228Q${u+s*30} ${70+50*i} ${402+s*50} 96`;
        tr(ligne,bois,21);tr(ligne,i===1?vert:or,2);
      }
      suite(32,i=>{
        const t=PI*i/31,x=401+279*cos(t)+16*sin(i*8),y=332-257*sin(t)+12*cos(i*15);
        o(x,y,31+7*sin(i*7),pres,vert);o(x+7,y-14,11,rose,mauve);
      });
      for(const x of [165,592])r(x,431,45,38,lac,ciel);
      cote(302,150,302,428,"4 m");tag(403,517,"Chemin du grand grenier",or);
    },"Portique de verger");
  coupe(63,"degel","Le chemin où il pleut deux fois",
    "Le bois gelé d’Integral Factor et la pluie d’un récit de Reis123 sont ici rapprochés. Le front du roman ne donne aucun matériau.",
    "La seconde averse tombe des arbres après le retour du soleil. Les verrières rejettent les deux pluies du même côté du parapet.",
    [["glace",167,99,"Branches prises"],["feuille",421,160,"Couche de glace"],["ville",484,300,"Verrière sèche"],["place",653,428,"Collecte en pied"]],()=>{
      soleil(627,73,25);
      for(let x of [122,681]){
        let a=x===122?1:-1;tr(`M${x} 512V107M${x} 232l${a*193} -141M${x} 177l${a*106} -112`,ciel,24);
        tr(`M${x} 512V107M${x} 232l${a*193} -141M${x} 177l${a*106} -112`,bois,6);
      }
      tr("M0 166Q173 74 351 131T806 102V144Q577 205 360 174T-4 209Z",ciel,2,"#7ab7ce85");
      suite(15,i=>{let x=96+i*43,y=164-19*sin(i*.36);tr(`M${x} ${y}l9 ${19+31*sin(i*.73)**2} 7 -39`,ciel,1.3,eau);
        o(x+20,y+65+34*cos(i),3,ciel,ciel);o(x+7,y-26,6,rose,or);});
      r(0,464,802,119,pierre,mur);
      for(let x of [248,561])pilier(x,465,x===248?133:91,20);
      tr("M182 312L617 370V385L182 325Z",ciel,2,acier);l(616,368,616,467,ciel,4);
      r(589,466,74,37,lac,ciel);reflet(631,510,111);
      tag(394,411,"Chemin couvert",or);
    });
  coupe(64,"cordes","Les douze cordes du col",
    "La lisière et le pré ouvert proviennent de deux fictions (F081 et F183). Le col et ses fils métalliques sont inventés.",
    "Les câbles les plus courts vibrent entre les deux têtes du rocher. Les ancrages restent en retrait. La même traversée passe en bas à l’abri.",
    [["col",108,176,"Chevalet de grès"],["col",460,170,"Cordes hautes"],["col",606,341,"Bloc d’ancrage"],["col",371,448,"Sentier encaissé"]],()=>{
      tr("M0 87L132 150 178 286 238 358 273 452 541 444 616 245 695 151 800 106V566H0Z",rose,2,pierre);
      for(const x of [129,658]){r(x,109,26,174,bois,or);r(x-18,272,63,45,sol,or);}
      for(let j=0;j<12;j++){
        const x=136+6*sin(j),y=116+13*j;
        tr(`M${x} ${y}Q382 ${y+13+j*3} 671 ${y+13*sin(j*.36)}`,j%2?or:encre,1.5);
        o(x,y,3,or,bois);
      }
      tr("M106 42Q200 14 259 48T498 43",vert,2);fleche(498,43,-32,vert);
      tr("M602 174Q530 112 435 168T96 167",ciel,2,vide,"6 6");
      r(257,448,303,26,sol,or);cote(273,515,539,515,"6 m libres");
    },"Profil au vent");
  coupe(67,"indigo","Une pièce entière de bleu",
    "La salle haute à faible emprise de 緑竜 (F084) est transposée dans un quartier de teinturiers. Le métier et la hauteur sont inventés.",
    "Le lin monte devant les séchoirs par une baie à ciel fermé. Une porte de côté donne sur la passerelle du toit, en retrait de la charge.",
    [["puits",216,112,"Poulie basse"],["puits",393,245,"Pièce en l’air"],["puits",388,457,"Cuve du fond"],["toit",614,210,"Vers les toits"]],()=>{
      r(126,-4,497,579,pierre,mur);r(176,-14,392,518,ombre,fond);
      for(let j=0;j<4;j++)for(const x of [133,493]){
        r(x,153+92*j,119,15,parquet,or);rambarde(x,149+92*j,119,5,26);
        l(x+13,190+92*j,x+73,170+92*j,or,4);
      }
      r(616,207,188,23,parquet,or);rambarde(625,207,170,7,32);r(551,134,70,72,fond,or);
      roue(242,71,22,6);tr("M221 447V70Q228 22 266 65L296 435",or,2);
      tr("M282 -29H462Q433 91 495 230L467 454H294Q258 264 298 170Z",ciel,2,"#353c8c");
      for(let j=0;j<9;j++)tr(`M304 ${28+47*j}l29 -13 26 15 24 -19 40 19`,ciel,1.3);
      r(274,435,226,73,lac,or);r(257,507,262,24,sol,or);
      tag(685,458,"Séchoirs",or);l(592,424,635,447,or,2);
    });
  coupe(68,"eau","Passer sous la rivière",
    "Les arceaux et la végétation vus à travers l’eau viennent d’Integral Factor. L’aqueduc ouvert au-dessus d’une vallée vient du dessin.",
    "Un voile magique arrête l’eau entre les arcs. Chaque côté comprend un rebord sec. La voie haute est représentée sur la rive du chenal.",
    [["dessus",128,100,"Chemin du dessus"],["galerie",334,182,"Lit transparent"],["galerie",502,247,"Voûte sèche"],["jet",683,350,"Voile d’eau"]],()=>{
      r(132,82,543,136,lac,ciel);
      for(let x of [37,568])r(x,213,198,252,lac,ciel);
      for(let i=0;i<3;i++){arcade(i*253+16,480,257,253,26,or,pierre);r(17+i*253,469,257,36,sol,or);}
      for(const x of [68,639]){r(x,129,111,101,pierre,mur);rambarde(x,124,111,6,40);}
      for(let j=0;j<12;j++){
        const x=184+j*38;tr(`M${x} 223q31 -19 18 -48t11 -44`,vert,4);o(x+8,137+21*sin(j*8),4,ciel,ciel);
      }
      tr("M240 82L316 448H412L278 82Z",ciel,1,"#b5efec34");
      l(405,90,595,465,ciel,2,"7 7");tag(403,44,"Courant en surface",ciel);tag(410,533,"Passage sous les arches",or);
    });
  coupe(69,"air","Le dernier parfum du jour",
    "Les coupoles et le bleu viennent d’Integral Factor. Le canal du poste de passage (F103) reste plus bas, au pied de la rue.",
    "L’air chargé de parfums remonte du séchoir à l’une des coiffes de la tour. L’autre bouche dirige l’air frais sur les tables.",
    [["tour",160,136,"Prise au vent"],["tour",236,356,"Coupes de séchage"],["tour",540,392,"Cheminée chaude"],["tour",639,119,"Sortie des pétales"]],()=>{
      r(0,429,800,154,pierre,or);
      r(177,260,445,175,sol,mur);arcade(295,428,220,149,20,or,bois);
      tr("M78 428V169Q74 73 260 65V164Q169 163 174 209V428Z",ciel,2,eau);
      tr("M720 428V130Q722 38 532 33V118Q635 130 631 166V428Z",ciel,2,eau);
      for(const x of [113,692])suite(6,j=>l(x-36,202+j*36,x+22,202+j*36,ciel,1.4));
      for(const x of [199,302,405,508]){tr(`M${x} 362q52 68 100 0Z`,ciel,3,eau);e(x+50,362,49,10,rose,or);}
      tr("M392 110H246Q128 121 130 203V321H489",vert,3,vide,"10 7");fleche(483,321,0,vert);
      tr("M531 320H668V161Q662 78 451 78",or,3,vide,"8 9");fleche(444,78,180,or);
      tag(395,493,"Grandes coupes de céramique",or);
    });
  coupe(70,"ondes","À quelle heure s’allume la clairière",
    "Les champignons lumineux sont une piste d’Integral Factor. La succession de trois vagues et leur implantation restent des choix d’ambiance.",
    "En quittant le sous-bois vers le sud, le sentier de pierre blanche traverse les trois cercles. Ils sont montrés ici au maximum de leur éclat.",
    [["rond",312,251,"Premières pousses"],["rond",475,161,"Anneau intermédiaire"],["rond",616,339,"Dernière vague"],["tache",545,472,"Plaques de craie"]],()=>{
      foret(32,30,718,483,12,8,17);e(396,271,295,231,fond,vert);
      for(let j=0;j<3;j++){
        let n=29+j*23,c=[vert,ciel,or][j];
        suite(n,i=>{let a=TAU*i/n,v=sin(17*i+j)*9;
          let x=390+(84+90*j+v)*cos(a),y=266+(66+59*j+v)*sin(a);
          e(x,y,15,11,c+"33",vide,0);o(x,y,5,c,c,1);o(x-3,y-3,1.8,encre,encre,1);
        });
      }
      voie("M230 0Q596 133 379 263T620 570",24,pale,roc);
      tr("M230 0Q596 133 379 263T620 570",encre,11,vide,"8 13");
      tag(144,508,"Lisière sud",ciel);nord();
    },"Plan à la tombée du jour");
  coupe(71,"calme","La descente sans écho",
    "Le sentier abrupt de Suradeku (F085) donne l’enchaînement. J’ajoute les plis de roche poreuse et un sas souple pour rendre le silence visible.",
    "En débouchant sous les oliviers on voit encore la première volée. Au retour, le coude entre les deux escaliers masque la lumière directe.",
    [["pas",118,137,"Sous les oliviers"],["pas",271,345,"Palier du vent"],["salle",532,240,"Roche poreuse"],["salle",588,422,"Centre calme"]],()=>{
      tr("M0 181L181 180 504 146 800 211V568H0Z",mur,2,pierre);
      tr("M91 166L182 157 307 280H376Q511 118 722 277L754 450H329L248 338 185 318Z",or,2,ombre);
      cime(49,184,100);cime(207,178,132);
      for(let j=0;j<2;j++)groupe(110+j*153,186+j*139,0,()=>{
        suite(8,i=>tr(`M${18*i} ${17*i}h18v17`,or,3));l(0,-29,142,100,or,2);
      });
      tr("M332 91L451 444H511L354 91Z",or,.6,"#fbd57542");
      suite(32,i=>{let x=393+i%8*43,y=241+13*sin(i)+41*Math.floor(i/8);o(x,y,5+3*cos(i),acier,mur,1);});
      for(let i=0;i<4;i++)tr(`M18 ${62+i*24}q80 21 148 -9`,vert,1.3);
      tag(539,517,"Parvis de pierre feutrée",or);
    });
  coupe(73,"rotonde","La place avant la chute",
    "La salle de 鮑旭 (F087) et les ruines de うずつるぎ (F086) donnent deux lieux. Leur dessin commun sert de fil conducteur au détour.",
    "À gauche, le motif entier figure sur le sol de la maison. À droite, les pans de l’ancien pavement subsistent à l’échelle de la place.",
    [["ville",95,213,"Sol de la salle"],["ville",226,361,"Mezzanine"],["place",606,172,"Aire effondrée"],["pont",537,290,"Passerelle basse"]],()=>{
      function carre(cx,cy,a,d,fn){
        groupe(cx,cy,a,()=>{
          for(let j=-d;j<=d;j++)for(let i=-d;i<=d;i++){
            const l=fn(i,j);if(!l)continue;
            const x=i*15,y=j*15,k=Math.max(Math.abs(i),Math.abs(j));
            const couleur=k%4===0?or:k%2===0?rose:Math.abs(i)===Math.abs(j)?encre:vert;
            r(x-7,y-7,14,14,couleur,fond,.55);
          }
        });
      }
      r(24,92,327,365,parquet,mur);carre(190,267,0,8,()=>true);r(45,355,285,38,sol,or);
      o(582,271,197,jardin,mur);carre(556,257,7,9,(i,j)=>i<1&&j<7);
      carre(601,277,-10,9,(i,j)=>i>0&&j<2);carre(572,306,1,9,(i,j)=>i>-2&&j>=2);
      voie("M413 413L582 250 744 180",12,or,bois);
      for(let i=0;i<9;i++)o(584+182*cos(i*TAU/9),270+176*sin(i*TAU/9),12,pierre,encre);
      tag(182,525,"Décor de la maison",vert);tag(585,525,"Place brisée",or);
    },"Deux plans sans échelle");
  coupe(76,"traverses","Les trois rues de la porte",
    "Le jeu PSP fournit le bassin, le portail et le nombre de passerelles. Le point de départ du lecteur vient de la tour proposée pour le 075.",
    "Au nord-ouest, les ateliers de la cité. À l’est, la grève et l’arrivée. Au sud, le faubourg. Trois travées libres sans pile dans le bassin.",
    [["bassin",385,279,"Socle de la porte"],["ville",237,183,"Vers Ormebrille"],["peche",568,383,"Rue de la grève"],["bord",344,468,"Faubourg des vitres"]],()=>{
      o(392,274,244,sol,mur);o(392,274,213,lac,ciel);
      for(let j=0;j<13;j++){const a=j*2.4;reflet(392+143*cos(a),268+143*sin(a),42,2);}
      for(const a of [-149,32,107]){
        groupe(392,274,a,()=>{
          r(32,-19,181,38,parquet,or,2);suite(14,i=>l(34+i*13,-14,34+i*13,14,bois,2));
          l(47,-14,220,-14,or,3);l(47,14,220,14,or,3);
          tr("M212 -22L470 -32V32L212 22Z",or,2,sol);
        });
      }
      o(392,274,73,pierre,or);o(392,274,59,sol,mur);o(392,274,41,fond,vert);
      for(const x of [348,421])r(x,256,15,36,acier,or,2);
      nord();cote(643,274,643,486,"94 m");tag(122,477,"Eau calme",ciel);
    },"Plan du bassin");
  coupe(77,"drisse","Comment faire nager la toile",
    "Le vent de l’îlot de Hollow Fragment inspire cette installation. La pente, le cabestan, les lignes et les carpes sont des inventions.",
    "Chaque manche est tenue ouverte par un jonc. L’amarre principale passe sur un mât haut qui dégage le chemin sans le couper.",
    [["treuil",120,428,"Treuil à poignées"],["treuil",278,157,"Renvoi supérieur"],["pointe",488,151,"Cercle de la gueule"],["ruban",663,323,"Toiles prises aux pins"]],()=>{
      cielDeFond("M0 416L204 298 329 325 499 301 610 415 800 357");
      tr("M0 476H425L584 508L684 455L800 414V566H0Z",vert,2,jardin);
      roue(133,418,47,10);support(133,440,36,15);pilier(278,476,323,14);
      tr("M116 375L274 151Q473 205 697 80",or,2);
      o(278,151,11,bois,or);
      function carpe(x,y,b,a,c){
        groupe(x,y,a,()=>{
          tr(`M0 ${-b}Q${3*b} ${-b} ${4*b} ${-b/3}L${6*b} ${-b} ${5*b} 0 ${6*b} ${b} ${4*b} ${b/3}Q${3*b} ${b} 0 ${b}Z`,or,2,c);
          e(0,0,b*.25,b,fond,or);o(b,0,b*.3,or,or);o(b,0,b*.12,fond,fond);
          suite(4,i=>tr(`M${b*(1.46+i*.53)} ${-.52*b}q${b*.64} ${b*.46} 0 ${b}`,or,1.4));
        });
      }
      for(const x of [554,637,690,737,781])cime(x,483-(x-554)*.27,139+51*sin(x));
      carpe(637,333,12,-16,rose);carpe(307,139,17,-16,bois);
      carpe(486,140,38,-8,rose);carpe(696,80,14,-12,vert);
      cote(223,170,223,473,"9 m");tag(377,520,"Sentier libre",vert);
    });
  coupe(78,"oreille","Le détour des voix",
    "La branche de la grotte borgne et celle des arbres viennent de Hollow Fragment. L’acoustique donne une raison de parcourir les deux.",
    "On arrive par la droite du dessin. À main gauche la voie de la grotte s’arrête au banc. La route de surface contourne la paroi.",
    [["fourche",572,228,"Rocher de la fourche"],["fond",433,395,"Banc du fond"],["fond",552,363,"Ouverture vers le haut"],["ville",190,111,"Premiers toits"]],()=>{
      r(-5,-5,810,580,jardin,vert);
      tr("M99 482Q86 352 176 243L276 158Q300 134 440 166L522 254 611 332Q692 484 531 498Z",mur,2,pierre);
      voie("M840 175L567 209Q473 132 369 104L24 74",36);
      voie("M569 213Q703 235 656 369Q631 431 536 414L447 390",44,ciel,fond);
      e(491,381,107,73,fond,ciel);tr("M446 422Q375 380 453 340",or,11);
      o(546,361,18,sol,or);o(546,361,10,or,or);
      for(let j=0;j<3;j++)tr(`M${449+27*j} 358q31 24 0 46`,vert,2);
      tr("M533 202L579 213 563 262 538 266 525 236Z",or,2,roc);
      for(const x of [74,163,247]){
        r(x,129,57,51,bois,or);l(x+26,129,x+26,180,or);
      }
      suite(12,i=>o(356+29*i,52+62*sin(i*.24),17,pres,vert));
      tag(683,130,"Arrivée",or);fleche(703,193,172,or);
      tag(348,270,"Sous la roche",ciel);tag(199,537,"Demi-tour au banc",vert);
    },"Plan des deux sentes");
  coupe(79,"maillet","La pluie qui frappe le fer",
    "L’itinéraire aquatique de Hollow Fragment et le métal ajouré d’Integral Factor m’inspirent cette coupe. Le mécanisme est inventé.",
    "La chute entraîne une roue à augets. Le marteau bascule sur le pivot au rythme de la roue. Une rambarde tient la galerie à distance.",
    [["eau",117,125,"Bief supérieur"],["roue",210,321,"Roue du bief"],["marteau",452,253,"Pivot du manche"],["marteau",626,293,"Masse et enclume"]],()=>{
      tr("M0 54H113V184H87V515H0Z",mur,2,pierre);tr("M0 71H145V169L131 457H96V112H0",ciel,2,lac);
      r(0,480,800,104,acier,mur);r(0,456,308,61,lac,ciel);
      roue(207,319,139,14,ciel);l(207,318,344,318,or,20);
      roue(345,318,36,6);groupe(345,318,36,()=>r(-12,-79,24,46,bois,or));
      support(467,264,215,22);support(632,382,98,36);
      groupe(467,264,-11,()=>{r(-170,-13,365,26,parquet,or);r(139,-44,74,129,acier,or);o(0,0,13,fond,or);});
      tr("M564 347H694L684 385H597L583 361H567Z",or,2,acier);r(612,337,57,9,rose,or);
      suite(7,i=>l(641,332,629+41*cos(i*.53),327-22*sin(i*.53),or,1.8));
      r(272,415,528,30,acier,mur);rambarde(284,415,523,22,32);
      for(let j=0;j<6;j++)tr(`M${477+j*40} 35v74l16 16`,or,1.3);
      tag(554,525,"Passerelle au premier plan",or);tag(310,88,"Augets",ciel);
    },"Coupe de la halle");
  coupe(80,"cellule","Midi dans la cellule",
    "Le site fermé évoqué par Hollow Fragment donne son enceinte à l’observatoire. La salle de mesure est une création.",
    "La galerie haute traverse derrière le pivot. En bas un garde-corps tient les visiteurs en retrait. La fente projette un trait sur l’arc.",
    [["poids",400,94,"Suspension"],["poids",489,402,"Poids de laiton"],["poids",349,458,"Traits de mesure"],["sortie",652,243,"Loge sur la plaine"]],()=>{
      r(-5,-9,812,590,pierre,mur);
      tr("M132 509V230Q132 35 400 28Q666 37 666 230V509Z",mur,3,fond);
      for(const x of [19,664]){r(x,158,121,101,ombre,or);rambarde(x,259,123,5,39);}
      tr("M705 41L308 503H384L725 48Z",or,1.3,"#fbd08c3d");
      tr("M209 422Q404 552 592 422",or,3);
      suite(31,i=>groupe(400,96,(i-15)*-1.89,()=>l(0,380,0,i%5?392:402,or,i%5?1:3)));
      for(const a of [-20,0,17])groupe(400,95,a,()=>{
        const c=a===-20?or:mur;l(0,0,0,335,c,a===-20?5:1.6,"5 2");o(0,335,41,a===-20?bois:vide,c);
        o(0,335,29,vide,c);
      });
      o(400,95,13,or,or);r(71,499,658,22,sol,or);cote(208,95,208,429,"16 m");
    });
  coupe(81,"mirage","Ce qui ne bouge pas",
    "Le mirage prolonge le thème du désert du jeu Hollow Fragment. Les dalles de visée servent à retrouver un point fixe dans la lumière.",
    "L’ouverture montre le pied de la tour au-dessus d’une croûte de gypse. En se décalant vers la gauche on voit l’image de la ville à l’envers.",
    [["visee",511,259,"Trou de visée"],["tour",553,205,"Tour sur le socle"],["faux",180,362,"Ville renversée"],["lit",379,453,"Ancien fond du lac"]],()=>{
      soleil(276,82,39);cielDeFond("M0 278Q95 185 190 252Q386 308 496 246Q597 207 800 257");
      suite(10,i=>{const h=32+79*(.5+.49*sin(14*i)),x=11+i*32;
        for(const s of [-1,1])groupe(x,276,s<0?180:0,()=>{
          r(-11,5,21,h,acier,s<0?or:ciel,1.3);
          tr(`M-12 ${5+h}l12 19 12 -19Z`,s<0?or:ciel,1.3,bois);
        });
      });
      suite(6,i=>tr(`M0 ${270+i*6}q42 5 87 0t89 0t106 1t62 -1`,ciel,2));
      tr("M0 423Q207 397 322 421L627 333 800 373V566H0Z",or,2,sol);
      r(518,148,63,131,pierre,or);toitVue(509,151,82,60);arcade(528,278,45,61,6);
      tr("M375 484V49H731V484H375ZM428 244A121 121 0 1 0 670 244A121 121 0 1 0 428 244Z",or,3,roc);
      o(549,244,131,vide,or);l(512,278,592,278,or,4);
      tag(174,501,"Image dans l’air",ciel);tag(546,522,"Pierre de visée",or);
    },"Vue des colonnes");
  coupe(82,"vires","Les trois rues de la montagne",
    "Hollow Fragment fournit les niveaux de roche et la salle de cristaux. J’ajoute la rue des fours et sa liaison avec les autres vires.",
    "Depuis la vis, chaque palier débouche à l’air libre sur une tablette. Seule la caverne inférieure se prolonge au-delà du puits.",
    [["haut",624,107,"Vire haute"],["ville",611,277,"Fours et marché"],["vis",354,243,"Vis dans le puits"],["cristal",130,425,"Salle des prismes"]],()=>{
      tr("M0 0H491L563 53 757 77 704 132 486 153 505 233 671 253 639 335 518 340 541 420 773 447 680 566H0Z",mauve,2,pierre);
      for(let j=0;j<7;j++)l(0,49+j*71,476,62+j*71,mauve,1);
      r(270,-4,177,500,fond,or);e(167,407,137,93,fond,ciel);
      for(const [x,y,a] of [[91,439,-12],[151,419,11],[197,459,24],[116,471,-16]])
        groupe(x,y,a,()=>{tr("M-12 0V-65L0 -89 16 -62V0Z",ciel,2,eau);l(0,0,0,-89,ciel,2);});
      suite(45,j=>{const a=j*PI/6,x=351+59*cos(a),y=456-j*9;r(x-25,y,54,9,sin(a)>0?bois:acier,or,1);});
      for(const [y,x] of [[87,748],[261,661],[445,745]]){
        r(421,y-51,x-421,55,fond,mur);r(398,y,x-382,15,parquet,or);
        rambarde(x-61,y,78,4,36);
      }
      r(523,189,63,72,bois,or);toitVue(511,193,90,29);arcade(536,259,34,41,5);
      tag(362,535,"Trois paliers ouverts sur le jour",or);
    },"Coupe des vires");
  coupe(83,"cale","Un bateau en travers de la rue",
    "Le navire à quai et la pluie de Port Cove dans Integral Factor donnent le point de départ. Le deuxième navire est à terre.",
    "Des coins bloquent le berceau. Un passage entre deux couples de la coque permet de passer du pavé du port au seuil des halles.",
    [["cale",401,221,"Rue dans la cale"],["cale",199,369,"Coins d’arrêt"],["ville",117,252,"Rue basse"],["haut",670,210,"Vers les cales"]],()=>{
      tr("M0 278H160V471H629V236H800V566H0Z",mur,2,pierre);
      r(44,231,123,48,sol,or);r(651,184,158,47,sol,or);
      for(let j=0;j<2;j++)groupe(j?592:251,453,j?37:-37,()=>{
        r(-32,-121,64,151,parquet,or);tr("M-12 -130H32V-53Z",or,2,bois);
      });
      tr("M128 95Q176 451 401 451Q637 451 672 95Z",or,3,parquet);
      for(let j=0;j<6;j++)tr(`M${139+j*17} 98Q${198+j*13} ${763-63*j} ${661-j*17} 98`,or,1.3);
      tr("M145 176L657 128 648 205 151 257Z",or,2,fond);
      tr("M111 253L689 196L688 219L112 275Z",or,2,bois);
      r(91,74,598,26,parquet,or);
      tr("M371 71V-50H414V71",or,2,bois);
      tr("M306 100Q322 151 402 137T540 100Z",or,1.6,or);
      l(86,258,729,196,vert,3,"7 7");fleche(718,197,-5,vert);
      tag(400,513,"Berceau immobilisé",or);
    },"Coupe transversale");
  coupe(84,"coque","Au creux du fruit",
    "La géologie de grès et les cavités du jeu Hollow Fragment ont inspiré une grotte végétale déposée dans une faille.",
    "La capsule se cale entre les deux bancs de pierre. Une ouverture à chaque bout donne sur le chemin. Les cloisons internes forment un banc.",
    [["graine",111,286,"Fente d’entrée"],["graine",377,383,"Cloison aplatie"],["graine",510,129,"Jour du fruit"],["graine",669,314,"Sortie vers la rive"]],()=>{
      r(0,387,800,208,pierre,mur);
      tr("M84 300Q122 78 358 78Q618 64 727 302L658 280Q571 144 353 135Q213 138 139 300Z",or,2,parquet);
      tr("M72 362Q391 545 751 353L555 351 362 374 224 356Z",or,2,parquet);
      for(const x of [142,214,278,517,565,642])tr(`M${x} 153Q${x<400?x-120:x+120} 269 ${x} 412`,or,7);
      tr("M487 64L541 89 425 365 315 370Z",or,1.2,"#fbd08c49");e(514,116,24,18,fond,or);
      for(const [x,y,a] of [[281,257,-12],[388,171,18],[540,315,38],[413,275,68],[41,195,9],[735,90,25]]){
        groupe(x,y,a,()=>{
          for(let j=-4;j<=4;j++)l(0,0,j*7,-31+j*j*.85,encre,1.5);
          l(0,0,0,31,encre,2);e(0,28,4,9,or,or);
        });
      }
      tr("M0 354H167L327 372H421L638 353H800",vert,4);tag(403,507,"Rive du lit sec",or);
    },"Coupe de la capsule");
  coupe(85,"signaux","Trouver son chemin dans la brume",
    "Le lac et la brume sont repris du guide de Hollow Fragment. Je crée une lanterne dont le feu change de hauteur selon le chemin.",
    "Trois lentilles et une seule flamme par mât. La hauteur du foyer et la forme de la coiffe permettent de s’orienter sans lire la couleur.",
    [["verre",148,156,"Verre à facettes"],["haut",175,74,"Chemin haut"],["feu",400,241,"Rive du lac"],["ligne",661,357,"Passage sur l’eau"]],()=>{
      r(0,441,800,135,lac,ciel);
      for(let i=0;i<3;i++){
        const x=147+253*i,c=[vert,or,encre][i];r(x-14,142,28,348,bois,or);
        r(x-55,86,110,312,acier,mur);r(x-86,436,172,26,parquet,or);
        for(let j=0;j<3;j++){
          const y=141+j*101;o(x,y,39,ombre,or);
          if(i===j){
            tr(`M${x} ${y-31}l31 31 -31 31 -31 -31Z`,c,2,c);
            o(x,y,16,or,encre);tr(`M${x+24} ${y-13}l107 -35v96l-107 -35Z`,c,1.3,c+"31");
          }else l(x-21,y,x+21,y,mur,4);
        }
        if(!i)toitVue(x-76,88,152,59);
        else if(i===1)tr(`M${x-70} 86a70 49 0 0 1 140 0Z`,or,2,bois);
        else r(x-74,66,148,20,bois,or);
        tag(x,517,["Crête","Berge","Levée"][i],c);
      }
    },"Élévation des feux");
  coupe(86,"papillons","La couture du rempart",
    "Le passage entre les ouvrages de défense et le champ évoqué dans Hollow Fragment me suggère un geste de reconstruction.",
    "Des pièces de calcaire en papillon rapprochent visuellement les parements. Un escalier placé sur la face intérieure donne accès au haut du mur.",
    [["joint",209,296,"Ancien mur"],["joint",441,202,"Clef en papillon"],["joint",370,393,"Ligne de rupture"],["ville",636,98,"Chemin de ronde"]],()=>{
      r(0,464,800,102,jardin,vert);
      tr("M48 461V50H106V92H167V50H223V92H281V50H343V92H398V49H461V92H522V49H582V92H640V49H731V462Z",or,2,pierre);
      suite(7,j=>{
        l(48,106+j*52,731,106+j*52,mur);
        for(let i=0;i<5;i++){const x=119+i*124+(j%2)*50;l(x,106+j*52,x,158+j*52,mur);}
      });
      tr("M373 42L404 135 381 212 418 270 382 352 401 463",fond,17);
      for(const [x,y,a] of [[398,127,-9],[392,202,9],[412,278,15],[390,354,-7],[396,413,-11]]){
        groupe(x,y,a,()=>{tr("M-70 -25L0 -9 70 -25 70 25 0 9 -70 25Z",encre,2,pale);l(0,-6,0,6,or,2);});
      }
      suite(46,j=>{const x=(j*337)%800,y=453+55*sin(31*j);l(x,532,x+4,y,vert);o(x+4,y,6,rose,rose);});
    },"Élévation extérieure");
  coupe(87,"tamis","Le tri des œufs de pierre",
    "Graviers et galeries de Hollow Fragment donnent les deux échelles de départ. Le mécanisme est une proposition de promenade.",
    "Chaque étage retient les pierres qui dépassent un certain diamètre. On descend par des galeries latérales en suivant le tri du haut vers le bas.",
    [["tri",276,111,"Première maille"],["tri",572,235,"Passage du milieu"],["tri",347,343,"Petit calibre"],["tri",639,422,"Escalier de visite"]],()=>{
      r(0,0,800,566,pierre,mur);r(109,-1,576,498,fond,or);
      for(let j=0;j<4;j++){
        const y=125+110*j,w=84-19*j,k=3+j*2,v=420/k;
        r(116,y+2,46,19,bois,or);
        for(let i=0;i<k;i++){
          r(164+i*v,y,v-w,20,parquet,or);
          if((i+j)%3!==0)o(164+(i+1)*v-w/2,y-w*.24,w*.57,j%2?acier:bois,pale);
          else{l(164+(i+1)*v-w/2,y-22,164+(i+1)*v-w/2,y+39,ciel,2,"6 5");}
        }
        r(585,y,91,20,bois,or);rambarde(590,y,83,3,28);
        if(j<3)escal(596,y+19,64,90,8);
      }
      l(581,0,581,499,mur,3);tag(387,529,"Salle de tri",or);
    });
  coupe(88,"racine","Les deux vies du cloître",
    "Une ruine centrale dans les marais est signalée par le guide de Hollow Fragment. Sa forme et la nouvelle rue sont des choix libres.",
    "Les bouleaux prennent appui sur le haut des voûtes. La passerelle portée par ses propres pieux rejoint la rue de bois du quartier habité.",
    [["arches",200,238,"Pierre de l’arcade"],["arches",449,134,"Lit des racines"],["tronc",277,84,"Bouleau de la nef"],["ville",626,324,"Chemin sur pilotis"]],()=>{
      r(0,399,800,168,lac,ciel);
      for(let x of [25,251,477])arcade(x,450,243,302,26,ciel,pierre);
      for(const x of [264,492]){
        tr(`M${x} 153l-5 -54 26 -49 -6 -76`,pale,13);
        for(let j=0;j<12;j++){
          const d=j%2?1:-1;tr(`M${x} 128q${d*j*17} 18 ${d*j*10} 60t${d*(j-4)*7} ${64+56*sin(j*91)}`,vert,2.4);
          l(x-1,132-j*9,x+5,128-j*9,fond,1.9);
        }
        for(const y of [65,34,11])for(const s of [-1,1])o(x+56*s+17*cos(y),y,32+15*sin(y),pres,vert);
      }
      for(let i=0;i<6;i++)support(431+61*i,360,113,10);
      r(407,352,398,21,acier,ciel);rambarde(413,351,387,17,35);
      suite(24,i=>{const x=21+(i*79)%754,y=429+(i*111)%124;reflet(x,y,47,2);o(x-7,y-7,4,or,or);});
    },"Façade sur l’eau");
  coupe(89,"cours","La diagonale des tours",
    "Deux sources, deux tours et un passage dans les airs sont indiqués pour Hollow Fragment. Les hauteurs et les minéraux sont de projet.",
    "On entre dans la galerie par la tour bleue. La pente accompagne la descente vers la tour courte. Les deux eaux restent séparées au fond.",
    [["haute",677,99,"Tour d’azur"],["haute",394,206,"Passage aérien"],["tour",116,220,"Tour d’ocre"],["bas",367,455,"Deux lits distincts"]],()=>{
      cielDeFond("M-5 283L204 350 367 473 478 447 572 348 805 277");
      tr("M0 370H217L277 436 320 480H497L575 393H800V566H0Z",mur,2,pierre);
      r(321,451,63,38,bois,or);r(411,451,71,38,lac,ciel);
      reflet(363,462,41,2,or);reflet(453,462,36,2);
      tr("M29 375L63 178H186L220 375Z",or,2,parquet);
      tr("M41 179Q117 66 205 179Z",or,2,bois);o(120,126,9,or,or);
      r(634,91,99,302,acier,ciel);toitVue(626,90,116,76,eau);
      for(let i=0;i<5;i++){r(663,135+i*52,37,29,ombre,ciel);r(86,188+i*35,57,20,fond,or);}
      groupe(172,262,-8,()=>{
        r(0,-75,485,75,ombre,or);rambarde(0,0,485,21,24);
        suite(12,i=>support(6+43*i,-72,55,7));
        r(-8,-88,503,15,parquet,or);
      });
      tag(402,525,"Regard vers le nord",ciel);
    },"Coupe de la galerie");
  coupe(90,"verger","La pomme qui tombe du pré",
    "Les terres en l’air du jeu Hollow Fragment m’inspirent deux niveaux d’un même verger. La toile accompagne les fruits jusqu’au village.",
    "Le reposoir de la route haute est à portée du pont. Sous les racines, le chemin au sol demeure libre sur toute la largeur du dessin.",
    [["portail",221,137,"Motte suspendue"],["ombre",118,277,"Route inclinée"],["ville",554,271,"Manche de toile"],["ville",679,414,"Tonneau de réception"]],()=>{
      cielDeFond("M0 375Q196 234 339 343Q583 275 800 371");
      tr("M0 379L103 390Q256 507 408 451L800 456V566H0Z",vert,2,jardin);
      tr("M157 133Q285 157 558 132Q503 260 296 200L225 240Z",or,2,pierre);
      for(const x of [235,283,343,419,472])tr(`M${x} 186l18 37 -23 27 9 23`,bois,4);
      for(const x of [257,377,492]){
        l(x,85,x,143,bois,11);o(x,65,57,pres,vert);
        for(let i=0;i<6;i++)o(x+39*cos(i),64+38*sin(i),7,rose,rose);
      }
      tr("M0 385Q142 309 236 140",or,16);
      tr("M0 353Q115 305 219 115",or,2);
      r(406,320,191,133,parquet,or);toitVue(378,322,245,88);
      tr("M541 121Q506 218 619 212Q655 226 570 247Q533 271 630 300Q675 314 688 385",or,21);
      tr("M541 121Q506 218 619 212Q655 226 570 247Q533 271 630 300Q675 314 688 385",bois,16);
      r(638,373,106,82,bois,or);o(598,219,8,rose,rose);o(684,354,9,rose,rose);
      for(const y of [390,431])l(634,y,748,y,or,3);
      tag(328,519,"Passage sous les racines",vert);
    });
  coupe(91,"email","Les fleurs de l’escalier",
    "Le jardin enclos, le bassin, la façade arrondie et les deux escaliers viennent d’Integral Factor. L’ornement en porcelaine est inventé.",
    "Une branche bleue se prolonge sur les marches. Les deux volées longent les murs puis se rejoignent devant les baies du balcon.",
    [["ville",294,174,"Balcon central"],["ville",196,333,"Volée de gauche"],["ville",597,335,"Rameau d’émail"],["fontaine",407,461,"Jets réunis"]],()=>{
      r(0,421,800,159,sol,mur);tr("M244 417V75Q397 5 556 75V417Z",pale,2,pierre);
      for(const x of [271,367,463]){arcade(x,218,67,133,9,encre,acier);l(x+33,117,x+33,211,ciel);}
      arcade(349,421,100,139,14,encre,acier);
      r(211,219,378,23,pierre,encre);rambarde(218,218,364,18,31);
      for(let j=0;j<2;j++){
        for(let i=0;i<16;i++){
          const a=i/15,x=261-181*sin(a*1.6),u=j?800-x:x,y=222+12.7*i;
          r(u-74,y,148,15,acier,encre,1);
          e(u+14*cos(i*.64),y+7,7,4,ciel,ciel);l(u-63,y+15,u-63,y-20,encre,2);
        }
      }
      e(400,495,140,41,acier,pale);e(400,486,131,33,lac,ciel);
      for(const x of [262,309,491,538])tr(`M${x} 482Q${x} 359 400 417`,ciel,2);
      l(400,417,400,485,ciel,4);
    },"Façade sur la cour");
  coupe(92,"spirale","L’adresse du dernier balcon",
    "La descente en spirale de Hollow Fragment guide le dessin. Les trois tours et la disposition des rues sont inventés.",
    "Au long de la spirale le rayon diminue de 306 m par tour. Les quatre traverses rejoignent les adresses de même orientation par des escaliers.",
    [["haut",301,483,"Rebord"],["ville",544,345,"Arcades rouges"],["laiton",433,172,"Coupe du nord"],["fond",414,290,"Dernier tournant"]],()=>{
      function p(t){
        const a=(38+15*t)*PI/180,d=(75.5-.936*t)*3.13;
        return [388+d*cos(a),279+d*sin(a)];
      }
      o(388,279,253,pierre,mur);o(388,279,42,fond,or);nord();
      for(const j of [5,11,17,23])voie("M"+p(j)+"L"+p(j+48),10,vert,pres);
      let route="M"+p(0);for(let t=.25;t<=72;t+=.25)route+="L"+p(t);
      voie(route+"L388 279",18,or,bois);
      for(let j=0;j<71;j++)if(j%6!==5)groupe(...p(j),38+15*j,()=>{
        r(12,-5,9,10,j%4?rose:sol,or,1);l(0,-4,0,4,encre,1);
      });
      o(388,279,12,acier,or);tag(658,494,"Entrée",or);l(600,474,576,429,or);
      tag(116,84,"Escaliers",vert);l(142,112,224,210,vert);
    },"Plan des trois spires");
  coupe(93,"navette","Le sol passé dans la navette",
    "Le guide de Hollow Fragment offre une plaine fracturée. Les amarres du métier distinguent ici le passage à pied des grandes lignes de tension.",
    "Au-dessus de la faille, trois nappes de fibres portent le passage. Un cordage de chaque côté précède le point d’attache dans l’herbe.",
    [["faille",141,103,"Prairie haute"],["pont",400,241,"Tablier de chanvre"],["pont",646,126,"Retour de l’amarre"],["bas",433,463,"Passage sous les fils"]],()=>{
      tr("M0 164H168L237 347 337 484H508L563 298 627 174H800V566H0Z",ciel,2,acier);
      for(let j=0;j<7;j++){
        tr(`M${18+j*22} 198L${188+j*11} 381`,ciel,1.3);
        tr(`M${645+j*22} 198L${544+j*11} 399`,ciel,1.3);
      }
      r(0,127,162,52,jardin,vert);r(637,127,163,52,jardin,vert);
      tr("M45 178Q402 312 759 178",or,17);
      tr("M53 118Q402 252 751 118",or,4);
      for(let j=0;j<=32;j++){
        const a=j/32,x=54+696*a,y=118+268*a*(1-a);
        l(x,y-5,x,y+65,or,2);l(x-7,y+53,x+4,y+67,bois,4);
      }
      for(const x of [70,728]){pilier(x,183,94,15);o(x,120,23,vide,or,6);}
      tr("M189 241L595 324 M617 235L229 344",pale,4);
      r(319,476,198,33,sol,or);tag(397,533,"Voie basse",ciel);
    });
  coupe(94,"ligne","La ligne qui se referme",
    "Porte et bande rouge viennent du décor d’Integral Factor. Je reporte la couleur sur des arbres du bois sombre, jusqu’au passage de la chute.",
    "En se plaçant dans la fourche on aligne les marques. Décalé de trois pas, on voit de nouveau les intervalles entre les troncs.",
    [["oeil",65,151,"Fourche de visée"],["noir",325,126,"Troncs du premier rang"],["porte",637,146,"Porte du bois"],["noir",455,373,"Décalage des troncs"]],()=>{
      function aspect(y,dx){
        r(17,y,766,228,jardin,vert);
        r(552,y+32,177,177,pierre,mur);arcade(585,y+208,110,162,17,or,pierre);
        r(600,y+107,76,102,bois,or);r(563,y+119,154,17,rose,rose);
        for(let i=8;i>=0;i--){
          const w=48+.8*(8-i),x=115+50*i+(i-4)*dx,z=y+(i-5)*dx*.62;
          r(x,y+15+(i%3)*12,w,202-i%3*12,parquet,bois);
          l(x+13,y+64,x+13,y+182,or,1.4);
          r(x,z+119,w,17,rose,rose);
        }
        tr(`M53 ${y+207}v-70l-19 -27 M53 ${y+137}l32 -29`,or,6);
      }
      aspect(18,0);aspect(320,12);
      tag(400,283,"Au repère, puis trois pas de côté",or);
    },"Étude de visibilité");
  coupe(95,"resine","Le soleil de la forêt basse",
    "Le canyon, la grotte et la forêt de Hollow Fragment donnent les trois moments du parcours. J’installe le couvert sous la lèvre du canyon.",
    "Deux puits d’air restent ouverts à côté des alvéoles d’ambre. Le chemin entre dans l’ombre puis rejoint les arbres sous le deuxième puits.",
    [["surplomb",610,157,"Fenêtre de résine"],["galerie",250,230,"Descente"],["ville",501,410,"Forêt basse"],["balcon",682,324,"Balcon de la veine"]],()=>{
      soleil(443,48,23);
      tr("M0 166L258 130 513 107 763 133 800 131V566H0Z",mur,2,pierre);
      tr("M0 180Q174 148 275 196L423 224Q590 153 739 205L683 419 334 471 248 353 0 271Z",mauve,1.8,fond);
      for(const [x,w] of [[292,91],[438,27],[555,105],[692,25]]){
        const c=w<31?fond:bois;r(x,108,w,115,c,or);
        if(w>31){
          e(x+w*.49,167,w*.25,39,or,pale);
          tr(`M${x} 219L${x-154} 456H${x-27}L${x+w} 219Z`,or,1,"#e8b04454");
        }
      }
      tr("M0 267L223 286 344 454 661 415",or,6);
      for(let j=0;j<11;j++)cime(349+j*31,454-j*4,148+59*sin(j*3.47));
      r(626,333,128,21,parquet,or);rambarde(631,334,106,5,39);
      tag(157,93,"Vent du canyon",pale);tag(387,515,"Couvert à l’abri du vent",vert);
    });
  coupe(96,"orgue","La voûte aux cent lames",
    "Les verrous et la salle des épées sont signalés dans Hollow Fragment. Les lames sans tranchant deviennent ici un décor de façade intérieure.",
    "Quatre groupes de vingt-cinq lames graduées reposent au-dessus du soubassement. Deux rails en retrait isolent le chemin et son entrée dans la tour.",
    [["nef",134,270,"Lames latérales"],["nef",306,375,"Gardes dorées"],["nef",409,415,"Départ du passage"],["tour",411,241,"Baie de la tour"]],()=>{
      r(0,387,800,189,pierre,mur);arcade(24,404,752,387,29,or,acier);
      arcade(326,430,148,259,15,or,pierre);
      for(let i=0;i<100;i++){
        const j=i%25,k=Math.floor(i/25),x=54+5.23*j+k*134+(i>=50?164:0),
          h=83+max(0,177-Math.abs(x-400)*.51)+23*sin(j*PI/24),y=383-12*cos(k*TAU/4);
        tr(`M${x-2} ${y}v-${h}l2 -13 2 13v${h}Z`,i%5?pale:or,.8,acier);
        l(x-3,y,x+3,y,or,2);l(x,y,x,y+11,rose,1.7);
      }
      for(const x of [37,488]){r(x,414,274,37,pierre,or);rambarde(x,462,271,17,28);}
      tr("M335 404L259 566H539L462 404",or,2,parquet);
      tag(401,527,"Passage libre",or);
    },"Élévation de la nef");
  coupe(97,"voute","Quatre jours puis la nuit",
    "Les volumes funéraires à plusieurs niveaux reprennent un motif de Hollow Fragment. Leur nombre et la seconde voûte sont inventés.",
    "Le puits de gauche distribue un jour décroissant. À sa droite, les conduits renvoient le ciel vers une plaque percée au-dessus de la galerie.",
    [["lys",100,88,"Terrasse du jour"],["oeil",221,238,"Faisceau traversant"],["voute",589,362,"Plaque de bronze"],["voute",573,471,"Voûte étoilée"]],()=>{
      r(-1,89,802,479,pierre,mur);
      for(let i=0;i<4;i++){
        const y=108+105*i;
        r(33,y,365,82,fond,acier);r(150+i*9,y-23,145-18*i,26,fond,mur);
        for(let x of [49,310]){arcade(x,y+81,72,78,7,ciel,acier);r(x+9,y+62,53,18,acier,or);}
      }
      tr("M140 26H297L243 508H207Z",or,1,"#efe2ad52");
      tr("M418 507V426Q425 273 765 375V507Z",ciel,2,fond);
      for(let i=0;i<3;i++)tr(`M${489+i*101} 92L${547+i*68} 346`,or,12);
      tr("M416 427Q468 293 765 385",or,9);
      for(let i=0;i<59;i++){
        const x=456+(i*137)%291,y=390+(i*37)%95;
        o(x,y,1+(i%3)*.65,or,or,1);
      }
      suite(11,i=>{l(54+i*59,88,45+i*59,55,vert,2);o(44+i*59,52,5,pale,pale);});
      l(0,90,800,90,vert,3);tag(392,538,"Galerie de nuit",ciel);
    },"Coupe dépliée");
  coupe(98,"portiques","Deux tours puis trois",
    "Les jeux donnent deux lectures différentes. Le diagramme teste comment une ligne de trois portiques peut ne donner que deux silhouettes.",
    "En or, la vue de l’avenue. La porte large couvre toute la largeur de la dernière. En bleu, une seconde station vers laquelle les trois façades sont dégagées.",
    [["deux",63,238,"Avenue des deux tours"],["trois",568,89,"Station latérale"],["deuxieme",547,364,"Porte large"],["dos",633,347,"Dernière porte"]],()=>{
      // Les coordonnées suivent les ancrages arrondis du disque. Échelle des deux axes identique.
      const pt=(x,y)=>[713+.746*x,355+.746*y],A=pt(-874,-157),B=pt(-202,-302);
      const tours=[[-537.5,16.5,17],[-235.5,22.5,50],[-112,13,13]];
      const coin=(x,y)=>pt(x,y).join(" ");
      r(0,0,800,565,jardin,vert);nord();
      for(let i=0;i<9;i++)l(0,355-61*i,800,355-61*i,mur,.55);
      l(0,355,800,355,encre,1.4,"12 5");
      tr("M"+A+"L"+coin(-213,-50)+"L792 356L792 479L"+coin(-258,50)+"Z",or,1.8,"#eeb24c35");
      for(const [x,w,h] of tours){
        const angles=[pt(x-w,h),pt(x+w,h),pt(x-w,-h),pt(x+w,-h)].sort(([s,t],[u,v])=>(s-B[0])/(t-B[1])-(u-B[0])/(v-B[1]));
        for(const z of [angles[0],angles[3]])l(...B,...z,ciel,1.8,"5 5");
        r(...pt(x-w,-h),2*w*.746,2*h*.746,parquet,or,2);
        l(...pt(x-w,0),...pt(x+w,0),or,5);
      }
      for(const [u,v] of [[-521,-17],[-554,17],[-125,-13],[-99,13]])l(...A,...pt(u,v),or,1.3);
      o(...A,10,or,or);o(...B,10,ciel,ciel);
      tag(166,451,"Deux silhouettes",or);
      tag(269,68,"Trois silhouettes",ciel);
      cote(312,502,538,502,"303 m");
    },"Plan des lignes de vue");
  coupe(99,"quatrevingt","Là où montent les couleurs",
    "La ville puis la cour viennent de Hollow Fragment. Des marches d’Integral Factor je garde la lumière. Le ruban et les fils sont inventés.",
    "Chaque plateau traversé est évoqué par une ligne dans le sol. La dernière monte à la verticale et change de matière au seuil du 100.",
    [["naissance",134,481,"Entrée des couleurs"],["cour",514,349,"Fils de pierre"],["tour",415,223,"Perron doré"],["tour",439,75,"Ruban du centième"]],()=>{
      tr("M0 75H800V249H0Z",mur,2,pierre);
      arcade(267,259,266,244,27,or,pierre);arcade(301,247,198,198,17,or,acier);
      for(const x of [38,152,564,678])arcade(x,240,93,164,13,pale,acier);
      for(let j=0;j<13;j++)r(335-4*j,179+j*7,130+8*j,7,bois,or,1.6);
      tr("M298 268L11 566H790L502 268Z",or,2,sol);
      for(let i=0;i<99;i++){
        const s=(i-49)/49,c=[or,ciel,vert,rose,mauve,pale][i%6];
        tr(`M${400+387*s} 566Q${400+173*s} 416 ${400+101*s} 271`,c,i%11?1:2.5);
      }
      tr("M402 267Q424 199 394 148Q345 97 438 51Q492 32 467 -8H501Q518 54 453 75Q384 100 414 141Q435 191 402 267Z",rose,2,"#c73b43");
      tag(131,304,"99 lignes",or);tag(653,305,"Vers le 100",rose);
    },"Perspective de la cour");
}
if(typeof module!=="undefined")module.exports=esquisses;
else window.Esquisses=esquisses;

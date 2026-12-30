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
}
if(typeof module!=="undefined")module.exports=esquisses;
else window.Esquisses=esquisses;

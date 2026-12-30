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
}
if(typeof module!=="undefined")module.exports=esquisses;
else window.Esquisses=esquisses;

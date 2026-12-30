"use strict";
/* Comparer les trois lectures des hauteurs, puis fournir au lecteur indépendant
   des relevés produits avec les fonctions qui tournent dans le navigateur. */
const path=require("node:path"),fs=require("node:fs"),z=require("node:zlib");
const assert=require("node:assert/strict");
const Geo=require("../../../docs/cartes/lecteur/geometrie.js");
const rep=path.resolve(__dirname,"../../../docs/cartes");
const brut=p=>fs.readFileSync(p);
const texte=p=>brut(p).toString("utf8");
const charge=(p,nom)=>{
  const src=texte(p).split("window."+nom+"=")[1].trim();
  return JSON.parse(src.slice(0,-1));
};
function lire(n){
  const k=String(n).padStart(3,"0"),dossier=path.join(rep,k+(+n===58?"-v2":"-v1"),"donnees");
  const fichier=f=>path.join(dossier,f);
  const a=JSON.parse(z.gunzipSync(Buffer.from(charge(fichier("atlas.js"),"EDITION"),"base64")));
  const grille=charge(fichier("hauteurs.js"),"MNT");
  const raw=Geo.decoder(grille),h=Geo.relief(grille,raw);
  const b=z.gunzipSync(brut(fichier("hauteurs.r16.gz")));
  assert.equal(Buffer.compare(b,Buffer.from(raw.buffer)),0,"Relief R16 différent de la lecture compacte");
  const t=brut(fichier("hauteurs.png"));
  assert.equal(t.readUInt32BE(16),grille.n);assert.equal(t.readUInt32BE(20),grille.n);
  assert.equal(t.readUInt16BE(24),4096,"PNG gris 16 bits");
  let parts=[];
  for(let i=8;i<t.length;){
    const l=t.readUInt32BE(i);
    const v=t.subarray(i+4,i+8+l);
    assert.equal(z.crc32(v),t.readUInt32BE(i+l+8));
    if(t.toString("ascii",i+4,i+8)==="IDAT")parts.push(t.subarray(i+8,i+8+l));
    i+=l+12;
  }
  const pixels=z.inflateSync(Buffer.concat(parts)),N=grille.n;
  assert.equal(pixels.length,N*(N*2+1));
  assert.equal(grille.rayon,a.rayon);assert.equal(N,1+a.rayon/5);assert.equal(grille.zero,6400);
  let min=65535,max=0,sols=0;
  for(let j=0;j<N;j++){
    assert.equal(pixels[j*(2*N+1)],0,"Filtre du PNG");
    for(let i=0;i<N;i++){
      const l=i+j*N,u=raw[l],dedans=(i*10-a.rayon)**2+(j*10-a.rayon)**2<=a.rayon*a.rayon;
      if(u!==pixels.readUInt16BE(2*l+1+j)||dedans!==!!u)throw Error(k+" sol différent "+i+","+j);
      if(u){sols++;min=Math.min(min,u);max=Math.max(max,u);}
    }
  }
  assert.equal((min-6400)/100,grille.minimum);assert.equal((max-6400)/100,grille.maximum);
  assert.equal(z.gunzipSync(Buffer.from(charge(fichier("semis.js"),"SEMIS"),"base64")).length,raw.length);
  const source=brut(path.join(dossier,"../ambiances.webp"));
  const vues=Buffer.from(charge(fichier("ambiances.js"),"AMBIANCES").split(",")[1],"base64");
  assert.equal(Buffer.compare(source,vues),0,"Feuille de peintures hors ligne");
  assert.deepEqual(a.haltes.map(v=>v.id).sort(),[...a.vues].sort(),"Étapes du voyage illustré");
  const image=Buffer.from(charge(fichier("paysage.js"),"PAYSAGE").split(",")[1],"base64");
  assert.equal(image.toString("ascii",8,12),"WEBP");assert.equal(image.readUInt32LE(4)+8,image.length);
  return {a,h,sols,grille};
}
function relations({a,h,grille,sols}){
  assert.deepEqual(require("./axes.cjs").conflits(a,.5),[],"Une voie de surface traverse une emprise bâtie");
  const p=id=>a.sites.find(v=>v.id===id);
  const dist=(i,j)=>Math.hypot(p(i).x-p(j).x,p(i).y-p(j).y);
  function pointDeVue(depart,arrivee){
    const dp=p(depart),ar=p(arrivee),z=h(dp.x,dp.y)+1.6;
    assert.equal(dp.y,ar.y);
    // Ligne de vue topographique vers le haut du fût, sans végétation ni constructions.
    const delta=ar.x-dp.x;
    for(let i=10;i<Math.abs(delta)-ar.rayon;i+=10){
      const f=i/Math.abs(delta),x=dp.x+delta*f;
      assert.ok(h(x,dp.y)<z+(95-z)*f,"Ligne de crête sur la visée depuis "+depart);
    }
  }
  for(const v of a.voies.filter(v=>["canal","barque","nage"].includes(v.mode))){
    // À un mètre au plus, chercher une remontée du terrain loin de chaque quai.
    const ds=v.trace.slice(1).map(([x,y],i)=>Math.hypot(x-v.trace[i][0],y-v.trace[i][1]));
    const longueur=ds.reduce((s,d)=>s+d,0);
    let s=0;
    for(const [i,t] of ds.entries()){
      const [x,y]=v.trace[i],[u,w]=v.trace[i+1],b=Math.ceil(t);
      for(let j=0;j<b;j++){
        const f=(j+.5)/b,abscisse=s+t*f;
        const z=h(x+f*(u-x),y+f*(w-y));
        if(z==null||z>2.5&&Math.min(abscisse,longueur-abscisse)>12)
          throw Error(v.titre+" · hauteur à contrôler à "+Math.round(abscisse)+" m");
      }
      s+=t;
    }
  }
  switch(a.etage){
    case 3:
      assert.deepEqual(["tronc-n","tronc-se","tronc-so"].map(k=>p(k).rayon),[15,15,15]);
      assert.equal(p("camp-sud").rayon,25);
      assert.equal(a.objets.filter(([k,x,y])=>k==="tente"&&Math.hypot(x-p("camp-sud").x,y-p("camp-sud").y)<25).length,19);
      break;
    case 5:{
      for(const entree of ["bas","haut"])assert.ok(Math.abs(dist("tour",entree)-p("tour").rayon)<.01,"Porte écartée du fût");
      const {x,y,rayon:r}=p("dedale");
      assert.ok(Math.abs(Math.hypot(x,y,r)-a.rayon)<.01,"Corde du mur avant la limite du disque");
      assert.ok(Math.abs(r-1609.344/3)<.01,"Rayon du dédale");
      assert.ok(dist("mur","dedale")>=r-1&&dist("mur","dedale")<=r+1);
      const haute=a.voies.find(v=>v.etapes.includes("haut")&&v.mode!=="combiné");
      assert.ok(haute.etapes.indexOf("mur")<haute.etapes.indexOf("balcon")&&haute.etapes.indexOf("balcon")<haute.etapes.indexOf("haut"));
      break;
    }
    case 10:
      assert.equal(a.objets.filter(([m])=>m==="cuve").length,3);
      assert.equal(a.objets.filter(([m])=>m==="echoppe").length,1);
      assert.equal(p("champs").origine,"projet");
      assert.deepEqual(a.horsPlan.map(q=>q.nom),["Château des Mille Serpents"]);
      assert.equal(p("tour").lectures.length,0);
      break;
    case 36:
      assert.equal(p("place").dessin,"triangle");
      assert.equal(a.objets.filter(([m])=>m==="tuyau").length,7);
      assert.equal(a.objets.filter(([m])=>m==="nervure").length,12);
      assert.equal(a.objets.some(([m])=>m==="banc"),false);
      assert.deepEqual(a.sites.flatMap(s=>s.fans),["F130","F131"]);break;
    case 65:
      assert.equal(a.objets.filter(([m])=>m==="soupirail").length,3);
      assert.deepEqual(["haute","moyenne","basse"].map(k=>h(p(k).x,p(k).y)),[48,30,12]);break;
    case 66:{
      const domaines=[];
      for(const [type,span,pts] of a.formes){
        if(type!=="voute")continue;
        assert.equal(pts.length,2);
        const [[x,y],[u,v]]=pts;
        assert.ok((x===u)!==(y===v),"Chaque nef possède un axe horizontal ou vertical");
        const rx=x===u?span/2:0,ry=y===v?span/2:0;
        const A=Math.min(x,u)-rx,B=Math.min(y,v)-ry,C=Math.max(x,u)+rx,D=Math.max(y,v)+ry;
        for(const X of [A,C])for(const Y of [B,D])assert.ok(Math.hypot(X,Y)<a.rayon,"Angle de voûte hors plateau");
        for(const [x0,y0,x1,y1] of domaines)assert.ok(x1<=A||x0>=C||y1<=B||y0>=D,"Nefs superposées");
        domaines.push([A,B,C,D]);
      }
      assert.equal(domaines.length,39);
      assert.equal(p("passerelle").x,p("rose").x);
      break;
    }
    case 46:assert.equal(dist("coude","sortie"),30);break;
    case 47:
      assert.equal(dist("floria","portail"),0);
      assert.ok(p("foret").y<p("floria").y&&p("floria").y<p("souvenirs").y);break;
    case 48:
      assert.equal(p("roue").x,p("atelier").x);
      assert.ok(p("roue").y>p("atelier").y);
      assert.deepEqual(a.sites.filter(q=>q.dessin==="roue"&&q.y<0).map(q=>q.id),["roues","aval"]);break;
    case 50:{
      const axes=new Set();
      for(const v of a.voies.filter(v=>v.mode==="rue"))v.trace.forEach(([x,y],i)=>{
        if(x||y)return;
        for(const t of [v.trace[i-1],v.trace[i+1]])if(t)axes.add([Math.sign(t[0]),Math.sign(t[1])].join());
      });
      assert.deepEqual([...axes].sort(),["-1,0","0,-1","0,1","1,0"]);break;
    }
    case 55:{
      const t=a.voies.find(v=>v.mode!=="combiné"&&v.etapes.includes("lacets")).trace;
      const marche=t.slice(1).reduce((s,[x,y],i)=>s+Math.hypot(x-t[i][0],y-t[i][1]),0);
      let penteForte=0;
      for(let i=1;i<t.length;i++){
        const [x,y]=t[i-1],[u,v]=t[i],d=Math.hypot(u-x,v-y);
        if(Math.abs(h(u,v)-h(x,y))>.22*d)penteForte+=d;
      }
      assert.ok(penteForte<80,"Contrôler le raccord des lacets de la montagne à la pente");
      assert.ok(Math.abs(marche-5000)<2);assert.ok(p("tour").x<p("porte").x);
      assert.ok(h(p("montagne").x,p("montagne").y)>=93);assert.ok(p("puits").rayon>=5);
      pointDeVue("porte","tour");break;
    }
    case 57:assert.ok(dist("place","fontaine")>150);break;
    case 58:assert.ok(a.esquisse&&!a.horsSerie&&a.sites.every(q=>q.origine!=="œuvre"));break;
    case 61:{
      let eau=0;
      for(let y=-grille.rayon;y<=grille.rayon;y+=10)
        for(let x=-grille.rayon;x<=grille.rayon;x+=10)if(h(x,y)===1)eau++;
      assert.ok(eau/sols>.8);break;
    }
    case 72:assert.ok(p("tour").x>p("terrasse").x);pointDeVue("terrasse","tour");break;
    case 74:assert.equal(h(310,-120)-h(310,-110),3);break;
    case 75:assert.ok(dist("colisee","dome")>1000&&dist("dome","tour")<p("tour").rayon);break;
    case 100:{
      assert.ok(!p("tour")&&!p("sortie"));
      for(const [id,t] of [["sommet","fleche"],["aile","pignons"]]){
        const v=a.objets.find(q=>q[0]===t);assert.deepEqual(v.slice(1,3),[p(id).x,p(id).y]);
      }
      assert.equal(a.objets.filter(q=>q[0]==="galerie").length,12);
      assert.equal(a.formes.filter(q=>q[0]==="parterre").length,2);
      assert.equal(h(p("rupture").x,p("rupture").y),5);
      const traverses=a.formes.filter(q=>q[0]==="passerelle");
      assert.equal(traverses.length,2);
      for(const [,w,[u,v]] of traverses){
        assert.ok(h(...u)>18&&h(...v)>34&&h((u[0]+v[0])/2,(u[1]+v[1])/2)===5);
        assert.ok(w>=7);
      }
      for(const id of ["rosier","haies","parterre"])
        assert.ok(a.voies.some(v=>v.etapes.includes(id)&&v.mode==="dalles"));
      break;
    }
  }
}
function ruelles({a,h}){
  assert.deepEqual(require("./axes.cjs").conflits({...a,voies:a.rues},.5),[],"Une rue empiète sur le bâti");
  const bilan={rues:0,metres:0,passerelles:0,echantillons:0};
  for(let [i,v] of a.rues.entries()){
    const pont=v.mode==="passerelle";
    assert.ok(["rue","quai","passerelle"].includes(v.mode)&&v.largeur>0&&v.trace.length>=2);
    bilan.rues++;if(pont)bilan.passerelles++;
    let base=Infinity;
    for(let j=1;j<v.trace.length;j++){
      const [x,y]=v.trace[j-1],[u,b]=v.trace[j],l=Math.hypot(u-x,b-y),m=Math.ceil(l);
      assert.ok(l>0&&Math.hypot(x,y)<=a.rayon&&Math.hypot(u,b)<=a.rayon);
      bilan.metres+=l;
      for(let k=0;k<=m;k++){
        const f=k/m,z=h(x+(u-x)*f,y+(b-y)*f);
        if(z==null)throw Error(a.etage+" · rue hors du relief "+i);
        base=Math.min(base,z);bilan.echantillons++;
      }
    }
    if(!pont&&base<=1.05)throw Error(a.etage+" · rue à fleur d’eau "+i+" · "+JSON.stringify(v.trace.slice(0,2)));
    if(pont&&base>1.5)throw Error(a.etage+" · passerelle loin de l’eau "+i);
  }
  if(a.etage===4){
    assert.equal(bilan.passerelles,20,"Rovia · passerelles des quatre quartiers");
    assert.ok(a.rues.some(v=>v.mode==="quai"));
    const v=a.voies.find(v=>v.mode==="canal"&&v.etapes.includes("chantier"));
    assert.equal(v.largeur,4.6);
    const tour=a.voies.find(v=>v.mode==="barque"&&v.etapes.includes("theatre"));
    assert.deepEqual(tour.trace[0],tour.trace.at(-1));
    assert.deepEqual(tour.etapes,["rovia","theatre","marche","logis","rovia"]);
  }
  if(a.etage===6){
    assert.equal(bilan.passerelles,4,"Suribus · quatre franchissements secondaires");
    assert.equal(a.rues.filter(v=>v.mode==="quai").length,2,"Une rue sur chaque rive");
    assert.equal(a.formes.filter(([m])=>m==="passerelle").length,0,"Ancien dessin à retirer");
  }
  return bilan;
}
// Test de projet en plan. Les portails et les petits repères ne sont pas
// des toitures. Les édifices flottants du 004 et la plateforme de Harin
// sont contrôlés à part. La grille de 10 m ne dit rien des pilotis.
function assises({a,h}){
  const {min,max,sin,cos,hypot,PI,abs}=Math;
  const volumes=[],lieux=Object.fromEntries(a.sites.map(p=>[p.id,p]));
  let surEau=0;
  for(const [type,x,y,w,b,angle] of a.objets){
    if(["arbre","portail","statue","puits","fontaine","horloge","borne","pilier"].includes(type))continue;
    const t=angle*PI/180,c=cos(t),s=sin(t),rond=a.disques.includes(type);
    const rayon=rond?w/2:hypot(w,b)/2;
    const profil=rond?Array.from({length:16},(_,i)=>[rayon*cos(i*PI/8),rayon*sin(i*PI/8)]):
      [[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>[i*c*w/2-j*s*b/2,i*s*w/2+j*c*b/2]);
    const sol=profil.map(([u,v])=>h(x+u,y+v));
    sol.push(h(x,y));
    const nom=a.etage+" · "+type+" ("+x+", "+y+")";
    assert.ok(sol.every(Number.isFinite),nom+" en dehors du terrain");
    const proche=id=>hypot(x-lieux[id].x,y-lieux[id].y)<=lieux[id].rayon;
    const humide=(a.etage===4&&(proche("usco")||proche("poisson")||proche("chantier")))||
      (a.etage===7&&proche("harin"));
    if(humide)surEau++;
    assert.equal(min(...sol)<=1.05,humide,nom+" vérifier la rive");
    const diff=max(...sol)-min(...sol);
    assert.ok(diff<=max(3,.22*hypot(w,b)),nom+" dénivelé "+diff.toFixed(2)+" m");
    volumes.push({nom,x,y,w,b,rond,rayon,c,s});
  }
  // Tri selon l'extrémité gauche du cercle circonscrit. Pour les
  // rectangles, tester les projections sur les deux paires de normales.
  const touche=(p,q)=>{
    const dx=p.x-q.x,dy=p.y-q.y;
    if(hypot(dx,dy)>=p.rayon+q.rayon)return false;
    if(p.rond&&q.rond)return true;
    if(p.rond||q.rond){
      if(q.rond)[p,q]=[q,p];
      return hypot(max(0,abs(dx*q.c+dy*q.s)-q.w/2),max(0,abs(dx*q.s-dy*q.c)-q.b/2))<p.rayon;
    }
    const demi=(m,u,v)=>(abs(m.c*u+m.s*v)*m.w+abs(m.s*u-m.c*v)*m.b)/2;
    return [p,q].every(({c,s})=>[[c,s],[-s,c]].every(([u,v])=>
      abs(u*dx+v*dy)<demi(p,u,v)+demi(q,u,v)));
  };
  volumes.sort((p,q)=>(p.x-p.rayon)-(q.x-q.rayon));
  for(const [i,p] of volumes.entries())for(let j=i+1;j<volumes.length;j++){
    const q=volumes[j];
    if(q.x-q.rayon>=p.x+p.rayon)break;
    assert.ok(!touche(p,q),p.nom+" superposé à "+q.nom);
  }
  return {assises:volumes.length,surEau};
}
function chronologie(a){
  const {sections,milieux}=require("../../../docs/cartes/lecteur/reseau.js");
  let tabliers=0,largeur=0;
  for(const v of a.voies){
    const portions=sections(a,v);
    let s=0;
    for(const q of portions){
      assert.ok(milieux[q.type]&&q.fin>q.debut);
      assert.equal(q.debut,s);s=q.fin;
      if(q.type==="pont"&&v.mode!=="combiné"){tabliers++;largeur+=q.fin-q.debut;}
    }
    const l=v.trace.slice(1).reduce((t,p,i)=>t+Math.hypot(p[0]-v.trace[i][0],p[1]-v.trace[i][1]),0);
    assert.ok(Math.abs(s-l)<1e-5,v.titre+" fin du profil");
    if(["canal","nage","barque"].includes(v.mode))assert.deepEqual(portions.map(q=>q.type),["eau"]);
    if(["souterrain","variable"].includes(v.mode))assert.deepEqual(portions.map(q=>q.type),[v.mode]);
  }
  const enPlus=a.etage===100?2:0;
  assert.equal(tabliers,a.ponts.length+enPlus);
  const cible=a.ponts.reduce((s,p)=>s+p.longueur,0)+134*enPlus;
  assert.ok(Math.abs(largeur-cible)<.005*a.ponts.length+1e-5,"Longueur des ponts sur la coupe");
  return {tabliers,metres_sur_pont:largeur};
}
function reseau(a){
  const {sections,construire}=require("../../../docs/cartes/lecteur/reseau.js"),r=construire(a);
  const pts=Array.from(r.acces.values());
  const liaisons=[],arcs=new Map();
  for(const [i,p] of pts.entries()){
    for(const q of pts.slice(i+1)){
      const c=r.relier(p.id,q.id);
      assert.deepEqual(c.trace[0],p.pt);
      assert.deepEqual(c.trace.at(-1),q.pt);
      assert.ok(Math.abs(c.longueur-c.portions.reduce((s,t)=>s+t.longueur,0))<1e-6);
      if(!c.longueur)assert.deepEqual(p.pt,q.pt);
      let precedent=0;
      for(const v of c.portions){
        assert.equal(v.debut,precedent);assert.ok(v.fin>v.debut);
        const t=a.voies[v.voie].trace;
        for(let j=v.debut;j<v.fin;j++){
          // Les deux sens sont admis. Une voie peut passer deux fois au même point.
          const k=JSON.stringify(c.trace[j])+"|"+JSON.stringify(c.trace[j+1]);
          const cle=v.voie;
          if(!arcs.has(cle)){
            const s=new Set(),noms=t.map(u=>JSON.stringify(u));
            for(let u=1;u<t.length;u++){
              s.add(noms[u-1]+"|"+noms[u]);s.add(noms[u]+"|"+noms[u-1]);
            }
            arcs.set(cle,s);
          }
          if(!arcs.get(cle).has(k))throw Error("Segment étranger à la voie "+cle);
        }
        precedent=v.fin;
      }
      assert.equal(precedent,c.trace.length-1);
      const t=sections(a,c);
      assert.ok(Math.abs((t.at(-1)?.fin||0)-c.longueur)<1e-5,"Coupe du trajet incomplète");
      const inverse={trace:[...c.trace].reverse(),portions:[...c.portions].reverse()};
      const retour=sections(a,inverse).reverse();
      assert.equal(t.length,retour.length);
      t.forEach((v,i)=>{
        const rev=retour[i];assert.equal(v.type,rev.type);
        assert.ok(Math.abs(v.fin+rev.debut-c.longueur)<1e-5);
      });
      liaisons.push(c.longueur);
    }
  }
  return {acces:pts.map(p=>p.pt),liaisons};
}
// Mesures au sol des créations. Ces vérifications n'attribuent rien aux œuvres.
function reperages({a,h}){
  if(!a.esquisse)return;
  const point=id=>a.sites.find(p=>p.id===id);
  if(a.etage===38)assert.equal(a.objets.filter(([m])=>m==="colombier").length,100);
  if(a.etage===76){
    const p=point("bassin");
    assert.equal(a.ponts.length,3,"Une traversée par accès au portail du 076");
    for(const t of a.ponts){
      const distances=t.trace.map(([x,y])=>Math.hypot(x-p.x,y-p.y));
      assert.ok(Math.min(...distances)<40&&Math.max(...distances)>88,"Tablier en dehors du bassin");
    }
  }
  if(a.etage===89){
    assert.equal(a.rivieres.length,2);
    for(const [w,ligne] of a.rivieres){
      const signe=Math.sign(ligne[0][0]);
      assert.ok(ligne.every(([x])=>signe*x>w/2),"Chevauchement des deux chenaux");
    }
  }
  if(a.etage===92){
    let precedent=86,montée=0,arc=0;
    const trace=a.voies[0].trace;
    for(let i=0;i<trace.length;i++){
      const [x,y]=trace[i],z=h(x,y);
      montée=Math.max(montée,z-precedent);
      precedent=Math.min(precedent,z);
      if(!i||Math.hypot(x,y)<108)continue;
      const [u,v]=trace[i-1];
      arc+=Math.atan2(y*u-x*v,x*u+y*v);
    }
    assert.ok(Math.abs(arc/(2*Math.PI)-3)<.03,"La rue du 092 doit parcourir trois spires");
    assert.ok(montée<1.6,"Reprise de pente dans les trois spires · "+montée);
    return {tours:arc/(2*Math.PI),montée};
  }
  if(a.etage===98){
    // Projection horizontale des six pieds, par paire. La hauteur du fût,
    // ses ajours et la couverture de sa silhouette restent à essayer en 3D.
    const pieds=a.objets.filter(([m])=>m==="pied-dore");
    assert.equal(pieds.length,6);
    const tours=[...new Set(pieds.map(([,x])=>x))].sort((a,b)=>a-b);
    assert.equal(tours.length,3);
    const champ=id=>{
      const p=point(id);
      return tours.map(u=>{
        const angles=[],appuis=pieds.filter(t=>t[1]===u);
        assert.equal(appuis.length,2);
        for(const [,x,y,w,b] of appuis)for(const i of [-1,1])for(const j of [-1,1]){
          const X=x+i*w/2,Y=y+j*b/2;
          for(let k=0;k<=24;k++){
            const t=k/24;
            assert.ok(Math.abs(h(p.x*(1-t)+t*X,p.y*(1-t)+t*Y)-28)<.08,"Sol du cône de vue · "+id);
          }
          angles.push(Math.atan2(Y-p.y,X-p.x)*180/Math.PI);
        }
        return [Math.min(...angles),Math.max(...angles)];
      });
    };
    const deux=champ("deux"),trois=champ("trois");
    const [[a1],[a2,b2],[a3,b3]]=deux;
    assert.ok(a1>b2+1&&a3>a2+.5&&b3<b2-.5,"Le portique médian doit recouvrir le dernier à la première station");
    assert.ok(trois[0][0]>trois[1][1]+1&&trois[1][0]>trois[2][1]+1,"Les trois portiques doivent se détacher à la deuxième station");
    return {deux,trois};
  }
}
if(require.main===module){
  const res=lire(+process.argv[2]),{a,h}=res;
  relations(res);
  reperages(res);
  const cadres=JSON.parse(fs.readFileSync(0,"utf8"));
  process.stdout.write(JSON.stringify({
    coupes:chronologie(a),assises:assises(res),ruelles:ruelles(res),reseau:reseau(a),sols:res.sols,min:res.grille.minimum,max:res.grille.maximum,
    zones:cadres.map(({x,y,cote,objet})=>Geo.releve(a,x,y,cote,h,objet))
  }));
}
module.exports={lire,relations,assises,reperages};

"use strict";
/* Feuilles de presse sans les toponymes. Le PDF place ensuite les noms en texte
   et les liens à l'échelle de la page, au-dessus du fond du lecteur. */
const path=require("node:path"),fs=require("node:fs"),{pathToFileURL}=require("node:url");
const assert=require("node:assert/strict");
const {chromium}=require("playwright-core");
const sharp=require("sharp");
const Planches=require("../../../docs/cartes/lecteur/plans.js");
const {lire}=require("./verifier.cjs");
const rep=path.resolve(__dirname,"../../../docs/cartes");
const dossier=process.argv[2];
if(!dossier)throw Error("Préciser le dossier de fabrication hors dépôt.");
const sommaire=JSON.parse(fs.readFileSync(path.join(rep,"plateaux.js"),"utf8").split("window.PLATEAUX=")[1].split(/;\r?\n/)[0].trim().replace(/;$/,""));
const lecture=process.argv[3]==="--lecture"?process.argv[4]:null;
const selection=lecture?[]:process.argv.slice(3).map(Number);
const etiquette=n=>String(n).padStart(3,"0");
const destination=(f)=>path.join(dossier,f);
const version=n=>path.join(rep,etiquette(n)+(n===1||n===58?"-v2":"-v1"));
sharp.concurrency(1);
const attendre=ms=>new Promise(r=>setTimeout(r,ms));
async function fond(contexte,n){
  const cible=destination(etiquette(n)+".jpg");
  const vues=n>2?"ambiances.webp":n===1?"vues/depart.webp":"vues/urbus.webp";
  await sharp(path.join(version(n),vues)).jpeg({quality:91})
    .toFile(destination(etiquette(n)+"-vues.jpg"));
  if(n<=2){
    await sharp(path.join(version(n),"ensemble.webp")).resize(2816).flatten({background:"#f5f2e7"})
      .jpeg({quality:89,mozjpeg:false}).toFile(cible);
    return;
  }
  const p=await contexte.newPage();
  try{
    for(const nom of ["geometrie","pinceaux","bocage","bourgs","decors","peinture"])
      await p.addScriptTag({path:path.join(rep,"lecteur",nom+".js")});
    for(const nom of ["hauteurs","atlas","paysage","semis"])
      await p.addScriptTag({path:path.join(version(n),"donnees",nom+".js")});
    const b64=await p.evaluate(async()=>{
      const decompresser=async s=>{
        const buf=Uint8Array.fromBase64(s);
        return new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());
      };
      const fond=new Image();fond.src=window.PAYSAGE;await fond.decode();
      const raw=Geo.decoder(window.MNT),z=Geo.relief(window.MNT,raw);
      const semis=await decompresser(window.SEMIS),d=JSON.parse(new TextDecoder().decode(await decompresser(window.EDITION)));
      const c=document.createElement("canvas"),g=c.getContext("2d"),w=2816,r=d.rayon,s=w/(2*r);
      c.width=w;c.height=w;
      g.fillStyle="#f5f2e7";g.fillRect(0,0,w,w);
      g.translate(w/2,w/2);g.scale(s,s);
      Peinture.peindre(g,d,{fond,raw,semis,z},[-r,-r,r,r],s,{terrain:true,"œuvre":true,fans:true,mode:"carte",impression:2.44});
      return c.toDataURL("image/jpeg",.88).split(",")[1];
    });
    fs.writeFileSync(cible,Buffer.from(b64,"base64"));
  }finally{await p.close();}
}
async function cahier(contexte,liste,nom,coteX,coteY){
  const p=await contexte.newPage();
  try{
    const css="@page{size:"+coteX+"px "+coteY+"px;margin:0}*{margin:0;padding:0;box-sizing:border-box;print-color-adjust:exact}"+
      "svg{display:block;width:"+coteX+"px;height:"+coteY+"px;break-after:page}svg:last-child{break-after:auto}";
    const planches=liste.map(({svg},i)=>svg.replaceAll('id="','id="f'+i+'-').replaceAll("url(#","url(#f"+i+"-"));
    await p.setContent('<!doctype html><html lang="fr"><meta charset="utf-8"><style>'+css+"</style><body>"+planches.join("")+"</body></html>");
    await p.evaluate(()=>document.fonts.ready.then(()=>true));
    assert.equal(await p.locator("body > svg").count(),liste.length);
    await p.pdf({path:destination(nom+".pdf"),printBackground:true,preferCSSPageSize:true,tagged:false,
                 omitBackground:true,timeout:120000});
    fs.writeFileSync(destination(nom+".json"),JSON.stringify(liste.map(({svg,...a})=>a),null,2));
    console.log(nom,liste.length);
  }finally{await p.close();}
}
async function tour(contexte,n){
  const p=await contexte.newPage(),resultat=[];
  try{
    const niveaux=Object.values(lire(n).a.interieurs).filter(q=>q.plan==="tour").sort((a,b)=>a.level-b.level);
    await p.goto(pathToFileURL(path.join(version(n),"tour.html")).href);
    for(const q of niveaux){
      if(q.level>1)await p.locator("#monter").click();
      await p.waitForFunction(t=>+document.getElementById("niveau").textContent.match(/\d+/)[0]===t,q.level);
      const svg=await p.locator("#plan svg").evaluate(el=>el.outerHTML);
      if(!svg.includes('class="echelle"><g')||/NaN|undefined|Infinity/.test(svg))throw Error("Niveau "+q.level);
      resultat.push({n,numero:q.level,svg});
    }
    return resultat;
  }finally{await p.close();}
}
(async()=>{
  fs.mkdirSync(dossier,{recursive:true});
  if(lecture){
    // Garde les mêmes planches et les mêmes proportions. Seule la définition des fonds change.
    if(path.resolve(lecture)===path.resolve(dossier))throw Error("Deux dossiers distincts sont nécessaires.");
    fs.mkdirSync(lecture,{recursive:true});
    for(const nom of ["planches.pdf","planches.json","niveaux.pdf","niveaux.json"])
      fs.copyFileSync(destination(nom),path.join(lecture,nom));
    for(const n of [1,2,...sommaire.map(p=>p.n)]){
      for(const suffixe of [".jpg","-vues.jpg"]){
        const nom=etiquette(n)+suffixe;
        await sharp(destination(nom)).resize(suffixe===".jpg"?1480:1176,null,{withoutEnlargement:true})
          .jpeg({quality:suffixe===".jpg"?81:82}).toFile(path.join(lecture,nom));
      }
    }
    console.log("Fonds allégés et planches vectorielles contrôlées à la lecture.");return;
  }
  const browser=await chromium.launch({executablePath:process.env.AINCRAD_CHROME||undefined,headless:true});
  try{
    const contexte=await browser.newContext({locale:"fr-FR",offline:true});
    const erreurs=[];
    contexte.on("page",p=>p.on("pageerror",e=>erreurs.push(String(e))));
    contexte.on("request",r=>{if(/^https?:/.test(r.url()))erreurs.push("Ressource distante");});
    const tous=[1,2,...sommaire.map(p=>p.n)];
    for(const n of selection.length?selection:tous){
      assert.ok(tous.includes(n));
      await fond(contexte,n);console.log("Fond",etiquette(n));
      await attendre(50);
    }
    const planches=[];
    for(const {n} of sommaire){
      const {a,h}=lire(n);
      for(const q of Planches.rep(n))planches.push({n,id:q.id,titre:q.titre,points:q.points.map(p=>p.lieu),svg:Planches.svg(a,q,h)});
    }
    await cahier(contexte,planches,"planches",1240,880);
    const niveaux=[];
    for(const n of [4,6])niveaux.push(...await tour(contexte,n));
    await cahier(contexte,niveaux,"niveaux",700,700);
    assert.deepEqual(erreurs,[]);
    await contexte.close();
  }finally{await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});

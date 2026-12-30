"use strict";
// Contrôle local du lecteur et d'une copie extraite du ZIP, sans serveur.
const {chromium}=require("playwright-core");
const {pathToFileURL}=require("node:url");
const path=require("node:path"),fs=require("node:fs"),assert=require("node:assert/strict");
const {lire}=require("./verifier.cjs");
const rep=path.resolve(__dirname,"../../../docs/cartes");
const racine=process.env.AINCRAD_LECTEUR||rep;
const tome=process.argv.includes("--tome"),reunion=process.argv.includes("--reunis");
const adresse=pathToFileURL(path.resolve(racine,"index.html")).href+(reunion?"?reunis=1":"");
const rapide=process.argv.includes("--rapide");
const entrees=JSON.parse(fs.readFileSync(path.join(rep,"plateaux.js"),"utf8").split("window.PLATEAUX=")[1].split(/;\r?\n/)[0].trim().replace(/;$/,""));
const chiffres=n=>String(n).padStart(3,"0");
const resultats={creations:0,archives:0,libres:0,hauteurs:0,cartes:0,anciens:0,liens:0,extraits:0,itineraires:0,fichiers:0,profils:0,lectures:0,formats:0,planches:0,numeros:0,libelles:0,haltes:0,niveaux:0};
const erreurs=[];
// Même grille en ligne, dans la copie autonome et dans la diffusion compacte.
// Relire ici les octets livrés, indépendamment de la fabrication Python.
const codeVolume=fs.readFileSync(path.join(racine,"plateaux.js"),"utf8");
const lots=JSON.parse(codeVolume.match(/^window\.TOMES=(.*);\s*$/m)?.[1]||"[]");
const debut=Number(codeVolume.match(/^window\.TOME=(\d+);/m)?.[1]);
const plage=lots.find(([n])=>n===debut);
if(tome||reunion)assert.ok(plage,"Indiquer avec AINCRAD_LECTEUR un volume extrait");
if(plage&&!tome&&!reunion)throw Error("Préciser --tome ou --reunis pour les ZIP publics");
const inclus=tome?entrees.filter(p=>p.n>=plage[0]&&p.n<=plage[1]):entrees;
function grilles(){
  const Geo=require("../../../docs/cartes/lecteur/geometrie.js"),z=require("node:zlib");
  for(const {nom} of [...inclus,...(inclus.some(p=>p.n===58)?[{nom:"058-v1"}]:[])]){
    const montage=fs.readFileSync(path.join(racine,nom,"donnees/hauteurs.js"),"utf8");
    const fichier=JSON.parse(montage.split("window.MNT=")[1].trim().slice(0,-1));
    const voisins=fichier.voisins?z.gunzipSync(Buffer.from(fichier.voisins,"base64")):null;
    const donnees=Geo.decoder(fichier,voisins);
    const original=z.gunzipSync(fs.readFileSync(path.join(rep,nom,"donnees/hauteurs.r16.gz")));
    assert.equal(Buffer.compare(original,Buffer.from(donnees.buffer)),0,"Relief différent "+nom);
    resultats.hauteurs+=donnees.length;
  }
}
grilles();
async function mesure(browser,mobile=false){
  const contexte=await browser.newContext({viewport:mobile?{width:390,height:844}:{width:1400,height:884},
    offline:true,locale:"fr-FR",hasTouch:mobile,isMobile:mobile,acceptDownloads:true});
  const p=await contexte.newPage();
  p.setDefaultTimeout(Number(process.env.AINCRAD_DELAI_MS)||45000);
  p.on("pageerror",e=>erreurs.push(String(e)));
  p.on("console",m=>{if(m.type()==="error")erreurs.push(m.text().slice(0,200));});
  p.on("requestfailed",r=>{if(r.failure()?.errorText!=="net::ERR_ABORTED")erreurs.push("Ressource "+r.url().slice(0,150));});
  p.on("request",r=>{if(/^https?:/.test(r.url()))erreurs.push("URL consultée "+r.url().slice(0,150));});
  const cliquer=(a,depart="")=>p.locator(depart+'[data-act="'+a+'"]').first().click();
  const onglet=a=>cliquer("mode:"+a,"nav ");
  const img=async()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true)))));
  const suivre=async id=>{await p.evaluate(id=>location.hash=id,id);};
  async function arrivee(n,lieu=""){
    await p.waitForFunction(([num,l])=>document.body.dataset.etage===num&&(!l||Carte.opts.selection===l)&&document.getElementById("attente").hidden,[chiffres(n),lieu]);
    await img();
  }
  async function reprise(n,lieu=""){
    await p.goto(adresse+"#"+chiffres(n)+(lieu?"/"+lieu:""));
    await arrivee(n,lieu);
  }
  const action=async id=>{
    const promesse=p.waitForEvent("download",{timeout:60000});
    await cliquer(id);
    const dl=await promesse;
    const nom=dl.suggestedFilename();
    const res=fs.readFileSync(await dl.path());
    assert.match(nom,/^Aincrad-\d{3}-/);
    await dl.delete();resultats.fichiers++;
    return nom.endsWith(".json")?JSON.parse(res):res;
  };
  const tailles=async()=>{
    await img();
    const dimensions=await p.evaluate(()=>{
      const departs=[];
      for(let sel of ["header","#fiche","#details","main","#carte","nav"]){
        const el=document.querySelector(sel);
        if(!el.clientWidth)continue;
        if(el.scrollWidth-el.clientWidth>3)departs.push(sel+" "+el.scrollWidth+"/"+el.clientWidth);
      }
      const c=document.querySelector("#plan");
      return {departs,l:c.clientWidth,h:c.clientHeight,doc:document.documentElement.scrollWidth-window.innerWidth};
    });
    assert.ok(dimensions.l>200&&dimensions.h>130&&dimensions.doc<=3,JSON.stringify(dimensions));
    assert.deepEqual(dimensions.departs,[],JSON.stringify([p.viewportSize(),dimensions.departs]));
    resultats.formats++;
  };
  async function archive(){
    await reprise(58);
    const nom=entrees.find(p=>p.n===58).titre;
    assert.equal(await p.textContent("#details h1"),nom);
    await p.locator('#details a[href*="archive=058"]').click();
    await p.waitForFunction(()=>window.ANCIEN58&&document.body.dataset.etage==="058");
    assert.ok((await p.textContent("#details h1")).includes("Hors série"));
    await suivre("058/voyage:3");await p.locator(".etape").waitFor();
    assert.equal(await p.locator('[data-act^="continuer:"]').count(),0);
    await suivre("058");await p.locator('#details a[href$="#058"]').click();
    await p.waitForFunction(()=>!window.ANCIEN58&&document.body.dataset.etage==="058");
    assert.equal(await p.textContent("#details h1"),nom);
    await suivre("058/voyage:3");await p.locator('[data-act="continuer:59"]').waitFor();
    assert.equal(await p.evaluate(()=>PLATEAUX.length),inclus.length);
    resultats.archives++;
  }
  try{
    if(inclus.some(q=>q.n===58))await archive();
    if(tome){
      await p.goto(adresse);await arrivee(plage[0]);
      await cliquer("etages","header ");
      assert.deepEqual(await p.evaluate(()=>PLATEAUX.map(a=>a.n)),inclus.map(a=>a.n));
      assert.equal(await p.locator('#contenu [data-act^="saut:"]').count(),inclus.length);
      assert.equal(await p.locator('#contenu .tomes a[download],#contenu .tomes a[href^="https:"]').count(),2);
      assert.equal(await p.locator('#contenu .tomes a[href^="?reunis=1"]').count(),1);
      assert.ok(await p.evaluate(()=>["#dialogue","#contenu",".choix",".tomes"].every(id=>{
        const el=document.querySelector(id);return el.scrollWidth-el.clientWidth<4;
      })), "Le choix des volumes dépasse du dialogue");
      if(process.env.AINCRAD_CACHE){
        const nom="volume-"+chiffres(debut)+(mobile?"-mobile":"")+".jpg";
        await p.screenshot({path:path.join(process.env.AINCRAD_CACHE,nom)});
      }
      await p.keyboard.press("Escape");
      for(const entree of [inclus[0],inclus.find(q=>q.creation),inclus.at(-1)]){
        await suivre(chiffres(entree.n));await arrivee(entree.n);await tailles();
        assert.equal(await p.textContent("#details h1"),entree.titre);
        await p.locator("#details .hero img").first().evaluate(img=>img.decode());
        await suivre(chiffres(entree.n)+"/voyage:3");await p.locator(".etape").waitFor();
        assert.equal(await p.locator('[data-act^="continuer:"]').count(),entree.n===plage[1]?0:1);
        resultats.cartes++;
      }
      return;
    }
    await reprise(10);
    await cliquer("etages","header ");
    await p.getByRole("button",{name:"Cartes libres",exact:true}).click();
    assert.deepEqual(await p.locator('#adresses [data-act^="saut:"]').evaluateAll(bs=>bs.map(b=>b.dataset.act)),["saut:10","saut:36","saut:65","saut:66"]);
    await p.keyboard.press("Escape");
    for(const n of [10,36,65,66]){
      await suivre(chiffres(n));await arrivee(n);
      await tailles();
      const sites=lire(n).a.sites;
      const controles=sites.filter(q=>q.origine==="œuvre").map(q=>q.id).sort();
      await cliquer("indices");
      await img();
      assert.equal(await p.evaluate(()=>Carte.opts.terrain),false);
      const officiels=await p.evaluate(()=>[...new Set(Carte.cibles().map(c=>c.id))].sort());
      assert.deepEqual(officiels,controles,"Repères isolés sur le "+n);
      await cliquer("indices");
      await cliquer("filtre:invention");await img();
      const ids=await p.evaluate(()=>Carte.cibles().map(c=>c.id));
      assert.ok(sites.filter(q=>q.origine==="invention").every(s=>!ids.includes(s.id)));
      await cliquer("filtre:invention");
      for(const type of ["œuvre","invention","projet"]){
        const s=sites.find(v=>v.origine===type);
        await suivre(chiffres(n)+"/"+s.id);await arrivee(n,s.id);
        const t=await p.locator("#details").textContent();
        assert.ok(t.includes("Invention")&&t.includes(s.invention));
        if(type!=="invention")assert.ok(t.includes(s.pointDepart)&&t.includes(s.extrapolation));
      }
      resultats.libres++;
    }
    await suivre("065/plan:cage");await arrivee(65);
    await p.locator('#feuille [data-act="autreplan:66:palier"] text').click();await arrivee(66);
    assert.equal(new URL(p.url()).hash,"#066/plan:palier");
    await p.locator('#feuille [data-act="autreplan:65:cage"] text').click();await arrivee(65);
    assert.equal(new URL(p.url()).hash,"#065/plan:cage");
    await reprise(3,"zumfut");
    await tailles();
    await cliquer("etages","header ");
    assert.equal(await p.locator('#contenu [data-act^="saut:"]').count(),entrees.length);
    assert.equal(await p.locator('#contenu [data-act^="ancien:"]').count(),2);
    assert.equal(await p.locator('#silhouette ellipse:not(.choisi)').count(),100);
    const horsSerie=entrees.filter(a=>a.horsSerie).length;
    assert.equal(await p.locator('#silhouette .dessine').count(),entrees.length+2-horsSerie);
    assert.equal(await p.locator('#silhouette .ecarte').count(),horsSerie);
    await p.getByRole("button",{name:"Créations",exact:true}).click();
    assert.deepEqual(await p.locator('#adresses [data-act^="saut:"]').evaluateAll(bs=>bs.map(b=>b.dataset.act)),
                     entrees.filter(a=>a.creation).map(a=>"saut:"+a.n));
    await p.locator('#familles button[data-groupe="2"]').click();
    assert.equal(await p.locator('#adresses [data-act="saut:3"]').count(),0);
    assert.equal(await p.locator('#adresses [data-act="saut:4"]').count(),1);
    assert.equal(await p.evaluate(()=>{const q=document.querySelector("#dialogue");return q.scrollWidth>q.clientWidth+3;}),false);
    await cliquer("saut:4","#contenu ");await arrivee(4);await tailles();
    // La promenade suit le circuit de Rovia sans changer d'étage à son retour.
    await suivre("004/plan:rovia");
    await p.locator('#feuille [data-act="trajet:20"] text')[mobile?"tap":"click"]();
    assert.equal(new URL(p.url()).hash,"#004/trajet:20");
    const jouer=p.locator("#parcourir"),controle=k=>p.locator('#suivi [data-lecture="'+k+'"]');
    await jouer[mobile?"tap":"click"]();await p.waitForFunction(()=>Carte.opts.defile&&+document.getElementById("distance").value>2);
    await controle("lire").click();
    assert.equal(await p.evaluate(()=>Carte.opts.defile),false);
    const position=await p.inputValue("#distance");await img();assert.equal(await p.inputValue("#distance"),position);
    await tailles();
    await controle("allure").click();assert.equal(await controle("allure").innerText(),"×2");
    await controle("apres").click();
    assert.equal(await p.locator("#suivi b").textContent(),"Théâtre et parc");
    await controle("avant").click();assert.equal(await p.inputValue("#distance"),"0");
    await controle("lire").click();await p.waitForFunction(()=>+document.getElementById("distance").value>1);
    await p.keyboard.press("Escape");assert.ok(await p.locator("#suivi").isHidden());
    assert.equal(await p.evaluate(()=>Carte.opts.defile),false);
    await suivre("004/plan:rovia");await p.locator('#feuille [data-act="trajet:21"] text').click();
    assert.equal(new URL(p.url()).hash,"#004/trajet:21");
    await jouer.click();
    await p.locator("#distance").focus();await p.keyboard.press("End");
    await p.waitForFunction(()=>document.getElementById("distance").value==="1000"&&!Carte.opts.defile);
    assert.deepEqual(await p.evaluate(()=>Carte.opts.profil),[963,-2690]);
    assert.equal(await jouer.innerText(),"Rejouer");
    await controle("fin").click();
    const section=async t=>{
      const bouton=p.locator('#coupe [data-milieu="'+t+'"]');
      await bouton[mobile?"tap":"click"]();
      assert.equal(await bouton.getAttribute("aria-pressed"),"true");
      assert.equal(await p.evaluate(()=>Carte.opts.milieu),t);
      return p.inputValue("#distance");
    };
    await section("eau");
    await suivre("008/trajet:0");await arrivee(8);
    const rive=await section("pont");
    assert.notEqual(await section("pont"),rive);
    assert.equal(await section("pont"),rive);
    await suivre("100/relier:sommet:seuil");await arrivee(100);
    await section("pont");
    const q=await p.evaluate(()=>Carte.opts.profil);
    assert.ok(Math.abs(q[1]-399)<.001&&Math.abs(q[0])<.001);
    if(!mobile){
      await suivre("007/trajet:14");await arrivee(7);await section("variable");
      assert.match(await p.textContent("#coupe .avertir"),/Harin/);
      await suivre("035/trajet:2");await arrivee(35);await section("variable");
      assert.match(await p.textContent("#coupe .avertir"),/Égarement/);
      await suivre("006/trajet:0");await arrivee(6);await section("souterrain");
    }
    await suivre("004");await arrivee(4);
    // Le même éclaté s’ouvre depuis la carte, une adresse de niveau et un détail de la tour voisine.
    await cliquer("niveaux:1","#details ");
    const tour=p.frameLocator("#volume iframe");
    const aNiveau=async n=>{
      const cle="tour-"+String(n).padStart(2,"0");
      await tour.locator("#niveau").filter({hasText:"Niveau "+cle.slice(-2)}).waitFor();
      await p.waitForFunction(k=>location.hash==="#004/interieur:"+k,cle);
      assert.equal(await tour.locator("#plan svg").count(),1);
      assert.equal(await tour.locator("#regle button").count(),20);
      assert.equal(await tour.locator("body").evaluate(b=>b.scrollWidth>b.clientWidth+3),false);
    };
    await aNiveau(1);
    await tour.locator("#ferme").click();assert.equal(await tour.locator("#ferme").getAttribute("aria-pressed"),"true");
    await tour.locator("#ouvert").click();
    if(!mobile){
      for(let j=2;j<=20;j++){
        await tour.locator("#monter").click();
        await aNiveau(j);
      }
      resultats.niveaux+=20;
      assert.ok(await tour.locator("#monter").isDisabled());
      const sauvegarde=p.waitForEvent("download");
      await tour.locator("#exporter").click();
      const svg=await sauvegarde;
      assert.equal(svg.suggestedFilename(),"Aincrad-004-v1-tour-20.svg");
      const dessin=fs.readFileSync(await svg.path(),"utf8");
      assert.ok(dessin.includes("C099")&&dessin.includes("C100")&&dessin.includes("Vers le 005")&&!/NaN|undefined/.test(dessin));
      await svg.delete();resultats.fichiers++;
      await tour.locator("#descendre").click();await aNiveau(19);
    }
    await tour.locator("#carte").click();
    await p.locator("#volume").waitFor({state:"hidden"});
    assert.equal(new URL(p.url()).hash,"#004");
    await suivre("004/interieur:tour-18");await aNiveau(18);
    await tour.locator("#source").click();
    assert.match(await tour.locator("#sources").innerText(),/C098/);
    await tour.locator("#dossier button").click();
    await tour.locator("#renvois button").last().click();await arrivee(7);
    await p.locator("#feuille svg").waitFor();
    assert.equal(new URL(p.url()).hash,"#007/plan:froid");
    await cliquer("autreniveau:4:18");await aNiveau(18);
    await tour.locator("#renvois button").first().click();await p.locator("#feuille svg").waitFor();
    assert.equal(new URL(p.url()).hash,"#004/plan:dix");
    await p.locator('#feuille [data-act="autreplan:7:froid"] text').first()[mobile?"tap":"click"]();
    await arrivee(7);assert.equal(new URL(p.url()).hash,"#007/plan:froid");
    const inverse=p.locator('#feuille [data-act="autreplan:4:dix"]');
    if(mobile)await inverse.locator("text").first().tap();
    else{await inverse.focus();await p.keyboard.press("Enter");}
    await arrivee(4);assert.equal(new URL(p.url()).hash,"#004/plan:dix");
    await cliquer("niveaux:10");await aNiveau(10);
    await p.keyboard.press("Escape");await p.locator("#volume").waitFor({state:"hidden"});
    assert.equal(new URL(p.url()).hash,"#004/plan:dix");
    await suivre("004/interieur:tour-20");await aNiveau(20);
    await tour.locator("#renvois button").last().click();await arrivee(5,"seuil");
    await suivre("006/plan:pentagone");await arrivee(6);
    await cliquer("niveaux:10");
    await tour.locator("#niveau").filter({hasText:"Niveau 10"}).waitFor();
    assert.equal(await tour.locator("#regle button").count(),10);
    assert.ok((await tour.locator("#plan svg").innerHTML()).includes("#bfdae3"));
    await tour.locator("#ferme").click();await img();
    assert.equal(await tour.locator("body").evaluate(b=>b.scrollWidth>b.clientWidth+3),false);
    assert.equal(await tour.locator("#diametre").textContent(),"≈ 52,6 m");
    if(!mobile){
      await tour.locator("#ouvert").click();
      for(let j=9;j>=1;j--){
        await tour.locator("#descendre").click();
        await p.waitForFunction(k=>location.hash==="#006/interieur:tour-0"+k,j);
        assert.equal(await tour.locator("#plan svg").count(),1);
      }
      resultats.niveaux+=10;
      await tour.locator("#regle button").last().click();
    }
    await tour.locator("#renvois button").last().click();await arrivee(7,"seuil");
    await p.locator("#requete").fill("ズムフト");
    await cliquer("saut:3:zumfut");await arrivee(3,"zumfut");
    await cliquer("plan:zumfut","#details ");await img();
    const depart=await p.locator("#feuille svg").boundingBox();
    await cliquer("plus","#loupes ");await img();
    assert.ok((await p.locator("#feuille svg").boundingBox()).width>depart.width*1.35);
    await cliquer("centre","#loupes ");await img();
    if(!mobile){
      const rendu=await action("dessin:svg");
      assert.ok(rendu.toString("utf8").includes("Les trois arbres de Zumfut")&&!rendu.toString("utf8").includes("undefined"));
      const image=await action("dessin:png");
      assert.equal(image.readUInt32BE(16),2480);assert.equal(image.readUInt32BE(20),1760);
      assert.ok(image.length>30000);
    }
    await p.locator('#feuille [data-act="lieu:tronc-se"] text').last()[mobile?"tap":"click"]();
    await arrivee(3,"tronc-se");
    await suivre("003/zumfut");await arrivee(3,"zumfut");
    await cliquer("zone","#details ");await p.selectOption("#cote","100");
    const zone=await action("zoneJSON"),{a,h}=lire(3);
    const orig=a.sites.find(v=>v.id==="zumfut");
    assert.deepEqual(zone,require("../../../docs/cartes/lecteur/geometrie.js").releve(a,orig.x,orig.y,100,h));
    if(mobile){
      await p.locator("#poignee").tap();await img();
      assert.ok(await p.evaluate(()=>document.body.classList.contains("etendu")));
      await p.locator("#poignee").tap();await img();
      await onglet("carte");await cliquer("voyage:0");
      await arrivee(3,"zumfut");await tailles();
      await cliquer("voyage:1",".vignettes ");await arrivee(3,"camp-sud");
      await onglet("routes");await cliquer("relier");await tailles();
      await p.selectOption("#borne-b","zumfut");
      assert.equal(await p.evaluate(()=>Carte.opts.circuit.b.id),"zumfut");
      await onglet("routes");await cliquer("trajet:0");await img();
      await p.locator("#distance").focus();await p.keyboard.press("End");
      assert.equal(await p.inputValue("#distance"),"1000");
      for(const [width,height] of [[320,568],[375,667],[428,926],[740,760],[768,1024],[844,390],[980,615],[1100,768]]){
        await p.setViewportSize({width,height});await tailles();
      }
      console.log("Contrôles des fenêtres et du tactile terminés.");
      return;
    }
    await onglet("carte");await cliquer("centre");await img();
    const coord=await p.evaluate(()=>{
      const t=Carte.cibles().find(v=>v.id==="zumfut");
      return [t.x+t.w/2,t.y+t.h/2];
    });
    let b=await p.locator("#plan").boundingBox();
    await p.mouse.click(b.x+coord[0],b.y+coord[1]);
    await arrivee(3,"zumfut");
    const k=await p.evaluate(()=>Carte.monde.k);
    await p.mouse.wheel(0,-202);await p.waitForFunction(k=>Carte.monde.k>k,k);
    await p.mouse.move(b.x+230,b.y+204);await p.mouse.down();
    await p.mouse.move(b.x+271,b.y+277,{steps:5});await p.mouse.up();
    assert.notEqual(await p.evaluate(()=>Carte.monde.x),orig.x);
    await p.keyboard.press("0");await img();assert.equal(await p.evaluate(()=>Carte.monde.k),1);
    await p.keyboard.press("f");await img();assert.ok(await p.evaluate(()=>document.body.classList.contains("plein")));
    await p.keyboard.press("Escape");await img();
    for(let v of ["fans","œuvre","terrain"]){
      await cliquer("filtre:"+v);await img();assert.equal(await p.evaluate(k=>Carte.opts[k],v),false);
      await cliquer("filtre:"+v);await img();assert.equal(await p.evaluate(k=>Carte.opts[k],v),true);
    }
    await cliquer("regle");await img();b=await p.locator("#plan").boundingBox();
    for(const n of [0,1,2])await p.mouse.click(b.x+b.width/2+n*72,b.y+b.height/2+n*24);
    assert.equal(await p.evaluate(()=>Carte.opts.mesure.length),3);
    await cliquer("undo");assert.equal(await p.evaluate(()=>Carte.opts.mesure.length),2);
    const m=await action("mesureJSON");
    assert.equal(m.points.length,2);
    assert.ok(Math.abs(m.longueur_plane-Math.hypot(m.points[0][0]-m.points[1][0],m.points[0][1]-m.points[1][1]))<.01);
    await onglet("relief");await cliquer("pas:10");await img();assert.equal(await p.evaluate(()=>Carte.opts.pas),10);
    await onglet("confiance");await cliquer("qualite:aspect");assert.equal(await p.evaluate(()=>Carte.opts.confiance),"aspect");
    await onglet("sources");await cliquer("ref:L001");assert.ok(await p.locator("#details .registre").count());
    await onglet("plans");await cliquer("vues");
    for(let i=1;i<=4;i++)await cliquer("vue:"+(i%4),"#contenu ");
    await p.keyboard.press("Escape");await onglet("carte");await cliquer("centre");
    await cliquer("voyage:0");await arrivee(3,"zumfut");
    await p.keyboard.press("ArrowRight");await arrivee(3,"camp-sud");
    const carte=await action("postale:1");
    assert.equal(carte.readUInt32BE(16),2160);assert.equal(carte.readUInt32BE(20),1440);
    assert.ok(carte.length>500000);
    if(process.env.AINCRAD_CACHE)fs.writeFileSync(path.join(process.env.AINCRAD_CACHE,"carte-postale.png"),carte);
    await cliquer("voyage:3",".vignettes ");await cliquer("continuer:4");await arrivee(4);
    assert.equal(await p.evaluate(()=>Carte.opts.halte),0);
    await suivre("003");await arrivee(3);
    await cliquer("soir");await img();await cliquer("soir");await cliquer("noms");
    const fichiers=[];
    for(const f of ["nu","entier","vue"]){
      await p.click("#tirage");
      const data=await action("png:"+f);
      assert.equal(data.toString("ascii",1,4),"PNG");assert.equal(data.readUInt32BE(16),4096);assert.ok(data.length>100000);
      fichiers.push(data.length);
    }
    assert.equal(new Set(fichiers).size,3);
    await cliquer("noms");await p.click("#tirage");
    let donnees=await action("donnees");assert.equal(donnees.edition,"003-v1");assert.deepEqual(donnees.sites,a.sites);
    await reprise(3,"tour");await cliquer("saut:4:seuil");await arrivee(4,"seuil");
    await cliquer("saut:3:tour");await arrivee(3,"tour");
    await p.locator("#requete").fill("リンダース");
    await cliquer("saut:48:lindarth");await arrivee(48,"lindarth");
    assert.ok((await p.textContent("#details")).includes("Lindearth"));
    await p.locator("#requete").fill("C245");
    await cliquer("autreref:55:C245");await arrivee(55);
    assert.ok((await p.textContent("#details h1")).startsWith("C245"));
    await p.locator("#requete").fill("maison en rondins");
    await cliquer("autreplan:22:chalet");await arrivee(22);
    assert.ok(await p.locator("#planche").isVisible());
    await p.keyboard.press("Escape");assert.ok(await p.locator("#planche").isHidden());
    await suivre("022/relier:coral:chalet");
    await p.waitForFunction(()=>Carte.opts.circuit?.b.id==="chalet");await img();
    const chemin=await action("calculJSON");
    assert.equal(chemin.depart.id,"coral");
    assert.equal(chemin.arrivee.id,"chalet");
    assert.ok(chemin.arrivee.ecart_hors_trajet_m>5&&chemin.arrivee.ecart_hors_trajet_m<10);
    assert.ok(chemin.longueur_plane_m>1700);
    await cliquer("relier:chalet:coral");
    assert.equal(await p.evaluate(()=>Geo.cent(Carte.opts.circuit.longueur)),chemin.longueur_plane_m);
    await cliquer("piquet:b");await cliquer("centre");await img();
    const sommet=await p.evaluate(()=>{
      const t=Carte.cibles().find(v=>v.id==="tour");return [t.x+t.w/2,t.y+t.h/2];
    });
    const terrain=await p.locator("#plan").boundingBox();
    await p.mouse.click(terrain.x+sommet[0],terrain.y+sommet[1]);await img();
    assert.equal(await p.evaluate(()=>Carte.opts.circuit?.b.id),"tour");
    await p.selectOption("#borne-b","falaises");
    assert.match(await p.textContent("#details"),/reste isolée/);
    await cliquer("etages","header ");
    const point=await p.evaluate(()=>{
      const svg=document.querySelector("#silhouette svg"),pt=new DOMPoint(136,422-4*74).matrixTransform(svg.getScreenCTM());
      return [pt.x,pt.y];
    });
    await p.mouse.move(...point);
    assert.equal(await p.textContent("#ancre b"),"Étage 075");
    await p.mouse.click(...point);await arrivee(75);
    const autonome=await p.evaluate(()=>!!window.ARCHIVE);
    const premiers=await p.evaluate(()=>window.PREMIERS);
    assert.deepEqual(premiers.map(a=>a.n),[1,2]);
    for(const [nom,id] of [["002","2"],["ウルバス","2:urbus"],["ホルンカ","1:horunka"]]){
      await p.locator("#requete").fill(nom);
      const ligne=p.locator('#details [data-act="ancien:'+id+'"]');
      await ligne.waitFor();
      assert.equal((await ligne.textContent()).includes("Télécharger le ZIP"),autonome);
    }
    if(!autonome){
      const verifierAncien=async n=>{
        const titre=p.frameLocator("iframe").locator("#content h1").first();
        await titre.waitFor();
        assert.equal(await p.locator("nav a[aria-current]").textContent(),chiffres(n));
        if(rapide)return;
        // La navigation par une ancre doit aussi fonctionner dans le HTML
        // autonome des deux lecteurs antérieurs. Aucun clic sur leurs sources.
        const noms=premiers[n-1].noms;
        const iframe=p.frames().find(f=>f.parentFrame()===p.mainFrame());
        const compte=await iframe.evaluate(async noms=>{
          let total=0;
          for(const [id,nom] of noms){
            history.replaceState(null,"","#"+id);dispatchEvent(new HashChangeEvent("hashchange"));
            const t=document.querySelector("#content h1")?.textContent;
            if(!t||id!=="plateau"&&t!==nom)throw Error(id+" · titre attendu "+nom+" · lu "+t);
            if(++total%6===0)await new Promise(r=>requestAnimationFrame(()=>r(true)));
          }
          return total;
        },noms);
        assert.equal(compte,noms.length);resultats.anciens+=compte;
      };
      await cliquer("ancien:1:horunka","#details ");await verifierAncien(1);
      if(rapide)assert.equal(await p.frameLocator("iframe").locator("#content h1").first().textContent(),"Horunka");
      await p.locator('a[href="?etage=2"]').click();await verifierAncien(2);
      await p.locator('a[href$="/recherche"]').click();await arrivee(3);
      await p.waitForFunction(()=>document.activeElement?.id==="requete");
      await p.locator("#requete").fill("ウルバス");await p.keyboard.press("Enter");
      const urbus=p.frameLocator("iframe").locator("#content h1").first();
      await urbus.waitFor();assert.equal(await urbus.textContent(),"Urbus");
      await p.locator("nav a").first().click();
      await arrivee(3);assert.ok(await p.locator("#dialogue").isVisible());
      await p.keyboard.press("Escape");
      console.log("Horunka, Urbus et le retour à l’atlas sont accessibles.");
    }
    console.log("Mouvements, recherche, calques, seuils et téléchargements conformes.");
    for(const item of entrees){
      const {n,nom}=item,k=chiffres(n);
      await suivre(k);await arrivee(n);await tailles();
      assert.equal(await p.textContent("#details h1"),item.titre);
      assert.ok(await p.evaluate(async()=>{
        const el=document.querySelector(".hero img");if(!el)return false;
        await el.decode();return el.naturalWidth>600;
      }),"Illustration manquante "+k);
      const images=Object.fromEntries(lire(n).a.sites.map(s=>[s.id,s.images||[]]));
      const bilan=await p.evaluate(async({k,rapide,item,images})=>{
        const compteur={creations:0,liens:0,extraits:0,itineraires:0,profils:0,lectures:0,planches:0,numeros:0,libelles:0,haltes:0};
        const naviguer=async cle=>{
          history.replaceState(null,"","#"+k+"/"+cle);dispatchEvent(new HashChangeEvent("hashchange"));
          await new Promise(t=>requestAnimationFrame(()=>t(1)));
          if(!document.getElementById("attente").hidden)throw Error(k+" ouverture interrompue "+cle);
        };
        const selection=v=>rapide?[v[0],v.at(-1)]:v;
        if(item.creation){
          if(!document.querySelector("#details .avertir")?.textContent.includes("Géographie imaginée")||
             document.querySelector('#details [data-act="indices"]')||document.querySelector("#origines .oeuvre"))
            throw Error(k+" · confusion avec un indice officiel");
          await naviguer("sources");
          const source=document.querySelector("#details");
          if(!source.querySelector('a[href$="/docs/cartes/'+item.nom+'/README.md"]')||
             !source.textContent.includes("Animé de 2012")||source.querySelector('[data-act^="ref:L"]'))
            throw Error(k+" · justification de la création");
          compteur.creations++;
        }
        for(let [key,t] of selection(item.noms)){
          await naviguer("lieu:"+key);
          if(Carte.opts.selection!==key||document.querySelector("#details h1")?.textContent!==t)throw Error(k+" · repère "+key);
          const image=document.querySelector(".hero img");if(image)await image.decode();
          if(!Carte.cibles().some(q=>q.id===key))throw Error(k+" · repère hors écran "+key);
          const liens=[...document.querySelectorAll("#details .extraits a")];
          if(liens.length!==images[key].length||liens.some((a,i)=>a.href!==images[key][i][1]
            ||!a.textContent.startsWith(images[key][i][0])||!a.relList.contains("noreferrer")))
            throw Error(k+" · renvoi vers un exemplaire privé "+key);
          compteur.extraits+=liens.length;
          compteur.liens++;
        }
        const haltes=new Set();
        for(let i=0;i<4;i++){
          await naviguer("voyage:"+i);
          const hero=document.querySelector(".etape .hero img"),lieu=Carte.opts.selection;
          if(!hero||!lieu||Carte.opts.halte!==i||document.querySelector('.vignettes [aria-current="step"]')?.dataset.act!=="voyage:"+i
             ||!document.querySelector('#details [data-act="postale:'+i+'"]')||!Carte.cibles().some(q=>q.id===lieu))
            throw Error(k+" · halte "+i);
          await hero.decode();haltes.add(lieu);
          if((document.querySelector('[data-act="continuer:58"]')&&!PLATEAUX.some(p=>p.n===58&&p.creation))||
             (item.horsSerie&&document.querySelector('[data-act^="continuer:"]')))
            throw Error(k+" · continuité abusive du 058");
          compteur.haltes++;
        }
        if(haltes.size!==4)throw Error(k+" · halte répétée");
        await naviguer("plans");
        const plans=Planches.rep(item.n);
        if(!plans.length||plans.length!==document.querySelectorAll('#details [data-act^="plan:"]').length)throw Error(k+" · plans absents");
        for(let plan of plans){
          await naviguer("plan:"+plan.id);
          const dessin=document.querySelector("#feuille svg");
          if(!dessin||Loupe.active()?.id!==plan.id||dessin.querySelectorAll('[data-act^="lieu:"]').length!==plan.points.length)
            throw Error(k+" · dessin absent "+plan.id);
          if(/NaN|undefined|Infinity/.test(dessin.outerHTML))throw Error(k+" · géométrie invalide "+plan.id);
          for(const el of dessin.querySelectorAll("text")){
            const b=el.getBBox(),m=dessin.getScreenCTM().inverse().multiply(el.getScreenCTM());
            for(const x of [b.x,b.x+b.width])for(const y of [b.y,b.y+b.height]){
              const q=new DOMPoint(x,y).matrixTransform(m);
              if(q.x<14||q.y<14||q.x>1226||q.y>864||(el.closest("[clip-path]")&&(q.x<42||q.x>842||q.y<126||q.y>692)))
                throw Error([k,plan.id,"texte hors cadre",el.textContent,q.x,q.y].join(" · "));
            }
          }
          // La vue numérique et la planche imprimée partagent le SVG. Contrôler
          // aussi la police de repli sur les postes sans Segoe UI.
          const echelle=Math.abs(dessin.getScreenCTM().a);
          const recouvre=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>echelle &&
                                Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>echelle;
          const jetons=[...dessin.querySelectorAll('[data-act^="lieu:"] ellipse:nth-of-type(2)')];
          if(jetons.length!==plan.points.length)throw Error(k+" · pastilles manquantes");
          const centres=jetons.map(e=>e.getBoundingClientRect());
          for(const [i,b] of centres.entries())for(const c of centres.slice(0,i))
            if(Math.hypot(b.x-c.x,b.y-c.y)<32*echelle)throw Error(k+" · pastilles superposées "+plan.id);
          const textes=[...dessin.querySelectorAll("text")];
          for(const famille of ["","Arial, sans-serif"]){
            dessin.style.fontFamily=famille;
            const mesures=textes.map(e=>e.getBoundingClientRect());
            for(const [i,el] of textes.entries()){
              const b=mesures[i],precedent=el.previousElementSibling,nom=k+" · "+plan.id+" · "+el.textContent;
              if(precedent?.localName==="rect"&&precedent.getAttribute("rx")==="4"&&
                +precedent.getAttribute("width")-el.getComputedTextLength()<8)
                throw Error("Cartouche étroit · "+nom);
              const j=mesures.slice(0,i).findIndex(c=>recouvre(b,c));
              if(j>=0)throw Error("Textes superposés · "+nom+" / "+textes[j].textContent);
              if(el.closest("[clip-path]")&&centres.some(c=>recouvre(b,c)))
                throw Error("Légende sous une pastille · "+nom);
            }
          }
          dessin.style.removeProperty("font-family");
          compteur.libelles+=textes.length;
          for(const [j,g] of [...dessin.querySelectorAll('[data-act^="lieu:"]')].entries()){
            if(g.tabIndex!==0||g.getAttribute("role")!=="link"||!g.getAttribute("aria-label")||g.dataset.act!=="lieu:"+plan.points[j].lieu||!item.noms.some(([id])=>id===plan.points[j].lieu))
              throw Error(k+" · attache "+plan.id);
            compteur.numeros++;
          }
          compteur.planches++;
        }
        await naviguer("relier");
        const c=Carte.opts.circuit;
        if(!c||!c.longueur||!document.querySelector("#profil")||c.a.id!=="seuil"||c.b.id!==(item.n===100?"sommet":"tour"))
          throw Error(k+" · itinéraire par défaut");
        await naviguer("relier:seuil:seuil");
        if(Carte.opts.circuit?.longueur!==0||document.querySelector("#profil"))throw Error(k+" · départ et arrivée identiques");
        await naviguer("routes");
        const parcours=[...document.querySelectorAll('#details [data-act^="trajet:"]')].map(b=>b.dataset.act);
        for(let q of selection(parcours)){
          await naviguer(q);
          const c=document.getElementById("distance");
          if(!c||!Carte.opts.profil||!document.getElementById("parcourir")||Suivi.visible()||Carte.opts.defile)
            throw Error(k+" · profil absent ou lecture non sollicitée "+q);
          c.value="1000";c.dispatchEvent(new Event("input"));
          if(!Carte.opts.profil||!document.querySelector("#lecture").innerText.includes("Altitude"))throw Error(k+" · lecture du profil "+q);
          compteur.profils++;compteur.itineraires++;
        }
        await naviguer("sources");
        const renvois=[...document.querySelectorAll('#details [data-act^="ref:"]')].map(b=>b.dataset.act);
        for(let r of selection(renvois)){
          if(!r)throw Error(k+" · aucune lecture");
          history.replaceState(null,"","#"+k+"/"+r);dispatchEvent(new HashChangeEvent("hashchange"));
          if(!document.querySelector("#details .registre")||!document.querySelector("#details h1").textContent.startsWith(r.slice(4)))throw Error(k+" · appui "+r);
          compteur.lectures++;
        }
        return compteur;
      },{k,rapide,item,images});
      resultats.cartes++;
      for(const [cle,nombre] of Object.entries(bilan))resultats[cle]+=nombre;
      if(erreurs.length)throw Error(erreurs.join("\n").slice(0,400));
      console.log(nom,"·",Object.values(bilan).join("/"));
    }
  }catch(e){
    if(process.env.AINCRAD_CACHE){
      const nom="navigateur-"+(mobile?"mobile":"large")+".jpg";
      await p.screenshot({path:path.join(process.env.AINCRAD_CACHE,nom)}).catch(()=>{});
    }
    console.error(p.url().slice(-110),erreurs.slice(-4));throw e;
  }finally{await contexte.close();}
}
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.AINCRAD_CHROME||undefined,headless:true});
  try{
    console.log("Chromium",browser.version(),rapide?"· parcours réduit":"· parcours intégral");
    await mesure(browser,true);await mesure(browser);
    assert.deepEqual(erreurs,[]);console.log(resultats);
  }finally{await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});

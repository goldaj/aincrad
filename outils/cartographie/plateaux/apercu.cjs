"use strict";
const path=require("node:path"),fs=require("node:fs"),{pathToFileURL}=require("node:url");
const {chromium}=require("playwright-core");
const sharp=require("sharp");
const REP=path.resolve(__dirname,"../../../docs/cartes");
async function anciens(){
  for(const [k,nom] of [["001","001-v2"],["002","002-v1"]]){
    await sharp(path.join(REP,nom,"apercu.jpg")).resize(180,180,{fit:"cover"}).webp({quality:84})
      .toFile(path.join(REP,"lecteur",k+".webp"));
  }
}
async function capture(browser,n,options={}){
  const k=String(n).padStart(3,"0"),dest=path.join(REP,k+(+n===58?"-v2":"-v1"));
  const ctx=await browser.newContext({viewport:{width:1512,height:946},offline:true,locale:"fr-FR",acceptDownloads:true});
  const p=await ctx.newPage();
  const erreurs=[];
  p.on("pageerror",e=>{console.error(e);erreurs.push(e.message);});
  p.on("console",m=>{if(m.type()==="error")console.error(m.text());});
  p.setDefaultTimeout(Number(process.env.AINCRAD_DELAI_MS)||35000);
  try{
    await p.goto(pathToFileURL(path.join(REP,"index.html")).href+"#"+k);
    await p.waitForSelector('body[data-etage="'+k+'"]');
    const prendre=async(nom,public_=false)=>{
      await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
      const capture=await p.screenshot({type:"jpeg",quality:92,timeout:Number(process.env.AINCRAD_DELAI_MS)||20000});
      fs.writeFileSync(path.join(public_?dest:process.env.AINCRAD_CACHE||".",nom+".jpg"),capture);
    };
    await p.locator(".hero img").first().evaluate(img=>img.decode());
    if(!options.sommaire)await prendre("lecteur",!options.test);
    if(!options.test&&!options.sommaire){
      let download=p.waitForEvent("download");
      await p.click("#tirage");
      await p.click('[data-act="png:entier"]');
      const file=await (await download).path();
      await sharp(file).resize(1800).webp({quality:86}).toFile(path.join(dest,"plan.webp"));
      await sharp(Buffer.from(fs.readFileSync(path.join(dest,"donnees/paysage.js"),"utf8").split(",")[1].split('"')[0],"base64")).resize(180).webp({quality:81}).toFile(path.join(dest,"apercu.webp"));
    }
    if(["4","6"].includes(n)&&!options.test){
      const rang=n==="4"?18:10;
      await p.evaluate(id=>{location.hash=id;},k+"/interieur:tour-"+rang);
      const t=p.frameLocator("#volume iframe");
      await t.locator("#niveau").filter({hasText:"Niveau "+rang}).waitFor();
      await t.locator("#regle button").first().waitFor();
      await p.mouse.move(10,10);
      await prendre("tour",true);
      await t.locator("#carte").click();
      await p.locator("#volume").waitFor({state:"hidden"});
    }
    if(n==="3"&&!options.test){
      await p.click("header .etage");
      await p.mouse.move(28,85);
      await p.locator("#silhouette").waitFor();
      await p.evaluate(async()=>Promise.all([...document.querySelectorAll(".mini")].slice(0,12).map(v=>v.decode())));
      await prendre("../lecteur/etages",true);
      await p.keyboard.press("Escape");
    }
    for(const etape of options.points||[]){
      if(etape==="mobile")await p.setViewportSize({width:390,height:844});
      else if(etape==="soir"||etape==="noms")await p.keyboard.press(etape==="soir"?"l":"r");
      else if(etape==="assemble"||etape==="eclate")await p.frameLocator("#volume iframe").locator(etape==="assemble"?"#ferme":"#ouvert").click();
      else await p.evaluate(q=>{location.hash=q;},k+"/"+etape);
      await p.waitForTimeout(360);
      await prendre(k+"-"+etape.replaceAll(":","-"));
    }
    if(erreurs.length)throw Error(erreurs.join("; "));
    console.log("Aperçu",k,await p.locator("h1").textContent());
  }catch(e){
    await p.screenshot({path:path.join(process.env.AINCRAD_CACHE||".","echec.jpg")});
    throw e;
  }finally{await ctx.close();}
}
if(require.main===module)(async()=>{
  const browser=await chromium.launch({executablePath:process.env.AINCRAD_CHROME||undefined,headless:true});
  try{
    if(process.argv.includes("--sommaire")){
      await anciens();
      await capture(browser,"3",{sommaire:true});return;
    }
    for(const arg of process.argv.slice(2)){
      const [n,...points]=arg.split("/");
      await capture(browser,n,{test:points.length>0,points});
    }
  }finally{await browser.close();}
})().catch(err=>{console.error(err);process.exitCode=1;});
module.exports=capture;

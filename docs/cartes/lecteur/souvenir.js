"use strict";
// Une feuille de quatre peintures originales par disque. L’index de la feuille
// et l’ordre de visite sont indépendants. Aucun téléchargement pour le tirage.
const Souvenir=(()=>{
  function ouvrir(data){
    const brut=atob(data.split(",")[1]),octets=new Uint8Array(brut.length);
    for(let i=0;i<brut.length;i++)octets[i]=brut.charCodeAt(i);
    return URL.createObjectURL(new Blob([octets],{type:"image/webp"}));
  }
  function imprimer(d,p,decor){
    const feuille=document.createElement("canvas");
    feuille.width=2160;feuille.height=1440;
    const g=feuille.getContext("2d"),peinture=decor.peinture;
    const numero=String(d.etage).padStart(3,"0");
    const j=d.vues.indexOf(p.id),i=d.haltes.findIndex(t=>t.id===p.id);
    const halte=d.haltes[i];
    const vert="#102f3a",clair="#f9f1dc",or="#e6c081";
    const cercle=(x,y,r)=>{g.beginPath();g.arc(x,y,r,0,Math.PI*2);};
    const ligne=(x,y,u,v)=>{g.beginPath();g.moveTo(x,y);g.lineTo(u,v);g.stroke();};
    function texte(s,x,y,t,f,c,l){
      g.font=t+"px "+f;
      if(g.measureText(s).width>l)g.font=Math.floor(t*l/g.measureText(s).width)+"px "+f;
      g.fillStyle=c;g.fillText(s,x,y);
    }
    g.imageSmoothingQuality="high";
    g.fillStyle=vert;g.fillRect(0,0,2160,1440);
    // Garder le centre de la vignette et laisser une marge au joint des peintures.
    const w=peinture.naturalWidth/2,h=peinture.naturalHeight/2;
    const k=Math.max(2160/(w*.976),1110/(h*.976));
    const sw=2160/k,sh=1110/k;
    g.drawImage(peinture,(j%2+.5)*w-sw/2,(j<2?.5:1.5)*h-sh/2,sw,sh,0,0,2160,1110);
    const soir=g.createLinearGradient(0,875,0,1110);
    soir.addColorStop(0,"#102f3a00");soir.addColorStop(1,"#112d3752");
    g.fillStyle=soir;g.fillRect(0,875,2160,235);
    g.strokeStyle=or;g.lineWidth=2;ligne(0,1110,2160,1110);
    g.strokeStyle="#fff1d2c7";g.strokeRect(25,25,2110,1390);
    g.strokeStyle=or;g.lineWidth=4;
    for(const x of [25,2135])for(const y of [25,1415]){
      ligne(x,y,x+(x<100?68:-68),y);ligne(x,y,x,y+(y<100?68:-68));
    }
    // Médaillon du plateau, nord en haut. Le point est repris à l’échelle du disque.
    const cx=1913,cy=1185,r=168;
    cercle(cx,cy,r+23);g.fillStyle=vert;g.fill();
    g.strokeStyle=or;g.lineWidth=3;cercle(cx,cy,r+10);g.stroke();
    g.save();cercle(cx,cy,r);g.clip();
    g.drawImage(decor.fond,cx-r,cy-r,2*r,2*r);
    g.restore();
    g.strokeStyle=clair;g.lineWidth=2;cercle(cx,cy,r);g.stroke();
    const u=cx+r*p.x/d.rayon,v=cy+r*p.y/d.rayon;
    cercle(u,v,17);g.fillStyle="#972d18";g.fill();g.lineWidth=5;g.stroke();
    cercle(u,v,4);g.fillStyle=clair;g.fill();
    for(let a=0;a<4;a++){
      g.save();g.translate(cx,cy);g.rotate(a*Math.PI/2);
      g.beginPath();g.moveTo(0,-r-20);g.lineTo(9,-r-3);g.lineTo(-9,-r-3);
      g.closePath();g.fillStyle=or;g.fill();g.restore();
    }
    const sans='"Segoe UI",sans-serif',serif='Georgia,serif';
    const serie=d.horsSerie?"HORS SÉRIE   ·   "+numero:"PLATEAU   "+numero;
    texte("A I N C R A D     /     "+serie+"     /     "+p.titre.toLocaleUpperCase("fr"),91,1185,31,sans,or,1550);
    texte(halte.titre,87,1289,89,serif,clair,1580);
    const loc=(x,pos,neg)=>String(Math.abs(Math.round(x)))+" m "+(x<0?neg:pos);
    const mention=d.horsSerie?"Attribution écartée · Montagne du 55ᵉ en japonais":"Interprétation du projet";
    texte(mention+"     ·     "+loc(p.x,"E","O")+"     "+loc(p.y,"S","N"),92,1361,30,sans,"#c9ddda",1340);
    texte("0"+(i+1)+"   /   04",1470,1361,30,sans,or,186);
    return new Promise((ok,ko)=>feuille.toBlob(v=>v?ok(v):ko(new Error("Tirage incomplet")),"image/png"));
  }
  return {ouvrir,imprimer};
})();

"use strict";
(()=>{
  const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
  const page=$("#details"),dialogue=$("#dialogue"),requete=$("#requete"),contenu=$("#contenu");
  const {opts:o,monde:m,fr,longueur,raf,viser}=Carte;
  const {abs,min,max,hypot,floor,round,ceil}=Math;
  const {cent,borne}=Geo;
  const ech=v=>String(v).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
  const simplifie=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().replace(/[-’' _]/g,"");
  const code=n=>String(n).padStart(3,"0");
  const pict=n=>'<svg aria-hidden="true"><use href="#i-'+n+'"/></svg>';
  const titre=(t,s)=>'<div class="sur">'+ech(s||"Aincrad · "+code(d.etage))+'</div><h1>'+ech(t)+'</h1>';
  const h3=t=>"<h3>"+ech(t)+"</h3>";
  const btn=(act,texte,icone,cls="",aide="")=>'<button data-act="'+act+'" class="'+cls+'" '+(aide?' title="'+ech(aide)+'" aria-label="'+ech(aide)+'"':"")+'>'+(icone?pict(icone):"")+(texte?"<span>"+ech(texte)+"</span>":"")+"</button>";
  const actions=(...a)=>'<div class="actions">'+a.join("")+"</div>";
  const ligne=(id,t,sub="",gauche="",cls="")=>'<button data-act="'+id+'" class="liste '+cls+'">'+gauche+'<span><b>'+ech(t)+'</b>'+(sub?'<small>'+ech(sub)+'</small>':"")+'</span>'+pict("arrow")+'</button>';
  const typeOrig={"œuvre":"Officiel",fans:"Fans",projet:"Extrapolé",invention:"Inventé"};
  const nomClasse=v=>v==="œuvre"?"oeuvre":v;
  const signe=v=>'<i class="symbole '+nomClasse(v)+'"></i>';
  const ident=p=>'<div class="origine '+nomClasse(p.origine)+'">'+signe(p.origine)+typeOrig[p.origine]+"</div>";
  const site=id=>d.sites.find(p=>p.id===id);
  const xyk=(x,y)=>"E "+fr(x,2)+" m · N "+fr(-y,2)+" m";
  const retour=()=>btn("debut","Vue du plateau","back","retour");
  const racine="https://github.com/goldaj/aincrad/blob/main/";
  const modes=[["carte","Carte","map"],["routes","Itinéraires","route"],["relief","Relief","level"],["confiance","Confiance","check"],["plans","Plans","plans"],["sources","Sources","book"]];
  const outils=[["plus","zoom","Agrandir (+)"],["moins","minus","Réduire (−)"],["centre","aim","Vue entière (0)"],
    ["regle","ruler","Mesurer (M)"],["zone","plot","Relevé de quartier (B)"],["noms","eye","Afficher les noms (R)"],
    ["soir","moon","Lumière du soir (L)"],["plein","full","Agrandir la carte (F)"]];
  let d,decor,version=0,idObjet,tempo,reprise=false;
  $("#modes").innerHTML=modes.map(([k,t,i])=>btn("mode:"+k,t,i,"",t)).join("");
  // Le 058 v1 se lit isolément. Il ne remplace jamais le 058 v2 dans une montée.
  const reunis=!!window.TOMES&&new URLSearchParams(location.search).get("reunis")==="1";
  const retourSerie=reunis?"?reunis=1":"?";
  function volumes(){
    if(!window.TOMES)return "";
    if(reunis)return '<span> · Les trois volumes sont réunis.</span>';
    return '<div class="tags tomes">'+TOMES.map(([a,b,zip])=>a===TOME?
      '<b>'+code(a)+'–'+code(b)+'</b>':
      '<a href="https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/'+zip+'">'+code(a)+'–'+code(b)+' ↓</a>').join("")+
      '<a href="?reunis=1#'+code(d.etage)+'/etages">J’ai réuni les 3 ZIP</a></div>';
  }
  const courant58=PLATEAUX.find(p=>p.n===58);
  const aDeuxEditions=courant58?.creation&&window.ARCHIVE58;
  window.ANCIEN58=!!(courant58?.horsSerie||aDeuxEditions&&new URLSearchParams(location.search).get("archive")==="058");
  if(aDeuxEditions&&ANCIEN58)PLATEAUX.splice(PLATEAUX.indexOf(courant58),1,ARCHIVE58);
  function autreEdition(){
    if(!aDeuxEditions||d.etage!==58)return "";
    return '<p class="compact"><a href="'+retourSerie+(ANCIEN58?"#058":(reunis?"&":"")+"archive=058#058")+'">'+
      (ANCIEN58?"Retour à la création du 058":"Ancienne attribution de la montagne · hors série")+'</a></p>';
  }
  const cleFiltre=v=>v==="projet"&&!d.proposition?"terrain":v;
  function filtres(){
    const liste=Object.entries(typeOrig).filter(([v])=>d.proposition?d.sites.some(p=>p.origine===v):v!=="invention");
    $("#origines").innerHTML=liste.map(([v,t])=>'<button class="'+nomClasse(v)+'" data-act="filtre:'+cleFiltre(v)+'" title="Afficher ou masquer les repères · '+t+'">'+signe(v)+t+'</button>').join("");
  }
  function rendreVisible(p){
    if(!Carte.entree(p))o[cleFiltre(p.origine)]=true;
    if(d.proposition&&(o.projet||o.invention))o.terrain=true;
  }
  $("#commandes").innerHTML=[outils.slice(0,3),outils.slice(3)].map(l=>"<div>"+l.map(([k,i,t])=>btn(k,"",i,"",t)).join("")+"</div>").join("");
  function informer(t){
    const a=$("#annonce");a.textContent=t;a.hidden=false;
    clearTimeout(tempo);tempo=setTimeout(()=>a.hidden=true,3200);
  }
  function onglets(){
    for(const b of $$("nav button,#origines button,#commandes button")){
      const [k,v]=b.dataset.act.split(":");
      let actif=k==="mode"?o.mode===v:k==="filtre"?o[v]:k==="plein"?document.body.classList.contains("plein"):k==="zone"?o.releve:o[k];
      if(actif!==undefined)b.setAttribute("aria-pressed",!!actif);
    }
    $("#plan").classList.toggle("outil",o.regle||o.releve);
  }
  function montrer(html){
    Suivi.liberer();
    page.innerHTML=(d?.horsSerie?'<aside class="avertir">'+ech(d.horsSerie)+' '+btn("saut:55:montagne","Voir le 55ᵉ","arrow","retour")+'</aside>':"")+html;page.scrollTop=0;onglets();raf();
  }
  function mobile(){
    document.body.classList.remove("plein");
    if(matchMedia("(max-width:740px)").matches&&document.body.classList.contains("etendu"))document.body.classList.remove("etendu");
  }
  function reinit(mode="carte"){
    Suivi.liberer();
    if(Loupe.active())Loupe.fermer();
    Object.assign(o,{mode,selection:null,halte:null,circuit:null,piquet:null,itineraire:null,mesure:[],profil:null,milieu:null,cap:0,releve:false,regle:false});
    idObjet=null;requete.value="";
    if(d?.proposition)o.terrain=o.invention||o.projet;
    if(mode!=="carte"&&mode!=="sources"&&mode!=="confiance")o.terrain=true;
    onglets();
  }
  function hash(clef=""){
    const cible="#"+code(d.etage)+(clef?"/"+clef:"");
    if(location.hash!==cible)history.replaceState(null,"",cible);
  }
  function dialogueOuvrir(nom,html){
    Suivi.pause();
    $("#titreDialogue").textContent=nom;contenu.innerHTML=html;
    if(!dialogue.open)dialogue.showModal();
    dialogue.scrollTop=0;
  }
  function fenetre(i){
    const p=site(d.vues[i]);
    return '<img src="'+decor.peinture.src+'" alt="'+ech(p.titre)+' · étude originale" style="'+(i%2?"right":"left")+':-1.6%;'+(i>1?"bottom":"top")+':-1.6%">';
  }
  function visuel(i,large=false) {
    const j=i<0?0:i%4,p=site(d.vues[j]),img=fenetre(j);
    if(large)return '<div class="illustration">'+img+'</div>';
    return '<button class="hero" data-act="vue:'+j+'">'+img+'<span>'+ech(p.titre)+' · interprétation</span>'+pict("more")+'</button>';
  }
  const positionHalte=id=>d.haltes.findIndex(h=>h.id===id);
  const postale=i=>btn("postale:"+i,"Carte postale · PNG","images","envoi");
  function vue(i){
    const p=site(d.vues[i]),q=positionHalte(p.id);
    const autre=s=>d.vues.indexOf(d.haltes[(q+4+s)%4].id);
    dialogueOuvrir(p.titre,visuel(i,true)+'<p class="lead">'+ech(d.haltes[q].texte)+'</p>'+
      actions(btn("vue:"+autre(-1),"Précédente","back"),btn("vue:"+autre(1),"Suivante","arrow"),btn("voyage:"+q,"Voir la halte","pin","fort"),postale(q))+
      '<p class="compact">'+(d.horsSerie?ech(d.horsSerie)+" ":"")+'Étude d’ambiance originale. La perspective peinte ne fournit aucune mesure. Pour les dimensions et le nombre des ouvrages, suivre le plan.</p>');
  }
  function voyage(i){
    const h=d.haltes[i];if(!h){depart();return;}
    const p=site(h.id),j=d.vues.indexOf(p.id);
    mobile();reinit();o.selection=p.id;o.halte=i;
    rendreVisible(p);
    hash("voyage:"+i);viser(p.x,p.y,min(50,max(3,d.rayon/max(120,p.rayon*1.9))));
    const prochain=PLATEAUX.find(t=>!t.horsSerie&&t.n>d.etage);
    const suite=i<3?btn("voyage:"+(i+1),"Halte suivante","arrow","fort"):
      (prochain&&!d.horsSerie?btn("continuer:"+prochain.n,"Carte suivante · "+code(prochain.n),"arrow","fort"):
      btn("etages","Autres cartes","volume","fort"));
    const vignettes=d.haltes.map((a,q)=>'<button data-act="voyage:'+q+'" aria-label="'+ech((q+1)+" · "+a.titre)+'" title="'+ech(a.titre)+'" aria-current="'+(q===i?"step":"false")+'">'+fenetre(d.vues.indexOf(a.id))+'<b>'+(q+1)+'</b></button>').join("");
    montrer(retour()+titre(h.titre,"Voyage · "+code(d.etage)+"  /  Halte "+(i+1)+" sur 4")+
      '<div class="etape">'+visuel(j)+'<div class="vignettes">'+vignettes+'</div>'+
      '<p class="lead">'+ech(h.texte)+'</p></div>'+
      actions(i?btn("voyage:"+(i-1),"Précédente","back"):btn("debut","Vue entière","map"),suite)+
      ligne("lieu:"+p.id,p.titre,"Sur le plan · "+typeOrig[p.origine],signe(p.origine))+
      actions(btn("vue:"+j,"Agrandir la vue","more"),postale(i))+
      '<p class="compact">Promenade imaginée à partir du plan. Les quatre peintures sont des interprétations des lieux. Les flèches gauche et droite changent de halte.</p>'+liensPlans(p.id));
  }
  function nomJP(p){
    const v=d.graphies?.[p.id];
    if(!v?.japonais)return "";
    return v.japonais+({Lecteurs:" · index de lecteurs","Image à confirmer":" · graphie à vérifier"}[v.statut]||"");
  }
  function graphie(p){
    const g=d.graphies?.[p.id];
    if(!g||d.horsSerie)return "";
    return '<details><summary>Noms et variantes · '+ech(g.statut)+'</summary>'+
      '<b>'+ech(g.nom)+'</b>'+(g.japonais?'<p lang="ja">'+ech(g.japonais)+'</p>':"")+
      (g.variantes?'<p>'+ech(g.variantes)+'</p>':"")+'<p>'+ech(g.limite)+'</p>'+
      '<div class="tags"><a target="_blank" rel="noopener" href="'+racine+'docs/lieux.md#étage-'+code(d.etage)+'">Registre des noms ↗</a>'+
      g.ecarts.split(" ").filter(Boolean).map(k=>'<a target="_blank" rel="noopener" href="'+racine+'docs/divergences.md#'+k.toLowerCase()+'">'+ech(k)+'</a>').join("")+'</div>'+
      g.sources.split(" ").map(source).join("")+'</details>';
  }
  function ligneSite(p,n=d.etage){
    return ligne("saut:"+n+":"+p.id,p.titre,nomJP(p)||typeOrig[p.origine],signe(p.origine));
  }
  function agences(){
    const notice=d.esquisse?d.edition+"/README.md":code(d.etage)+".md";
    return '<div class="tags"><a target="_blank" rel="noopener" href="'+racine+'etages/'+code(d.etage)+'.md">Fiche d’étage ↗</a><a target="_blank" rel="noopener" href="'+racine+'docs/cartes/'+notice+'">'+(d.esquisse?"Choix et provenance":"Archives du plan")+' ↗</a></div>';
  }
  function depart(centrer=true){
    reinit();hash();if(centrer)viser();
    const abords=d.sites.filter(p=>(p.rang===1||d.proposition&&p.origine==="œuvre")&&Carte.entree(p));
    const s='<div class="sous"><span lang="ja">アインクラッド · 第 '+d.etage+' 層</span><span>Ø '+longueur(2*d.rayon)+' · '+fr(Math.PI*(d.rayon/1000)**2,2)+' km²</span></div>';
    montrer(titre(d.titre,"Plateau "+code(d.etage))+s+autreEdition()+visuel(0)+'<p class="lead">'+ech(d.accroche)+'</p>'+
      (d.esquisse?'<aside class="avertir"><b>Création libre</b> · Géographie imaginée. '+btn("mode:sources","Origine de l’ambiance","eye","retour")+'</aside>':d.proposition?'<aside class="avertir">Carte libre · '+ech(d.sites.find(p=>p.origine==="œuvre").pointDepart)+' '+btn("indices",o.terrain?"Isoler les indices officiels":"Rétablir la carte","eye","retour")+'</aside>':!d.horsSerie&&d.E<=50?'<p class="avertir">Étude exploratoire. Les quelques lieux décrits laissent la majeure partie de ce plateau à l’invention.</p>':"")+
      actions(btn("voyage:0","Voyage illustré","images","fort"),btn("trajet:0","La traversée","route"),btn("etages","Autre étage","volume"),btn("lieu:seuil","Point d’arrivée","pin"))+
      liensPlans()+
      h3(d.proposition&&!o.terrain?"Indices · positions proposées":"Repères principaux")+abords.map(p=>ligneSite(p)).join("")+
      h3("Choix de la carte")+'<p>'+ech(d.choix)+'</p><p class="compact">Les positions exactes, le relief et les liaisons sont des propositions du projet.</p>'+agences()+
      actions(btn("aide","Lire la carte","info"),btn("export","Tirages et données","more")));
  }
  function tags(ids){
    return '<div class="tags">'+ids.map(k=>btn("ref:"+k,k)).join("")+'</div>';
  }
  const niveau=(v1,v2)=>'<div class="nombres">'+[["Implantation",v1],["Détail dessiné",v2]].map(([t,q])=>'<div>'+t+'<b>'+q+' %</b><meter min="0" max="100" value="'+q+'"></meter></div>').join("")+'</div>';
  function extraits(p){
    if(!p.images?.length)return "";
    return '<div class="extraits"><b>Aspect · exemplaires privés</b>'+
      p.images.map(([t,lien])=>'<a target="_blank" rel="noopener noreferrer" href="'+ech(lien)+'">'+ech(t)+' ↗</a>').join("")+
      '<span>Ces images éclairent le décor. Les coordonnées restent proposées.</span></div>';
  }
  function fiche(id,focus=true){
    const p=site(id);if(!p){depart();return;}
    mobile();reinit();o.selection=id;
    rendreVisible(p);
    hash(modes.some(([m])=>m===id)?"lieu:"+id:id);if(focus)Carte.centrer(p);
    const i=d.vues.indexOf(id),v=nomJP(p);
    const ref=p.lectures.concat(p.cotes,p.fans);
    const parcours=d.voies.map((v,i)=>v.etapes.includes(id)?ligne("trajet:"+i,v.titre,longueur(v.longueur),pict("route")):"").join("");
    const z=decor.z(p.x,p.y);
    const suivant=id==="tour"?d.etage+1:id==="seuil"?d.etage-1:0;
    let passage="";
    if(suivant===2)passage=ligne("ancien:2","Revenir au 2ᵉ","Palier supérieur de la tour",pict("return"));
    else if(!d.horsSerie&&window.TOMES&&suivant>=3&&suivant<=100&&!PLATEAUX.some(t=>t.n===suivant)){
      const [a,b,zip]=TOMES.find(([a,b])=>suivant>=a&&suivant<=b);
      passage='<p><a href="https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/'+zip+'">Accès au '+code(suivant)+' · Télécharger le ZIP '+code(a)+'–'+code(b)+' ↓</a></p>';
    }
    else if(!d.horsSerie&&PLATEAUX.some(t=>t.n===suivant&&!t.horsSerie)){
      const autre=id==="tour"?"seuil":"tour";
      passage=ligne("saut:"+suivant+":"+autre,(autre==="seuil"?"Monter":"Redescendre")+" au "+suivant+"ᵉ","Voir l’autre côté du passage",pict("volume"));
    }
    montrer(retour()+ident(p)+"<h1>"+ech(p.titre)+"</h1>"+(v?'<p lang="ja" class="compact">'+ech(v)+"</p>":"")+
      '<div class="sous"><span>'+xyk(p.x,p.y)+'</span><span>Z '+(z==null?"—":fr(z,1)+' m')+'</span></div>'+
      (i!==-1?visuel(i):"")+
      actions(btn("situer","Voir sur le disque","aim"),btn("zone","Relevé à l’échelle","plot"),
        btn(id==="seuil"?"relier":"relier:seuil:"+id,id==="seuil"?"Préparer la montée":"Venir du seuil","route","large"))+liensPlans(id)+passage+
      (p.pointDepart?h3("Point de départ")+'<p>'+ech(p.pointDepart)+'</p>'+h3("Extrapolation")+'<p>'+ech(p.extrapolation)+'</p>':"")+
      h3(d.proposition?"Invention":"Parti de dessin")+'<p class="lead">'+ech(p.invention||p.interpretation)+'</p>'+extraits(p)+graphie(p)+
      (ref.length?h3("Appuis du motif")+ref.map((k,j)=>{
        const r=d.refs[k];
        return '<details '+(j===0?"open":"")+'><summary>'+k+' · '+ech(r.support)+'</summary><b class="compact">'+ech(r.type)+'</b><p>'+ech(r.texte)+'</p>'+btn("ref:"+k,"Passage et sources","book","lien")+'</details>';
      }).join(""):d.proposition?"":"<p>Ce lieu est une création du projet.</p>")+
      niveau(p.position,p.aspect)+'<p class="compact">Appréciations locales du projet. Les coordonnées précises restent proposées.</p>'+
      (parcours?h3("Trajets à proximité")+parcours:"")+agences());
  }
  const volume=$("#volume");
  let pageDeRetour;
  function serie(n){
    const cle="tour-"+String(n).padStart(2,"0");
    if(!d.interieurs?.[cle])return;
    if(!volume.open)pageDeRetour=location.hash;
    const vue=document.createElement("iframe");
    vue.title="Plans de la tour · "+code(d.etage);
    vue.name="aincrad/"+cle;
    vue.src=d.edition+"/tour.html";
    volume.replaceChildren(vue);
    hash("interieur:"+cle);
    if(!volume.open)volume.showModal();
    vue.focus();
  }
  function fermerSerie(retour=true){
    if(!volume.open)return;
    if(retour&&pageDeRetour)history.replaceState(null,"",pageDeRetour);
    volume.close();
    volume.replaceChildren();
  }
  volume.addEventListener("cancel",e=>{e.preventDefault();fermerSerie();});
  window.addEventListener("message",e=>{
    if(!volume.open||e.source!==volume.firstElementChild?.contentWindow)return;
    if(e.data==="aincrad:retour"){fermerSerie();return;}
    const {plan,commande}=e.data||{};
    const niveau=d.interieurs?.[plan];
    if(!niveau)return;
    if(!commande){hash("interieur:"+plan);return;}
    if(niveau.renvois.some(([cmd])=>cmd===commande)){
      fermerSerie();action(commande);
    }
  });
  function liensPlans(id){
    const etudes=Planches.rep(d.etage).filter(r=>!id||r.points.some(q=>q.lieu===id));
    const pile=d.interieurs&&(!id||id==="tour"||id==="port")?
      ligne("niveaux:1","Tous les niveaux de la tour","Éclaté · "+Object.keys(d.interieurs).length+" plans",pict("volume")):"";
    return etudes.length||pile?h3("Plans de détail")+pile+etudes.map(r=>ligne("plan:"+r.id,r.titre,r.type,pict("plans"))).join(""):"";
  }
  function tiragePlan(){
    return actions(btn("dessin:png","Tirage PNG","images","fort"),btn("dessin:svg","Dessin SVG","plot"));
  }
  function etude(id){
    const p=Planches.rep(d.etage).find(q=>q.id===id);
    if(!p){clicMode("plans");return;}
    mobile();reinit("plans");hash("plan:"+id);Loupe.ouvrir(d,p,btn,decor.z);
    const points=[...new Set(p.points.map(q=>q.lieu))].map(site);
    const refs=[...new Set(points.flatMap(q=>[...q.lectures,...q.cotes,...q.fans]))];
    const suite={
      "3/racines":[["autreplan:4:ilot","Le palier du 004"],["saut:4:seuil","Voir l’îlot"]],
      "4/rovia":[["trajet:20","Faire le tour des quartiers"],["trajet:21","Entrer au chantier"]],
      "65/cage":[["autreplan:66:palier","Déboucher au 066"],["saut:66:seuil","Sur le disque supérieur"]],
      "66/palier":[["autreplan:65:cage","Redescendre au 065"],["saut:65:tour","Sur le disque inférieur"]],
      "74/salle":[["saut:75:seuil","Monter au 075"]],
      "4/ilot":[["autreplan:3:racines","Vers les portes du 003"],["trajet:0","Suivre le canal"]],
      "5/cristal":[["saut:6:seuil","Monter au 006"]],
      "6/pentagone":[["niveaux:10","Niveau 10"],["saut:7:seuil","Monter au 007"]],
      "4/dix":[["niveaux:10","Niveau 10"],["niveaux:18","Niveau 18"],["autreplan:7:froid","Voir l’autre salle au 007"]],
      "4/granit":[["niveaux:20","Niveau 20"],["saut:5:seuil","Monter au 005"]],
      "7/froid":[["autreniveau:4:18","Aller au 004 · niveau 18"],["autreplan:4:dix","Voir l’autre salle"]],
    }[d.etage+"/"+id];
    montrer(btn("mode:plans","Tous les plans","back","retour")+titre(p.titre,p.type)+
      '<p class="compact">Choisissez un numéro pour retrouver le lieu sur le disque. '+(id==="rovia"?"Les flèches ouvrent les deux itinéraires. ":suite&&id!=="pentagone"?"Le cartouche de l’autre étage ouvre le passage. ":"")+'La molette, le pincement ou le double clic agrandissent le dessin.</p>'+
      tiragePlan()+(suite?actions(...suite.map(([cle,t])=>btn(cle,t,"volume"))):"")+h3(d.horsSerie?"Ancien témoin":"Appuis")+'<p>'+ech(p.appui)+'</p>'+h3("Dessin proposé")+'<p>'+ech(p.choix)+'</p>'+
      h3("Situation sur le plateau")+points.map(q=>ligneSite(q)).join("")+(refs.length?h3("Lectures et cotes")+tags(refs):"")+agences());
  }
  function plans(){
    let lignes="";
    for(const [id,t] of [["œuvre","Œuvres officielles"],["fans","Apports de lecteurs"],["projet","Extrapolations"],["invention","Inventions"]]){
      const ps=d.sites.filter(p=>p.origine===id);
      if(!ps.length)continue;
      lignes+=h3(t+" · "+ps.length)+ps.map(p=>ligneSite(p)).join("");
    }
    montrer(retour()+titre("Plans des lieux")+liensPlans()+h3("Explorer la carte")+actions(btn("zone","Relevé de quartier","plot"),btn("vues","Vues d’ambiance","images"))+
      '<p class="compact">Choisissez une destination pour rejoindre son plan rapproché. Les repères masqués se réactivent à la sélection.</p>'+lignes);
  }
  function source(k){
    const v=d.sources[k];
    if(!v)return "";
    const [nom,consultation,lng,url]=v;
    const lien=/^https?:\/\/[^\s]+$/.test(url)?url:racine+"docs/lectures.md";
    return '<div class="registre"><b>'+ech(k+" · "+nom+" · "+lng)+'</b><p>'+ech(consultation)+'</p><a target="_blank" rel="noopener" href="'+ech(lien)+'">'+(url===lien?"Voir la référence":"Concordance des exemplaires")+' ↗</a></div>';
  }
  function ref(k){
    let r=d.refs[k];if(!r)return;
    reinit("sources");hash("ref:"+k);
    const usagers=d.sites.filter(p=>[...p.lectures,...p.cotes,...p.fans].includes(k));
    montrer(btn("mode:sources","Tous les appuis","back","retour")+titre(k+" · "+r.support,r.type)+
      '<p class="lead">'+ech(r.texte)+'</p><p class="compact">'+ech(r.passage)+'</p>'+
      r.sources.split(" ").map(source).join("")+h3("Sur le plan")+usagers.map(p=>ligneSite(p)).join("")+agences());
  }
  function inspiration(){
    if(!d.esquisse)return "";
    const a=d.esquisse.image;
    return h3("Lumière et matières")+'<p><b>'+ech(a.lieu)+'</b> · Animé de 2012, épisode '+a.episode+' à '+a.minutage+'.</p>'+
      '<div style="display:flex;gap:3px;height:24px">'+[a.couleur_a,a.couleur_b,a.couleur_c].map(c=>'<div style="flex:1;background:'+c+'"></div>').join("")+'</div>'+
      '<p class="compact">'+ech(a.indication)+'</p><p>'+ech(d.esquisse.parti)+'</p>'+
      '<p class="compact">Cette scène donne une ambiance. Elle ne situe aucun lieu sur ce disque. <a target="_blank" rel="noopener" href="'+racine+'docs/visuel/nuancier.md">Nuancier de la série ↗</a></p>'+
      h3("Ce que retient le dossier")+'<p>'+ech(d.synthese)+'</p>'+
      '<p class="compact">Les jeux et les récits de fans restent des versions distinctes. Les liens vers les témoins et leur niveau de consultation figurent dans la fiche d’étage.</p>'+
      h3("Dans cette création")+'<p>'+ech(d.choix)+'</p><p>'+ech(d.reserve)+'</p>';
  }
  function sources(){
    montrer(retour()+titre("Sources du dessin")+inspiration()+'<p class="compact">La série principale prime sur Progressive. Chaque passage conserve son niveau de lecture. Les traductions restent provisoires. Les variantes sont archivées dans la fiche d’étage.</p>'+agences()+
      ["L","C","F"].map((n,i)=>{
        const cles=Object.keys(d.refs).filter(k=>k[0]===n);
        return cles.length?h3(["Lectures","Cotes et décomptes","Contributions de fans"][i]+" · "+cles.length)+cles.map(k=>ligne("ref:"+k,k+" · "+d.refs[k].support,d.refs[k].texte.slice(0,111)+(d.refs[k].texte.length>111?"…":""))).join(""):"";
      }).join(""));
  }
  function confiance(){
    montrer(retour()+titre("Confiance locale")+'<p>'+(d.esquisse?"Chaque point de cette création porte une appréciation nulle pour le premier SAO. La carte reste une proposition entière, y compris les routes et le relief.":"La teinte autour de chaque point porte sur le dessin de ce lieu. Le fond sombre est extrapolé.")+'</p>'+
      actions(btn("qualite:position","Implantation","pin",o.confiance==="position"?"fort":""),btn("qualite:aspect","Détail dessiné","eye",o.confiance==="aspect"?"fort":""))+
      '<div class="sous"><span>Faible</span><span>20 %</span><span>40 %</span><span>65 %</span><span>Forte</span></div><div style="background:linear-gradient(90deg,#c55174,#ec813e,#ffe290,#29dd9f);height:9px;border-radius:4px;margin-top:6px"></div>'+
      h3("Dossier documentaire")+'<p><b>K '+d.K+' %</b> de connaissance du premier SAO. <b>E '+d.E+' %</b> de confiance pour prolonger l’ambiance.</p><p class="compact">Ces notes décrivent la documentation du plateau. Les valeurs par repère apprécient une implantation ou un détail. Aucune de ces valeurs ne mesure une part de surface.</p>'+
      h3("Choix du plateau")+'<p>'+ech(d.choix)+'</p>'+d.sites.filter(Carte.entree).sort((a,b)=>b[o.confiance]-a[o.confiance]).map(p=>ligne("lieu:"+p.id,p.titre,p[o.confiance]+" %",signe(p.origine))).join(""));
  }
  function relief(){
    montrer(retour()+titre("Relief de projet")+'<p class="lead">Du point bas à '+fr(decor.min,1)+' m aux hauteurs à '+fr(decor.max,1)+' m.</p>'+
      h3("Équidistance des courbes")+actions(...[5,10,20,50].map(k=>btn("pas:"+k,k+" m","level",o.pas===k?"fort":"")))+
      '<p>La courbe renforcée revient toutes les cinq lignes. Le plan est gradué en mètres. Chaque plateau a un zéro local.</p>'+
      actions(btn("regle","Tracer une coupe","ruler"),btn("zone","Extraire le sol","plot"))+
      h3("Réserves pour la suite")+'<p>'+ech(d.reserve)+'</p><p class="compact">Échantillons tous les 10 m. Le sol nu ne décrit ni la profondeur des lacs, ni les tabliers, ni les niveaux intérieurs.</p>');
  }
  function choisir(id,focus){
    if(o.circuit&&o.piquet){
      const {a,b}=o.circuit;
      relier(o.piquet==="a"?id:a.id,o.piquet==="b"?id:b.id);
    }else fiche(id,focus);
  }
  function encadrer(c){
    Carte.ajuster([c.a.xy,...c.trace,c.b.xy]);
  }
  function relier(debut="seuil",fin=d.etage===100?"sommet":"tour"){
    if(!site(debut)||!site(fin)){route();return;}
    reinit("routes");hash("relier:"+debut+":"+fin);
    for(const id of [debut,fin]){
      const p=site(id);
      rendreVisible(p);
    }
    const reseau=decor.reseau??=Reseau.construire(d);
    const c=o.circuit=reseau.relier(debut,fin);
    const choix=[...d.sites].sort((a,b)=>a.titre.localeCompare(b.titre,"fr"));
    function borne(acces,lettre,nom){
      const id="borne-"+lettre;
      const options=choix.map(p=>'<option value="'+p.id+'"'+(acces.id===p.id?" selected":"")+'>'+ech(p.titre)+'</option>').join("");
      const label=acces.ecart<.005?"Sur le tracé":(acces.etape?"Écart au jalon":"Écart au réseau")+" · "+longueur(acces.ecart);
      return '<div class="borne"><label for="'+id+'">'+lettre.toUpperCase()+" · "+nom+'</label><select id="'+id+'">'+options+'</select>'+
        btn("piquet:"+lettre,"","pin","pointer","Choisir "+(lettre==="a"?"le départ":"l’arrivée")+" sur la carte")+
        '<small>'+label+'</small></div>';
    }
    const enMarche=c.portions.length>0;
    const ecarts=[c.a,c.b].filter(q=>q.ecart>=.005);
    const isolement=d.etage===22&&[debut,fin].includes("falaises")?'<p class="avertir">L’enceinte du nord-ouest reste isolée. Aucun chemin représenté ne franchit sa falaise.</p>':"";
    montrer(btn("mode:routes","Tous les itinéraires","back","retour")+titre("Relier deux lieux")+
      borne(c.a,"a","Départ")+borne(c.b,"b","Arrivée")+
      actions(btn("relier:"+fin+":"+debut,"Inverser","return"),btn("encadrer","Vue du trajet","route"))+
      '<div class="total"><span>Sur les voies tracées</span><strong>'+longueur(c.longueur)+'</strong></div>'+
      isolement+(ecarts.length?'<p class="compact">Les écarts indiquent la distance en ligne droite du repère à son jalon ou, à défaut, au point du réseau le plus proche. Ils restent hors du trajet. L’accès sur place est à vérifier.</p>':"")+
      (enMarche?'<div id="coupe"></div>'+actions(btn("suivre","Voir ici","aim","fort"),btn("calculJSON","Tracé · JSON","more")):
        '<p>Les deux repères partagent le même point sur le réseau. Examinez les abords en gros plan.</p>')+
      (enMarche?h3("Chemin le plus court sur le plan")+c.portions.map((q,i)=>ligne("segment:"+i,q.titre,longueur(q.longueur)+" · "+q.mode,pict("route"))).join(""):"")+
      h3("Aux deux extrémités")+[c.a,c.b].map((q,i)=>ligne("acces:"+i,(i?"B · ":"A · ")+site(q.id).titre,xyk(...q.pt),pict("aim"))).join("")+
      '<p class="compact">Le calcul suit les voies de la carte dans les deux sens et minimise la distance horizontale. Les tunnels, canaux et passages variables suivent le dessin. Le profil indique le sol de surface.</p>');
    if(enMarche)profil(c.trace);
    encadrer(c);
    for(const el of $$(".borne select"))el.onchange=()=>{
      relier($("#borne-a").value,$("#borne-b").value);
      $("#"+el.id).focus({preventScroll:true});
    };
  }
  function telechargerCalcul(){
    const c=o.circuit;if(!c)return;
    const ancre=({id,pt,xy,ecart,etape})=>({id,repere:xy,sur_voie:pt,etape,ecart_hors_trajet_m:cent(ecart)});
    sauver("de-"+c.a.id+"-a-"+c.b.id+".json",{edition:d.edition,unite:"m",x:"est",y:"sud",
      statut:d.horsSerie||"Trajet horizontal proposé entre deux points du réseau. Les écarts aux lieux sont exclus.",
      depart:ancre(c.a),arrivee:ancre(c.b),longueur_plane_m:cent(c.longueur),
      portions:c.portions.map(q=>({...q,longueur:cent(q.longueur)})),trace:c.trace});
  }
  function route(id){
    reinit("routes");
    if(id===undefined){
      hash("routes");montrer(retour()+titre("Itinéraires")+
        actions(btn("relier","Relier deux lieux","route","large fort"))+
        '<p class="compact">Longueurs en projection horizontale. Les raccords et les détours sont proposés. Sélectionnez une ligne pour en parcourir le profil.</p>'+
        d.voies.map((v,i)=>ligne("trajet:"+i,v.titre,longueur(v.longueur)+" · "+v.mode,pict("route"))).join(""));
      return;
    }
    const v=d.voies[id];
    if(!v){route();return;}
    o.itineraire=id;hash("trajet:"+id);Carte.ajuster(v.trace);
    montrer(btn("mode:routes","Tous les itinéraires","back","retour")+titre(v.titre,"Parcours "+(1+id)+" · "+v.mode)+
      '<div class="sous"><span>Projection horizontale</span><strong>'+longueur(v.longueur)+'</strong></div>'+
      '<div id="coupe"></div>'+actions(btn("suivre","Voir ici","aim","fort"),btn("traversee","Vue entière","route"))+
      h3("Étapes du dessin")+v.etapes.map(k=>ligneSite(site(k))).join("")+
      '<p class="compact">Le profil suit le terrain de surface. Les escaliers, tabliers, bateaux et galeries ont leur propre niveau. Les pastilles colorées permettent de rejoindre les tronçons correspondants. Les repères ne garantissent pas la praticabilité en 3D.</p>');
    profil(v.trace);
  }
  function dist(a,b){return hypot(a[0]-b[0],a[1]-b[1]);}
  const total=p=>p.reduce((t,v,i)=>i?t+dist(v,p[i-1]):0,0);
  function profil(pts){
    const mesures=[];
    let s=0;
    for(let i=0;i<pts.length;i++){
      const n=i?max(1,ceil(dist(pts[i],pts[i-1])/8)):1;
      for(let j=1;j<=n;j++){
        const point=i?pts[i].map((x,k)=>Geo.melange(pts[i-1][k],x,j/n)):pts[i];
        if(mesures.length)s+=dist(point,mesures.at(-1).p);
        mesures.push({p:point,z:decor.z(...point),s});
      }
    }
    const val=mesures.filter(x=>x.z!=null);
    if(!val.length||s===0)return;
    const minZ=min(...val.map(x=>x.z)),maxZ=max(...val.map(x=>x.z));
    const lecture=o.mode==="routes";
    const entete=lecture?'<div class="lecture-du-profil">'+h3("Profil du sol")+
      '<button id="parcourir" title="Suivre la ligne sur la carte">'+pict("lire")+'<span>Parcourir</span></button></div>':h3("Profil du sol");
    $("#coupe").innerHTML=entete+'<canvas id="profil" width="720" height="280" aria-label="Profil du terrain le long du trajet"></canvas><input id="distance" type="range" min="0" max="1000" value="0" aria-label="Distance sur le profil"><div class="sous" id="lecture"></div>';
    const img=$("#profil"),curseur=$("#distance"),g=img.getContext("2d");
    const parcours=lecture&&(o.circuit||d.voies[o.itineraire]);
    const sections=parcours?Reseau.sections(d,parcours):[];
    const milieux=Reseau.milieux,types=[...new Set(sections.map(v=>v.type))];
    const particulier=types.some(k=>k!=="marche");
    if(particulier){
      const legende=document.createElement("div");
      legende.className="parties";legende.setAttribute("role","group");
      legende.setAttribute("aria-label","Rejoindre une partie du tracé");
      for(const type of types){
        const groupe=sections.filter(q=>q.type===type);
        const [nom,teinte]=milieux[type];
        const bouton=document.createElement("button");
        bouton.type="button";bouton.dataset.milieu=type;
        bouton.style.setProperty("--signe",teinte);
        const w=groupe.reduce((s,q)=>s+q.fin-q.debut,0);
        bouton.title=nom+" · "+longueur(w)+" au total · "+(groupe.length>1?"Montrer le tronçon suivant":"Montrer sur la carte");
        bouton.innerHTML='<i></i>'+nom+(groupe.length>1?' <b>×'+groupe.length+'</b>':"");
        let indice=0;
        bouton.onclick=()=>{
          const q=groupe[indice];indice=(indice+1)%groupe.length;
          changer((q.debut+q.fin)/(s*2));
          viser(...o.profil,borne(d.rayon/Math.max(56,.82*(q.fin-q.debut)),2,98));
        };
        legende.append(bouton);
      }
      $("#coupe").append(legende);
      if(types.includes("variable")){
        const texte=document.createElement("p");texte.className="avertir";
        texte.textContent=d.etage===7?"À Harin, les pierres émergent de l’eau. Les intervalles entre les appuis varient. Le tracé retient une suite de passages possible.":
          "Dans la forêt de l’Égarement, cette connexion ne représente qu’un état possible des portes.";
        $("#coupe").append(texte);
      }
    }
    const cles=$("#coupe").querySelectorAll("[data-milieu]");
    let actif=null;
    const tr=v=>[12+696*v.s/s,236-187*(v.z-minZ)/max(1,maxZ-minZ)];
    const base=document.createElement("canvas");base.width=720;base.height=280;
    function fond(g){
      g.clearRect(0,0,720,280);
      g.font="22px Segoe UI";g.fillStyle="#556d74";g.fillText(fr(maxZ,1)+" m",10,24);g.fillText(fr(minZ,1)+" m",10,271);
      if(particulier){
        for(const q of sections){
          const x=12+696*q.debut/s,w=696*(q.fin-q.debut)/s;
          g.fillStyle=milieux[q.type][1];
          g.fillRect(x,32,Math.max(1,w),9);
        }
        // Un pont peut mesurer moins d’un pixel au milieu d’un long trajet.
        for(const q of sections)if(q.type==="pont"){
          const x=12+348*(q.debut+q.fin)/s;
          g.fillStyle="#87511d";g.fillRect(x-2.5,26,5,21);
          g.fillStyle="#ffe596";g.fillRect(x-1,26,2,21);
        }
      }
      g.lineWidth=1.5;g.strokeStyle="#b9c9bf";
      for(let q=0;q<5;q++){g.beginPath();g.moveTo(12,48+47*q);g.lineTo(708,48+47*q);g.stroke();}
      const couleurs=g.createLinearGradient(0,45,0,239);
      couleurs.addColorStop(0,"#418d78ca");couleurs.addColorStop(1,"#b7b5683a");
      Geo.chemin(g,val.map(tr));g.strokeStyle="#185e5a";g.lineWidth=3.5;g.stroke();
      g.lineTo(708,236);g.lineTo(12,236);g.fillStyle=couleurs;g.fill();
    }
    fond(base.getContext("2d"));
    function position(t){
      const longueurVisee=t*s;
      let a=0,b=val.length-1;
      while(b-a>1){
        const milieu=(a+b)>>1;
        if(val[milieu].s<longueurVisee)a=milieu;else b=milieu;
      }
      const v0=val[a],v1=val[b],f=borne((longueurVisee-v0.s)/(v1.s-v0.s||1));
      const p=f<=0?v0.p:f>=1?v1.p:v0.p.map((q,i)=>Geo.melange(q,v1.p[i],f));
      const v={p,s:longueurVisee,z:decor.z(...p)??Geo.melange(v0.z,v1.z,f)};
      const [x,y]=tr(v);
      if(lecture){
        const portion=sections.find(q=>v.s<q.fin)||sections.at(-1);
        o.cap=Math.atan2(v1.p[1]-v0.p[1],v1.p[0]-v0.p[0]);
        o.milieu=portion.type;
        if(actif!==portion){
          actif=portion;
          for(const el of cles){
            const courant=el.dataset.milieu===portion.type;
            el.setAttribute("aria-pressed",courant);
          }
        }
      }
      o.profil=p;
      g.clearRect(0,0,720,280);g.drawImage(base,0,0);
      g.beginPath();g.moveTo(x,38);g.lineTo(x,237);g.strokeStyle="#9f5823";g.lineWidth=3;g.stroke();
      g.beginPath();g.arc(x,y,7,0,Math.PI*2);g.fillStyle="#fff";g.fill();g.stroke();
      $("#lecture").innerHTML="<b>"+longueur(v.s)+"</b><span>Altitude locale "+fr(v.z,1)+" m</span>";
      curseur.value=round(t*1000);
      curseur.setAttribute("aria-valuetext",longueur(v.s)+(lecture?" · "+milieux[o.milieu][0]:"")+" · Altitude du sol "+fr(v.z,1)+" m");raf();
    }
    if(lecture)Suivi.ouvrir(d,pts,mesures,s,position);
    const changer=t=>{if(!lecture||!Suivi.curseur(t))position(t);};
    curseur.oninput=()=>changer(curseur.value/1000);
    img.onpointermove=e=>{
      if(!Suivi.visible()||img.hasPointerCapture(e.pointerId))changer(borne((e.offsetX/img.clientWidth*720-12)/696));
    };
    img.onpointerdown=e=>{img.setPointerCapture(e.pointerId);img.onpointermove(e);};
    position(0);
  }
  function metres(){
    const n=o.mesure.length;
    o.profil=null;
    montrer(retour()+titre("Mesurer une ligne")+
      '<p>Posez des points sur la carte, dans le disque. Faites glisser la carte pour déplacer la vue.</p>'+
      '<div class="nombres"><div>Points<b>'+n+'</b></div><div>Distance plane<b>'+longueur(total(o.mesure))+'</b></div></div>'+
      actions(btn("undo","Retirer le dernier","return"),btn("effacer","Tout effacer","close"))+'<div id="coupe"></div>'+
      (n>1?actions(btn("mesureJSON","Télécharger le tracé","more","large")):"")+
      o.mesure.map(([x,y],i)=>ligne("point:"+i,xyk(x,y),"Z "+fr(decor.z(x,y),2)+" m",pict("pin"))).reverse().join(""));
    if(n>=2)profil(o.mesure);
  }
  function lieuReleve(){
    const x=cent(m.x),y=cent(m.y);
    if(hypot(x,y)>d.rayon)return null;
    return Geo.releve(d,x,y,o.cote,decor.z,idObjet);
  }
  function majReleve(){
    if(!$("#releve"))return;
    if(idObjet){
      const a=d.objets[Number(idObjet.slice(1))-1];if(a[1]!==cent(m.x)||a[2]!==cent(m.y))idObjet=null;
    }
    const z=lieuReleve();
    $("#releve").innerHTML=z?'<b>'+xyk(z.cadre.x,z.cadre.y)+'</b><p>'+z.objets.length+' emprise'+(z.objets.length>1?'s':'')+' · '+z.reperes.length+' repère'+(z.reperes.length>1?'s':'')+'</p>'+
      (idObjet?'<p>'+idObjet+" · "+ech(z.objets.find(q=>q.id===idObjet)?.type||"")+"</p>":"")+
      '<p>'+z.terrain.colonnes+' × '+z.terrain.lignes+' nœuds de terrain</p>':"Ramenez le centre dans le disque.";
    $('[data-act="zoneJSON"]').disabled=!z;
  }
  function cadrer(pt,id){
    idObjet=id||null;viser(pt[0],pt[1],d.rayon*1.35/o.cote);majReleve();
  }
  function zone(){
    const p=site(o.selection),centre=p?[p.x,p.y]:[m.x,m.y];
    reinit("zone");o.releve=true;hash("zone");
    montrer(retour()+titre("Relevé de quartier")+'<p>Choisissez une emprise ou un point de la carte. Le carré reste centré quand vous déplacez la vue.</p><label for="cote">Côté du carré</label><select id="cote">'+[100,250,500].map(v=>'<option value="'+v+'" '+(v===o.cote?"selected":"")+'>'+v+' m</option>').join("")+'</select>'+
      '<div class="registre" id="releve"></div>'+actions(btn("zoneJSON","Exporter le carré · JSON","more","fort large"))+
      '<p class="compact">Format aincrad.zone/1. Les emprises sont sélectionnées par leur centre et conservent leurs dimensions complètes. Les houppiers du paysage, la voirie et le mobilier restent à part. Les nœuds hors du disque sont vides.</p>');
    $("#cote").onchange=e=>{o.cote=+e.target.value;cadrer([m.x,m.y],idObjet);};
    cadrer(centre);
  }
  function etages(){
    const tous=[...PREMIERS,...PLATEAUX];
    const groupes=[
      ["Tous",null],["Forêts",[1,3,7,11,14,17,20,21,22,35,39,41,45,63,64,70,71,74,77,78,87,88,90,94,95]],["Au fil de l’eau",[2,4,6,8,9,10,12,14,16,21,22,24,25,26,30,48,58,61,68,72,75,76,79,83,85,88,89,94]],
      ["Cités",[1,2,5,6,7,9,10,11,15,18,23,25,27,31,34,37,40,43,47,48,49,50,51,55,57,61,65,66,67,69,72,74,75,76,79,80,83,86,91,92,96,98,99,100]],
      ["Montagnes",[2,3,4,13,16,19,27,29,35,40,42,46,49,55,56,63,64,76,78,82,84,87,95]],["Jardins et prairies",[1,2,7,8,9,10,15,19,20,28,32,36,38,39,44,47,52,57,59,61,62,64,72,74,86,90,91,93,97,98,100]],
      ["Cartes libres",[10,36,65,66]],["Créations",tous.filter(a=>a.creation).map(a=>a.n)],["Souterrains",[5,11,16,24,33,37,41,42,45,54,60,67,71,76,78,79,82,87,95,97]]
    ].filter(([,ids])=>!ids||tous.some(a=>ids.includes(a.n)));
    const mini=a=>{
      const {n,titre,nom}=a;
      const note=n<3?(window.ARCHIVE?"Télécharger le ZIP · ":"Lecteur d’origine · ")+a.v:
        a.horsSerie?"Ancienne traduction · montée située au 55ᵉ en japonais":(a.creation?"Création · ":"")+"Ø "+longueur(2*a.rayon)+" · "+a.noms.length+" repères";
      return ligne((n<3?"ancien:":"saut:")+n,code(n)+" · "+titre,note,'<img class="mini" alt="" loading="lazy" src="'+(n<3?"lecteur/"+code(n)+".webp":nom+"/apercu.webp")+'">',n===d.etage?"active":"");
    };
    dialogueOuvrir("Changer de plateau",'<div class="selecteur"><div id="tour" aria-hidden="true"><div id="ancre"></div><div id="silhouette"></div><small>Cartes du filtre en or<br>Hauteur schématique</small></div>'+
      '<div class="choix"><div id="familles" aria-label="Paysages">'+groupes.map(([lib],i)=>'<button data-groupe="'+i+'">'+lib+'</button>').join("")+'</div>'+
      volumes()+'<p class="compact" id="compte"></p><div id="adresses"></div></div></div>');
    const liste=$("#adresses"),tour=$("#silhouette"),marge=$("#ancre");
    const hauteur=n=>422-(n-1)*4;
    function afficher(groupe){
      const ids=groupes[groupe][1],present=tous.filter(a=>!ids||ids.includes(a.n));
      const retenus=present.filter(a=>!a.horsSerie),annexe=present.filter(a=>a.horsSerie);
      const nbs=retenus.length;
      $("#compte").textContent=window.ARCHIVE?
        retenus.filter(p=>p.n>2).length+" cartes ici"+(annexe.length?" et une étude hors série":"")+". Les ZIP du 001 et du 002 sont séparés.":
        nbs+" cartes"+(annexe.length?" et une étude hors série":"")+". Les deux premiers plateaux gardent leur lecteur.";
      liste.innerHTML='<div class="grille">'+retenus.map(mini).join("")+'</div>'+
        (annexe.length?h3("Hors de la géographie retenue")+annexe.map(mini).join(""):"");
      for(const b of $$("#familles button"))b.setAttribute("aria-pressed",+b.dataset.groupe===groupe);
      const actuel=present.find(a=>a.n===d.etage)||present[0];
      const ellipse=(n,r,c)=>'<ellipse cx="136" cy="'+hauteur(n)+'" rx="'+r+'" ry="'+Math.max(1.6,r*.085).toFixed(2)+'" class="'+c+'"/>';
      const rayon=n=>FORME[n-1]/100;
      const disques=FORME.map((diam,j)=>{
        const n=j+1,r=diam/100,v=present.find(a=>a.n===n);
        return ellipse(n,r,v?(v.horsSerie?"ecarte":"dessine"):"inconnu");
      }).reverse().join("");
      const marques=[1,25,50,75,100].map(n=>'<text x="19" y="'+(hauteur(n)+4)+'">'+code(n)+'</text>').join("");
      tour.innerHTML='<svg viewBox="0 0 260 454"><path d="M136 8V442" stroke="#f8dfa057" stroke-dasharray="2 5"/>'+marques+disques+
        '<g id="anneau"></g></svg>';
      let courant;
      function situer(a){
        if(!a||courant===a)return;
        courant=a;
        const n=a.n,y=hauteur(n);
        marge.innerHTML='<b>Étage '+code(n)+'</b><span>'+ech(a.titre)+'</span>';
        $("#anneau").innerHTML=ellipse(n,rayon(n),"choisi")+'<path d="M32 '+y+'H241" stroke="#ffdfa1" stroke-width="1"/><circle cx="244" cy="'+y+'" r="3" fill="#ffdfa1"/>';
        for(const b of liste.querySelectorAll("button"))b.classList.toggle("vise",b.dataset.act.endsWith(":"+n));
      }
      situer(actuel);
      for(const b of liste.querySelectorAll("button")){
        const a=present.find(t=>b.dataset.act.endsWith(":"+t.n));
        b.onpointerenter=()=>situer(a);
        b.onfocus=()=>situer(a);
      }
      const svg=tour.querySelector("svg");
      function survol(e){
        const y=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse()).y;
        const n=max(1,min(100,round((422-y)/4)+1));
        const cible=present.reduce((a,t)=>abs(t.n-n)<abs(a.n-n)?t:a);
        if(abs(cible.n-n)<=1)return cible;
        return {n,titre:tous.some(t=>t.n===n)?"Hors du filtre":"Sans plan complet",absent:true};
      }
      svg.onpointermove=e=>{
        const a=survol(e);
        svg.style.cursor=a.absent?"default":"pointer";
        situer(a);
      };
      svg.onclick=e=>{const a=survol(e);if(!a.absent)action((a.n<3?"ancien:":"saut:")+a.n);};
      dialogue.scrollTop=0;
    }
    for(const b of $$("#familles button"))b.onclick=()=>afficher(+b.dataset.groupe);
    afficher(0);
  }
  function chercher(){
    if(Loupe.active())Loupe.fermer();
    const s=simplifie(requete.value);
    if(!s){depart(false);return;}
    const lieux=[],extras=[];
    // Un numéro complet ou un nom exact doit encore être accessible avec
    // Entrée, même lorsqu'une cote ou une lecture contient la même suite.
    for(const a of [...PLATEAUX,...PREMIERS].sort((a,b)=>(b.n===d.etage)-(a.n===d.etage))){
      const ancien=a.n<3,zip=ancien&&window.ARCHIVE;
      const prefixe=(ancien?"ancien:":"saut:")+a.n;
      const numero=s===String(a.n)||s===code(a.n)||s===String(a.n).padStart(2,"0");
      const sousTitre=zip?"Télécharger le ZIP · "+a.v:ancien?"Lecteur d’origine · "+a.v:"Vue entière";
      if(numero||simplifie(a.titre).includes(s)){
        const html=ligne(prefixe,code(a.n)+" · "+a.titre,sousTitre,pict("map"));
        if(numero)lieux.unshift(html);else lieux.push(html);
      }
      for(const [id,t] of a.noms){
        const alias=a.alias[id]||"";
        if(![id,t,alias].some(q=>simplifie(q).includes(s)))continue;
        const html=ligne(prefixe+":"+id,t,code(a.n)+" · "+(zip?sousTitre:a.titre),pict("pin"));
        (simplifie(t)===s||simplifie(id)===s?lieux:extras).push(html);
      }
      if(ancien)continue;
      for(const q of Planches.rep(a.n)){
        if(simplifie(q.titre).includes(s))extras.push(ligne("autreplan:"+a.n+":"+q.id,q.titre,code(a.n)+" · "+q.type,pict("plans")));
      }
      if(a.n!==d.etage)for(const [k,libelle] of Object.entries(a.cotes||{})){
        if(simplifie(k+" "+libelle).includes(s))
          (simplifie(k)===s?lieux:extras).push(ligne("autreref:"+a.n+":"+k,code(a.n)+" · "+k,libelle,pict("book")));
      }
    }
    const lignes=lieux.concat(extras);
    for(const [k,q] of Object.entries(d.refs)){
      if(simplifie(k+" "+q.sources+" "+q.texte).includes(s))
        lignes.push(ligne("ref:"+k,k+" · "+q.support,q.texte.slice(0,105),pict("book")));
    }
    montrer(titre("Recherche")+baie(lignes));
    function baie(tab){
      if(!tab.length)return '<p>Aucun résultat. Essayez un nom plus court ou le numéro d’un étage.</p>';
      const message=tab.length>72?"72 premiers résultats sur "+tab.length+". Précisez votre recherche.":"Noms de toutes les cartes, plans, cotes et lectures du plateau actif.";
      return '<p class="compact">'+message+'</p>'+tab.slice(0,72).join("");
    }
  }
  function clicMode(k){
    reinit(k);hash(k==="carte"?"":k);
    if(k==="carte")depart(false);
    else ({plans,confiance,relief,sources,routes:route})[k]?.();
  }
  function aide(){
    dialogueOuvrir("Lire les cartes",'<p class="lead">Chaque disque représente une seule implantation du premier Aincrad. Le nord est en haut. L’est se lit vers la droite. Les cotes de projet sont en mètres.</p>'+
      Object.entries(typeOrig).filter(([v])=>d.proposition||v!=="invention").map(([v,t],i)=>'<h3 class="'+nomClasse(v)+'">'+signe(v)+t+'</h3><p>'+[
        "Un passage, une planche ou une image officielle confirme le motif. Sa position exacte et sa forme peuvent être proposées.",
        "La fiche crédite le contributeur et situe le détail repris. Le bouton masque ces repères et leurs motifs propres.",
        d.proposition?"Une hypothèse prolonge un indice. Chaque fiche explique le passage du texte au dessin.":"Les inventions relient les régions décrites. Masquer cette couche retire le paysage, les tracés et les lieux inventés. Le schéma résiduel conserve le cadre d’eau et les positions de projet.",
        "Un carré rose marque une invention sans modèle documentaire. Les boutons filtrent les repères. Masquez Extrapolé et Inventé pour retirer aussi le paysage et les routes. Les positions des indices restent des choix de dessin."][i]+'</p>').join("")+
      h3("Navigation")+'<p>Molette ou pincement pour zoomer. Glissez pour déplacer la vue. Choisissez un repère ou recherchez-le par son nom. Les liens internes conservent l’étage et le lieu.</p>'+
      '<p><b>Parcourir</b> suit la ligne d’un itinéraire. Changez l’allure ou passez au jalon suivant sur la carte. Faites glisser le curseur du profil pour choisir une distance. La vitesse de lecture ne donne aucun temps de marche.</p>'+
      '<p><kbd>0</kbd> vue entière · <kbd>+</kbd> <kbd>−</kbd> zoom · <kbd>V</kbd> voyage illustré · <kbd>F</kbd> pleine carte · <kbd>R</kbd> noms · <kbd>L</kbd> couchant · <kbd>M</kbd> mesure · <kbd>B</kbd> relevé · <kbd>P</kbd> plans · <kbd>C</kbd> confiance · <kbd>S</kbd> sources · <kbd>/</kbd> recherche · <kbd>Échap</kbd> retour.</p>'+
      '<p class="compact">Les études de décor sont des illustrations originales de conception. Les liens vers les œuvres et le dépôt demandent une connexion.</p>'+agences());
  }
  function exporter(){
    if(Loupe.active()){
      dialogueOuvrir(Loupe.active().titre,'<p>Le tirage reprend la planche entière avec ses légendes. Le fichier SVG conserve les traits et le texte du dessin.</p>'+tiragePlan()+
        '<p class="compact">Pour exporter le plateau, revenez à la carte.</p>'+actions(btn("debut","Retour à la carte","map","large")));
      return;
    }
    dialogueOuvrir("Exporter le plateau "+code(d.etage),'<p>Le tirage reprend les calques visibles. Les coordonnées du relevé restent dans le repère du plateau.</p>'+
      actions(btn("png:entier","Disque annoté · PNG","images","fort"),btn("png:nu","Disque sans noms · PNG","images"),btn("png:vue","Vue à l’écran · PNG","map"),btn("zone","Relevé de quartier","plot"),btn("donnees","Repères et tracés · JSON","book","large"))+
      '<p class="compact">Les cartes et les illustrations sont des propositions du projet. Les registres conservent les appuis distincts des ajouts de dessin.</p>');
  }
  function sauver(n,v,origine=d){
    const a=document.createElement("a");
    a.href=URL.createObjectURL(v instanceof Blob?v:new Blob([JSON.stringify(v,null,2)],{type:"application/json"}));
    a.download="Aincrad-"+code(origine.etage)+(origine.horsSerie?"-hors-serie-":"-")+n;
    document.body.append(a);a.click();a.remove();
    setTimeout(()=>URL.revokeObjectURL(a.href),30000);
  }
  function action(act){
    if(!d)return;
    const [k,v,w]=act.split(":");
    if(k==="traversee"||k==="encadrer")Suivi.arreter();
    else if(!["soir","noms","plein"].includes(k))Suivi.pause();
    if(dialogue.open&&k!=="vue"&&k!=="postale")dialogue.close();
    if(k==="mode"){mobile();clicMode(v);return;}
    if(k==="indices"){
      const tout=!o.terrain;
      Object.assign(o,{"œuvre":true,fans:tout,projet:tout,invention:tout,terrain:tout,noms:true});
      depart();
      if(!tout){
        const points=d.sites.filter(p=>p.origine==="œuvre").map(p=>[p.x,p.y]);
        if(points.length>1)Carte.ajuster(points);
      }
      informer(tout?"Carte complète":"Motifs officiels · positions proposées");return;
    }
    if(k==="filtre"){
      o[v]=!o[v];
      if(d.proposition&&["carte","sources","confiance"].includes(o.mode))o.terrain=o.projet||o.invention;
      if(o.selection&&!Carte.entree(site(o.selection)))depart(false);
      if(!o.selection&&o.mode==="carte")depart(false);
      if(o.mode==="confiance")confiance();
      if(v==="terrain")informer(o.terrain?"Paysage de projet rétabli":"Schéma de situation · les positions restent proposées");
      onglets();raf();return;
    }
    if(Loupe.active()){
      if(k==="centre"){Loupe.centrer();return;}
      if(k==="plus"||k==="moins"){Loupe.zoom(k==="plus"?1.5:1/1.5);return;}
      if(k==="noms"||k==="soir")return;
    }
    const f={
      niveaux:()=>serie(+v),autreniveau:()=>ouvrir(+v,"interieur:tour-"+String(w).padStart(2,"0")),
      plan:()=>etude(v),voyage:()=>voyage(+v),continuer:()=>ouvrir(+v,"voyage:0"),
      postale:async()=>{
        const origine=d,p=site(d.haltes[+v].id);
        try{
          informer("Préparation de la carte postale…");
          const img=await Souvenir.imprimer(d,p,decor);
          sauver("carte-postale-"+p.id+".png",img,origine);
          informer("Carte postale préparée");
        }catch(e){informer("Impossible de préparer la carte postale");console.error(e);}
      },
      dessin:async()=>{
        const origine=d,p=Loupe.active();if(!p)return;
        try{const img=await Loupe.image(v);sauver(p.id+"."+v,img,origine);informer("Plan préparé");}
        catch(e){informer("Impossible d’enregistrer le plan");console.error(e);}
      },
      debut:()=>depart(),etages,aide,fermer:()=>{},lieu:()=>fiche(v),ref:()=>ref(v),vue:()=>vue(+v),
      vues:()=>vue(0),plus:()=>Carte.zoomer(1.6),moins:()=>Carte.zoomer(1/1.6),
      centre:()=>viser(),situer:()=>viser(),plein:()=>{document.body.classList.toggle("plein");onglets();},
      deplier:()=>document.body.classList.toggle("etendu"),
      zone,zoneJSON:()=>{const z=lieuReleve();if(z)sauver("zone-"+o.cote+"m.json",z);},
      noms:()=>{o.noms=!o.noms;onglets();raf();},soir:()=>{o.soir=!o.soir;onglets();raf();},
      relier:()=>{mobile();relier(v,w);},calculJSON:telechargerCalcul,
      encadrer:()=>encadrer(o.circuit),
      piquet:()=>{
        o.piquet=o.piquet===v?null:v;
        for(const b of $$(".borne button"))b.setAttribute("aria-pressed",b.dataset.act==="piquet:"+o.piquet);
        if(o.piquet)informer("Choisissez "+(v==="a"?"le départ":"l’arrivée")+" sur la carte");
      },
      segment:()=>{
        const c=o.circuit,q=c.portions[+v];Carte.ajuster(c.trace.slice(q.debut,q.fin+1));
      },
      acces:()=>{const q=o.circuit[+v?"b":"a"];viser(...q.pt,32);},
      trajet:()=>{mobile();route(+v);},suivre:()=>{if(o.profil)viser(...o.profil,max(18,m.k));},
      traversee:()=>Carte.ajuster(d.voies[o.itineraire].trace),
      qualite:()=>{o.confiance=v;confiance();},pas:()=>{o.pas=+v;relief();},
      regle:()=>{if(o.regle){depart(false);return;}mobile();reinit("regle");hash("mesure");o.regle=true;metres();},
      point:()=>viser(...o.mesure[+v],24),undo:()=>{o.mesure.pop();metres();},effacer:()=>{o.mesure=[];metres();},
      mesureJSON:()=>sauver("mesure.json",{edition:d.edition,unite:"m",x:"est",y:"sud",points:o.mesure,longueur_plane:cent(total(o.mesure))}),
      export:exporter,
      png:async()=>{informer("Préparation du tirage…");const origine=d,img=await Carte.png(v!=="vue",v!=="nu");sauver(v+".png",img,origine);informer("Tirage préparé");},
      donnees:()=>sauver("plan.json",{...d,unite:"m",x:"est",y:"sud",origine:[0,0]}),
      saut:()=>{mobile();ouvrir(+v,w?"lieu:"+w:undefined);},
      autreplan:()=>{mobile();ouvrir(+v,"plan:"+w);},autreref:()=>{mobile();ouvrir(+v,"ref:"+w);},
      ancien:()=>{const n=+v,rep=n===1?"001-v2":"002-v1";
        if(window.ARCHIVE)location.href="https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/"+rep+"/Aincrad-0"+n+".zip";
        else location.href="lecteur/premiers.html?etage="+n+(w?"#"+w:d.etage===3&&n===2&&o.selection==="seuil"?"#interieur:tour-20":"");}
    };
    f[k]?.();
  }
  document.addEventListener("click",e=>{
    const b=e.target.closest("[data-act]");if(b)action(b.dataset.act);
    if(e.target===dialogue)dialogue.close();
  });
  const drag=$("#poignee");let y0,glisse;
  drag.addEventListener("pointerdown",e=>{drag.setPointerCapture(e.pointerId);y0=e.clientY;glisse=false;});
  drag.addEventListener("pointerup",e=>{if(abs(e.clientY-y0)>28){document.body.classList.toggle("etendu",e.clientY<y0);glisse=true;}});
  drag.addEventListener("click",e=>{if(glisse){e.stopPropagation();glisse=false;}});
  requete.addEventListener("input",chercher);
  document.addEventListener("keydown",e=>{
    if(dialogue.open||volume.open||!d)return;
    const k=e.key.toLowerCase();
    if(e.target===requete){
      if(k==="escape"){e.preventDefault();requete.blur();depart(false);}
      if(k==="enter")page.querySelector(".liste")?.click();
      return;
    }
    if(e.target.closest("select,input"))return;
    if((e.ctrlKey||e.metaKey)&&k!=="k")return;
    if(e.altKey)return;
    const repere=e.target.closest("#feuille g[data-act]");
    if(repere&&(k==="enter"||k===" ")){
      e.preventDefault();if(!e.repeat)action(repere.dataset.act);return;
    }
    if(k==="/"||k==="k"&&(e.ctrlKey||e.metaKey)){
      e.preventDefault();mobile();requete.focus();requete.select();return;
    }
    if(k==="escape"){
      if(Suivi.arreter())return;
      if(document.body.classList.contains("plein"))action("plein");
      else if(Loupe.active())clicMode("plans");
      else depart();return;
    }
    if(o.halte!=null&&(k==="arrowleft"||k==="arrowright")){
      e.preventDefault();voyage((o.halte+(k==="arrowright"?1:3))%4);return;
    }
    if(k.startsWith("arrow")){
      Suivi.pause();
      const a=e.shiftKey?220:70;
      (Loupe.active()?Loupe.defiler:Carte.bouger)(k==="arrowleft"?-a:k==="arrowright"?a:0,k==="arrowup"?-a:k==="arrowdown"?a:0);
      e.preventDefault();return;
    }
    const cmd={"+":"plus","=":"plus","-":"moins","0":"centre",v:"voyage:0",f:"plein",r:"noms",l:"soir",m:"regle",b:"zone",p:"mode:plans",c:"mode:confiance",s:"mode:sources",e:"etages",i:"mode:routes","?":"aide",backspace:o.regle?"undo":null}[k];
    if(cmd){e.preventDefault();action(cmd);}
  });
  function charger(url,nom){
    return new Promise((ok,ko)=>{
      const s=document.createElement("script");s.src=url;
      s.onload=()=>{const v=window[nom];delete window[nom];s.remove();ok(v);};
      s.onerror=()=>{s.remove();ko(new Error("Fichier inaccessible · "+url));};document.head.append(s);
    });
  }
  async function decompresser(s){
    const brut=Uint8Array.from(atob(s),x=>x.charCodeAt(0));
    const flux=new Blob([brut]).stream().pipeThrough(new DecompressionStream("gzip"));
    return new Uint8Array(await new Response(flux).arrayBuffer());
  }
  async function ouvrir(n,clef){
    if(n!==58&&ANCIEN58&&aDeuxEditions){
      location.replace(retourSerie+"#"+code(n)+(clef?"/"+clef:""));return;
    }
    Suivi.liberer();
    const ici=++version;
    try{
      const meta=PLATEAUX.find(p=>p.n===n)||PLATEAUX[0];
      if(meta.n!==d?.etage){
        const wait=$("#attente");wait.hidden=false;wait.textContent="Ouverture du plateau "+code(meta.n)+"…";
        const base=meta.nom+"/donnees/";
        const fond=new Image();
        const [pack,grille,vegetation,paysage,volet]=await Promise.all([
          charger(base+"atlas.js","EDITION"),charger(base+"hauteurs.js","MNT"),
          charger(base+"semis.js","SEMIS"),charger(base+"paysage.js","PAYSAGE"),
          charger(base+"ambiances.js","AMBIANCES")
        ]);
        if(ici!==version)return;
        fond.src=paysage;
        const peinture=new Image();peinture.src=Souvenir.ouvrir(volet);
        const [texte,semis,voisins]=await Promise.all([decompresser(pack),decompresser(vegetation),
          grille.voisins?decompresser(grille.voisins):null,fond.decode(),peinture.decode()])
          .catch(e=>{URL.revokeObjectURL(peinture.src);throw e;});
        if(ici!==version){URL.revokeObjectURL(peinture.src);return;}
        if(decor)URL.revokeObjectURL(decor.peinture.src);
        const raw=Geo.decoder(grille,voisins);
        d=JSON.parse(new TextDecoder().decode(texte));
        decor={fond,peinture,raw,semis,z:Geo.relief(grille,raw),min:grille.minimum,max:grille.maximum};
        if(d.etage!==meta.n||raw.length!==semis.length||grille.rayon!==d.rayon)throw Error("Édition incohérente");
        for(let v of d.voies)v.longueur=cent(total(v.trace));
        $("#num").textContent=String(d.etage).padStart(2,"0");
        document.title="Aincrad · "+code(d.etage)+" · "+d.titre;
        Object.assign(o,{"œuvre":true,fans:true,terrain:true,noms:true,projet:true,invention:true});
        filtres();
        Carte.installer(d,decor,{lieu:choisir,metres,cadrer,majReleve});
      }
      $("#attente").hidden=true;
      if(clef?.startsWith("interieur:")&&d.interieurs?.[clef.slice(10)]){
        fiche("tour");serie(d.interieurs[clef.slice(10)].level);
      }
      else if(clef?.startsWith("plan:"))etude(clef.slice(5));
      else if(clef?.startsWith("lieu:"))fiche(clef.slice(5));
      else if(modes.some(([k])=>k===clef))clicMode(clef);
      else if(site(clef))fiche(clef);
      else if(clef?.startsWith("voyage:"))voyage(+clef.split(":")[1]);
      else if(clef==="relier"||clef?.startsWith("relier:"))relier(...clef.split(":").slice(1));
      else if(clef?.startsWith("trajet:"))route(+clef.split(":")[1]);
      else if(clef?.startsWith("ref:")&&d.refs[clef.split(":")[1]])ref(clef.split(":")[1]);
      else if(clef==="etages"){depart();etages();}
      else if(clef==="recherche"){depart();mobile();requete.focus();}
      else if(clef==="mesure"){o.regle=false;action("regle");}
      else if(clef==="zone")zone();
      else depart();
      document.body.dataset.etage=code(d.etage);
    }catch(err){
      if(ici!==version)return;
      $("#attente").hidden=false;
      $("#attente").textContent="La carte n’a pas pu être ouverte. Décompressez l’ensemble du dossier et utilisez un navigateur récent. "+err.message;
      console.error(err);
    }
  }
  function lien(){
    fermerSerie(false);
    const [num,k]=location.hash.slice(1).split("/");
    if(!window.ARCHIVE&&[1,2].includes(Number(num))){
      const id=k?.replace(/^lieu:/,"");
      const cible=PREMIERS.find(a=>a.n===Number(num)).noms.some(([cle])=>cle===id)?"#"+id:"";
      location.replace("lecteur/premiers.html?etage="+Number(num)+cible);return;
    }
    ouvrir(Number(num)||PLATEAUX[0].n,k);
  }
  window.addEventListener("hashchange",lien);
  lien();
})();

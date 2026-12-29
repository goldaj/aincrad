/* Lecture facultative d'un trajet à l'échelle du territoire.
   L'allure sert à lire un dessin. Elle n'est ni une vitesse ni une durée de marche. */
"use strict";
const Suivi=(()=>{
  const {min}=Math;
  const cadre=document.getElementById("suivi");
  const carte=document.getElementById("plan");
  const {opts,monde,viser,longueur}=Carte;
  const vitesses=[1,2,4,.5];
  let actif=null;
  function liberer(){
    if(!actif)return;
    actif.pause();actif=null;cadre.hidden=true;cadre.replaceChildren();
    Carte.raf();
  }
  function arreter(){
    if(!actif||cadre.hidden)return false;
    actif.fermer();return true;
  }
  function pause(){actif?.pause();}
  document.addEventListener("visibilitychange",()=>{if(document.hidden)pause();});
  carte.addEventListener("pointerdown",pause);
  carte.addEventListener("wheel",pause,{passive:true});
  // Les points intermédiaires sont les jalons du dessin. Une boucle peut
  // revenir au lieu de départ. L'écart entre une façade et la rue est exclu.
  function etapes(d,mesures,fin){
    const arrets=[{nom:"Départ",t:0}];
    const site=k=>d.sites.find(p=>p.id===k);
    const c=opts.circuit;
    if(c){
      arrets[0].nom=site(c.a.id).titre;
      let s=0;
      for(const q of c.portions.slice(0,-1)){
        s+=q.longueur;
        if(s<fin-.05)arrets.push({nom:q.titre,t:s/fin});
      }
      arrets.push({nom:site(c.b.id).titre,t:1});
    }else{
      const itin=d.voies[opts.itineraire],labels=itin.etapes.map(site);
      for(const [j,p] of labels.entries()){
        if(!p)continue;
        let m=null,a=Infinity;
        for(const z of mesures){
          if(z.s/fin<arrets.at(-1).t-.00001)continue;
          const f=(z.p[0]-p.x)**2+(z.p[1]-p.y)**2;
          if(f<a||j===labels.length-1&&f===a){m=z;a=f;}
        }
        if(!m)continue;
        const t=m.s/fin;
        if(t===0)arrets[0].nom=p.titre;
        else if(t>arrets.at(-1).t+.00001)arrets.push({nom:p.titre,t});
      }
      if(arrets.at(-1).t<1)arrets.push({nom:"Arrivée",t:1});
    }
    return arrets;
  }
  function ouvrir(d,pts,mesures,dist,position){
    liberer();
    const bouton=document.getElementById("parcourir");
    if(!bouton||!dist)return;
    const arrets=etapes(d,mesures,dist);
    const duree=1000*(10+min(114,Math.sqrt(dist)*.61));
    const k=Geo.borne(d.rayon/Geo.borne(dist*.064,36,560),3.2,118);
    const sous=document.createElement("div");
    let t=0,enCours=false,frame=0,vitesse=0,dernier=0,retourFocus=false;
    const commande=(cle,ico,texte)=>'<button type="button" data-lecture="'+cle+'" title="'+texte+'" aria-label="'+texte+'">'+
      (ico?'<svg aria-hidden="true"><use href="#i-'+ico+'"/></svg>':"×1")+'</button>';
    sous.innerHTML='<div class="lecture-texte"><b></b><small></small></div><div class="lecture-commandes">'+
      commande("avant","precedent","Jalon précédent")+commande("lire","pause","Pause")+
      commande("apres","suivant","Jalon suivant")+commande("allure","","Changer l’allure")+
      commande("fin","close","Quitter la lecture et revoir le trajet")+'</div><i></i>';
    cadre.replaceChildren(...sous.childNodes);
    const [avant,lire,apres,allure,fin]=cadre.querySelectorAll("button");
    const nom=cadre.querySelector("b"),bilan=cadre.querySelector("small"),barre=cadre.querySelector("i");
    function presser(el,texte,ico){
      el.title=texte;el.setAttribute("aria-label",texte);
      el.querySelector("use").setAttribute("href","#i-"+ico);
      if(el===bouton)el.querySelector("span").textContent=texte;
    }
    function afficher(){
      const chaine=enCours?"Pause":t>=1?"Rejouer":t>0?"Reprendre":"Parcourir";
      presser(bouton,chaine,enCours?"pause":"lire");
      presser(lire,chaine,enCours?"pause":"lire");
      allure.textContent="×"+String(vitesses[vitesse]).replace(".",",");
      allure.setAttribute("aria-label","Changer l’allure, actuellement "+allure.textContent);
      actualiser();
    }
    function actualiser(){
      if(cadre.hidden)return;
      const prochain=arrets.find(p=>p.t>t+.00001);
      const ici=arrets.find(q=>Math.abs(q.t-t)<.00001);
      const titre=ici?ici.nom:prochain?"→ "+prochain.nom:"Arrivée";
      if(nom.textContent!==titre){nom.textContent=titre;nom.title=titre;}
      bilan.textContent=longueur(t*dist)+" / "+longueur(dist);
      if(opts.milieu)bilan.title=Reseau.milieux[opts.milieu][0];
      barre.style.transform="scaleX("+t+")";
      avant.disabled=t<=0;apres.disabled=t>=1;
    }
    function fixer(u,zoom=monde.k){
      t=Geo.borne(u);
      position(t);
      if(!cadre.hidden){viser(...opts.profil,zoom);actualiser();}
    }
    function pause(){
      if(frame)cancelAnimationFrame(frame);
      frame=0;dernier=0;opts.defile=false;
      if(enCours){enCours=false;afficher();Carte.raf();}
    }
    function defiler(now){
      if(!enCours)return;
      if(!dernier)dernier=now;
      const delta=now-dernier;
      if(delta>=32){
        dernier=now;
        fixer(t+min(delta,120)*vitesses[vitesse]/duree);
        if(t>=1){pause();return;}
      }
      frame=requestAnimationFrame(defiler);
    }
    function basculer(){
      if(enCours){pause();return;}
      const debut=cadre.hidden;
      cadre.hidden=false;
      if(document.body.classList.contains("etendu"))document.body.classList.remove("etendu");
      retourFocus=document.activeElement===bouton;
      enCours=true;opts.defile=true;
      fixer(t>=1?0:t,debut||monde.k<2?k:monde.k);
      afficher();frame=requestAnimationFrame(defiler);
    }
    function glisser(u){
      pause();fixer(u);afficher();
    }
    function fermer(){
      pause();cadre.hidden=true;
      if(opts.circuit)Carte.ajuster([opts.circuit.a.xy,...pts,opts.circuit.b.xy]);
      else Carte.ajuster(pts);
      if(retourFocus||cadre.contains(document.activeElement))bouton.focus({preventScroll:true});
    }
    bouton.onclick=basculer;lire.onclick=basculer;fin.onclick=fermer;
    avant.onclick=()=>glisser(arrets.filter(p=>p.t<t-.00001).at(-1)?.t||0);
    apres.onclick=()=>glisser(arrets.find(p=>p.t>t+.00001)?.t??1);
    allure.onclick=()=>{vitesse=(vitesse+1)%vitesses.length;afficher();};
    actif={pause,fermer,glisser,basculer};
  }
  function curseur(t){
    if(!actif)return false;
    actif.glisser(t);return true;
  }
  // Symbole de position à taille fixe sur l'écran. Ne pas le confondre
  // avec une embarcation ou un ouvrage mesuré en mètres sur le plan.
  function repere(g,x,y,k){
    if(cadre.hidden||!opts.milieu)return false;
    const type=opts.milieu;
    g.save();g.translate(x,y);g.rotate(opts.cap||0);g.scale(k,k);
    g.lineJoin="round";g.lineCap="round";
    function forme(d,c,t,w){
      const p=new Path2D(d);
      if(c){g.fillStyle=c;g.fill(p);}
      if(t){g.strokeStyle=t;g.lineWidth=w;g.stroke(p);}
    }
    if(type==="eau"){
      if(opts.defile){
        forme("M-5-7Q-16-9 -27-15M-5 7Q-16 9 -27 15M-12-5Q-20-6 -29-9M-12 5Q-20 6 -29 9",null,"#b6faffad",1.3);
      }
      const coque="M18 0Q9-6 0-6Q-10-6 -17 0Q-10 6 0 6Q9 6 18 0Z";
      forme(coque,"#45232b","#152f45b7",5);
      forme(coque,"#903d23","#fff0c1",2.5);
      forme("M11 0Q3-5 -9 0Q3 5 11 0Z","#ffe2a5");
      forme("M-6-4V4M-2-4V4M5-3V3M-12-1L-14-2M-17 0L-20-1",null,"#431f1a",1.56);
      forme("M-10-8L-3 9M-5 9L-3 12",null,"#ffd291",1.5);
    }else{
      const fleche="M14 0L-9-9L-5 0L-9 9Z";
      forme(fleche,Reseau.milieux[type][1],"#1b243c9f",5);
      forme(fleche,null,"#fff4d0",2.23);
      forme("M-4 0L11 0L-6 6Z","#5a28368a");
    }
    g.restore();return true;
  }
  return {ouvrir,pause,liberer,arreter,curseur,repere,visible:()=>!cadre.hidden};
})();

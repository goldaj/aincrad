/* Même interpolation et même graine dans le lecteur et sur la presse. */
"use strict";
const Geo = (() => {
  const {min, max, floor, ceil, hypot, round, imul} = Math;
  const borne = (v, a=0, b=1) => max(a, min(b,v));
  const lisse = x => (x=borne(x), x*x*(3-2*x));
  const cent = x => x == null ? null : round(100*x)/100;
  const melange = (a,b,f) => a+(b-a)*f;
  function hache(x,y,s) {
    let n=imul(x,1973)^imul(y,9277)^imul(s,26699);
    n=imul(n^(n>>>16),0x7feb352d);
    n=imul(n^(n>>>15),0x846ca68b);
    return (n^(n>>>16))>>>0;
  }
  function alea(s) {
    return (a=0,b=1) => a+(b-a)*((s=(imul(1664525,s)+1013904223)>>>0)/4294967296);
  }
  // Spline d’Hermite. Les tangentes raccourcies empêchent une virgule
  // au droit d’une paire de seuils voisins entre deux grands tronçons.
  function courbe(p,pas=15,raide=false) {
    const out=[p[0]];
    const unit=([x,y],[a,b])=>{let d=hypot(a-x,b-y)||1;return [(a-x)/d,(b-y)/d]};
    for(let i=1;i<p.length;i++){
      const a=p[i-1], b=p[i], prev=p[i-2]||a, next=p[i+1]||b;
      const d=hypot(b[0]-a[0],b[1]-a[1]), n=ceil(d/pas);
      if(!d) continue;
      const q=unit(prev,a),r=unit(a,b),s=unit(b,next);
      const da=raide?0:min(d,hypot(a[0]-prev[0],a[1]-prev[1])||d)*0.43;
      const db=raide?0:min(d,hypot(b[0]-next[0],b[1]-next[1])||d)*0.43;
      for(let j=1;j<n;j++){
        const t=j/n, f=t*t*(3-2*t);
        out.push([0,1].map(k=>cent(melange(a[k],b[k],f)+t*(1-t)*((1-t)*da*(q[k]+r[k])-t*db*(r[k]+s[k])))));
      }
      out.push(b);
    }
    return out;
  }
  function chemin(ctx,pts,ferme=false) {
    ctx.beginPath();ctx.moveTo(...pts[0]);
    for(let i=1;i<pts.length;i++) ctx.lineTo(...pts[i]);
    if(ferme) ctx.closePath();
  }
  function decoder(d,voisins=null) {
    const raw=new Uint16Array(d.n*d.n);
    // ZIP de consultation. Résidu signé par rapport au plan local passant
    // par les trois voisins déjà décodés. Les bords extérieurs valent zéro.
    if(d.voisins){
      if(!voisins)throw Error("Résidus d’altitude absents");
      let i=0;
      for(let k=0;k<raw.length;k++){
        let delta=0,shift=0,b;
        do{
          if(i>=voisins.length||shift>=21)throw Error("Résidu d’altitude incomplet");
          b=voisins[i++];delta|=(b&127)<<shift;shift+=7;
        }while(b&128);
        const x=k%d.n,g=x?raw[k-1]:0,h=k>=d.n?raw[k-d.n]:0,c=x&&k>=d.n?raw[k-d.n-1]:0;
        const v=g+h-c+((delta>>>1)^-(delta&1));
        if(v<0||v>65535)throw Error("Altitude hors plage");
        raw[k]=v;
      }
      if(i!==voisins.length)throw Error("Taille des résidus incohérente");
      return raw;
    }
    const b=atob(d.valeurs);
    let i=0,k=0,h=0;
    function entier(){
      let v=0, u=0, c;
      do { c=b.charCodeAt(i++); v|=(c&127)<<u; u+=7; } while(c&128);
      return v;
    }
    while(i<b.length){
      let a=entier();
      if(a) raw[k++]=h+=(a&1)?-((a+1)>>>1):a>>>1;
      else {let n=entier();raw.fill(h,k,k+n);k+=n;}
    }
    if(k!==raw.length) throw Error("Taille de grille incohérente");
    return raw;
  }
  function relief(d,raw) {
    const {pas,rayon,zero,n}=d;
    return (x,y)=>{
      if(x*x+y*y>rayon*rayon+0.001) return null;
      const X=(x+rayon)/pas,Y=(y+rayon)/pas,i=min(n-2,floor(X)),j=min(n-2,floor(Y));
      const u=X-i,v=Y-j;
      let poids=0, total=0;
      for(let a=0;a<2;a++) for(let b=0;b<2;b++){
        const val=raw[(j+a)*n+i+b],w=(a?v:1-v)*(b?u:1-u);
        if(val){poids+=w;total+=val*w;}
      }
      return poids?(total/poids-zero)/100:null;
    };
  }
  function graine(i,j,sel) {
    let v=hache(i,j,sel);
    return [(v&255)/32-4,((v>>>8)&255)/32-4,v>>>16];
  }
  function proche(x,y,a,b) {
    const dx=b[0]-a[0],dy=b[1]-a[1];
    const t=borne(((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy||1));
    return hypot(x-a[0]-dx*t,y-a[1]-dy*t);
  }
  function releve(d,x,y,cote,z,objet=null) {
    const r=cote/2, test=p=>max(Math.abs(p.x-x),Math.abs(p.y-y))<=r;
    const x0=10*floor((x-r)/10),y0=10*floor((y-r)/10);
    const colonnes=ceil((x+r-x0)/10)+1,lignes=ceil((y+r-y0)/10)+1;
    const z_m=Array.from({length:lignes},(_,j)=>Array.from({length:colonnes},(_,i)=>cent(z(x0+i*10,y0+j*10))));
    return {
      format:"aincrad.zone/1",etage:d.etage,edition:d.edition,unite:"m",
      statut:d.proposition?"Plan libre. Les positions, emprises et reliefs sont proposés. Les repères distinguent les indices, les extrapolations et les inventions.":"Proposition de dessin. Les coordonnées, les dimensions des objets et la surface du terrain sont extrapolées.",
      repere:{origine:"Centre du plateau",x:"est",y:"sud",z:"haut",angle:"degrés horaires depuis l’axe x",rayon:d.rayon},
      cadre:{x,y,cote,objet},terrain:{x0,y0,pas:10,colonnes,lignes,ordre:"nord vers sud, ouest vers est",hors_disque:null,z_m},
      objets:d.objets.flatMap(([type,x,y,largeur,profondeur,rotation],i)=>test({x,y})?
        [{id:"E"+String(i+1).padStart(5,"0"),type,x,y,largeur,profondeur,rotation,forme:d.disques.includes(type)?"disque":"rectangle",sol:cent(z(x,y))}]:[]),
      reperes:d.sites.filter(test).map(({id,titre,x,y,origine,lectures,cotes,fans,interpretation,pointDepart,extrapolation,invention})=>
        ({id,titre,x,y,origine,lectures,cotes,fans,interpretation,...(d.proposition?{pointDepart,extrapolation,invention}:{})})),
      registre:d.registre,
    };
  }
  return {borne,lisse,melange,cent,hache,alea,courbe,chemin,decoder,relief,graine,proche,releve};
})();
if (typeof module!=="undefined") module.exports=Geo;

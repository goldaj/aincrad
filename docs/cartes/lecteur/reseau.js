/* Tracer le chemin le plus court entre deux points du réseau choisi.
   Les stations sont les sommets du tracé exporté, avec les accès des repères
   prioritaires lorsqu’ils sont renseignés. Les croisements sans sommet commun
   ne créent aucune bifurcation, notamment au-dessus des passages couverts. */
"use strict";
const Reseau=(()=>{
  const distance=([x,y],[a,b])=>Math.hypot(x-a,y-b);
  const cle=p=>p[0]+","+p[1];
  function construire(d){
    const sommets=[],index=new Map(),portes=new Map(),acces=new Map();
    function adresse(pt){
      const k=cle(pt);
      if(!index.has(k)){
        index.set(k,sommets.length);
        sommets.push({pt,voisins:[]});
      }
      return index.get(k);
    }
    d.voies.forEach((v,voie)=>{
      if(v.mode==="combiné")return;
      let precedent;
      for(const pt of v.trace){
        const i=adresse(pt),a=sommets[i];
        if(precedent!=null&&i!==precedent){
          const b=sommets[precedent],l=distance(pt,b.pt);
          a.voisins.push({vers:precedent,l,voie});
          b.voisins.push({vers:i,l,voie});
        }
        precedent=i;
      }
      for(const id of v.etapes){
        if(!portes.has(id))portes.set(id,new Set());
        for(const pt of v.points)portes.get(id).add(index.get(cle(pt)));
      }
    });
    const tous=sommets.map((_,i)=>i);
    for(const p of d.sites){
      const xy=[p.x,p.y],candidats=portes.get(p.id);
      let ecart=Infinity,indice=-1;
      for(const i of candidats||tous){
        const l=distance(sommets[i].pt,xy);
        if(l<ecart){indice=i;ecart=l;}
      }
      if(indice<0)throw Error("Accès manquant · "+p.id);
      acces.set(p.id,{id:p.id,indice,xy,pt:sommets[indice].pt,ecart,etape:!!candidats});
    }
    // Dijkstra avec tas binaire. Les entrées périmées ne sont pas développées.
    function distances(indice){
      const cout=new Float64Array(sommets.length).fill(Infinity);
      const parent=new Int32Array(sommets.length).fill(-1),voie=new Int32Array(sommets.length).fill(-1);
      const file=[];
      function enfiler(i,l){
        let k=file.length;
        while(k){
          const j=(k-1)>>1;
          if(file[j].l<=l)break;
          file[k]=file[j];k=j;
        }
        file[k]={i,l};
      }
      function retirer(){
        const premier=file[0],fin=file.pop();
        if(file.length){
          let k=0;
          while(k*2+1<file.length){
            let j=k*2+1;
            if(j+1<file.length&&file[j+1].l<file[j].l)j++;
            if(file[j].l>=fin.l)break;
            file[k]=file[j];k=j;
          }
          file[k]=fin;
        }
        return premier;
      }
      cout[indice]=0;enfiler(indice,0);
      while(file.length){
        const {i,l}=retirer();
        if(cout[i]<l)continue;
        for(const arc of sommets[i].voisins){
          const j=arc.vers,n=l+arc.l;
          if(n>=cout[j])continue;
          cout[j]=n;parent[j]=i;voie[j]=arc.voie;enfiler(j,n);
        }
      }
      return {cout,parent,voie};
    }
    let memoire,origine;
    function relier(debut,fin){
      const a=acces.get(debut),b=acces.get(fin);
      if(origine!==a.indice){
        origine=a.indice;
        memoire=distances(origine);
      }
      const {cout,parent,voie}=memoire;
      if(!Number.isFinite(cout[b.indice]))throw Error("Tracés disjoints");
      const indices=[];
      for(let i=b.indice;i!==-1;i=parent[i])indices.push(i);
      indices.reverse();
      const trace=indices.map(i=>sommets[i].pt),portions=[];
      for(let j=1;j<indices.length;j++){
        const i=indices[j],num=voie[i],v=d.voies[num];
        if(portions.at(-1)?.voie!==num)portions.push({voie:num,titre:v.titre,mode:v.mode,debut:j-1,longueur:0});
        const p=portions.at(-1);
        p.fin=j;p.longueur+=distance(trace[j-1],trace[j]);
      }
      return {a,b,trace,portions,longueur:cout[b.indice]};
    }
    return {acces,relier};
  }
  // Les indices relatifs à la coupe sont des longueurs sur le tracé,
  // indépendantes de la vitesse de lecture et du sens de la traversée.
  const milieux={
    marche:["À pied","#b75c22"],eau:["Sur l’eau","#11758d"],
    pont:["Pont","#946229"],souterrain:["Sous terre","#7d438f"],variable:["Variable","#b32862"]
  };
  const franchissements=new WeakMap();
  function sections(d,v){
    let ponts=franchissements.get(d);
    const clef=(a,b)=>cle(a)+"|"+cle(b);
    if(!ponts){
      ponts=new Set();
      for(const {trace} of d.ponts){
        for(let i=1;i<trace.length;i++){
          ponts.add(clef(trace[i-1],trace[i]));ponts.add(clef(trace[i],trace[i-1]));
        }
      }
      franchissements.set(d,ponts);
    }
    const supports=[];
    if(v.portions){
      for(const q of v.portions)for(let i=q.debut;i<q.fin;i++)supports.push(q.mode);
    }else if(v.troncons){
      const debut=d.voies.findIndex(r=>r.mode!=="combiné");
      for(const k of v.troncons){
        const q=d.voies[debut+k-1];
        for(let i=1;i<q.trace.length;i++)supports.push(q.mode);
      }
    }else for(let i=1;i<v.trace.length;i++)supports.push(v.mode);
    if(supports.length!==v.trace.length-1)throw Error("Découpage des voies différent du tracé");
    const tranches=[];
    let s=0;
    function troncon(type,l){
      if(l<=1e-8)return;
      if(tranches.at(-1)?.type===type)tranches.at(-1).fin=s+l;
      else tranches.push({type,debut:s,fin:s+l});
      s+=l;
    }
    for(let i=0;i<supports.length;i++){
      const a=v.trace[i],b=v.trace[i+1],m=supports[i],l=distance(a,b);
      if(["canal","barque","nage"].includes(m)){troncon("eau",l);continue;}
      if(m==="variable"||m==="souterrain"){troncon(m,l);continue;}
      if(ponts.has(clef(a,b))){troncon("pont",l);continue;}
      // Au dernier plateau, deux tabliers sur le fossé sec, sans rivière.
      // Les autres passerelles hors des axes tracés restent des détails locaux.
      if(d.etage===100){
        let couvert=false;
        for(const [type,,[p,q]] of d.formes){
          if(type!=="passerelle")continue;
          const fixe=p[0]===q[0]?0:1,axe=1-fixe;
          if(a[fixe]!==p[fixe]||b[fixe]!==p[fixe]||l===0)continue;
          const sens=Math.sign(b[axe]-a[axe]),u=sens*(p[axe]-a[axe]),w=sens*(q[axe]-a[axe]);
          const x=Math.max(0,Math.min(u,w)),y=Math.min(l,Math.max(u,w));
          if(y<=x)continue;
          troncon("marche",x);troncon("pont",y-x);troncon("marche",l-y);
          couvert=true;break;
        }
        if(couvert)continue;
      }
      troncon("marche",l);
    }
    return tranches;
  }
  return {construire,sections,milieux};
})();
if(typeof module!=="undefined")module.exports=Reseau;

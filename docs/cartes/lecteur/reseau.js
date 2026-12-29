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
  return {construire};
})();
if(typeof module!=="undefined")module.exports=Reseau;

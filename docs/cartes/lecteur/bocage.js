/* Motifs originaux. Une graine par cellule et une planche commune aux deux échelles. */
"use strict";
const Bocage=(()=>{
  const {sin,cos,PI,floor,ceil,sqrt,max,min}=Math;
  const {graine,alea}=typeof module!=="undefined"?require("./geometrie.js"):Geo;
  const couleurs=[
    [],["193f43","275c45","41833e","8eae44","cfdb6a"],
    ["133b44","225746","347766","629351","9cba62"],
    ["385340","597435","8ca841","b6c957","eef089"],
    ["634a58","b46676","e39196","f9c2a1","fff1c1"],
    ["682e32","964330","c16a31","e99b3a","ffe581"],
    ["352e3a","51433e","826456","b2936f","ebcd8c"],
    ["4d4a39","6c8039","93a04e","b6c769","e8df8e"],
    ["314965","547689","79a3ae","bddbdb","fffbec"],
    ["1e4944","306152","428466","96bb4c","cfdf6d"],
    ["393443","645950","998577","bfa781","fae5be"],
    ["f7e886","ffccd2","f6f7e7","e9adff","78d2fb"]
  ];
  let atlas=null;
  function fabriquer(make){
    const c=make(1536,1408),g=c.getContext("2d"),r=alea(13779);
    const rond=(x,y,a,b,col,ang=0)=>{
      g.fillStyle=col; g.beginPath();g.ellipse(x,y,a,b,ang,0,2*PI);g.fill();
    };
    for(let m=1;m<=11;m++)for(let k=0;k<12;k++){
      const f=couleurs[m];
      g.save();g.translate(k*128+53,(m-1)*128+53);
      if(m===11){
        for(let j=0;j<25;j++) rond(r(-31,31),r(-30,30),r(2,5),r(1,4),"#"+f[k%5],r(0,3));
      }else if(m===10){
        rond(16,18,42,29,"#12283965",.7);
        g.rotate(r(0,2*PI));
        for(let j=0;j<5;j++)rond(0,0,43-j*5,35-j*6,"#"+f[j],.1*j);
      }else{
        rond(18,18,57,38,"#10284663",.7);
        rond(8,9,47,38,"#0b24475e",.6);
        const pin=m===2||m===8;
        const secteurs=pin?10:17;
        const pousses=[];
        for(let j=0;j<secteurs;j++){
          const a=j*2.4,rho=30*sqrt(j/secteurs);
          pousses.push([rho*cos(a),rho*sin(a),r(11,19),a]);
        }
        pousses.sort((a,b)=>b[0]+b[1]-a[0]-a[1]);
        const dev=k%3-1;
        rond(0,0,34,32,"#"+f[0]);
        for(let [x,y,t,a] of pousses){
          const lum=min(3,max(1,round(2.4-(x+y)/24+.45*dev)));
          if(pin){
            const u=cos(a),v=sin(a);
            for(let j=0;j<5;j++){
              rond(u*(24-5*j),v*(24-5*j),22-3*j,8-1.25*j,"#"+f[min(4,max(0,lum-2+j))],a);
            }
          }else{
            rond(x,y,t,t*.87,"#"+f[lum-1],a);
            rond(x-1,y-2,t*.88,t*.76,"#"+f[lum],a);
            for(let i=0;i<20;i++) {
              const u=r(-1,1)*t*.62,v=r(-1,1)*t*.62;
              rond(x+u-2,y+v-3,r(1,4),r(1,3),"#"+f[u+v<0?lum+1:lum-1]+"91",a+i);
            }
          }
        }
        if(pin) rond(-2,-3,6,6,"#"+f[4]);
      }
      g.restore();
    }
    return c;
  }
  const {round}=Math;
  function arbres(g,d,semis,rect,detail,make) {
    if(!atlas) atlas=fabriquer(make);
    const R=d.rayon,N=R/5+1;
    const x0=max(0,floor((rect[0]+R-21)/10)),x1=min(N-1,ceil((rect[2]+R+21)/10));
    const y0=max(0,floor((rect[1]+R-21)/10)),y1=min(N-1,ceil((rect[3]+R+21)/10));
    for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){
      const a=semis[j*N+i];
      if(!a)continue;
      const [u,v,rand]=graine(i,j,d.etage);
      const x=10*i-R+u,y=10*j-R+v, id=a>>4,b=a&15;
      const w=id===11?7+0.4*b:id===10?1.8+1.1*b:9+1.42*b;
      g.drawImage(atlas,rand%12*128,(id-1)*128,128,128,x-w*.414,y-w*.414,w,w);
    }
  }
  // Le 005 est bâti jusque dans ses lointains. Les rues fantômes, ruinées
  // par pâtés, changent d'orientation d'une ancienne province à l'autre.
  function vestiges(g,d,[x0,y0,x1,y1]){
    const R=d.rayon;
    const limites=d.sites.filter(p=>p.dessin!=="val").map(p=>[p.x,p.y,(p.rayon+78)**2]);
    g.save();
    g.lineJoin="miter";g.lineCap="butt";
    for(let i=floor((x0-170)/186);i<=(x1+170)/186;i++)for(let j=floor((y0-170)/186);j<=(y1+170)/186;j++){
      const h=alea((i*39839+j*89903+13428)>>>0);
      let x=186*i+h(-35,35),y=186*j+h(-35,35);
      if(x*x+y*y>(R+60)**2||((x+695)/937)**2+((y+2640)/730)**2<1||
        ((x-2040)/801)**2+((y+1620)/638)**2<1||limites.some(([a,b,r])=>(x-a)**2+(y-b)**2<r))continue;
      g.save();g.translate(x,y);
      const a=.27*sin(x/980)-.41*cos(y/1610)+.17*floor((x+y)/1340)+h(-.047,.048);
      g.rotate(a);
      const q=h(27,65),v=h(19,54);
      g.fillStyle=h()>.42?"#69645c51":"#ffeaba47";
      g.fillRect(-q-7,-v-7,2*q+16,2*v+12);
      g.beginPath();
      for(let k=0;k<8;k++){
        if(h()<.18)continue;
        const w=k%2?v:q,b=k%2?q:v;
        g.rotate(PI/2);g.moveTo(-w,-b);
        g.lineTo(h(-.6,.41)*w,-b);g.moveTo(w,-b);g.lineTo(h(.2,.82)*w,-b);
        if(k===3){g.rotate(PI/2);g.moveTo(-q,-v*.22);g.lineTo(q*.61,-v*.22);g.rotate(-PI/2);}
        if(k===3||k===7){g.translate(h(-43,47),h(-41,45));g.scale(.6,.65);}
      }
      const l=h(6,14);
      g.strokeStyle="#443641a3";g.lineWidth=l;g.stroke();
      g.translate(-2,-3);
      g.strokeStyle="#e9d9b698";g.lineWidth=l*.72;g.stroke();
      g.strokeStyle="#fff3d3cc";g.lineWidth=l*.27;g.stroke();
      g.restore();
    }
    g.restore();
  }
  return {arbres,vestiges};
})();
if(typeof module!=="undefined") module.exports=Bocage;

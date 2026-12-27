// Hypothèse unique de terrain nu. +x vers l'est, +y vers le sud, +z vers le haut.
// Ne jamais déduire une altitude officielle de cette maquette.
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const {curves,R,CY,CR,side}=require('./geographie.cjs');
const dir=path.join(__dirname,'..','donnees');
const {abs,min,max,cos,sin,exp,sqrt,floor,round,ceil,hypot}=Math;
const N=1001,step=2*R/(N-1),total=N*N;
const Z=new Float64Array(total),idx=(i,j)=>i+j*N;
const clamp=t=>max(0,min(1,t));
function s(a,b,t){let q=clamp((t-a)/(b-a));return q*q*(3-2*q)}
const mix=(a,b,t)=>a+(b-a)*t;
const m=p=>(p-450)*side/900;
const walk=(x,y,w,h,fn)=>{
 const left=max(0,ceil((R+x-w)/step)),right=min(N-1,floor((R+x+w)/step));
 const top=max(0,ceil((R+y-h)/step)),bottom=min(N-1,floor((R+y+h)/step));
 for(let j=top;j<=bottom;j++)for(let i=left;i<=right;i++) {
 const k=idx(i,j);Z[k]=fn(i*step-R,j*step-R,Z[k],k)
 }
};
function poly(points,x) {
 if(x<=points[0][0])return points[0][1];
 for(let i=1;i<points.length;i++){
 const [u,v]=points[i], [a,b]=points[i-1];
 if(x<=u)return mix(b,v,(x-a)/(u-a))
 }return points.at(-1)[1]
}
const lip=[[28,400],[58,386],[94,357],[138,361],[168,348],[205,329],[239,346],[264,365],[287,364],[319,344],[351,328],[365,317],[392,332],[416,340],[444,352],[475,340],[508,320],[534,325],[553,317],[590,295],[615,298],[650,317],[680,309],[718,314],[748,304],[782,327],[809,333],[875,316]].map(p=>p.map(m));
function seed(){
 walk(0,0,R,R,(x,y)=>{
 const north=s(-2850,-3750,y), apron=s(-900,-1320,y),z0=1.6-.0008*y;
 const stair=poly(lip,x)+14*sin(x/67)+11*cos(x/31);
 let h=s(60,-55,y-stair);
 const cut=1-s(65,174,abs(x-poly([[-1600,-435],[-1442,-433],[-1192,-358],[-925,-492],[-800,-434]],y)));
 h=mix(h,s(-714,-1620,y),cut);
 const rise=17.4+1.6*cos(x/580)+1.2*sin(x/1240);
 let z=mix(z0+rise*h,0,north);
 let grass=(sin(.0041*x+.0009*y)+cos(.0039*y-.0018*x))*.81+sin(x*.009-.003*y)*.39+cos(y*.011+.004*x)*.3;
 z+=grass*mix(1,1.9,apron)*mix(1,.52,north);
 z+=sin(x*.022+y*.014)*.23+cos(.026*y-.012*x)*.12;
 return z
 });
}
function ridge(u,v,radius,wide,rotation,height){
 // Les crêtes sont ajustées au tirage de contrôle de 900 px.
 const cx=m(u),cy=m(v),a=radius*side/900,b=wide*side/900;
 let C=cos(rotation),S=sin(rotation),l=max(a,b)*2;
 walk(cx,cy,l,l,(x,y,z)=>{
 const dx=x-cx,dy=y-cy,along=(dx*C+dy*S)/a;
 const across=(dy*C-dx*S)/b+.08*cos(dx/154+dy/176)+.076*sin(dx/85-dy/62);
 const q=along*along+across*across;
 if(q>=4)return z;
 const edge=(.96+.04*cos(dx*.013+dy*.019)+.027*sin(.035*dx-.007*dy));
 return z+height*(exp(-1.5*q)-.00247875)*edge
 })
}
const hills=[
 [235,160,119,24,.29,15],[228,102,99,29,-.45,17],[272,99,86,17,.47,21],
 [283,148,103,23,.44,18],[285,193,118,20,.14,16],[290,231,96,24,-.34,25],
 [341,66,74,25,-.4,29],[375,103,51,21,.7,17],[198,211,74,24,-.53,14],
 [156,274,66,28,.32,10],[345,141,72,16,.47,10],[299,287,100,16,-.25,8],
 [568,62,70,26,.18,29],[600,99,91,23,.6,21],[615,172,111,21,-.37,16],
 [633,230,97,23,.26,20],[704,162,100,30,.4,18],[545,159,62,20,-.41,12],
 [724,222,48,20,.25,18],[614,121,96,18,-.21,17],[648,192,72,16,-.36,14],
 [268,570,62,21,.19,4],[207,536,60,37,-.31,5],[364,501,92,18,-.38,4],
 [101,550,48,22,-.45,11],[83,606,38,12,.54,14],[132,625,23,10,.62,8],
 [112,649,26,10,.33,6],[170,391,79,20,-.12,6],[501,481,57,15,-.54,8],
 [551,524,83,18,.73,10],[501,376,45,19,-.4,7],[587,363,56,19,-.54,8],
 [641,594,64,16,.31,5],[752,607,50,23,-.12,5],[794,370,60,19,.52,8],
 [806,525,44,21,.1,4],[407,277,49,12,.5,4],[504,226,36,19,-.61,7]
];
function terrace(x,y,rx,ry,z,edge=1.75){
 walk(x,y,rx*edge,ry*edge,(u,v,value)=>{
 let k=s(1,edge,hypot((u-x)/rx,(v-y)/ry));return mix(typeof z==='function'?z(u,v):z,value,k)
 })
}
function shore(q){
 // Union d'ellipses pour les plans d'eau. Une même surface garde un niveau constant.
 for(let [x,y,a,b,h,k]of q)terrace(m(x),m(y),a*side/900,b*side/900,h,k||1.42)
}
function hydrology(){
 shore([
 [161,724,43,35,-5.2],[179,711,23,22,-5.2],
 [616,412,77,39,7.4],[580,429,33,32,7.4],
 [762,405,54,49,9.3],[742,449,47,45,9.3],[767,479,44,33,9.3],
 [706,494,51,38,9.3],[657,498,59,32,9.3],
 [845,475,36,66,5.7],[693,577,52,29,-3.6],[712,603,36,37,-3.6],
 [695,349,12,10,14.4,1.6],[759,610,13,11,-2.8,1.6]
 ]);
 // Les niveaux des cours s'abaissent vers la Cité et la lèvre du disque.
 const runoff=[
 [ [m(731),m(210),26],[m(773),m(255),23],[m(761),m(278),22],[m(789),m(338),20],[m(780),m(368),9.3] ],
 [ [m(680),m(518),9.3],[m(683),m(527),9.3],[m(688),m(557),-3.6],[m(677),m(565),-3.6] ],
 [ [m(579),m(447),7.4],[m(571),m(476),6.8],[m(585),m(510),5.2],[m(625),m(551),4],[m(611),m(582),3.1],[1790,2135,1.55] ],
 [ [m(148),m(217),23],[m(134),m(275),22],[m(150),m(347),21],[m(105),m(422),6],[m(111),m(460),5],[m(90),m(491),4],[m(43),m(568),-1] ]
 ];
 for(const way of runoff)grade(way,14,54);
}
function places(){
 // Estomper le relief au pied de la Cité, du restaurant, des étables et du fût.
 terrace(0,CY,CR,CR,(x,y)=>.00124*(3300-y),1.095);
 terrace(-3040,1880,94,105,0,3.98);
 terrace(-2834,218,162,152,2.1);
 terrace(825,-450,118,122,12.3,2.9);
 terrace(200,-3083,154,134,13.4,1.62);
 terrace(429,-3100,109,91,13.4,1.45);
 terrace(-83,-4283,157,157,0,1.98);
 terrace(25,-4058,8,8,0.68,6.8);
 terrace(-3275,-1142,27,19,3.45,2.8);
 terrace(-3117,-1483,28,21,21.8,3);
 terrace(2292,-1592,62,42,8.5,2.52);
 terrace(2130,-1791,61,45,22.4,1.8);
 terrace(-310,-338,324,169,-.45,1.78);
 terrace(-4071.6,2726.2,116,132,(x,y)=>3.7-.077*(hypot(x,y)-4850),1.62);
 // Le tablier du pont de Tolbana est horizontal à 13,40 m, sur le vide entre deux rives.
 walk(240,-3083,78,155,(x,y,z)=>{
 const t=(y+3083),r=abs(x-240-.00136*t*t);
 return z-7.9*s(22,4,r)*s(155,99,abs(t))
 })
}
function grade(pts,cut,fillet){
 // Projection orthogonale sur le tronçon le plus proche. Suivre une cible par section.
 const records=new Map();
 for(let i=1;i<pts.length;i++){
 let [x,y,h]=pts[i-1],[u,v,t]=pts[i],dx=u-x,dy=v-y,len2=dx*dx+dy*dy;
 if(!len2)continue;
 walk((x+u)/2,(y+v)/2,abs(dx)*.5+fillet,abs(dy)*.5+fillet,(a,b,z,k)=>{
 const t0=clamp(((a-x)*dx+(b-y)*dy)/len2),r=hypot(a-x-t0*dx,b-y-t0*dy);
 if(r<fillet&&!(records.get(k)?.r<=r))records.set(k,{r,h:mix(h,t,t0)});
 return z
 })
 }
 for(let [k,{r,h}] of records)Z[k]=mix(h,Z[k],s(cut,fillet,r))
}
function routes(){
 // Les rampes suivent les guides du tracé au milieu des extérieurs dessinés.
 const levels={
  'direct':[2.42,2,1.9,2,1.8,1.4,.7,-.05,-.2,-.45,-.45,1.2,4.2,11.8,18.3],
  'nord-raccord':[18.3,19.5,20,19,18.1],
  'ouest':[1.27,1.2,1,.8,.55,.3,.85,.7,1.5,1.9,2,1.8,1.9,2.6,2.3,2.1,2.1,2.1],
  'nord-bois':[2.1,2.1,2.1,2.1,2.1,2.15,2.6,3.6,3.1,3.9,4.3,3.6,3.45,3.45],
  'sortie':[21.8,21.6,22.3,24.5,23,22.3,21.4,20.2,19.4,19.3,19.6,18.1],
  'est':[1.62,1.8,2,3.4,4.2,5.8,6.2,7.1,8.8,9.9,10.8,12.6,12.3,12.3,12.3,12.6,11.7,11,10.6,9.8,9.4,8.5],
  'est-raccord':[22.4,22.8,23,22,19.6],
  'col':[18.1,17.1,16.9,13.4,13.4,13.4,13.4],
  'tour':[13.4,13.4,13.4,12.2,9,5.5,2.5,1,0],
  'quai':[6.2,5.7,5.5,6.6,8.5,9.62],
  'pente':[.8,.4,.7,2.8,4,5.1,4.4,4.04],
  'peche':[2.8,2.7,1.5,0,-1.7,-3.15,-4.7,-4.7],
 };
 for(let [k,h]of Object.entries(levels)){
 const way=curves.find(w=>w.id===k);
 if(h.length!==way.points.length)throw Error(k+' · '+way.points.length+' altitudes nécessaires');
 grade(way.points.map(([x,y],i)=>[x,y,h[i]]),k==='direct'?26:10,k==='direct'?98:57)
 }
}

// PNG gris 16 bits, sans correction gamma. Un échantillon de valeur n représente n/100 − 64 m.
function u32be(n){let out=Buffer.alloc(4);out.writeUInt32BE(n);return out}
function chunk(type,payload){
 const data=Buffer.concat([Buffer.from(type,'ascii'),payload]);
 return Buffer.concat([u32be(payload.length),data,u32be(zlib.crc32(data))])
}
function outputs(){
 const raw=Buffer.alloc(2*total),lines=Buffer.alloc(2*total+N);
 const bytes=[];
 const write=n=>{while(n>=128){bytes.push(128|n&127);n>>>=7}bytes.push(n)};
 let prev=0,repeat=0,low=1e6,high=-1e6,points=0,small,big;
 for(let k=0;k<total;k++){
 const row=floor(k/N),x=(k%N)*step-R,y=row*step-R;
 const valid=x*x+y*y<=R*R;
 const h=valid?round((Z[k]+64)*100):0;
 if(valid){points++;if(h<low){low=h;small=[x,y]}if(h>high){high=h;big=[x,y]}}
 raw.writeUInt16LE(h,2*k);lines.writeUInt16BE(h,2*k+row+1);
 if(h===prev){repeat++;continue}
 if(repeat){write(0);write(repeat);repeat=0}
 const delta=h-prev;
 write(delta<0?-2*delta-1:delta*2);prev=h
 }
 if(repeat){write(0);write(repeat)}
 const png=Buffer.concat([Buffer.from('89504e470d0a1a0a','hex'),chunk('IHDR',Buffer.concat([u32be(N),u32be(N),Buffer.from([16,0,0,0,0])])),chunk('IDAT',zlib.deflateSync(lines,{level:9})),chunk('IEND',Buffer.alloc(0))]);
 fs.writeFileSync(path.join(dir,'hauteurs.png'),png);
 fs.writeFileSync(path.join(dir,'hauteurs.r16.gz'),zlib.gzipSync(raw,{level:9}));
 const model={n:N,pas:step,rayon:R,zero:6400,minimum:low/100-64,maximum:high/100-64,valeurs:Buffer.from(bytes).toString('base64')};
 fs.writeFileSync(path.join(dir,'hauteurs.js'),'// Terrain interprété. Encodage et repère dans fabrication/relief.cjs.\nwindow.MNT='+JSON.stringify(model)+';\n');
 console.log('Grille de projet',N,step,points,model.minimum,small,model.maximum,big,bytes.length);
}
seed();for(let c of hills)ridge(...c);hydrology();places();routes();outputs();

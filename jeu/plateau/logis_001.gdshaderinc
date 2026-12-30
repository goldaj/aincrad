// Tissus, enduits, bois et pierres des pièces habitées. Les mètres
// restent dans le repère du bâtiment, y compris pour la lumière projetée.
vec3 rosace(vec3 p) {
	vec2 plan=vec2(p.x-.114*(24.801-p.y),(-p.z-.688*(24.801-p.y))*1.317)/6.563;
	float r=length(plan);
	if(r>=1.04) return vec3(0.);
	float a=atan(plan.x+.00001,plan.y);
	float s=abs(cos(12.*a));
	float rais=smoothstep(.094,.291,s)*(1.-smoothstep(.614,.77,r));
	float plomb=smoothstep(.014,.08,abs(r-.556))*smoothstep(.011,.074,abs(r-.296));
	float perle=length(vec2((r-.787)*7.19,sin(12.*a)*1.062));
	float petale=(1.-smoothstep(.717,1.,perle));
	vec3 couleur=mix(vec3(.147,.558,.939),vec3(.879,.326,.124),smoothstep(.186,.941,.5+.51*cos(a*8.+r*5.91)));
	vec3 couronne=vec3(.536,.845,.937)*(1.-smoothstep(.0,.072,abs(r-.93)));
	couleur=couleur*(.23+plomb*.78)*rais+vec3(.937,.606,.191)*petale+couronne;
	couleur=mix(couleur,vec3(.991,.751,.366),1.-smoothstep(.078,.181,r));
	return couleur*(1.-smoothstep(.947,1.04,r));
}

vec3 vermeil(vec3 p,float masse) {
	float y=p.y;
	float z=abs(p.z+.03);
	bool sud=z<1.38;
	bool choeur=p.z< -48.;
	vec2 r=vec2(p.x,y-24.801);
	if((sud && y>17.21)||(p.x< -10.6&&z<1.92&&y>11.78)){
		if(p.x< -10.6) r=vec2(p.x+14.405,p.y-15.195);
		float a=atan(r.x+.0001,r.y);
		float t=length(r);
		float pollen=.5+.5*cos(a*12.+.74*t);
		float couronne=.5+.5*sin(t*4.32+a*8.);
		vec3 gemme=mix(vec3(.019,.084,.257),vec3(.044,.382,.676),pollen);
		gemme=mix(gemme,vec3(.83,.337,.089),smoothstep(.594,.883,couronne));
		gemme=mix(gemme,vec3(1.,.876,.617),.83*(1.-smoothstep(.371,1.042,t)));
		return gemme*(.69+.66*masse);
	}
	if(choeur) return vec3(.212,.513,.846);
	return vec3(.577,.724,.869);
}

void logis(float type,vec3 p,vec2 uv,vec2 st,vec3 face,vec3 vue,float veine,float grain,float masse,
	inout vec3 c,inout vec3 n,inout vec3 e,inout float met,inout float rug){
	// Les pétales et les fils sous le pixel peuvent extrapoler la couleur d'un sommet.
	c=clamp(c,vec3(0.),vec3(1.48));
	e=max(e,vec3(0.));
	float jour=1.-.835*soir;
	bool bois=type==2.||type==5.||type==22.;
	bool pierre=type==20.||type==3.||type==4.||type==8.;
	bool etoffe=type==21.||type==44.;
	bool verre=type==6.;
	if(bois||pierre){
		float carte=bois?0.:(type==8.?5.:(type==4.?3.:2.));
		vec2 motif=bois?vec2(st.x*1.323,st.y*.71):uv*.398;
		if(bois && type==22.) motif=uv*vec2(.273,.664);
		if(qualite>=3) {
			vec2 pente=(face.y>.62?vue.xz:(face.z>face.x?vue.xy:vue.zy));
			motif=creuser(carte,motif,dFdx(motif),dFdy(motif),pente,bois?.018:.009);
		}
		Surface s=scan(carte,motif,dFdx(motif),dFdy(motif));
		float luma=dot(s.albedo,vec3(.21,.72,.07));
		float ecorce=clamp(.65+2.35*luma,.612,1.47);
		float poids=bois?.915:(type==3.?.274:.579);
		c*=mix(1.,ecorce,poids)*(.741+.259*s.cavite);
		vec3 pente=face.y>.67?vec3(s.pente.x,0.,s.pente.y):(face.z>face.x?vec3(s.pente,0.):vec3(.0,s.pente.y,s.pente.x));
		n=normalize(n+pente*(bois?.394:.146));
		rug=clamp(.19+.625*s.rugosite+.133*grain,.32,.88);
		if(type==20.) rug*=.737;
		if(type==4.){
			vec3 pierre_taille=joints(uv*vec2(.811,1.836),.5,.009);
			c*=.561+.439*pierre_taille.x;
		}
	}else if(etoffe){
		float loin=1.-smoothstep(.114,.731,length(fwidth(uv*121.)));
		float trame=cos(uv.x*267.+veine)*sin(uv.y*318.);
		c*=.972+loin*trame*.084;
		rug=.879;
		e+=sqrt(c)*pow(1.-clamp(dot(n,vue),0.,1.),3.)*.063;
	}else if(type==25.){
		met=.089;
		rug=.231;
		e*=.376;
		if(lieu==2 && (p.y>16.9 && p.z> -1.6 || p.x< -10.74 && p.y>11.79 && p.z> -1.929)) {
			e=vermeil(p,masse)*(.131+1.671*jour)*(.495+.927*veine);
			c*=.46;
		}
	}else if(verre) {
		if(lieu==2){
			float tranche=p.x< -10.74?.51:.83;
			e*=tranche*(.731+jour*.55)*(.71+.597*veine);
			c*=.62;
		}else{
			e*=.96+.386*jour;
			e+=c*(.084+jour*.263);
		}
	}
	if(type==7.||type==26.){
		e*=type==26.?2.261:1.817;
		return;
	}
	if(type==42.||type==9.||type==23.) e*=.635+.434*jour;
	if(lieu!=2)return;
	float hauteur=1.-smoothstep(.164,2.614,p.y);
	float recule=length(regard_local-p);
	if(p.x>=-10.87){
		float pres=1.-smoothstep(4.,26.,abs(p.z+45.));
		float cote=abs(p.x);
		float fond=exp(-abs(p.z+48.)*.116);
		float nef=1.-smoothstep(5.771,10.,cote);
		float baies=smoothstep(8.,15.,p.y)*(1.-smoothstep(19.,33.,p.y));
		float compas=.18+.82*clamp(dot(n,normalize(vec3(-.114,1.,.689))),.0,1.);
		float transept=exp(-max(0.,abs(p.z+43.)-4.)*.286);
		vec3 bleus=vec3(.275,.438,.54);
		vec3 rebond=vec3(.68,.772,.898)*(baies*.076+.11*fond+.013);
		rebond+=bleus*(.057+.773*baies)*transept*(.23+.467*abs(n.x));
		float boucle=.168+.832*smoothstep(-.05,.916,dot(n,normalize(vec3(-p.x*.1,.21,-.773))));
		rebond+=vec3(.396,.589,.819)*fond*boucle*.257;
		rebond+=vec3(.392,.493,.639)*exp(-abs(p.z+14.789)*.151)*compas*.119;
		vec3 reflet=rosace(p);
		float reflet_haut=.217+.783*nef;
		rebond+=reflet*(.189+.84*compas)*reflet_haut*(.52+.58*veine)*(1.-smoothstep(13.,24.,p.y));
		vec3 halo=vec3(.295,.121,.038)*exp(-abs(cote-3.1)*.71-abs(p.z+46.35)*.464-abs(p.y-2.1)*.464);
		float brume=.018*smoothstep(7.,38.,recule);
		e+=sqrt(c)*(rebond*jour+halo*(.32+.68*pres));
		e+=vec3(.449,.532,.626)*brume*(.523+.477*jour);
		c*=.61+.247*nef+.117*baies;
		if(pres>.4&&p.y<1.453&&p.y>1.376&&n.y>.65) {
			float bord=length(vec2(cote-1.645,p.z+45.067));
			float socle=length(vec2(cote-1.785,p.z+46.023));
			float ombre=1.-.73*exp(-min(bord*7.9,socle*5.2));
			vec2 page=vec2(p.x,p.z+45.265);
			page=abs(mat2(vec2(.986,.167),vec2(-.167,.986))*page)-vec2(.324,.207);
			ombre*=1.-.61*exp(-length(max(page,vec2(0.)))*17.);
			c*=ombre;
			e*=ombre;
		}
		if(type==20. && hauteur>.44 && n.y>.619) {
			float travee=abs(fract((p.z+45.4)/6.731+.5)-.5);
			float ombre=exp(-abs(cote-6.52)*1.296-travee*6.289);
			float bande=exp(-abs(cote-2.981)*1.732);
			e+=bande*transept*vec3(.033,.039,.058)*jour*(.34+grain);
			e*=1.-.76*ombre;
			c*=1.-.82*ombre;
		}
	} else {
		float fenetre=exp(-abs(p.x+20.51)*.463);
		float vitrage=exp(-abs(p.z+2.03)*.257);
		float jour_haut=1.-smoothstep(8.,16.,p.y);
		float parquet=abs(fract((p.z-.22*p.x+.17*p.y)*.243)-.5);
		float ombre=smoothstep(.036,.103,parquet)*(1.-smoothstep(.28,.387,parquet));
		float eclat=fenetre*(.173+ombre*.481)*(.227+.773*max(n.y,.0))*jour_haut;
		e+=sqrt(c)*vec3(.817,.666,.411)*(eclat+.102*vitrage+.019)*jour;
		float coin=(1.-smoothstep(.0,.68,min(abs(p.y-4.686),abs(p.y))))*(1.-abs(n.y));
		c*=.848-.342*coin;
		if(p.y>4.65 && type==3.) c*=.81;
	}
}

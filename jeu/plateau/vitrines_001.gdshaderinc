// Vue depuis une boutique. Chaque bit désigne une baie réellement ouverte dans sa travée.
// Portes, volets pleins et vitrines occupées sont retirés au moment de la fabrication.
uniform vec4 dimensions_rue;
uniform vec4 rythme_rue;
uniform ivec4 jours_rue;
uniform ivec2 jours_hauts;
uniform vec3 echelle_rue=vec3(1.);
uniform vec3 foyer_rue;

float montant_rue(float u,float hauteur,float recul,vec2 rythme,int masque,float largeur){
	float phase=u/rythme.y+(rythme.x-1.)*.5;
	int i=int(round(phase));
	if(i<0||i>=int(rythme.x)||(masque&(1<<i))==0)return 0.;
	vec2 q=vec2((phase-float(i))*rythme.y,hauteur);
	float ep=.024+.037*recul;
	float limite=max(abs(q.x)-min(.661*largeur,.211*rythme.y),abs(q.y)-.683);
	float fer=min(abs(q.x),abs(q.y-.157));
	return (1.-smoothstep(-.012,ep,limite))*(.36+.64*smoothstep(.0,.028+.586*ep,fer));
}

void vitrine(float type,vec3 p,float jour,vec3 vue,vec3 n,float grain,float veine,inout vec3 c,inout vec3 e,inout float met,inout float rug){
	if(dimensions_rue.x<=.0)return;
	bool haut=p.y>=dimensions_rue.z-.021;
	bool dernier=dimensions_rue.w>.0&&p.y>=dimensions_rue.w-.021;
	float niveau=dernier?dimensions_rue.w:(haut?dimensions_rue.z:.0);
	float y=(p.y-niveau)/echelle_rue.y;
	float axe=haut?1.548:1.937;
	float facade=abs(p.z+.23);
	float gauche=abs(p.x+dimensions_rue.x-.211);
	float cote=abs(abs(p.x)-dimensions_rue.x+.211);
	float fond=abs(p.z+dimensions_rue.y-.37);
	vec3 rayon=vec3(-.669,.722,1.);
	ivec2 masque=dernier?jours_hauts:(haut?jours_rue.yw:jours_rue.xz);
	float ligne=montant_rue(p.x+facade*rayon.x,y+facade*rayon.y/echelle_rue.y-axe,facade,rythme_rue.xy,masque.x,echelle_rue.x);
	float lateral=montant_rue(p.z+dimensions_rue.y*.5+gauche/(-rayon.x),y+gauche*(rayon.y/-rayon.x)/echelle_rue.y-axe,gauche,rythme_rue.zw,masque.y,echelle_rue.z);
	vec3 aube=vec3(.497,.726,.911);
	vec3 soleil_rue=mix(vec3(.958,.281,.066),vec3(1.,.839,.588),jour);
	float tache=max(ligne,lateral)*clamp(dot(n,normalize(rayon)),.0,1.);
	float traverse=exp(-facade*.683)+exp(-cote*.65)+.679*exp(-fond*.493);
	vec3 coloration=sqrt(max(c,vec3(.0)));
	e+=coloration*jour*(vec3(.027,.031,.046)+aube*.152*traverse);
	e+=coloration*soleil_rue*(tache*1.059)*jour*jour*(.854+.236*veine);
	vec3 r=reflect(-vue,n);
	bool acier=type==42.;
	bool laiton=type==9.||type==23.;
	if(acier||laiton){
		float coupe=clamp(dot(n,vue),.0,1.);
		float bord=pow(1.-coupe,3.);
		float strie=clamp(.65*veine+.351*grain,.0,1.);
		float abat=pow(max(.0,1.-abs(.518-r.y)),11.);
		float eclair=pow(max(.0,1.-abs(.863-abs(r.x))),19.);
		vec3 rideau=mix(vec3(.09,.072,.036),aube,.43+.54*r.y);
		vec3 poli=acier?mix(rideau,aube,.48):soleil_rue;
		e+=poli*(.117*bord+.197*eclair+.384*abat)*(.69+.616*strie)*(.381+.619*jour);
		rug=clamp((acier?.297:.339)+.29*(.5-strie),.189,.573);
		met=acier?.778:.691;
	}
	if(foyer_rue.y>.0){
		vec3 flamme=foyer_rue-p;
		float d=length(flamme);
		float face=clamp(dot(n,flamme/max(.001,d)),.0,1.);
		float rond=clamp(dot(r,flamme/max(.001,d)),.0,1.);
		float pulsation=.868+.093*sin(TIME*3.4)+.065*sin(TIME*9.671);
		float reflet=acier||laiton||type==25.?pow(rond,9.):.0;
		float presence=1.-smoothstep(dimensions_rue.z-.164,dimensions_rue.z,p.y);
		vec3 four=vec3(1.,.257,.059)*pulsation*presence;
		e+=four*exp(-.329*d)*(coloration*.52*face+1.371*reflet);
		if(type==25.&&p.y<.622&&d<5.137){
			float miroitement=sin(12.37*p.x+TIME*.743+sin(p.z*31.+TIME*2.813));
			e+=aube*(.067+.236*max(.0,r.y))*(.914+.226*miroitement)*jour;
		}
	}
}

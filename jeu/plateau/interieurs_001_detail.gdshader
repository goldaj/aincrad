shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;

// Le repère métrique local empêche la matière de glisser quand le secteur est isolé.
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform sampler2D inscriptions : filter_linear_mipmap_anisotropic,repeat_disable;
uniform int lieu=0;
uniform bool porche=false;
uniform vec3 origine_piece=vec3(.0);
uniform float soir=0.0;
uniform float veille=1.;
#include "res://rendu/matiere.gdshaderinc"
varying vec3 ici;
varying vec3 normale;
varying flat float couche;

// Repère de la baie. L'axe x entre dans la chambre, z longe le mur du seuil.
uniform vec3 baie;
uniform vec3 bloc;
uniform vec4 volume;
varying flat vec3 regard_local;

float ecart_boite(vec2 q, vec2 demi) {
	vec2 d=abs(q)-demi;
	return length(max(d,vec2(0.)))+min(max(d.x,d.y),0.);
}

// Intersection du rayon réfléchi avec le bloc. Fonctionne aussi hors écran.
float ombre_table(vec3 q, vec3 r, float flou) {
	vec3 b=bloc.zyx*.5;
	vec3 centre=vec3(volume.y,b.y,.0);
	vec3 u=mix(vec3(.00001),r,greaterThan(abs(r),vec3(.00001)));
	vec3 a=(centre-b-q)/u;
	vec3 c=(centre+b-q)/u;
	vec3 pres=min(a,c);
	vec3 loin=max(a,c);
	float entree=max(.0,max(max(pres.x,pres.y),pres.z));
	float fin=min(min(loin.x,loin.y),loin.z);
	return smoothstep(-flou,flou,fin-entree);
}

vec3 chambre(vec3 q, vec3 r, float mat, float bruit_fin) {
	vec3 b=vec3(volume.y,0.,0.);
	float distance_bloc=ecart_boite((q-b).xz,bloc.zx*.5);
	float rive=min(min(q.x,volume.x-q.x),volume.x*.5-abs(q.z));
	float entree=1.-smoothstep(-2.2,-.18,regard_local.x-baie.x);
	vec3 ivoire=vec3(.968,.976,.739);
	if(mat<.5) {
		float halo=smoothstep(.02,2.38,rive)*.443+.479;
		ivoire*=halo*(1.-.72*exp(-abs(distance_bloc)*8.74));
		float flou=.14+.36*smoothstep(.023,.51,distance_bloc);
		float noir=ombre_table(q,normalize(r+vec3(bruit_fin-.5,0.,0.)*.019),flou);
		ivoire*=1.-noir*.639*exp(-5.3*max(.0,distance_bloc));
		// Ombre de la porte sur la dalle opaline.
		float t=q.x/max(.0001,-r.x);
		float u=abs(q.z+t*r.z);
		float cadre=1.-smoothstep(volume.z*.509,volume.z*.71,u);
		float vitrage=1.-smoothstep(.0,volume.w*1.03,r.y*t);
		float ref=step(.0,-r.x)*cadre*vitrage;
		ivoire=mix(ivoire,vec3(.137,.155,.143),ref*.784);
		ivoire+=.078*(bruit_fin-.5);
	} else {
		ivoire*=.768+.116*smoothstep(.02,3.8,q.y)+.062*smoothstep(0.,2.8,min(q.x,volume.x-q.x));
		float joue=smoothstep(volume.x*.4,volume.x*.4999,abs(q.z));
		ivoire=mix(ivoire,vec3(1.028,1.005,.897),.071+.72*joue);
	}
	return mix(ivoire,vec3(3.21,3.144,2.965),entree);
}

vec3 marbre(vec3 point,vec3 n,vec3 r) {
	// Granulation de serpentinite, fissures ramifiées et deux reflets de jour.
	vec2 p=point.xz+point.y*vec2(.416,.917);
	vec2 remous=vec2(texture(bruit,p*.121).r,texture(bruit,p*.183+vec2(.32,.23)).r);
	vec2 q=p+remous*.145;
	float nappe=texture(bruit,q*.313).r;
	float nuage=texture(bruit,q*.861+p*.114).r;
	float grain=texture(bruit,p*4.616).r;
	float m=nappe*.574+nuage*.314+grain*.103;
	float nervure=smoothstep(.482,.683,m);
	float fil=1.-smoothstep(.0008,.029,abs(.514-m));
	float fil2=1.-smoothstep(.0005,.023,abs(.358-m));
	vec3 fond=mix(vec3(.011,.016,.018),vec3(.025,.036,.034),nervure);
	fond+=vec3(.044,.059,.055)*(fil*.52+fil2*.26)*smoothstep(.25,.68,nuage);
	fond*=.68+.46*nuage+.372*grain;
	float ligne=abs(abs(point.z+.173*(point.x-volume.y)+.392*r.z)-.688);
	float jour=exp(-ligne*17.)+.116*exp(-ligne*4.8);
	float cote=clamp(.596-(point.x-volume.y)*.86,0.,1.);
	fond+=vec3(.119,.176,.151)*(jour+.452)*cote*(.711+grain*.39)*max(n.y,0.);
	fond*=.38+.62*max(n.y,0.);
	return fond;
}

#include "res://plateau/vitrines_001.gdshaderinc"

// Pièces rigides indépendantes. La période des tours entiers coïncide avec la reprise de TIME.
// x = tours par heure, y = amplitude du balancier, z = phase, w = axe de la pièce.
instance uniform vec4 pivot_local = vec4(.0);
// Dans une meunerie, x exprime les tours du mobile par tour des ailes.
uniform float phase_ailes=-1.;

#include "res://plateau/finition_locale_001.gdshaderinc"

void vertex() {
	if(pivot_local.x!=.0) {
		float angle=pivot_local.x*(phase_ailes>=0.&&pivot_local.w!=4.?phase_ailes:(TIME/3600.)*TAU)+pivot_local.z;
		if(pivot_local.w==2.) {
			float levee=.5+.5*sin(angle);
			VERTEX.y+=pivot_local.y*levee*levee;
		} else {
			if(pivot_local.w==3.) {
				// Deux pierres opposées. La vitesse tangentielle du bas annule celle du bras.
				float spin=-sign(VERTEX.x)*pivot_local.y*angle;
				float cs=cos(spin),sn=sin(spin);
				mat2 roulement=mat2(vec2(cs,sn),vec2(-sn,cs));
				VERTEX.yz=roulement*VERTEX.yz;
				NORMAL.yz=roulement*NORMAL.yz;
			} else if(pivot_local.y>.0)angle=pivot_local.y*sin(angle);
			float ca=cos(angle),sa=sin(angle);
			mat2 rotation=mat2(vec2(ca,sa),vec2(-sa,ca));
			if(pivot_local.w==1.||pivot_local.w==3.) {
				VERTEX.zx=rotation*VERTEX.zx;
				NORMAL.zx=rotation*NORMAL.zx;
			} else {
				VERTEX.xy=rotation*VERTEX.xy;
				NORMAL.xy=rotation*NORMAL.xy;
			}
		}
	}
	regard_local=(inverse(MODEL_MATRIX)*vec4(CAMERA_POSITION_WORLD,1.)).xyz;
	ici=VERTEX;
	normale=NORMAL;
	if(lieu>=2) {
		regard_local=CAMERA_POSITION_WORLD-origine_piece;
		ici=mat3(MODEL_MATRIX)*VERTEX+(MODEL_MATRIX[3].xyz-origine_piece);
		normale=MODEL_NORMAL_MATRIX*NORMAL;
	}
	couche=round(UV2.x);
	if(lieu==1 && couche==24.) {
		VERTEX.y+=sin(TIME*.817+ici.x+ici.z)*.156;
		VERTEX.x+=sin(TIME*.572+ici.z)*.073;
	}
	if((lieu==4||lieu==6)&&couche==26.&&foyer_rue.y>.0){
		vec3 t=ici-foyer_rue;
		float germe=fract(sin(dot(floor(ici.xz*7.),vec2(44.,81.)))*137.139);
		float phase=9.291*t.z+13.743*t.x;
		float v=sin(TIME*5.673+phase);
		if(ici.y>1.61&&ici.y<2.11){
			float a=fract(TIME*(.741+.354*germe)+t.y);
			VERTEX.y+=a*.909-.492;
			VERTEX.xz+=a*vec2(.113*cos(phase+TIME*4.771),.136*v);
		}else{
			float pointe=smoothstep(.011,.454,t.y);
			VERTEX.xz+=pointe*vec2(.073*v,.069*cos(TIME*7.973+phase));
			VERTEX.y+=pointe*(.137*v+.074*sin(TIME*8.373+phase));
		}
	}else if(couche==26.) {
		float vague=sin(TIME*5.2+ici.x*2.9+ici.z*2.3);
		float pointe=clamp(UV2.y,0.,1.95);
		VERTEX.xz+=pointe*vec2(.055*vague,.038*sin(TIME*6.02+ici.x*4.4));
		VERTEX.y+=pointe*(.074*vague+.057*sin(TIME*8.13+ici.x*6.71));
	}
}

// L'appareil est continu. La largeur de joint est filtrée au-delà de quelques travées.
vec3 joints(vec2 uv, float quinconce, float marge) {
	vec2 f=uv;
	f.x+=mod(floor(uv.y),2.)*quinconce;
	vec2 cellule=floor(f);
	vec2 bord=abs(fract(f)-.5);
	float d=.5-max(bord.x,bord.y);
	float df=clamp(fwidth(d),.0004,.28);
	float ame=smoothstep(.001-df,marge+df,d);
	float chanfrein=smoothstep(marge-df,marge*2.45+df,d);
	float nuance=texture(bruit,(cellule+.5)*.0457).r;
	return vec3(mix((.79+.41*nuance)*(.315+.685*ame+.34*ame*(1.-chanfrein)),.985,smoothstep(.044,.211,df)),chanfrein,nuance);
}

vec3 galerie(vec3 p,vec3 r,float fibre) {
	// Reflet des feux sur les dalles, y compris si le brasier est hors écran.
	float az=max(.0001,abs(r.x));
	float t=(8.46-sign(r.x)*p.x)/az;
	vec3 q=p+r*t;
	float z=abs(q.z+11.93);
	z=min(z,abs(q.z+4.53));
	z=min(z,abs(q.z+19.33));
	z=min(z,abs(q.z+28.17));
	z=min(z,abs(q.z+37.532));
	z=min(z,abs(q.z+46.729));
	float lum=exp(-z*z*2.4/(.16+.09*abs(t))-.88*abs(q.y-2.27))*step(0.,t);
	vec3 miroir=lum*vec3(.066,.378,.762)*(.41+fibre*.9);
	float tz=(-23.75-p.z)/(sign(r.z)*max(abs(r.z),.0001)+.000001);
	vec3 mur=p+r*tz;
	float face=(1.-smoothstep(11.57,12.86,abs(mur.x)))*step(0.,tz);
	miroir+=vec3(.294,.179,.069)*face*exp(-abs(mur.y-6.46)*1.57)*.74;
	float nef=(1.-smoothstep(4.32,7.23,abs(p.x+29.*r.x/max(r.y,.001))));
	miroir+=vec3(.085,.18,.277)*nef*(.42+.67*fibre);
	return miroir;
}

vec3 souterrain(vec3 p,vec3 n,vec3 q,vec3 matiere, float grain,float mouche,float flammec) {
	// Diffusion du halo sur le schiste. Le centre du foyer suit la lanterne.
	float l=length((regard_local-p)*vec3(1.,.72,1.));
	float d=length(q.xz);
	float foyer=1.-smoothstep(14.,42.,l);
	float diffusion=(.31+.69*veille)*(.13+.87*foyer);
	float gris=dot(matiere,vec3(.236,.696,.068));
	vec3 g=normalize(vec3(regard_local.x-p.x,.381*(regard_local.y-p.y)+1.653,regard_local.z-p.z));
	vec3 violet=vec3(.83,.829,1.);
	vec3 e=vec3(.0036,.0039,.0065);
	float mat=gris*(.862+.144*grain+.168*mouche);
	float pas=n.y;
	float sol=max(.0,pas);
	bool rue=p.z> -23.1 && p.x<40.;
	bool fut=couche==25.;
	bool mur=couche==28.;
	bool roche=couche==29.;
	bool gres=couche==20.;
	bool brique=couche==4.;
	bool entree=(q.x> -3.1 && abs(q.z)<2.06&&q.y<3.);
	if(fut) {
		float face=clamp(dot(n,g),.0,1.);
		float cote=abs(p.x-32.)<9.?abs(n.x):abs(n.z);
		float liseron=smoothstep(.176,.85,cote);
		float frottement=smoothstep(.006,.102,mat);
		float bord=pow(max(0.,1.-abs(face-.493)),4.);
		e+=violet*vec3(.782,.839,1.)*diffusion*mat*(liseron*(.446+1.429*bord)+.086*face+.029)*frottement;
	} else if(roche) {
		vec2 axe=vec2(-.452,sign(q.z)*1.208);
		vec2 flanc=q.xz-axe;
		float face=dot(normalize(flanc+vec2(.0001)),vec2(.416,-.91*sign(q.z)));
		float bande=cos((q.y+.569*flanc.y)*61.5+grain*4.8+4.*mouche);
		float blanc=smoothstep(-.37,.881,face*.719+.281*dot(n,normalize(vec3(.48,.25,-sign(q.z)))));
		float relief=texture(bruit,vec2(p.x*3.52+p.z*2.15,p.y*5.88)+.082*mouche).r;
		float scorie=clamp(.531+.74*grain+.64*relief+.284*bande,.25,1.6);
		e+=vec3(1.,.87,.667)*(.013+.643*mat)*((.145+blanc*blanc*2.641)*scorie)*(.805+.295*bande);
	} else if(mur) {
		float biais=.17+.83*max(.0,dot(n,normalize(vec3(.56*g.x,.12,.87*g.z))));
		float aplomb=smoothstep(.09,.88,max(abs(n.z),abs(n.x)));
		float faisceau=diffusion*pow(max(0.,.793+.298*flammec),3.);
		float air=.62+.38*smoothstep(.0,.48,mat*5.);
		e+=violet*mat*air*aplomb*faisceau*(.143+.924*biais)*(.58+.38*grain);
	} else if(gres) {
		float centre=abs(p.x-32.);
		if (p.x>40.6 && p.z< -95.) centre=min(abs(p.z+120.8),abs(p.x-66.4));
		float trottoir=1.-smoothstep(2.36,6.32,centre);
		float creux=.065+.733*pow(sol,1.1);
		float largeur=.133+.866*trottoir;
		float nez=pow(max(.0,dot(n,g)),4.);
		float etage=p.x<41.?-12.92:-17.34;
		float rib=1.-smoothstep(.0,2.96,abs(p.y-etage-9.51));
		float hauteur=(1.-smoothstep(.0,.081,abs(p.y-etage)))*(.287+.713*trottoir);
		float foyer_haut=1.-smoothstep(21.,42.,l);
		float plat=(.095+(.251+1.322*hauteur)*creux*largeur+.177*nez)*diffusion;
		float fuite=1.-smoothstep(22.,44.,l);
		e+=violet*mat*(plat*(.597+.583*mouche)*(.801+.482*grain)+rib*foyer_haut*.326*fuite);
	} else if(brique) {
		float reflet=exp(-abs(p.z+56.73)*.51);
		float courbe=exp(-abs(p.y+3.173)*2.831)*exp(-abs(p.z+56.16)*.676);
		e+=vec3(.005,.003,.021)*((.144+1.87*reflet)*(.12+.88*foyer))*(.397+mouche*1.521);
		e+=vec3(.023,.019,.081)*courbe*(.23+grain)*foyer;
	} else {
		e+=violet*mat*.11*diffusion;
	}
	if(rue) e*=.87;
	float trace=exp(-abs(q.z)*.913)*exp(-abs(q.x)*.163);
	float halo=(1.-smoothstep(-2.,.18,regard_local.x-baie.x));
	float dalle=1.-smoothstep(.0,.072,abs(q.y));
	if(q.x<.015 && abs(q.z)<8.6 && q.y<.254 && !roche && (gres||couche==.0)) {
		float cote=exp(-abs(q.z)*.864);
		float bord=smoothstep(.011,.096,gris);
		float dos=smoothstep(-1.,1.4,regard_local.x-baie.x);
		float joint=clamp(bord*.743+mat*2.7,.015,1.421);
		vec3 pierre=vec3(.032,.036,.067)*joint*(.48+.678*mouche)*(.38+.55*cote)*(.35+foyer);
		pierre=mix(pierre,vec3(.162,.159,.164)*joint*exp(q.x*.684),dos);
		float ombre=length(q.xz-vec2(-.45,sign(q.z)*1.208));
		pierre*=.22+.78*smoothstep(.2,.7,ombre);
		float tache=(1.-smoothstep(.34,.95,abs(q.z)))*exp(-abs(q.x+.252)*3.9);
		pierre+=vec3(.634,.591,.456)*tache*halo*(.779+.33*joint);
		pierre+=vec3(.082,.083,.093)*trace*halo*(.08+.96*joint);
		e=mix(e,pierre,dalle);
	}
	if(entree && !roche && q.y>.0) e*=mix(1.,.33,halo*smoothstep(.0,.157,q.y));
	return e;
}

#include "res://plateau/logis_001.gdshaderinc"

uniform sampler2D masque_contact : repeat_disable,filter_linear;
uniform vec4 niveaux_contact;
uniform vec4 niveaux_contact_hauts;
uniform vec4 borne_contact;
uniform int couches_contact=0;

float facteur_contact(vec3 p){
	float sol=1000.;
	float i=0.;
	for(int k=0;k<couches_contact;k++){
		float h=abs(p.y-(k<4?niveaux_contact[k%4]:niveaux_contact_hauts[k%4]));
		if(h<sol){sol=h; i=float(k);}
	}
	if(sol>.574) return 1.;
	vec2 st=(p.xz-borne_contact.xy)/borne_contact.zw;
	st.y=(i+clamp(st.y,.006,.994))/float(couches_contact);
	return 1.-.739*textureLod(masque_contact,st,0.).r*exp(-5.43*sol);
}

void fragment() {
	vec3 v=normalize((INV_VIEW_MATRIX*vec4(VIEW,0.)).xyz);
	vec3 n=normalize(normale);
	if(dot(n,v)<0.) n=-n;
	vec3 p=ici;
	vec3 a=abs(n);
	vec2 uv=(a.y>.625)?p.xz:((a.z>a.x)?p.xy:p.zy);
	vec2 projection=vec2(p.x+p.z*.276+p.y*.41,p.z-p.x*.321+p.y*.846);
	float masse=texture(bruit,projection*.064).r;
	float veine=texture(bruit,projection*.377+vec2(.016*masse)).r;
	float grain=texture(bruit,uv*2.155).r;
	float fil=texture(bruit,vec2(uv.x*1.6,uv.y*.075)+vec2(veine*.065,.0)).r;
	float patine=clamp(.65*masse+.34*grain+.59*veine-.286,.0,1.);
	vec3 c=COLOR.rgb;
	vec3 e=vec3(0.);
	float rug=.781;
	float met=.0;
	float fresnel=pow(1.-clamp(dot(n,v),.0,1.),3.);
	vec3 reflet=reflect(-v,n);
	bool froid=(lieu==0||lieu==1);
	vec3 ciel=froid?vec3(.376,.645,1.):vec3(1.,.817,.615);
	vec3 bas=froid?vec3(.065,.144,.246):vec3(.263,.16,.069);
	if(couche==42.||couche==25.||couche==9.||couche==23.||couche==22.) {
		bool laiton=couche==9.||couche==23.;
		float strie=clamp(.61*fil+.39*grain,0.,1.);
		c*=.661+.418*patine+.274*strie;
		rug=clamp((couche==25.?.293:.454)+(.5-strie)*.27, .165,.68);
		met=laiton?.64:.51;
		float panneau=(couche==42.&&a.y<.135)?1.:0.;
		vec3 bord=joints(uv*vec2(.416,.767),.5,.0067);
		c*=mix(1.,bord.x,panneau*.54);
		float eclair=pow(max(0.,1.-abs(reflet.y-.309)),7.);
		float bande=pow(max(0.,1.-abs(abs(reflet.x)-.719)),15.);
		vec3 laque=mix(bas,ciel,clamp(.36+.77*reflet.y,0.,1.));
		vec3 liseron=mix(laque,vec3(1.,.762,.472),laiton?.81:.0);
		e+=liseron*(.074+.128*eclair+.21*bande+fresnel*.217)*sqrt(max(c,vec3(.0)));
		if(couche==22. && lieu==0) {
			float lettres=texture(inscriptions,UV).r;
			float sillon=texture(inscriptions,UV+vec2(.00018,.00053)).r;
			float brillance=.77+.23*sin(p.y*1.727+2.94*p.x/7.);
			c=mix(c,vec3(.912,.817,.555),lettres);
			c*=1.-sillon*.28;
			e+=lettres*vec3(.73,.569,.341)*brillance*(.72+veine*.59);
			rug=.377;
		}
	} else if(couche==8.&&lieu==0) {
		vec3 pierre=joints(uv*vec2(.6666667,.6666667),0.,.007);
		c*=pierre.x*(.746+.354*veine+.166*grain);
		float orbe=abs(fract(length(vec2(uv.x,uv.y+(uv.y< -25.5?37.5:12.)))*.775)-.5);
		c*=.961+.039*smoothstep(.0,.06,orbe);
		reflet.xz+=(vec2(fil,grain)-.5)*.029;
		e+=galerie(p,reflet,grain)*(.29+.78*fresnel)*pierre.y;
		met=.317;
		rug=.343+(.51-veine)*.234;
	} else if(couche==7.||couche==26.) {
		float vie=1.+.119*sin(TIME*6.555+p.x*2.915+p.z*2.012)+.047*cos(TIME*7.9+p.y*7.31);
		e+=c*(couche==26.?3.6*vie:1.415);
		c*=.2;
	} else if(couche==6.) {
		float carreau=joints(uv*vec2(2.2,1.52),0.,.019).x;
		float vitrail=.551+.63*veine+.433*masse;
		e+=c*vitrail*(1.651-.951*soir)*(.72+.28*carreau);
		c*=.28;
	} else {
		c*=.625+.461*patine+.254*grain;
	}
	if(lieu==0) {
		// Jour froid de la verrière et lumière rasante du portail derrière le joueur.
		float clairiere=exp(-.073*abs(p.x-1.6*sin(.16*p.z)))*(.761+.22*masse);
		float pignon=exp(-.114*abs(p.z+50.))*exp(-.07*abs(p.x));
		float puits=(clairiere*.53+pignon*.44)*(.217+.78*max(0.,dot(n,normalize(vec3(.29,1.,.23)))));
		e+=sqrt(c)*ciel*puits*(1.-.56*soir);
		float leger=smoothstep(0.,1.44,p.y);
		if(n.y<.52) c*=.561+.439*leger;
	}
	if(lieu==1) {
		vec3 q=p-baie;
		float soleil=1.-smoothstep(-2.2,-.18,regard_local.x-baie.x);
		if(couche==45.||couche==3.||(couche==.0&&q.x>=-.001&&abs(q.z)<volume.x*.502)) {
			e=couche==45.?marbre(q,n,reflet):chambre(q,reflet,couche,grain);
			if(couche==45.) e=mix(e,vec3(3.125,3.09,2.975),soleil);
			c=vec3(0.);
			met=.0;
			rug=1.;
		} else if(couche==23.) {
			float miroitement=texture(bruit,uv*.373+vec2(TIME*.019,TIME*.016)).r;
			float flux=texture(bruit,uv*vec2(.73,.137)+vec2(-TIME*.025,TIME*.003)).r;
			e=vec3(.044,.144,.146)*(.41+.91*flux*fresnel)+vec3(.376,.731,.761)*smoothstep(.656,.823,miroitement*.58+flux*.42);
			n=normalize(n+vec3(miroitement-.5,.0,flux-.5)*.51);
			c=COLOR.rgb*.77;
			rug=.187;
			met=.282;
		} else if(couche==24.) {
			e=(p.x<45.?vec3(.235,.316,.887):vec3(1.17,.142,.156))*(.74+.32*sin(p.x*7.9+p.z*6.37+TIME*1.567));
		} else {
			bool appareil=(couche==4.);
			bool roche=(couche==28.);
			bool colonne=(couche==25.);
			bool feu=(couche==7.);
			bool crypte=(p.z< -23.1 || p.x>41.);
			if(!feu) {
				if(couche==20.||roche||appareil||colonne||couche==29.) {
					vec2 plan=projection*.51;
					plan=mix(uv*.53,plan,.164);
					float carte=couche==29.?8.:((appareil||colonne)?2.:7.);
					Surface s=scan(carte,plan,dFdx(plan),dFdy(plan));
					float valeur=dot(s.albedo,vec3(.241,.671,.088));
					float matiere=clamp(.47+valeur*2.52,.47,1.56);
					c*=mix(.9,matiere,roche?.951:.631)*(.68+.32*s.cavite);
					vec3 pente=(a.y>.625)?vec3(s.pente.x,0.,s.pente.y):((a.z>a.x)?vec3(s.pente,0.):vec3(.0,s.pente.y,s.pente.x));
					n=normalize(n+pente*(roche?.716:.32));
				}
				if(crypte) { e=vec3(.0); met=.0; }
				if(appareil) {
					vec3 brique=joints((a.y>.227||p.y> -8.?UV:uv)*(crypte?vec2(1.372,5.67):vec2(1.56,4.35)),.5,.024);
					c*=.439+.623*brique.x;
					e+=vec3(.012,.014,.028)*(.193+veine)*(.141+.893*(1.-brique.y));
					if(p.y< -1.6) e*=.21+smoothstep(0.,.86,-n.y);
				}
				if(colonne) {
					e*=.073;
					c*=1.162;
					met=.046;
					rug=.715+.104*grain;
				}
				if(roche) {
					c*=.59+.921*patine;
					met=.024;
					rug=.758;
				}
				// Dessus des marches et érosion des dalles. Les deux rives restent calmes.
				if(couche==20.) {
					c*=.768+.253*grain+.146*fil;
					rug=.648+.163*patine;
					met=.104;
				}
				if(couche==42.) e*=.21;
				if(crypte) {
					e+=souterrain(p,n,q,c,grain,veine,masse);
					if(p.y< -3.2 && p.z< -22. && p.z> -43.16 && couche==20.) {
						float lustre=1.-smoothstep(.276,4.994,abs(p.x-32.));
						float usure=.3+.65*smoothstep(.22,.794,veine);
						e*=.423+.362*lustre;
						e+=vec3(.042,.046,.069)*lustre*usure*(.34+.576*max(.0,n.y));
					}
					c*=couche==29.?.35:.653;
					if(q.x> -2. && abs(q.z)<3. && q.y<3.) c*=.243;
				}
			} else if(q.x> -3.1 && q.y<2.8) {
				e=vec3(.28,.013,.033)*COLOR.r; c=vec3(.0);
			}
		}
	}
	if(lieu==1 && p.z< -40. && p.x<45.) {
		float cote=abs(p.x-32.);
		float distance_vue=length(regard_local-p);
		float remonte=1.-smoothstep(26.,44.,distance_vue);
		vec3 chant=vec3(.0099,.0103,.0186);
		float pied=clamp(smoothstep(-13.,-11.,p.y)+.08,0.,1.);
		float ruban=smoothstep(.26,.89,abs(n.x))*(1.-smoothstep(5.,9.,cote));
		if (p.z> -43.16 && couche==28.) e*=.156;
		if(couche==28.&&p.z< -43.16) e+=vec3(.018,.014,.014)*remonte*(.19+veine)*smoothstep(-13.,-11.,p.y);
		if(couche==25.) e+=vec3(.019,.024,.044)*pied*ruban*grain*remonte;
		if(couche==25.&&p.z> -43.16) e*=.653;
		if(p.z< -43.16 && couche==25.) e*=.43+.72*smoothstep(.15,.923,abs(n.x));
		e=mix(chant,e,.049+.951*remonte);
		if(couche==20. && abs(p.y+12.92)<.159 && p.z< -43.16) {
			float trottoir=smoothstep(5.81,6.,cote)*(1.-smoothstep(6.187,7.3,cote));
			e+=vec3(.02,.021,.027)*trottoir*remonte;
			e*=.777+.22*smoothstep(4.,6.,cote);
		}
		c*=remonte;
	}
	if(lieu==1 && couche==24.) {
		float pres=smoothstep(.932,6.,length(regard_local-p));
		e*=.285+.869*pres;
	}
	if(lieu==1 && p.z< -95. && p.x>41. && p.x<baie.x) {
		float recule=length(regard_local-p);
		float lanterne=.51+.49*veille;
		if(couche==25.) e+=vec3(.017,.017,.024)*lanterne*abs(n.z)*(.53+veine);
		if(couche==20. && p.y> -9.1) e*=.25+.25*lanterne;
		if(couche==20. && p.y< -17.31) {
			float miroitement=(.53+grain)*exp(-abs(p.z-baie.z)*.665);
			e+=vec3(.115,.118,.128)*miroitement*smoothstep(3.,21.,baie.x-p.x)*lanterne;
		}
		float lointain=smoothstep(12.,34.,recule);
		e+=vec3(.009,.009,.017)*lointain;
	}
	if(lieu==1 && p.z< -43.16 && p.z>= -68. && p.y> -6.) {
		vec3 initial=e;
		float coeur=exp(-abs(p.z+56.16)*.512)*smoothstep(-6.,-4.1,p.y)*(.022+.978*(1.-smoothstep(4.,12.8,length(regard_local.xz-p.xz))));
		float bord=smoothstep(1.7,5.63,abs(p.x-32.));
		float brume=exp(-abs(p.y+4.35)*1.12)*coeur;
		float densite=.066+.648*pow(veine,2.);
		e+=vec3(.081,.051,.316)*brume*(.23+bord)*densite;
		e+=vec3(.023,.018,.075)*coeur*bord*(.311+masse);
		if(couche==4.){
			float inclinaison=abs(abs(p.z+56.06)-abs(p.x-32.));
			float ogive=exp(-inclinaison*1.438);
			e+=vec3(.021,.019,.084)*ogive*coeur*(.27+.73*veine);
			e*=.713+.287*smoothstep(-2.01,-.76,abs(p.x-32.)-1.972);
			e*=.476+.524*smoothstep(-59.,-54.,p.z);
			if(p.y< -4.1) e*=mix(1.,.51,smoothstep(4.06,5.63,abs(p.x-32.)));
			float cintre=abs(p.z+56.06)-abs(p.x-32.);
			e+=vec3(.013,.008,.057)*smoothstep(.0,.176,cintre)*coeur*(.14+.84*veine);
			e=mix(initial,e,smoothstep(-67.,-60.2,p.z)*(1.-smoothstep(-52.,-46.1,p.z)));

		}
	}
	if(lieu==1 && couche==28. && p.z> -43.16 && p.z< -23. && p.y> -13.1){
		float tombant=max(0.,p.y+3.4-(p.z+23.)*.47222);
		e+=vec3(.031,.035,.047)*(.411+.667*veine)*exp(-tombant*1.889);
	}
	if(lieu>=2) logis(couche,p,uv,UV,a,v,veine,grain,masse,c,n,e,met,rug);
	if(lieu>=2) finition_locale(p,UV,couche,c,n,rug);
	if(couches_contact>0){
		float assise=facteur_contact(p);
		c*=assise;
		e*=assise;
	}
	if(porche) e=e*2.71+sqrt(max(c,vec3(0.)))*vec3(.099,.198,.387);
	SPECULAR=(lieu==1?.159:.5);
	NORMAL=normalize((VIEW_MATRIX*vec4(n,0.)).xyz);
	ALBEDO=c;
	METALLIC=met;
	ROUGHNESS=rug;
	EMISSION=e;
}

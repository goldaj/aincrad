shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
#include "res://plateau/plan_jardin.gdshaderinc"

uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform vec2 rayons=vec2(98.,84.);
uniform float plein_detail=0.;
uniform int jardin=0;
varying vec3 monde;
varying vec2 p;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	p=VERTEX.xz;
}

float filet(float d,float largeur,float pixel) {
	return 1.-smoothstep(max(.0,largeur-pixel),largeur+pixel,abs(d));
}

// Trois calepinages. Les contours sont métriques, les petits joints
// s'amortissent dès que leur largeur devient inférieure à celle du pixel.
vec3 mosaique(vec3 sol,vec2 lieu,int id,float pixel,float usure) {
	vec2 q=lieu+vec2(.0,id==0?4.25:.0);
	float r=length(q);
	if (r>9.87 || pixel>.46) return sol;
	float a=atan(q.y,q.x+.0001);
	float R=id==1?8.47:7.08;
	float anneau=r-R;
	float or_fin=max(filet(anneau-.22,.039,pixel),filet(anneau+.27,.047,pixel));
	float bande=filet(anneau,.228,pixel);
	float email=.0;
	float clair=.0;
	float bronze=.0;
	vec3 ton=vec3(.043,.203,.196);
	vec3 fil=vec3(.694,.372,.088);
	vec3 lait=vec3(.557,.534,.417);
	if (id==0) {
		// Les douze axes de la corolle répondent aux colonnes du kiosque.
		float angle=mod(a+.2617994,.5235988)-.2617994;
		vec2 t=vec2(r*cos(angle),r*sin(angle));
		float contour=length((t-vec2(3.783,.0))/vec2(2.637,.713))-.96;
		float petale=abs(t.y)-.177+.053*(t.x-3.89)*(t.x-3.89);
		float bord=filet(contour,.057,pixel);
		email=1.-smoothstep(-pixel,pixel,contour);
		clair=(1.-smoothstep(-pixel,pixel,petale))*email;
		bronze=max(filet(t.y,.038,pixel)*email,bord);
		bronze=max(bronze,filet(r-1.11,.116,pixel));
		email=max(email,1.-smoothstep(.93,1.06,r));
		clair=max(clair,1.-smoothstep(.49,.55,r));
	} else if (id==1) {
		// Pointes longues des quatre directions, pointes courtes des diagonales.
		float angle=mod(a+.3926991,.7853982)-.3926991;
		float bras=step(.0,cos(4.*a));
		float rayon=6.831+bras*1.231;
		float bord=abs(r*sin(angle))-.385*(rayon-r*cos(angle));
		email=(1.-smoothstep(-pixel,pixel,bord))*smoothstep(5.31,5.46,r);
		bronze=filet(bord,.048,pixel)*smoothstep(5.314,5.428,r);
		clair=email*step(.0,angle)*.873;
		bronze=max(bronze,filet(r-5.31,.127,pixel));
		float graduation=abs(sin(a*36.))*r/36.;
		or_fin=max(or_fin,filet(graduation,.029,pixel)*bande);
		ton=vec3(.051,.102,.164);
		fil=vec3(.811,.468,.096);
	} else {
		// Un rameau de terre cuite porte deux rangs de feuilles en fuseau.
		float axe=4.98+.731*sin(4.*a);
		float ecart=r-axe;
		bronze=filet(ecart,.078,pixel);
		float t=mod(28.*a+step(.0,ecart)*PI,TAU)-PI;
		float feuille=length(vec2((t-.771*abs(ecart))*.48,(abs(ecart)-.639)*1.89))-.91;
		email=1.-smoothstep(-pixel,pixel,feuille);
		clair=filet(feuille,.057,pixel);
		bande=max(bande,filet(r-2.46,.079,pixel));
		bronze=max(bronze,filet(r-1.39-.357*cos(8.*a),.069,pixel));
		ton=vec3(.19,.254,.073);
		fil=vec3(.338,.095,.044);
	}
	vec3 resultat=mix(sol,ton,max(bande,email));
	resultat=mix(resultat,lait,clair);
	resultat=mix(resultat,fil,max(bronze,or_fin));
	float tesson=abs(fract(8.76*r)-.5);
	float joint=filet(tesson-.5,.041,pixel*7.61);
	float masque=max(max(bande,email),max(bronze,or_fin));
	resultat*=1.+(.136*(usure-.5)-.243*joint)*masque;
	return mix(sol,resultat,.942*(1.-smoothstep(.083,.46,pixel)));
}

#include "res://plateau/reflets_fleches.gdshaderinc"

void fragment() {
	vec2 polaire=p/rayons;
	float rho=length(polaire);
	float d=length(monde-CAMERA_POSITION_WORLD);
	float large=1.-smoothstep(8.,28.,max(.0,d-plein_detail));
	vec2 st=monde.xz*.617;
	vec2 dx=dFdx(st),dy=dFdy(st);
	float nuage=texture(bruit,monde.xz*.127).r;
	float tache=texture(bruit,monde.xz*.038).r;
	float distance_voie=allees_jardin(p,rayons,jardin);
	float pave=1.-smoothstep(-.08,.114,distance_voie+.237*(nuage-.5));
	float seuil=smoothstep(.04,.139,distance_voie)*(1.-smoothstep(.259,.315,distance_voie));
	float ornement=smoothstep(.334,.38,distance_voie)*(1.-smoothstep(.403,.431,distance_voie));
	float index=pave>.5?9.:12.;
	if (jardin>=3) index=12.;
	if (qualite>1 && large>.0) {
		vec3 visee=normalize(CAMERA_POSITION_WORLD-monde);
		st=creuser(index,st,dx,dy,visee.xz,.024*large);
	}
	Surface revetement=scan(index,st,dx,dy);
	vec2 ortho=vec2(.81*st.x-.58*st.y,.58*st.x+.81*st.y)*.621;
	vec2 ddx=dFdx(ortho),ddy=dFdy(ortho);
	float dessin=texture(bruit,monde.xz*.32+nuage*.059).r;
	if (pave<.99 && d<81.+plein_detail) {
		Surface biais_sol=scan(12.,ortho,ddx,ddy);
		biais_sol.pente=mat2(vec2(.81,-.58),vec2(.58,.81))*biais_sol.pente;
		revetement=transition(revetement,biais_sol,smoothstep(.33,.63,dessin*.43+nuage*.57)*(1.-pave));
	}
	float ombre=1.-.327*(1.-smoothstep(.51,1.56,abs(distance_voie)));
	float frais=smoothstep(.221,.791,tache*.536+nuage*.384+dessin*.178);
	vec3 pelouse=mix(vec3(.073,.135,.021),vec3(.036,.16,.056),frais)*ombre;
	pelouse*=.67+.366*dessin+.273*tache+.191*nuage;
	if (jardin==1) pelouse*=vec3(.824,.932,1.41);
	if (jardin==2) pelouse*=vec3(1.47,.939,.804);
	vec3 dalle=jardin==0 ? vec3(.385,.342,.266) : jardin==1 ? vec3(.354,.321,.282) : vec3(.422,.308,.181);
	vec3 pierre=dalle*(.716+.429*tache+.211*nuage);
	float pixel=clamp(.721*(length(dx)+length(dy)),.004,.62);
	vec3 fond=mix(pelouse,pierre,pave);
	vec3 couleur_bord=jardin==2?vec3(.25,.099,.063):vec3(.086,.184,.174);
	fond=mix(fond,couleur_bord,.925*seuil);
	fond=mix(fond,vec3(.697,.439,.132),ornement);
	if (jardin<3)fond=mosaique(fond,p,jardin,pixel,dessin);
	else {
		float bordure=1.-smoothstep(.853,1.,rho);
		fond=mix(pelouse*vec3(1.116,1.467,.849),vec3(.31,.203,.097),pave);
		fond*=.84+.237*bordure+.117*frais;
		if (jardin==3) {
			vec3 paille=mix(vec3(.128,.244,.042),vec3(.39,.313,.062),soir);
			fond=mix(paille*(.713+.376*dessin+.273*tache+.191*nuage),pierre,pave);
			EMISSION=fond*mix(.059,.186,soir);
		}
		// Mare très peu profonde, végétation rase et rive sableuse.
		if (jardin==4 || jardin==6 || jardin==7) {
			float fraisage=distance_voie+.513*(nuage-.5);
			float eau=1.-smoothstep(-.17,.22,fraisage);
			float ride=texture(bruit,st*vec2(.183,.79)+vec2(.029,.121)*TIME).r;
			float remous=sin(.783*p.x+1.85*p.y+TIME*.924)*.5+.5;
			vec3 reflet=reflect(normalize(monde-CAMERA_POSITION_WORLD),normalize(vec3(.091*(nuage-.5),1.,.165*(ride-.5))));
			float mirage=pow(max(.0,dot(soleil,reflet)),57.);
			vec3 glints=mix(vec3(.086,.355,.344),vec3(.651,.261,.075),soir);
			glints+=vec3(.59,.686,.486)*(ride*.316+remous*.104+.46*mirage);
			fond=mix(fond,mix(vec3(.539,.438,.255),glints,eau),1.-smoothstep(.0,.68,fraisage));
			EMISSION=glints*(.056+.56*mirage)*eau;
		}
	}
	// Cordons de pierre aux terrasses et bord incliné du canal.
	float talus=1.-smoothstep(.012,.036,abs(rho-.974));
	float gorge=jardin==0 ? (1.-smoothstep(.0,.86,abs(abs(p.x)-2.68)))*smoothstep(32.,34.,p.y) : 0.;
	fond*=1.-.251*talus-.375*gorge;
	vec3 grain=revetement.albedo;
	ALBEDO=fond*mix(vec3(1.),.589+1.79*grain,.49+.41*large);
	ROUGHNESS=mix(.935,.617,pave);
	if (jardin==4 || jardin==6 || jardin==7) ROUGHNESS=mix(.872,.183,pave);
	SPECULAR=.139+.182*pave;
	AO=.549+.451*revetement.cavite;
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*vec3(revetement.pente.x,0.,-revetement.pente.y)*(.24+.63*large));
	// Eau affleurante des terrasses de l'ouest. Normales de la petite
	// houle et reflet de l'astre au-dessus de la lèvre, dans le monde.
	if (jardin==0 || jardin==4 || jardin==6 || jardin==7) {
		float anse=1.-smoothstep(-.19,.67,distance_voie+.413*(nuage-.5));
		if (jardin==0) {
			float bord=p.y-(33.+1.47*sin(p.x*.101)+2.17*cos(p.x*.171))+2.67*(tache-.5);
			anse=smoothstep(-1.27,1.05,bord)*(1.-smoothstep(.974,.991,rho));
			anse*=smoothstep(2.222,3.54,abs(p.x)-5.233*smoothstep(66.,83.74,p.y));
			anse*=smoothstep(1.09,2.1,length((p-vec2(14.78,68.04))*vec2(.277,1.)));
			anse*=1.-smoothstep(.66,.95,pave)*(1.-smoothstep(30.,54.,d));
		}
		vec3 vers=normalize(CAMERA_POSITION_WORLD-monde);
		vec2 uv=vec2(dot(p,vec2(.85,-.527)),dot(p,vec2(.527,.85)));
		float h1=texture(bruit,uv*vec2(.168,1.063)+TIME*vec2(-.017,.041)).r;
		float h2=texture(bruit,uv*vec2(.233,.41)+TIME*vec2(.039,.071)).r;
		float vague=.57*h1+.43*h2;
		vec3 n=normalize(vec3(.263*(h1-.5),1.,.232*(h2-.5)));
		vec3 r=reflect(-vers,n);
		float lame=pow(max(0.,dot(r,soleil)),34.);
		float onde=texture(bruit,uv*vec2(.047,.132)+vec2(.083,.107)*TIME).r;
		float grain_fin=texture(bruit,uv*vec2(.298,.876)+vec2(.035,.015)*TIME).r;
		float strie=smoothstep(.38,.763,vague+.164*(onde-.49)+.218*(grain_fin-.48));
		float source=exp(-abs(p.x-(83.8-p.y)*-.433)*.186);
		if(jardin==6) source=exp(-abs(p.x+11.+.35*p.y)*.055);
		if(jardin==7) source=exp(-abs(p.x)*.231);
		if(jardin==4) source=exp(-abs(p.x+44.13+.2*p.y)*.181);
		float etincelle=.084+.051*nuage+.217*h2+2.89*strie*strie+lame*.34;
		vec3 lagon=mix(vec3(.071,.317,.348),vec3(.249,.082,.026),soir);
		vec3 cuivre=mix(vec3(.997,1.133,1.057),vec3(2.525,.912,.117),soir);
		vec3 chant=lagon*(.285+.786*vague)+cuivre*((.037+.493*source)*etincelle+.056*source);
		if (jardin==7) chant*=.353;
		if (jardin==0 && anse>.011) {
			vec3 axe=reflect(-vers,normalize(vec3(.037*(vague-.48),1.,.026*(h2-.52))));
			vec2 ecart=p+.237*vec2(h1-.5,grain_fin-.5);
			float ombre=ombre_des_fleches(ecart,axe);
			chant=mix(chant,vec3(.113,.065,.036)*(.471+strie),ombre*.917);
			chant+=vec3(.933,.413,.085)*source*soir*smoothstep(.31,.625,onde+grain_fin*.07);
		}
		ALBEDO=mix(ALBEDO,lagon*.376,anse);
		ROUGHNESS=mix(ROUGHNESS,.491,anse);
		SPECULAR=mix(SPECULAR,.012,anse);
		NORMAL=mix(NORMAL,mat3(VIEW_MATRIX)*n,anse);
		EMISSION=mix(EMISSION,chant,anse);
	}
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}

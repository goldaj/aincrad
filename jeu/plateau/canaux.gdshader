shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never;
// Une seule lame pour le reflet, le fond réfracté et le sillage. Le tampon
// de profondeur contient le lit, les coques et la pierre avant les embruns.
uniform sampler2D opaque : hint_screen_texture, filter_linear_mipmap,repeat_disable;
uniform sampler2D z_opaque : hint_depth_texture,filter_nearest,repeat_disable;
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform float soir;
uniform float profondeur;
uniform float distance_vue=750.;
uniform float vent=1.;
uniform int qualite=2;
uniform vec3 soleil;
uniform vec4 sillage;
#include "res://plateau/brumes_rovia.gdshaderinc"
varying vec3 monde;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

vec3 reconstruire(vec2 uv, mat4 inv) {
	vec4 p=inv*vec4(uv*2.-1.,textureLod(z_opaque,uv,0.).x,1.);
	return p.xyz/p.w;
}

vec2 projeter(vec3 p, mat4 projection) {
	vec4 clip=projection*vec4(p,1.);
	return clip.xy/clip.w*.5+.5;
}

float marge(vec2 uv) {
	vec2 m=.5-abs(uv-.5);
	return smoothstep(0.,.042,min(m.x,m.y));
}

vec4 image_eau(vec3 debut,vec3 dir,mat4 proj,mat4 inv,vec2 frag) {
	// Espacement croissant et recherche du premier croisement. Rejeter
	// une silhouette en avant du rayon au lieu de l’étirer sur le canal.
	float pas=mix(.75,.139,smoothstep(0.,3.,float(qualite)));
	float alea=fract(52.982*fract(dot(floor(frag),vec2(.06711056,.00583715))));
	float t=.09+pas*(.9+.43*alea);
	float dernier=.0;
	int nb=qualite==0?8:(qualite==1?13:(qualite==2?19:27));
	float base=pow(1.+112./pas,1./float(nb));
	for(int k=0;k<27;k++) {
		if(k>=nb) break;
		vec3 point=debut+dir*t;
		if(point.z>-.08) break;
		vec2 uv=projeter(point,proj);
		if(max(abs(uv.x-.5),abs(uv.y-.5))>.498) break;
		float delta=reconstruire(uv,inv).z-point.z;
		if(delta>.0 && delta<max(.38,2.4*(t-dernier))) {
			float lo=dernier;
			float hi=t;
			for(int j=0;j<4;j++) {
				float m=(lo+hi)*.5;
				vec3 q=debut+dir*m;
				vec2 st=projeter(q,proj);
				if(reconstruire(st,inv).z>q.z) hi=m;
				else lo=m;
			}
			vec3 hit=debut+dir*hi;
			vec2 st=projeter(hit,proj);
			float erreur=abs(reconstruire(st,inv).z-hit.z);
			float rejet=max(.36,.086*hi);
			return vec4(textureLod(opaque,st,clamp(.186+.017*t,.0,2.1)).rgb,
				marge(st)*(1.-smoothstep(rejet,2.*rejet,erreur)));
		}
		dernier=t;
		t=t*base+pas;
	}
	return vec4(0.);
}

float reseau(vec2 p,float t) {
	// Deux trains d’ondes convergents donnent des lignes claires sur le sable.
	vec2 q=p;
	for(int i=1;i<=3;i++) {
		float f=float(i);
		q+=.72/f*vec2(sin(q.y*1.41+f+t*.69),cos(q.x*1.73-f-t*.65));
		q=mat2(vec2(.8,.6),vec2(-.6,.8))*q;
	}
	float v=abs(sin(q.x+sin(q.y))+cos(q.y+cos(q.x)));
	return pow(1.-smoothstep(.0,.44,v),1.81);
}

void fragment() {
	vec2 p=monde.xz;
	if(dot(p,p)>4850.*4850.) discard;
	float t=TIME*(.61+.39*vent);
	vec3 oeil=normalize(CAMERA_POSITION_WORLD-monde);
	float d=length(VERTEX);
	vec2 flot=vec2(texture(bruit,p*.041+vec2(.008,-.019)*t).r,
		texture(bruit,p.yx*vec2(.032,.068)+.013*t).r)-.5;
	vec2 rides=vec2(texture(bruit,p*vec2(.124,.294)+flot*.147-t*.047).r,
		texture(bruit,p.yx*.21-flot*.164+t*.036).r)-.5;
	vec2 cap=vec2(sin(sillage.z),cos(sillage.z));
	vec2 fond=p-sillage.xy;
	vec2 vel=vec2(dot(fond,vec2(cap.y,-cap.x)),dot(fond,cap));
	float vague=abs(vel.x)-.411-.243*(vel.y+1.);
	float s=smoothstep(.04,4.,sillage.w)*smoothstep(-2.,-.3,vel.y)*(1.-smoothstep(2.,11.,vel.y));
	float ecume=s*(1.-smoothstep(.0,.31+.34*rides.x,abs(vague)));
	float vent_fort=.67+.33*vent;
	// Les vents diminuent dans les anses. Aux grandes chutes les remous
	// reprennent avant que la barque ne touche le rideau d'eau.
	float caldeira=1.-smoothstep(127.,273.,length(p-vec2(.0,-170.)));
	float miroir=1.-smoothstep(191.,693.,length((p-vec2(-1521.,-2316.))*vec2(.847,1.08)));
	float sources=1.-smoothstep(144.,393.,length(p-vec2(-2705.,-3194.)));
	float ardoise=1.-smoothstep(273.,922.,length((p-vec2(1230.,2088.))*vec2(.78,1.)));
	float soie=1.-smoothstep(245.,837.,length(p-vec2(2593.,2687.)));
	float limon=1.-smoothstep(179.,759.,length((p-vec2(-3104.,-1548.))*vec2(1.09,.767)));
	float roule=1.-smoothstep(119.,402.,length(p-vec2(-2386.,-2421.)));
	vent_fort*=1.-.49*miroir-.38*soie-.146*ardoise+.28*roule;
	vec2 pente=(flot*.126+rides*.119)*vent_fort*mix(1.,.34,smoothstep(14.,156.,d));
	pente+=s*.047*(1.-smoothstep(.0,1.3,abs(vague)))*sin(11.*vague-.77*t)*sign(vel.x)*vec2(cap.y,-cap.x);
	vec3 n=normalize(vec3(pente.x,1.,pente.y));
	vec3 axe=reflect(-oeil,n);
	float regard=clamp(dot(n,oeil),0.,1.);
	float fresnel=pow(1.-regard,4.);
	vec3 lit=reconstruire(SCREEN_UV,INV_PROJECTION_MATRIX);
	float trajet=length(lit-VERTEX);
	vec2 decale=pente*.073*min(1.,trajet*.53)*min(1.,16./d);
	vec2 st=SCREEN_UV+decale;
	vec3 filtre=reconstruire(st,INV_PROJECTION_MATRIX);
	if(filtre.z>=VERTEX.z-.01) {
		st=SCREEN_UV;
		filtre=lit;
	}
	vec3 sol=(INV_VIEW_MATRIX*vec4(filtre,1.)).xyz;
	float hauteur=clamp(monde.y-sol.y,.0,15.);
	vec3 image=textureLod(opaque,st,.097).rgb;
	vec3 transmission=exp(-vec3(.912,.342,.254)*min(trajet,32.));
	float distance_ile=length(p-vec2(-1080.,-4140.));
	float lagon=1.-smoothstep(140.,750.,distance_ile);
	float lac=smoothstep(940.,2200.,p.y);
	float claire=1.-smoothstep(.42,6.32,hauteur+.13*trajet);
	vec3 eau=mix(vec3(.003,.128,.208),vec3(.016,.076,.148),lac);
	eau=mix(eau,vec3(.005,.059,.342),caldeira);
	eau=mix(eau,vec3(.008,.223,.171),miroir);
	eau=mix(eau,vec3(.027,.227,.236),limon);
	eau=mix(eau,vec3(.008,.287,.317),sources);
	eau=mix(eau,vec3(.011,.043,.075),ardoise);
	eau=mix(eau,vec3(.015,.102,.164),soie);
	eau=mix(eau,vec3(.013,.391,.388),claire*.71);
	float rive=1.-smoothstep(.37,2.978,hauteur+.17*rides.y+.28*flot.x);
	float couronne=1.-smoothstep(15.6,22.94,distance_ile+rides.x*1.173+flot.y*1.347);
	eau=mix(eau,vec3(.012,.311,.319),rive*lagon*.54);
	eau=mix(eau,vec3(.082,.674,.538),couronne*.76);
	// Dans l'anse claire, la couleur du lit de sable se perd au pied
	// des falaises. La réfraction reste calée sur les reliefs sous l'eau.
	float butte=1.-smoothstep(36.,61.,distance_ile);
	float flottant=distance_ile+flot.x*3.1+flot.y*1.638+rides.y*.741;
	float ceinture=1.-smoothstep(15.83,26.76,flottant);
	float rive_claire=butte*(1.-profondeur);
	vec3 gorge=mix(vec3(.006,.089,.147),vec3(.012,.195,.279),
		.431+.284*flot.x+.171*rides.x+.438*ceinture);
	vec3 tour=vec3(.041,.734,.659)*(.967+.214*rides.y+.28*flot.x);
	eau=mix(eau,mix(gorge,tour,ceinture),rive_claire*smoothstep(.19,1.18,trajet));
	float volute=sin(hauteur*7.+rides.x+flot.y*3.1-t*.54);
	vec2 remous=flot*.413+rides*.312;
	float arriere=1.-smoothstep(.17,1.84,hauteur+volute*.14);
	float ligne=reseau(p*1.78+remous,t*.867);
	float jour=mix(1.-.84*soir,.143,profondeur);
	eau*=jour*(.85+.22*flot.x+.105*rides.y);
	float rayon=(.53+.47*smoothstep(.05,.56,image.g))*jour;
	float lumiere=reseau(sol.xz*4.86,t)*.53+reseau(sol.zx*6.92,-t*1.2)*.34;
	image+=vec3(.54,.91,.86)*lumiere*rayon*(1.-smoothstep(1.9,7.,trajet));
	vec3 couleur=mix(eau,image,transmission);
	couleur+=vec3(.157,.466,.364)*ligne*(.138*lagon+.554*arriere)*jour*(1.-smoothstep(27.,81.,d));
	couleur*=mix(vec3(.673,.797,.882),vec3(1.),smoothstep(.054,.426,image.g));
	float bord_ile=rive_claire*ceinture*(1.-smoothstep(1.76,3.98,hauteur));
	couleur+=vec3(.471,.578,.511)*jour*bord_ile*ligne*(.167+.639*clamp(oeil.y,.0,1.));
	vec3 ciel=mix(vec3(.267,.633,.933),vec3(.89,.965,1.),smoothstep(.05,.76,flot.x+.33));
	ciel=mix(ciel,mix(vec3(.159,.131,.234),vec3(1.,.534,.293),max(0.,dot(soleil,axe))),soir);
	vec4 reflet=image_eau(VERTEX+mat3(VIEW_MATRIX)*vec3(.0,.034,.0),mat3(VIEW_MATRIX)*axe,
		PROJECTION_MATRIX,INV_PROJECTION_MATRIX,FRAGCOORD.xy);
	// Les bords sans information prennent les couleurs de l'atmosphère.
	vec3 reflet_loin=mix(eau,ciel,.274+.34*max(axe.y,.0));
	reflet_loin=mix(reflet_loin,vec3(.006,.057,.091),profondeur);
	vec3 retour=mix(reflet_loin,reflet.rgb,reflet.a);
	retour*=mix(vec3(1.),vec3(.593,.754,1.118),caldeira);
	float part_reflet=clamp(.136+.754*fresnel+.172*reflet.a,.09,.976);
	couleur=mix(couleur,retour,part_reflet*(1.-.52*bord_ile));
	float eclat=max(.0,dot(axe,soleil))*(1.-profondeur);
	couleur+=mix(vec3(1.,.953,.79),vec3(1.,.561,.252),soir)*
		(2.84*pow(eclat,853.)+.33*pow(eclat,78.));
	float recif=smoothstep(.247,.646,flot.x+rides.y+.371+.262*volute);
	float bord=(1.-smoothstep(.018,.21,trajet))*(.041+.138*recif);
	float fil=(1.-smoothstep(.012,.134,abs(.151+.672*flot.x+.62*rides.y+.126*volute-hauteur)))*smoothstep(.012,.129,trajet);
	couleur+=vec3(.587,.886,.817)*(bord+.519*ecume+fil*(.024+.178*recif+.256*ligne))*jour;
	// Un réseau d'éclats discrets conserve les crêtes au ras de l'eau.
	float biais=dot(axe,normalize(soleil+vec3(.041,.47,.108)));
	float points=smoothstep(.513,.642,flot.y+rides.x+ligne*.224);
	couleur+=vec3(.762,.953,1.)*points*(.2+.67*max(.0,biais))*(1.-smoothstep(19.,64.,d))*jour;
	// L'éclat des remous reste clair au bord des cascades. Entre les
	// vasques et la plage, la fosse est plus sombre que le haut-fond.
	float recul=rive_claire*smoothstep(.047,.356,regard)*smoothstep(.24,1.149,trajet);
	couleur=mix(couleur,couleur*mix(vec3(.153,.336,.502),vec3(.417,1.072,.946),ceinture),
		recul*(1.-.72*ecume));
	float distance_brumes=1.-exp(-d*.000864);
	float horizon=smoothstep(.39,.98,d/distance_vue);
	vec3 loin=mix(vec3(.421,.716,.837),vec3(.961,.489,.291),soir);
	couleur=mix(couleur,loin,min(.814,distance_brumes*.647+horizon*.651));
	vec3 souterrain=vec3(.002,.021,.047)+.293*image+.92*retour
		+vec3(.037,.278,.303)*(.43*ligne*claire+bord+.93*ecume);
	couleur=mix(couleur,mix(souterrain,vec3(.015,.083,.121),smoothstep(29.,139.,d)),profondeur);
	float miroir_des_iles=clamp(lac_blanc(CAMERA_POSITION_WORLD)+.741*eau_du_croissant(CAMERA_POSITION_WORLD),0.,1.);
	if (miroir_des_iles>.001 && profondeur<.01) {
		// Un ciel plus clair se reflète dans les rides longues. Dos à
		// l’astre, l’eau reprend les bleus et les violets de l’autre rive.
		float couchant=max(.0,dot(normalize(axe.xz+vec2(.0001)),normalize(soleil.xz)));
		float reflet_rose=pow(couchant,5.);
		vec3 frange=mix(vec3(.224,.527,.833),vec3(.267,.254,.489),soir);
		vec3 cuivre=mix(vec3(.741,.889,1.),vec3(1.088,.549,.287),soir);
		vec3 nacre=mix(frange,cuivre,.164+.541*reflet_rose+.093*rides.y);
		float des_iles=smoothstep(.17,.61,reflet.a);
		float transparence=clamp(fresnel*.697+.061,.0,.722)*(1.-.629*des_iles)*miroir_des_iles;
		couleur=mix(couleur,nacre,transparence);
		float ruban=pow(couchant,463.)*smoothstep(.06,.91,abs(flot.x+.62*rides.y)+.261);
		couleur+=vec3(1.,.693,.391)*soir*miroir_des_iles*(1.-.839*des_iles)*ruban*
			smoothstep(.42,.867,1.-regard)*(.922+2.599*pow(eclat,173.));
		float retour_horizon=smoothstep(.22,.88,d/distance_vue);
		vec3 rive=mix(vec3(.596,.821,.993),vec3(.53,.423,.568),soir);
		vec3 feu=mix(vec3(.651,.84,.931),vec3(.994,.563,.38),soir);
		couleur=mix(couleur,mix(rive,feu,.52*reflet_rose),retour_horizon*lac*.883);
		vec4 vapeur=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,vec4(.0));
		couleur=mix(couleur,vapeur.rgb,vapeur.a);
	}
	ALBEDO=couleur;
	ALPHA=1.;
}

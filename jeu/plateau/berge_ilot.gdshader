shader_type spatial;
render_mode cull_back, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float plein_detail;
uniform float vent=1.;
varying vec3 monde;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

float ligne(float distance_m,float demi_largeur,float taille) {
	return 1.-smoothstep(demi_largeur-taille,demi_largeur+taille,abs(distance_m));
}

// Longueurs en mètres. Deux joncs de bronze et des navettes d'émail
// encadrent des corolles incrustées dans le bandeau sous la margelle.
vec2 incrustation(vec2 p,float taille) {
	float y=p.y-.989;
	float bord=abs(y);
	float metal=ligne(bord-.163,.008,taille);
	float filet=ligne(bord-.141,.005,taille);
	float x=mod(p.x+.62,1.24)-.62;
	float rayon=length(vec2(x,y));
	float a=atan(y,x+.00001);
	float petale=.071+.037*cos(6.*a);
	float fleur=ligne(rayon-petale,.009,taille);
	float coeur=ligne(rayon,.023,taille);
	float losange=abs(abs(x)-.306)*.341+bord;
	float lame=ligne(losange-.062,.008,taille);
	float onde=ligne(y-.033*sin(x*10.135),.008,taille)*smoothstep(.119,.169,abs(x));
	float ornement=max(max(metal,lame),max(fleur,coeur));
	return vec2(max(ornement,onde),max(filet,max(ligne(rayon,.115,taille),ligne(losange,.062,taille))));
}

void fragment() {
	vec3 ax=dFdx(VERTEX);
	vec3 ay=dFdy(VERTEX);
	vec3 plan=normalize(cross(ax,ay));
	if(dot(plan,VIEW)<.0) plan=-plan;
	vec2 p=UV;
	float d=p.y;
	float metre=max(.0004,.44*max(fwidth(p.x),fwidth(d)));
	float distance_oeil=max(.0,length(VERTEX)-plein_detail);
	float fin=1.-smoothstep(8.,34.,distance_oeil);
	float relief=1.-smoothstep(.005,.072,metre);
	bool face=UV2.y<3.;
	bool courbe=UV2.y<9.5;
	vec2 texture_pierre=monde.xz*.78+monde.y*vec2(.159,.738);
	float id=7.;
	if (face) {
		id=3.;
		texture_pierre=vec2(p.x,-monde.y)*.354;
	} else if (courbe) {
		texture_pierre=vec2(p.x+p.y*.41,p.y-UV2.x)*.815;
	}
	vec2 dx=dFdx(texture_pierre),dy=dFdy(texture_pierre);
	Surface roche=scan(id,texture_pierre,dx,dy);
	vec2 naturel=monde.xz-vec2(2834.,3842.);
	float grain=texture(bruit,texture_pierre*3.1).r;
	float tache=texture(bruit,naturel*.143+monde.y*.215).r;
	float patine=texture(bruit,naturel*.671+monde.y*.791).r;
	float ton=dot(roche.albedo,vec3(.286,.485,.229));
	vec3 teinte=mix(vec3(.228,.16,.098),vec3(.483,.39,.272),tache);
	float lueur=.0;
	float metal=.0;
	float trace=.0;
	float mouille=.0;
	float bord=.0;
	float creux=.0;
	if (face) {
		teinte=mix(roche.albedo,vec3(.295,.217,.151),.23);
		float niveau=-1.273+.02*sin(TIME*vent*.98+.23*p.x);
		float souille=monde.y-niveau+.145*(patine-.5)+.095*(grain-.5);
		mouille=1.-smoothstep(.041,.183,souille);
		float vase=(1.-smoothstep(.015,.102,souille))*smoothstep(.28,.65,tache);
		teinte=mix(teinte,vec3(.08,.133,.066)*(.573+.895*grain),vase);
		teinte*=.67+.27*smoothstep(-.21,-.19,UV2.x);
	} else {
		// Décaler les joints du parement et de chaque rang de dalles.
		float rang=floor((d-1.19)/.493);
		float largeur=courbe?1.24:(mod(rang,3.)<.5?.96:.8266667);
		float x=p.x+(courbe?.0:.4133333*mod(rang,2.));
		float ecart=mod(x+.5*largeur,largeur)-.5*largeur;
		float ligne_d=mod(d-1.19+.2465,.493)-.2465;
		float joint=abs(ecart);
		float variation=.5+.5*sin(floor(x/largeur)*31.94+(courbe?.0:rang*8.637));
		if(courbe) {
			teinte=mix(vec3(.497,.393,.263),vec3(.653,.564,.399),variation);
			lueur=ligne(UV2.y-6.49,.491,.049)*.13;
			teinte*=.526+.474*smoothstep(-.139,-.086,UV2.x);
			teinte*=.832+.168*smoothstep(-.031,.017,d);
			bord=ligne(d-.524,.009,metre)*.32;
		} else if (d>=.79 && d<1.19) {
			teinte=vec3(.049,.139,.137)*(.81+.357*patine);
			vec2 motif=incrustation(p,metre);
			metal=motif.x*relief;
			teinte=mix(teinte,vec3(.036,.071,.104),motif.y*.91);
			teinte=mix(teinte,vec3(.684,.438,.137),metal);
			joint=min(abs(abs(d-.99)-.20),abs(mod(p.x,1.24)-.62));
			trace=.1;
		} else {
			joint=min(joint,abs(ligne_d));
			teinte=mix(vec3(.246,.165,.117),vec3(.459,.351,.231),.235+.654*variation);
			teinte=mix(teinte,vec3(.198,.179,.172),.182+.177*tache);
			teinte*=.842+.151*patine;
		}
		float erosion=.0065+.006*(grain-.5)+.007*(patine-.5);
		float lie=1.-smoothstep(erosion-metre,erosion+metre,joint);
		creux=lie*relief;
		float chanfrein=ligne(joint-.019,.007,metre);
		lueur+=chanfrein*.093*relief;
		float crasse=1.-smoothstep(.0,.053+grain*.059,joint);
		trace=max(trace,crasse*.219);
		teinte*=.753+.197*patine+.158*grain+.10*variation;
		teinte*=.79+.27*clamp(ton*6.,.0,2.);
		teinte=mix(teinte,roche.albedo,.073+.131*patine);
		teinte=mix(teinte,vec3(.137,.118,.089)*(.68+.74*grain),creux);
		// Là où les roseaux reprennent, le bandeau sépare la pierre
		// d'un lit de petits galets. Leur pied reste dans la mousse.
		float prairie=1.-smoothstep(-.986,-.757,monde.y-UV2.x)*smoothstep(2626.5,2628.2,monde.x);
		if (d>1.19 && prairie>.0) {
			Surface pierres=scan(10.,texture_pierre*1.52,dx*1.52,dy*1.52);
			Surface herbe=scan(12.,texture_pierre*.548,dx*.548,dy*.548);
			float mousse=smoothstep(.71,2.91,d+(patine-.57)*1.47+.81*(tache-.55));
			float surface_verte=dot(herbe.albedo,vec3(.4,.51,.09));
			vec3 gazon=vec3(.39,.724,.129)*(.09+surface_verte)*(.74+.46*grain);
			vec3 silex=pierres.albedo*vec3(.87,.864,.719)*(.52+.77*patine);
			vec3 parc=mix(silex,gazon,mousse)*(.45+.55*smoothstep(1.19,1.36,d));
			teinte=mix(teinte,parc,prairie);
			ton=mix(ton,dot(parc,vec3(.315,.567,.118)),prairie);
			trace*=1.-prairie;
			creux*=1.-prairie;
			lueur*=1.-prairie;
		}
	}
	float ao=(1.-.27*creux)*(1.-trace)*(1.-bord);
	ALBEDO=teinte*(1.-.4*mouille)*(1.+lueur)*ao;
	ROUGHNESS=mix(.702,.88,roche.rugosite)-.341*mouille-.37*metal;
	METALLIC=.48*metal;
	SPECULAR=.285+.134*mouille;
	AO=roche.cavite;
	// Un faible relief de surface reste lisible à vue rasante.
	float h=(.24*ton+.046*grain-.079*creux+.029*metal-.035*bord)*.012;
	vec3 tx=cross(ay,plan);
	vec3 ty=cross(plan,ax);
	float aire=dot(ax,tx);
	vec3 pente=(dFdx(h)*tx+dFdy(h)*ty)*sign(aire);
	NORMAL=normalize(plan-pente*fin*relief/max(.0000001,abs(aire)));
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}

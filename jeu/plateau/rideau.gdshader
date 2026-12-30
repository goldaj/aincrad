shader_type spatial;
render_mode cull_disabled,unshaded,depth_draw_never;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float vent=1.;
uniform float duree=3.5;
uniform float largeur=4.8;
uniform float vitesse=2.52;
uniform int site=0;
varying vec3 monde;
varying float couche;

void vertex() {
	float t=UV.y;
	float u=UV.x;
	couche=UV2.x;
	float bruit_jet=sin(u*28.+couche*6.)*.167+.09*sin(u*47.-t*3.);
	float depart=TIME-t*duree;
	float evase=smoothstep(.22,1.,t);
	if (t>.0) {
		float prise=site==0 ? 1. : smoothstep(.0,.227,t);
		VERTEX.x+=prise*(bruit_jet+.082*sin(6.45*depart+u*12.98))*(.44+evase*2.39);
		VERTEX.x+=.6*vent*t*t;
		VERTEX.z+=prise*(.31*bruit_jet+.091*sin(u*32.+t*9.+couche*3.1)
					+t*(.505*sin(u*22.87+4.*couche)+.103*sin(depart*2.9)));
	}
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

void fragment() {
	float u=UV.x;
	float t=UV.y;
	float temps=TIME-t*duree;
	vec2 q=vec2(u*largeur*.454+couche*.75,-temps*.571);
	float ruban=texture(bruit,q*.57).r;
	q.x+=.44*(ruban-.5);
	float leger=texture(bruit,q+vec2(.17*temps,.0)).r;
	float strie=texture(bruit,q*vec2(4.16,1.31)).r;
	float vapeur=smoothstep(.71,.994,t);
	float filament=smoothstep(.364,.72,leger*.38+ruban*.26+strie*.36+vapeur*.131);
	float bord=1.-smoothstep(.737+.12*strie,1.,abs(2.*u-1.));
	float transparence=mix(.756,.35,couche)*mix(.329,1.,filament)*bord;
	float filet=smoothstep(.3,.679,leger+.183*strie+.38*filament);
	vec3 azur=mix(vec3(.16,.589,.673),vec3(.785,.969,1.079),filament);
	azur=mix(azur,vec3(.957,.988,1.176),.592*vapeur+.273*smoothstep(.651,.941,strie));
	if (site>0) {
		transparence*=smoothstep(-.123,.126,t);
		float tension=smoothstep(.0,.624,t);
		float veine=sin(u*(site==1 ? 34.18 : 19.369)+sin(11.57*u)*1.32+.081*sin(temps*2.136));
		float rubans=smoothstep(-.802,.81,veine+.414*(ruban-.5));
		float liseret=smoothstep(.612,.849,strie+.257*filet-.069+rubans*.096);
		if (site==1) {
			azur=mix(azur,vec3(.162,.697,.617),.496*(1.-filament));
			transparence*=mix(.627,1.21,.68*rubans+.32*filet);
		} else {
			azur*=mix(vec3(.497,.611,.802),vec3(.922,.988,1.147),.61*rubans+.39*filament);
			transparence*=mix(.662,1.571,rubans);
		}
		azur=mix(azur,vec3(.907,1.069,1.17),(.217+.439*tension)*liseret);
	}
	if (site==0) {
		// Les filets d'eau restent différenciés au contre-jour. Les bords
		// se divisent en gouttes vers le bas de la nappe.
		float clair=smoothstep(.04,.91,.65*strie+.46*ruban+.29*filament-.18);
		float peigne=.5+.5*cos(u*71.84+1.768*ruban+.234*sin(4.1*temps+42.*u));
		float or_fin=pow(peigne,3.4)*clair*(1.-vapeur);
		vec3 feu=mix(vec3(.264,.17,.095),vec3(.761,.539,.282),.496*clair+.399*peigne);
		feu+=vec3(.684,.497,.267)*or_fin;
		feu+=vec3(1.461,.906,.131)*(1.-smoothstep(.0,.44,t));
		float lumiere=smoothstep(.72,.993,t);
		feu=mix(feu,vec3(.154,.127,.106),lumiere*.824);
		azur=mix(azur,feu,soir*.976*(1.-.048*vapeur));
		transparence*=.221+.147*peigne-.112*vapeur;
		transparence=mix(transparence,bord*(.119+.066*peigne-.042*vapeur),.521*soir);
		transparence+=.017*vapeur*bord;
		// Devant la mousse claire, les filets prennent la couleur du roc
		// d'en face. La surface capte à nouveau le jour au premier contact.
		float humide=smoothstep(.672,.873,t)*(1.-smoothstep(.966,.998,t));
		float brin=pow(peigne,1.81);
		float contact=smoothstep(.927,.999,t+.017*(ruban-.46));
		vec3 roche=vec3(.028,.026,.023)*(.74+.54*clair+.346*brin);
		vec3 choc=vec3(.904,.788,.651)*(.87+.417*filet);
		azur=mix(azur,mix(roche,choc,contact),soir*humide*.857);
		transparence=mix(transparence,bord*(.364+.134*brin+.131*contact),soir*humide);
		transparence+=bord*.136*contact*(.47+.461*filament)*soir;
		// Fin mouillée de la nappe. Loin du bord, on voit surtout la
		// pulvérisation du jet qui s'étale dans la largeur de la baie.
		float ecrasement=smoothstep(.953,.994,t+.023*(strie-.431)+.017*(filet-.43));
		transparence*=1.-.792*ecrasement*soir;
		float iris=exp(-.136*abs(monde.y-34.7))*smoothstep(.142,.96,soir);
		azur+=vec3(.529,.354,.016)*iris*(.497+.837*peigne);
		// Vue d'en dessous, la lumière traverse les filets supérieurs.
		// Une lame observée en plongée réfléchit le versant boisé.
		float montee=smoothstep(.02,.309,normalize(monde-CAMERA_POSITION_WORLD).y);
		vec3 cuivre=mix(vec3(.856,.808,.763),vec3(1.562,1.336,1.392),montee);
		azur*=mix(vec3(1.),cuivre,soir*(1.-smoothstep(.7,.87,t)));
	}
	azur*=mix(vec3(1.),vec3(1.23,.827,.887),soir);
	vec4 air=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	float lointain=smoothstep(.628,.99,air.a);
	ALBEDO=mix(azur,air.rgb,air.a*(site==0?1.-soir*.376:1.));
	ALPHA=clamp(transparence*(site==0?.637+.363*filet:.39+.61*filet)*(1.-lointain),.0,.918);
}

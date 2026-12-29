shader_type spatial;
render_mode blend_mix,unshaded,cull_disabled,depth_draw_never;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float vent=1.;
uniform float largeur=5.;
uniform int effet=0;
uniform int site=0;
varying vec3 monde;
varying float age;
varying float phase;

void vertex() {
	age=.0;
	phase=INSTANCE_CUSTOM.x;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	if (effet==1 || effet==2) {
		float e=INSTANCE_CUSTOM.y;
		float t=fract(TIME*mix(.36,.86,e)+phase);
		age=t;
		float k=effet==2?1.:.0;
		vec3 origine=MODEL_MATRIX[3].xyz;
		float vie=mix(2.4,.934,k)*mix(1.,.839,e);
		float a=6.283185*INSTANCE_CUSTOM.z;
		float r=t*(.96+3.33*INSTANCE_CUSTOM.w);
		if (site==0 && effet==1) r*=2.05;
		vec3 q=vec3(r*cos(a)+vent*t*t*1.16,.0,r*sin(a));
		q.y=mix((.71+3.7*e)*t,4.905*vie*vie*t*(1.-t),k);
		float taille=mix(1.1+t*2.77,.061+.087*e,k);
		if (site==0 && effet==1) taille*=2.377;
		if (site>0) {
			q.y*=site==1 ? .584 : .727;
			taille*=k>.5 ? 1. : (site==1 ? .787 : .711);
		}
		vec3 centre=origine+q;
		vec3 avant=normalize(MAIN_CAM_INV_VIEW_MATRIX[3].xyz-centre);
		vec3 droite=cross(vec3(.0,1.,.0),avant);
		droite=length(droite)<.001?vec3(1.,0.,0.):normalize(droite);
		vec3 haut=cross(avant,droite);
		monde=centre+taille*(droite*VERTEX.x+haut*VERTEX.y);
		VERTEX=(inverse(MODEL_MATRIX)*vec4(monde,1.)).xyz;
	} else if (effet==3) {
		// Arc de brume local. La direction est la même pour les deux yeux.
		vec3 centre=MODEL_MATRIX[3].xyz;
		vec3 axe=MAIN_CAM_INV_VIEW_MATRIX[3].xyz-centre;
		vec3 droite=normalize(vec3(axe.z+.00001,.0,-axe.x));
		monde=centre+droite*(VERTEX.x-10.74)+vec3(.0,VERTEX.y+14.75,.0);
		VERTEX=(inverse(MODEL_MATRIX)*vec4(monde,1.)).xyz;
	}
}

void fragment() {
	vec2 p=UV-.5;
	float d=length(p);
	float temps=TIME;
	float n=texture(bruit,p*1.27+vec2(phase*1.81,-temps*.081)).r;
	vec3 teinte=mix(vec3(.91,.967,1.07),vec3(1.22,.891,.759),soir);
	float opacite=.0;
	if (effet==0) {
		float rayon=d*2.;
		float ride=.5+.5*cos(rayon*46.7-temps*6.11+1.03*n);
		float mousse=smoothstep(.33,.74,n+.274*ride);
		opacite=(1.-smoothstep(.16,1.,rayon))*(.227+.462*mousse+ride*.298);
	} else if (effet==1) {
		float vie=smoothstep(.0,.239,age)*(1.-smoothstep(.38,.998,age));
		opacite=(site==0 ? .593 : site==1 ? .321 : .374)*vie*(1.-smoothstep(.031,.467,d+.243*(n-.5)));
	} else if (effet==2) {
		opacite=.75*(1.-age*age)*(1.-smoothstep(.147,.492,d));
	} else if (effet==3) {
		vec2 q=(UV-vec2(.54,1.08))*vec2(2.,1.02);
		float r=length(q);
		float k=(r-.68)*7.8;
		vec3 spectre=vec3(smoothstep(.363,.731,k),1.-smoothstep(.057,.438,abs(k-.527)),1.-smoothstep(.261,.5,k));
		teinte=.041+1.837*spectre;
		opacite=.84*(1.-smoothstep(.04,.54,abs(k-.5)))*smoothstep(-.21,.59,-q.x+.455)
				*(1.-smoothstep(.797,1.,UV.y))*(.797+.32*n);
	} else if (effet==7) {
		// Réflexions discontinues du contre-jour dans le bassin de la prairie.
		// La brume de choc reste visible même lorsque le vent est coupé.
		vec2 vague=monde.xz*vec2(.714,1.91);
		float etincelle=texture(bruit,vague*.37+vec2(.097,-.17)*temps).r;
		float bris=texture(bruit,vague*.71+vec2(-.18,.06)*temps).r;
		float voile=1.-smoothstep(.261,.479,d);
		float rayons=sin(d*76.-2.4*temps+.98*etincelle);
		float glisse=smoothstep(.551,.923,.47*etincelle+.541*bris+.036*rayons);
		float lueur=pow(glisse,3.)*1.163+.056*glisse;
		teinte=mix(vec3(.976,1.47,1.655),vec3(3.43,1.546,.382),soir);
		opacite=voile*(1.+soir)*lueur;
	} else if (effet==5) {
		vec2 q=p*14.19;
		float r=length(q);
		if (r>7.024) discard;
		float a=(floor(atan(q.y,q.x)*8./TAU)+.5)*TAU/8.;
		float choc=length(q-vec2(cos(a),sin(a))*5.219);
		float ceinture=cos(choc*21.37-temps*8.14+n*.927);
		float blanc=(1.-smoothstep(.17,2.1,choc))*(.395+.33*n+.207*ceinture);
		teinte=mix(vec3(.029,.271,.33),teinte,blanc+.206*n);
		opacite=.853;
	} else if (effet==6) {
		float film=texture(bruit,vec2(UV.x*1.48,(UV.y-temps)*1.17)).r;
		teinte=mix(vec3(.071,.475,.628),teinte,smoothstep(.22,.78,film));
		opacite=.377+.3*n;
	} else {
		vec2 axe=vec2(p.x*4.79,UV.y*50.83-temps*1.665);
		float vague=texture(bruit,axe*vec2(.127,.219)+vec2(.007,-.021)*temps).r;
		float courant=texture(bruit,axe*vec2(.51,.061)+vec2(vague*.49,n*.108)).r;
		float filet=smoothstep(.494,.91,courant+.1*n);
		float replis=texture(bruit,axe*vec2(.34,.284)+vec2(-.24*vague,.17*courant)).r;
		float bord=smoothstep(.401,.493,abs(p.x));
		float ecume=smoothstep(.37,.84,replis+.23*courant);
		float reflet=clamp(.19*filet+.12*ecume+(UV2.x+.123*bord)*(.31+.63*ecume),0.,1.);
		teinte=mix(vec3(.032,.326,.398)*(.79+.31*vague),teinte,reflet);
		teinte*=1.-.197*bord;
		opacite=.917;
	}
	vec4 air=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	ALBEDO=mix(teinte,air.rgb,air.a);
	ALPHA=clamp(opacite*(1.-smoothstep(.619,.991,air.a)),.0,1.);
}

shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://plateau/flore_vent.gdshaderinc"
#include "res://plateau/hauts_sol.gdshaderinc"

#include "res://plateau/plan_jardin.gdshaderinc"
uniform int famille=0;
uniform int variete=-1;
uniform vec4 plan_jardin=vec4(0.,0.,1.,1.);
uniform float herbes=19.;
uniform vec3 marcheur=vec3(0.);
varying vec3 teinte;
varying float eclat;

void vertex() {
	// Même point de départ pour les deux distances. Le vent du plateau
	// couche aussi ces herbes, plus courtes à découvert près des rambardes.
	vec3 origine=MODEL_MATRIX[3].xyz;
	float germe=choix_flore(origine.xz);
	float energie=choix_flore(origine.zx+.238);
	vec2 decalage=(vec2(germe,energie)-.5)*.527;
	vec2 pied=origine.xz+decalage;
	bool plat=variete>=0;
	vec4 jardin=vec4(.0);
	float voie=.0;
	float base=origine.y;
	if (plat) {
		voie=allees_jardin(pied-plan_jardin.xy,plan_jardin.zw,variete);
	} else {
		jardin=jardin_haut(pied);
		base=hauteur_balcon(jardin);
	}
	float d=length(MAIN_CAM_INV_VIEW_MATRIX[3].xyz-vec3(pied.x,base+1.49,pied.y));
	float enveloppe=herbes>.0 ? 1.-smoothstep(plein_detail+.397*herbes,plein_detail+mix(.731,1.,energie)*herbes,d) : 1.;
	float libre=1.-smoothstep(.261,.548,jardin.a+germe*.038);
	float nappe=sin(dot(pied,vec2(.226,.459)))+.72*sin(dot(pied,vec2(1.17,-.625)));
	float densite=enveloppe*libre*(1.-smoothstep(.245,.971,jardin.b));
	if (plat) {
		float bord=smoothstep(.454,.793,voie+.068*germe);
		densite=enveloppe*bord;
		nappe+=.393*sin(dot(pied,vec2(.52,-.367)));
	}
	bool frais=plat ? variete!=2 : pied.x<0.;
	bool au_sud=pied.y>0.;
	float pente=smoothstep(.43,5.2,base-origine.y);
	if (famille==1) densite*=smoothstep(-.296,.36,nappe*.44+energie-.466);
	if (famille==3) densite*=smoothstep(.25,.62,.342*nappe+.69*energie-.21*jardin.b);
	monde=origine;
	teinte=vec3(.0);
	eclat=.0;
	if ((!plat && jardin.a<.177) || d<relais.x || d>=relais.y || densite<.023) {
		VERTEX=vec3(.0);
	} else {
		float angle=6.283*germe;
		mat2 tour=mat2(vec2(cos(angle),sin(angle)),vec2(-sin(angle),cos(angle)));
		vec2 local=tour*VERTEX.xz*min(1.,densite*2.7);
		float h=VERTEX.y;
		float avance=clamp(h*(famille==0?3.9:1.75),.0,1.);
		float poussant=(.438+.368*energie+.106*nappe+.194*pente);
		if (famille==1) poussant*=frais?.86:.682;
		// Les pousses sont courtes à la limite du gazon tondu, puis
		// plus hautes derrière les bordures et sous les rangs de fruitiers.
		if (plat) poussant*=mix(.315,.774,smoothstep(.44,2.77,voie))*(variete==2?1.103:.933);
		if (variete>=3) poussant*=variete==3 ? .643 : 1.675;
		if (variete==0 && pied.y>plan_jardin.y+33.) poussant=0.;
		float hauteur=h*poussant*densite;
		float passage=1.-smoothstep(.084,.627,distance(marcheur.xz,pied));
		passage*=1.-smoothstep(.049,1.31,abs(base-marcheur.y));
		vec2 biais=oscillation(vec3(pied.x,base,pied.y),.142,vent,TIME);
		biais+=passage*.247*(pied-marcheur.xz);
		biais*=avance*avance*densite;
		float appui=plat ? base : hauteur_balcon(jardin_haut(pied+local));
		VERTEX.xz=decalage+local+biais;
		VERTEX.y=clamp(appui,base-.216,base+.216)-origine.y+hauteur-.017-min(.26*hauteur,length(biais)*.293);
		monde=origine+VERTEX;
		vec2 n=tour*NORMAL.xz;
		NORMAL=normalize(vec3(n.x*.334,.955,n.y*.334));
		vec3 gamme=mix(vec3(.519,.747,.831),vec3(1.087,1.07,.671),energie);
		gamme*=frais?vec3(.813,.967,1.376):vec3(1.126,1.027,.743);
		teinte=COLOR.rgb*gamme*(.534+.701*avance)*(.753+.393*germe);
		if (variete>=3) teinte*=mix(vec3(1.19,1.47,.881),vec3(1.964,1.386,.781),soir);
		if (famille==3 && round(UV2.x)==47.) {
			vec3 petale=frais ? (au_sud?vec3(.771,.485,.891):vec3(.531,.799,.976)) :
				(au_sud?vec3(1.21,.647,.109):vec3(1.032,1.025,.742));
			if (plat) {
				if (variete==0) petale=mix(vec3(.813,.649,1.27),vec3(.931,1.16,.94),step(.44,germe));
				else if (variete==1) petale=vec3(.581,.743,1.274);
				else if (variete>=3) petale=mix(vec3(.864,.757,1.449),vec3(1.562,1.279,.636),step(.386,germe));
				else petale=mix(vec3(1.193,.759,.191),vec3(1.182,.329,.21),step(.63,germe));
			}
			teinte=COLOR.rgb*petale*(.948+.256*germe);
			eclat=.139;
		}
	}
}

void fragment() {
	NORMAL*=FRONT_FACING?1.:-1.;
	float nervure=1.-smoothstep(.0,.121,abs(UV.x-.5));
	ALBEDO=teinte*mix(vec3(1.),vec3(1.194,.953,.783),soir)*(.985+.187*nervure);
	EMISSION=teinte*eclat;
	BACKLIGHT=teinte*.331;
	ROUGHNESS=.929;
	FOG=aerien(length(monde-CAMERA_POSITION_WORLD),monde-CAMERA_POSITION_WORLD);
}

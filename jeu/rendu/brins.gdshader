shader_type spatial;
render_mode cull_disabled, specular_disabled;
uniform sampler2D masque : filter_linear, repeat_disable;
uniform sampler2D passage : filter_linear, repeat_disable;
uniform vec4 pas_joueur=vec4(0.);
uniform vec2 sillage=vec2(0.);
uniform sampler2D hauteurs : filter_nearest, repeat_disable;
uniform float pas=10.;
uniform float etendue=768.;
uniform float prairie=15.;
uniform float froment=6.5;
uniform float vent=1.;
uniform float soir=0.;
#include "res://rendu/champ.gdshaderinc"
varying vec3 ton;
varying float bord;
varying float nervure;
varying float enveloppe_grain;
varying float hauteur_fibre;

float hash(vec2 p) {
	vec3 z=fract(p.xyx*vec3(.1031,.103,.0973));
	z+=dot(z,z.yzx+33.33);
	return fract((z.x+z.y)*z.z);
}

uniform sampler2D terroir : filter_nearest, repeat_disable;
uniform float intervalle=.3125;
float triangle_sol(vec2 st, sampler2D terrain, float maille) {
	float n=float(textureSize(terrain,0).x);
	vec2 uv=st/maille+(n-1.)*.5;
	vec2 f=fract(uv);
	ivec2 a=ivec2(clamp(floor(uv),vec2(0.),vec2(n-2.)));
	float b = texelFetch(terrain,a+ivec2(1,0),0).r;
	float c = texelFetch(terrain,a+ivec2(0,1),0).r;
	if (f.x+f.y<1.) {
		float h = texelFetch(terrain,a,0).r;
		return h+(b-h)*f.x+(c-h)*f.y;
	}
	float h = texelFetch(terrain,a+ivec2(1,1),0).r;
	return h+(c-h)*(1.-f.x)+(b-h)*(1.-f.y);
}


float relief(vec2 st) {
	float demi=intervalle*float(textureSize(terroir,0).x-1)*.5;
	if(max(abs(st.x),abs(st.y))<demi) return triangle_sol(st,terroir,intervalle);
	return triangle_sol(st,hauteurs,pas);
}

void vertex(){
	vec2 origine=MODEL_MATRIX[3].xz;
	vec3 oeil=CAMERA_POSITION_WORLD;
	float x=hash(origine);
	float a=1.57079633*floor(3.999*x);
	mat2 tour=mat2(vec2(cos(a),sin(a)),vec2(-sin(a),cos(a)));
	vec2 xy=tour*UV;
	vec2 racine=origine+xy;
	float hauteur=VERTEX.y;
	bool epi=UV2.x>34.5;
	float rayon=epi?froment:prairie;
	float base=relief(racine);
	float distance_oeil=length(vec3(oeil.x-racine.x,oeil.y-base-1.56,oeil.z-racine.y));
	float enveloppe=1.-smoothstep(.68*rayon,rayon,distance_oeil);
	vec2 tc=racine/etendue+.5;
	vec4 code=textureLod(masque,tc,0.);
	if(max(abs(tc.x-.5),abs(tc.y-.5))>.496) code=vec4(0.);
	float filon=hash(racine);
	float s=.5+.225*sin(racine.x*1.968-racine.y*.832)+.19*sin(racine.x*.816+racine.y*1.13)+.085*sin(racine.x*5.13-racine.y*4.83);
	float jardin=(1.-smoothstep(.02,.74,code.r+filon*.128))*(1.-smoothstep(.0,.28,code.a))*(1.-smoothstep(.54,.91,code.b));
	// Quelques brins entre les deux traces de charrette. Le pavage et la terre
	// tassée au fond des ornières restent dégagés.
	if (!epi && code.r>.07 && code.g<.13 && max(abs(racine.x),abs(racine.y))<185.) {
		vec2 sillons=textureLod(passage,racine*(2./etendue)+.5,.0).rg;
		float mousse=smoothstep(.22,.91,sillons.x-sillons.y)*smoothstep(.306,.83,s+filon*.47);
		float liseron=(1.-smoothstep(.29,.7,code.r))*(1.-sillons.y);
		jardin=max(jardin,.41*max(mousse*(.269+.793*smoothstep(.25,.71,pousses(racine))),liseron)*(1.-smoothstep(.0,.13,code.g)));
	}
	nervure=UV2.y;
	enveloppe_grain=UV2.x>35.51?1.:0.;
	hauteur_fibre=hauteur;
	float densite=epi?smoothstep(.72,.91,code.a):jardin;
	float croissance=epi?.887+.137*s+.118*filon:.331+1.15*s+.273*filon;
	float intensite=densite*enveloppe;
	if (intensite<.023) {
		VERTEX=vec3(.0,-28.,.0);
		ton=vec3(0.);
		bord=0.;
	} else {
		float phase=dot(racine,vec2(.831,.42))-TIME*1.789;
		float vague=epi?houle(racine,TIME):.34+.29*sin(phase)+.29*sin(phase*.47+.81)+.083*sin(racine.y*5.14-TIME*3.21);
		float rafale=(1.+.27*sin(phase*1.81+filon))*(vague+sin(TIME*3.2+filon*6.28)*.093);
		float avance=clamp(hauteur*(epi?.972:4.43),0.,1.16);
		float plis=avance*avance*vent*rafale*(epi?.237:.092);
		vec2 local=tour*(VERTEX.xz-UV);
		vec2 ecart=racine-pas_joueur.xz;
		float d2=dot(ecart,ecart);
		vec2 courbe=vec2(1.,.397)*plis;
		if (pas_joueur.w>.0 && d2<1.78 && abs(base-pas_joueur.y)<1.07) {
			float recul=clamp(-dot(ecart,sillage)/(.031+dot(sillage,sillage)),.0,1.);
			vec2 appui=ecart+sillage*recul;
			float ecrase=(1.-smoothstep(.08,pas_joueur.w,length(appui)))*(1.-.768*recul);
			ecrase*=1.-smoothstep(.057,.98,abs(base-pas_joueur.y));
			vec2 penche=appui*inversesqrt(dot(appui,appui)+.0065);
			courbe+=penche*ecrase*avance*avance*(epi?.54:.117);
		}
		float longueur=max(.001,hauteur*croissance);
		float repli=longueur-sqrt(max(.075*longueur*longueur,longueur*longueur-dot(courbe,courbe)));
		VERTEX.xz=xy+local*min(1.,intensite*2.7)+courbe*intensite;
		VERTEX.y=base+(hauteur*croissance-repli)*intensite-.007;
		vec3 n=vec3(tour[0].x*NORMAL.x+tour[1].x*NORMAL.z,NORMAL.y,tour[0].y*NORMAL.x+tour[1].y*NORMAL.z);
		NORMAL=normalize(vec3(.0,1.,.0)+vec3(n.x,.0,n.z)*(epi?.891:.474));
		if (enveloppe_grain>.5) NORMAL=normalize(vec3(.0,1.,.0)+n*.912);
		float masse=.763+.179*sin(racine.y*.863+racine.x*.477)+.152*cos(racine.x*1.024-.35);
		vec3 teinte=mix(vec3(.512,.881,.791),vec3(1.121,1.141,.713),s);
		if (epi) {
			float occlusion=smoothstep(.351,1.06,hauteur);
			vec3 pigment=blond(pousses(racine),vague*vent)*COLOR.rgb;
			ton=pigment*mix(.222,.83,occlusion)*(.634+.557*filon);
			bord=avance*.589;
		} else {
			vec3 pigment=COLOR.rgb*teinte*saison(racine);
			ton=pigment*(.514+.624*avance)*(.873+.313*filon)*(.638+.556*masse);
			bord=avance;
		}
		ton*=mix(vec3(1.),vec3(1.21,.921,.76),soir);
	}
}

void fragment() {
	NORMAL*=FRONT_FACING?1.:-1.;
	float fibre=1.-abs(nervure*2.-1.);
	float filet=.861+.148*fibre+.202*smoothstep(.89,.99,fibre);
	float facteurs=1.-smoothstep(.062,.193,fwidth(nervure));
	vec3 couleur=ton*filet;
	if (enveloppe_grain>.5) {
		float fente=1.-smoothstep(.0,.113,abs(fibre-.89));
		float fils=sin(43.2*nervure+.376*sin(hauteur_fibre*741.));
		float strie=.983-.317*fente+.113*fils+.15*smoothstep(.86,.99,fibre);
		couleur*=mix(vec3(1.),vec3(strie,.963*strie,strie*.916),facteurs);
	}
	ALBEDO=couleur;
	ROUGHNESS=.937;
}

void light() {
	float l=.351+.729*max(dot(NORMAL,LIGHT),.0);
	float translucidite=pow(max(.0,dot(-LIGHT,VIEW)),3.);
	DIFFUSE_LIGHT+=LIGHT_COLOR*ATTENUATION*(l+translucidite*bord*.727)/PI;
}

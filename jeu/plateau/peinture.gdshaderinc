// Soleil en coordonnées du lot. Filtrer les comparaisons autour de la
// surface réceptrice évite d'étirer l'ombre du premier plan sur le fond.
#include "res://rendu/air.gdshaderinc"
uniform sampler2D irradiation : filter_nearest, repeat_disable;
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
uniform vec4 cadre;
uniform vec2 incidence;
varying vec3 position_locale;
varying flat float touche;

void vertex() {
	position_locale=VERTEX;
	touche=round(UV2.x);
}

float pan(float x,float a,float b,float l) {
	return smoothstep(a-l,a,x)*(1.-smoothstep(b,b+l,x));
}

float poussiere(vec2 uv) {return texture(bruit,uv).r;}

float soleil_local(vec3 p,vec3 n) {
	vec2 taille=vec2(textureSize(irradiation,0));
	vec2 texel=1./taille;
	vec3 q=p+.019*n;
	vec2 pos=(q.xz-q.y*incidence-cadre.xy)/cadre.zw-.5;
	float pente=abs(dot(vec3(incidence.x,1.,incidence.y),n));
	float biais=.01+.009/sqrt(.069+pente);
	float jour=0.;
	// Neuf lectures autour du point. Une variation de hauteur estimée
	// dans le plan du mur sépare l'aplomb d'une ombre de corniche.
	vec2 delta=min(vec2(3.2),max(vec2(-3.2),-n.xz/(pente+.005)));
	vec2 debut=floor(pos+.5);
	for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++){
		vec2 coin=debut+vec2(float(i),float(j));
		float plafond=textureLod(irradiation,(coin+.5)*texel,0.).r;
		float y=q.y+dot((coin-pos)*cadre.zw,delta);
		vec2 t=clamp(1.48-abs(coin-pos),0.,1.);
		jour+=t.x*t.y*smoothstep(-biais,biais, y+biais-plafond);
	}
	return min(1.,jour*.259);
}

vec3 pinceau(vec3 mat,vec3 p,vec3 n,vec2 uv) {
	vec2 plan=p.xy+n.xz*vec2(.058,.034)+p.z*vec2(.397,.754);
	float flaque=poussiere(plan*.104);
	float grain=poussiere(plan*.936+flaque*.115);
	float veine=poussiere(plan*3.1+grain*.092);
	mat*=.779+.213*flaque+.132*grain+.097*veine;
	if(touche==2.) {
		vec2 bois=p.xy+vec2(.731,.261)*p.z;
		float coeur=poussiere(bois*vec2(.122,.012));
		float fibres=poussiere(bois*vec2(1.66,.067)+coeur*vec2(.065,.07));
		float fil=poussiere(bois*vec2(6.78,.249)+fibres*.021);
		mat*=.733+.184*coeur+.292*fibres+.11*fil;
	} else if(touche==21.) {
		float replis=.548+.22*sin(uv.x*7.62+flaque*1.53)+.168*cos(uv.x*9.3-uv.y*4.93);
		float trame=poussiere(uv*vec2(17.,8.));
		mat*=.791+.079*replis+.054*trame;
	} else if(touche==20. || touche==4.){
		float chaux=poussiere(plan*.392+vec2(.008*veine,.02*grain));
		mat*=.831+.176*chaux+.148*grain;
		mat=mix(mat,mat*vec3(1.097,1.055,.962),smoothstep(.427,.872,grain));
	}
	return mat;
}

vec3 distance_rue(vec3 c,vec3 point,vec3 oeil) {
	vec4 air=air_du_plateau(point,oeil);
	return mix(c,air.rgb,air.a);
}

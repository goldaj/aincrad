shader_type spatial;
// Profil vu d'en dessous, à contre-jour sur l'ouverture du ciel.
render_mode cull_back, unshaded, shadows_disabled, fog_disabled, depth_draw_never;
#include "brume_voute.gdshaderinc"
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
uniform float soir;
uniform vec3 soleil;
uniform float limite=750.;
uniform float plein_detail=0.;
varying vec3 monde;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

float filet(float d,float demi) {
	float passage=max(.001,fwidth(d));
	float largeur=max(demi,.63*passage);
	return (1.-smoothstep(largeur-.5*passage,largeur+.5*passage,abs(d)))*(demi/largeur);
}

void fragment() {
	if (CAMERA_POSITION_WORLD.y>103.75) discard;
	vec3 axe=monde-CAMERA_POSITION_WORLD;
	vec3 vue=normalize(axe);
	float r=length(monde.xz-vec2(2834.,-218.));
	float rayon=length(axe.xz);
	float detail=plein_detail>.0 ? 1.-smoothstep(.0,76.,rayon-plein_detail) : .0;
	float fuite=1.-exp(-length(axe)*.00164);
	vec2 face=vec2(UV.x*46.,UV.y*2.);
	float grain=texture(bruit,face*.018).r*.612+texture(bruit,face*.139).r*.388;
	float retour=abs(fract(UV.x)-.5);
	float console=1.-smoothstep(.088,.171,retour);
	float joint=filet(fract(UV.x*5.)-.5,.012);
	float gorge=filet(UV.y-3.95,.36)+filet(UV.y-6.2,.115)+filet(UV.y-9.,.083);
	float fil=filet(UV.y-2.57,.14)+filet(UV.y-8.51,.118)+filet(UV.y-10.,.082);
	float arete=filet(retour-.076,.006)*(1.-smoothstep(2.4,3.8,abs(UV.y-5.62)));
	float clou=length(vec2(retour*8.,UV.y-5.49));
	float anneau=filet(clou-.35,.05)+.87*(1.-smoothstep(.089,.176,clou));
	float lumiere=clamp(dot(normalize(monde.xz-vec2(2834.,-218.)),soleil.xz),0.,1.);
	float courbe=smoothstep(5.83,6.42,UV.y)*(1.-smoothstep(7.85,8.52,UV.y));
	float aplomb=smoothstep(9.2,11.58,UV.y);
	float face_claire=clamp(.416+.53*(grain-.5)+.46*courbe+.14*console-.24*joint-.51*gorge,.0,1.);
	vec3 ombre=mix(vec3(.061,.053,.132),vec3(.069,.048,.126),soir);
	vec3 haut=mix(vec3(.285,.327,.520),vec3(.384,.132,.273),soir);
	vec3 pierre=mix(ombre,haut,face_claire);
	float relief=clamp(fil+arete+anneau,.0,1.);
	vec3 bronze=mix(vec3(.48,.367,.207),vec3(.6,.254,.123),soir);
	pierre=mix(pierre,bronze*(.674+.84*grain),relief);
	pierre+=(.087*courbe+.27*aplomb)*lumiere*mix(vec3(1.,.823,.614),vec3(1.,.39,.18),soir);
	vec3 voile=mix(vec3(.499,.544,.779),vec3(.744,.342,.443),soir);
	ALBEDO=mix(pierre,voile,smoothstep(.082,.596,fuite)*(.979-.46*detail));
	ALPHA=brume_sous_face(rayon,fuite,detail,vue.y,CAMERA_POSITION_WORLD.y,0.,r,limite);
}

#include "res://rendu/air.gdshaderinc"
#include "res://rendu/vent.gdshaderinc"
uniform float vent=1.0;
uniform float plein_detail=0.;
// Le choix de géométrie est fait par pied, avec la même valeur dans les
// deux yeux et dans les cascades d'ombres. Les lots voisins sont anticipés.
uniform vec2 relais=vec2(-1.,68.);
varying flat float espece;
varying flat float hasard;
varying float croissance;
varying vec3 monde;
varying vec3 rameau;

float choix_flore(vec2 pos) {
	vec3 v=fract(pos.xyx*vec3(.1031,.103,.0973));
	v+=dot(v,v.yzx+33.33);
	return fract((v.x+v.y)*v.z);
}

float distance_flore(vec3 oeil,vec3 pied,float r,float hauteur) {
	vec3 e=oeil-pied;
	e.y-=clamp(e.y,0.,hauteur);
	return max(.0,length(e)-r);
}

vec3 courbure_flore(vec3 p,float h,float taille,float germe) {
	// Même inflexion pour tous les rameaux, leurs attaches et leurs fruits.
	float t=clamp(h/max(.1,taille),.0,1.3);
	float phase=6.28*germe;
	vec2 penche=vec2(sin(phase),cos(phase));
	vec2 poids=penche*(taille*t*t*.053);
	poids+=penche.yx*(.027*taille*t*sin(t*8.+phase));
	poids+=oscillation(p,t*(.032*taille+.05),vent,TIME);
	return vec3(poids.x,0.,poids.y);
}

vec3 dominante_flore(float germe) {
	return mix(vec3(.763,.918,1.113),vec3(1.184,1.089,.789),germe);
}

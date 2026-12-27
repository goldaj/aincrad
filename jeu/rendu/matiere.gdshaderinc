// Ordre des couches dans matieres.gd. Albedo sRGB, normal OpenGL, ARM et hauteur linéaires.
uniform sampler2DArray pigments : source_color, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2DArray normales : hint_normal, filter_linear_mipmap_anisotropic, repeat_enable;
uniform sampler2DArray reponse : filter_linear_mipmap, repeat_enable;
uniform sampler2DArray epaisseur : filter_linear_mipmap, repeat_enable;
uniform int qualite = 2;

struct Surface {
	vec3 albedo;
	vec2 pente;
	float rugosite;
	float cavite;
};

vec2 creuser(float source, vec2 st, vec2 dx, vec2 dy, vec2 pente, float echelle) {
	// Décalage limité même sous incidence rasante. Les dérivées sont celles du plan initial.
	vec2 rayon = pente*echelle;
	float h = textureGrad(epaisseur,vec3(st,source),dx,dy).r;
	vec2 point = st + rayon*(h-.52);
	if (qualite>2) {
		float h2 = textureGrad(epaisseur,vec3(point,source),dx,dy).r;
		point += rayon*(h2-h)*.68;
	}
	return point;
}

Surface scan(float source, vec2 st, vec2 dx, vec2 dy) {
	vec3 q = vec3(st,source);
	Surface resultat;
	resultat.albedo = textureGrad(pigments,q,dx,dy).rgb;
	resultat.pente = textureGrad(normales,q,dx,dy).xy*2.-1.;
	vec3 arm = textureGrad(reponse,q,dx,dy).rgb;
	resultat.cavite = source == 10. ? .83 : arm.r;
	resultat.rugosite = arm.g;
	return resultat;
}

Surface transition(Surface a,Surface b,float part) {
	Surface s;
	s.albedo = mix(a.albedo,b.albedo,part);
	s.pente = mix(a.pente,b.pente,part);
	s.cavite = mix(a.cavite,b.cavite,part);
	s.rugosite = mix(a.rugosite,b.rugosite,part);
	return s;
}

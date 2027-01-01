shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/air.gdshaderinc"

// Le damier est continu en mètres. Même pas si l'on découpe le sol en lots.
varying vec3 monde;
varying vec2 carre;
varying flat float parement;
varying flat vec3 axe;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz;
	carre = monde.xz - vec2(2200., -2420.);
	parement = UV2.x;
	axe = NORMAL;
}

// Une rainure garde son énergie en devenant plus fine qu'un pixel. Mesurer
// la largeur de la projection avant de replier les coordonnées du pavé.
float rainure(vec2 p, vec2 empreinte, float largeur) {
	vec2 w = max(empreinte, vec2(.0001));
	vec2 d = abs(fract(p + .5) - .5);
	vec2 a = max(vec2(.0), min(d + .5 * w, vec2(largeur * .5))
			- max(d - .5 * w, vec2(-largeur * .5))) / w;
	a = mix(a, vec2(largeur), smoothstep(vec2(.35), vec2(.9), w));
	return a.x + a.y - a.x * a.y;
}

float trait(vec2 p, vec2 a, vec2 b) {
	vec2 t = b - a;
	return length(p - a - t * clamp(dot(p - a, t) / dot(t, t), .0, 1.));
}

float ovale(vec2 p, vec2 c, vec2 r) {
	return abs(length((p - c) / r) - 1.) * min(r.x, r.y);
}

// Chiffres de l'atelier des graveurs, tracés de haut en bas dans la dalle.
float chiffre(vec2 p, int n) {
	if (n == 1) {
		return min(trait(p, vec2(-.121, -.191), vec2(.025, -.286)),
				min(trait(p, vec2(.025, -.286), vec2(.025, .276)),
				trait(p, vec2(-.113, .276), vec2(.154, .276))));
	}
	if (n == 2) {
		float haut = max(ovale(p, vec2(.0, -.12), vec2(.183, .162)), p.y + .111);
		float biais = trait(p, vec2(.182, -.116), vec2(-.187, .27));
		return min(haut, min(biais, trait(p, vec2(-.187, .27), vec2(.19, .27))));
	}
	if (n == 3) {
		float a = max(ovale(p, vec2(-.024, -.14), vec2(.18, .141)), -.118 - p.x);
		float b = max(ovale(p, vec2(-.033, .144), vec2(.202, .144)), -.145 - p.x);
		return min(a, b);
	}
	if (n == 4) {
		float m = trait(p, vec2(.099, -.286), vec2(.099, .276));
		float k = trait(p, vec2(.099, -.286), vec2(-.202, .107));
		return min(m, min(k, trait(p, vec2(-.202, .107), vec2(.2, .107))));
	}
	if (n == 5) {
		float m = trait(p, vec2(.163, -.27), vec2(-.149, -.27));
		float k = trait(p, vec2(-.149, -.27), vec2(-.16, -.043));
		float a = max(ovale(p, vec2(-.022, .107), vec2(.196, .178)),
				min(-p.x - .148, p.y - .012));
		return min(a, min(m, k));
	}
	if (n == 6 || n == 9) {
		vec2 q = n == 6 ? p : -p;
		float anneau = ovale(q, vec2(.0, .117), vec2(.177, .168));
		float courbe = max(ovale(q, vec2(.122, .068), vec2(.3, .353)),
				max(q.y - .114, q.x - .12));
		return min(anneau, courbe);
	}
	if (n == 7) {
		return min(trait(p, vec2(-.193, -.265), vec2(.188, -.265)),
				trait(p, vec2(.188, -.265), vec2(-.095, .281)));
	}
	return min(ovale(p, vec2(.0, .131), vec2(.177, .156)),
			ovale(p, vec2(.0, -.147), vec2(.15, .137)));
}

float veinure(vec2 p) {
	vec3 q = fract(vec3(p.x, p.y, p.y) * vec3(.1031, .0973, .1099));
	q += dot(q, q.yzx + 33.33);
	return fract((q.x + q.y) * q.z);
}

void fragment() {
	bool mur = parement > 19.;
	vec2 trame = abs(axe.x) > .5 ? vec2(carre.y, monde.y - 15.) : vec2(carre.x, monde.y - 15.);
	vec2 dalle = mur ? (trame + vec2(60.)) * 5. : (carre + vec2(24.3)) * 5.;
	vec2 dx = dFdx(dalle);
	vec2 dy = dFdy(dalle);
	vec2 empreinte = sqrt(dx * dx + dy * dy);
	float px = max(.001, max(empreinte.x, empreinte.y));
	vec2 q = fract(dalle) - .5;
	ivec2 i = clamp(ivec2(floor(dalle)), ivec2(0), ivec2(242));
	ivec2 g = i / 9;
	ivec2 k = i - 9 * g;
	int rang = g.y * 27 + g.x;
	float joint = rainure(dalle, empreinte, .019);
	float filet = rainure(dalle / 9., empreinte / 9., .0148);
	float pres = 1. - smoothstep(.081, .45, px);
	float mat = veinure(vec2(i));
	float ton = mix(.5, mat, pres);
	float quartier = veinure(vec2(g));
	float poussiere = (veinure(floor(carre * 139.)) - .5) * (1. - smoothstep(.012, .038, px));
	float veine = sin(carre.x * 2.82 + sin(carre.y * 4.1 + 1.61 * quartier) + carre.y * 3.63);
	vec3 pierre = mix(vec3(.218, .24, .285), vec3(.448, .476, .504), .232 + .53 * ton);
	pierre *= .886 + .218 * quartier + poussiere * .205 + veine * .029;
	pierre = mix(pierre, vec3(.084, .088, .102), joint * .864);
	pierre = mix(pierre, vec3(.066, .078, .11), filet);
	float cuivre = rainure(dalle / 9., empreinte / 9., .0025);
	pierre = mix(pierre, vec3(.58, .34, .124), cuivre);

	// Les deux translations circulaires donnent une permutation des 81 cases.
	// 20 chiffres, et un 21e sur un groupe sur quatre après retrait du centre.
	int ordre = rang - (rang > 364 ? 1 : 0);
	int a = (k.x + (k.y + 1) * (k.y + g.x + 2) + g.y) % 9;
	int b = (k.y + (a + 2) * (a + g.y + 1) + g.x) % 9;
	int compte = 20 + (ordre % 4 == 0 ? 1 : 0);
	float email = .0;
	float taille = .0;
	if (!mur && px < .22 && rang != 364 && 9 * a + b < compte) {
		// Décaler la séquence des neuf grands carrés évite de relire
		// les mêmes indices sur le groupe situé 16,20 m plus loin.
		int n = 1 + (k.x + k.y * 3 + k.y / 3 + g.x * 7 + g.y * 5 + g.x / 9 + (g.y / 9) * 3) % 9;
		float rayon = chiffre(q, n);
		taille = (1. - smoothstep(.037 - px * .5, .037 + px * .5, rayon))
				* (1. - smoothstep(.065, .22, px));
		email = (1. - smoothstep(.014 - px * .5, .014 + px * .5, rayon))
				* (1. - smoothstep(.028, .12, px));
		pierre = mix(pierre, vec3(.026, .046, .069), taille);
		pierre = mix(pierre, vec3(.45, .249, .082), email * .81);
	}
	vec2 pente = sign(q) * smoothstep(vec2(.455), vec2(.495), abs(q)) * pres;
	vec3 normal = normalize(vec3(.26 * pente.x, 1., .26 * pente.y));
	NORMAL = normalize(mat3(VIEW_MATRIX) * normal);
	ALBEDO = pierre;
	METALLIC = clamp(.051 + .5 * cuivre + .27 * email, .0, 1.);
	SPECULAR = .54;
	ROUGHNESS = clamp(.39 - ton * .136 + joint * .43 + filet * .327 + taille * .29, .2, .93);
	if (mur) {
		float matiere = veinure(floor(dalle));
		vec3 pierre_mur = COLOR.rgb * (1. + (.141 * matiere - .067) * pres + veine * .017);
		ALBEDO = pierre_mur * (1. - .482 * joint + .059 * poussiere);
		METALLIC = .015;
		ROUGHNESS = .572 + .214 * joint;
		vec3 arrete = abs(axe.x) > .5 ? vec3(.0, pente.y, pente.x) : vec3(pente.x, pente.y, .0);
		NORMAL = normalize(mat3(VIEW_MATRIX) * (axe + .164 * arrete));
	}
	FOG = air_du_plateau(monde, CAMERA_POSITION_WORLD);
}

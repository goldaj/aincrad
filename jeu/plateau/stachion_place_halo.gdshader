shader_type spatial;
render_mode blend_add, depth_draw_never, cull_disabled, unshaded, shadows_disabled;
#include "res://rendu/air.gdshaderinc"

// Le verre est une double peau facettée. Seule sa lumière est mobile.
// La couche la plus claire reste aux bords quand on traverse le portail.
varying vec3 monde;
varying vec3 position_locale;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz;
	position_locale = monde - vec3(2200., 15., -2420.);
}

void fragment() {
	vec3 p = position_locale;
	float angle = atan(p.z * 2.71, p.x + .00001);
	float bord = 1. - abs(dot(VIEW, NORMAL));
	float montant = .5 + .5 * cos(angle * 16. + sin(p.y * 1.868 - TIME * .9));
	float fil = pow(montant, 9.);
	float anneau = fract(p.y * .474 - TIME * .257 + .061 * sin(angle * 4.));
	float front = smoothstep(.747, 1., anneau) * (1. - smoothstep(.926, 1., anneau));
	float force = smoothstep(.037, .284, p.y) * (1. - smoothstep(4.12, 4.92, p.y));
	float sol = 1. - smoothstep(.0, .56, p.y);
	float energie = .043 + .309 * fil + .45 * front + .514 * bord * bord + .691 * sol;
	float hors_vue = 1. - smoothstep(38., 143., length(VERTEX));
	float proximite = smoothstep(.08, .74, length(VERTEX));
	vec3 feu = mix(vec3(.03, .268, 1.), vec3(.09, .83, 1.), front * .55 + fil * .397);
	ALBEDO = feu * (1.147 + .417 * soir);
	ALPHA = clamp(energie * force * hors_vue * proximite, .0, .95);
}

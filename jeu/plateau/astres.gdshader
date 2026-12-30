shader_type spatial;
render_mode unshaded, fog_disabled, cull_disabled, depth_draw_never, blend_add;
#include "res://rendu/air.gdshaderinc"

// Ornements des prés suspendus du 001. Même base de visée pour les deux yeux.
uniform bool halo = false;
uniform bool croissant = false;
varying vec3 monde;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz;
	if (halo) {
		vec3 centre = MODEL_MATRIX[3].xyz;
		mat3 axes = mat3(MAIN_CAM_INV_VIEW_MATRIX);
		monde = centre + axes[0] * VERTEX.x + axes[1] * VERTEX.y;
		VERTEX = (inverse(MODEL_MATRIX) * vec4(monde, 1.)).xyz;
	}
}

void fragment() {
	vec4 air = air_du_plateau(monde, CAMERA_POSITION_WORLD);
	float visible = 1. - smoothstep(.535, .973, air.a);
	vec3 lumiere = mix(vec3(.94, 1.06, .939), vec3(1.196, .49, .067), soir);
	float force = 1.;
	if (halo) {
		vec2 uv = UV * 2. - 1.;
		float r = length(uv);
		force = (1. - smoothstep(.07, 1., r)) * (.066 + 2.18 * exp(-3.51 * r));
		force += .029 * exp(-91. * abs(uv.y)) * (1. - smoothstep(.14, .831, abs(uv.x)));
		force *= (.32 + .961 * soir) * (croissant ? .238 : 1.214);
	} else {
		float coeur = abs(dot(NORMAL, VIEW));
		lumiere = mix(lumiere, vec3(1., .861, .392), coeur * .719);
		force = (croissant ? 1.091 : 1.477) + .972 * coeur;
	}
	ALBEDO = lumiere * max(1., force);
	ALPHA = min(1., force) * visible;
}

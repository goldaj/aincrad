shader_type spatial;
render_mode cull_disabled, specular_disabled, depth_draw_opaque;

uniform sampler2D feuillage : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D botanique : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float vent = 1.0;
uniform float soir = 0.0;
varying flat float espece;
varying float modulation;
varying vec3 position_monde;

void vertex() {
	vec3 racine = MODEL_MATRIX[3].xyz;
	espece = round(UV2.x);
	modulation = fract(sin(dot(racine.xz, vec2(32.637, 14.13)))*1322.559);
	vec3 centre = (MODEL_MATRIX * vec4(VERTEX,1.)).xyz;
	float rafale = .46+.54*smoothstep(-.8,1.,sin(TIME*1.08+centre.x*.321+centre.z*.123));
	float force = (0.26 + 0.42*sin(TIME*1.73+centre.x*0.51+centre.z*0.38)
		+ 0.29*sin(TIME*2.71+centre.y*2.1+centre.z*0.42))*rafale;
	float poids = UV2.y;
	if (poids > 0.6) {
		poids *= 0.054;
	}
	VERTEX.xz += vec2(1.0, 0.38) * force * poids * vent;
	position_monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec2 coin = (espece == 11.0) ? vec2(0.0) : (espece == 12.0) ? vec2(0.5,0.0)
		: (espece == 14.0) ? vec2(0.5) : vec2(0.0,0.5);
	vec4 feuille;
	if (espece >= 16.) {
		coin = vec2(mod(espece,2.),step(17.5,espece))*.5;
		feuille = texture(botanique,coin+.003+UV*.494);
		feuille.a *= smoothstep(.0,.017,min(min(UV.x,1.-UV.x),min(UV.y,1.-UV.y)));
	} else {
		feuille = texture(feuillage, coin + 0.004 + UV*0.492);
	}
	vec3 couleur = feuille.rgb * COLOR.rgb;
	float v = 1.0 - smoothstep(0.13, 0.91, UV.y);
	if (espece == 13.0) {
		couleur = mix(vec3(0.064,0.234,0.026), vec3(0.357,0.711,0.078), v*0.64+modulation*0.36);
		couleur *= 0.76+feuille.g*0.48;
	} else if (espece == 15.0) {
		couleur = mix(vec3(0.43,0.178,0.025), vec3(1.0,0.767,0.192), v);
	} else if (espece < 13.0) {
		couleur = mix(couleur, feuille.rgb, 0.39) * (0.88 + 0.31*modulation);
	}
	if (espece == 16. || espece == 17.) {
		couleur *= vec3(.8,.87,.96)*mix(.77,1.02,modulation);
	}
	if (espece >= 13.0) {
		couleur *= mix(vec3(1.),vec3(1.52,1.146,.85),soir);
	} else {
		float poches = sin(position_monde.x*3.1+position_monde.z*2.7+position_monde.y*4.8);
		couleur *= .94+.12*poches;
	}
	ALBEDO = couleur * (0.625 + v*0.536);
	ALPHA = feuille.a;
	ALPHA_SCISSOR_THRESHOLD = espece >= 16. ? .277 : .39;
	vec3 haut = mat3(VIEW_MATRIX)*vec3(0.0,1.0,0.0);
	NORMAL = normalize(haut + 0.34*NORMAL*(FRONT_FACING ? 1.0 : -1.0));
	ROUGHNESS = 1.0;
}

void light() {
	float diffus = 0.56 + 0.48*max(dot(NORMAL, LIGHT),0.0);
	DIFFUSE_LIGHT += LIGHT_COLOR * (diffus*ATTENUATION/PI);
}

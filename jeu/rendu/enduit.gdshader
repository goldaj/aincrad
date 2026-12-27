shader_type spatial;
render_mode cull_disabled, specular_disabled;

uniform sampler2D architecture : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D prairie : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float soir = 0.0;
varying vec3 monde;
varying flat float touche;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	touche = round(UV2.x);
}

vec3 teinte(sampler2D atlas, vec2 p, vec2 dec, vec2 dx, vec2 dy) {
	return textureGrad(atlas, dec + vec2(0.006) + fract(p)*0.488, dx*0.488, dy*0.488).rgb;
}

void fragment() {
	vec3 base = COLOR.rgb;
	vec2 dx = dFdx(UV);
	vec2 dy = dFdy(UV);
	float grain;
	NORMAL = normalize(NORMAL) * (FRONT_FACING ? 1.0 : -1.0);
	if (touche == 1.0 || touche == 8.0) {
		vec3 tuile = teinte(architecture, UV, vec2(0.0), dx, dy);
		if (touche == 1.0) {
			base *= tuile * vec3(1.05, 1.35, 1.38);
		} else {
			base *= 0.22 + 1.68*dot(tuile, vec3(0.51, 0.34, 0.15));
		}
	} else if (touche == 2.0) {
		vec3 chene = teinte(architecture, UV, vec2(0.5, 0.0), dx, dy);
		grain = dot(chene, vec3(0.5, 0.4, 0.1));
		base *= 0.29 + 2.1*grain;
	} else if (touche == 3.0) {
		vec3 mur = teinte(architecture, UV, vec2(0.0, 0.5), dx, dy);
		base *= 0.43 + 0.61*mur;
	} else if (touche == 4.0) {
		vec3 mur = teinte(architecture, UV, vec2(0.5, 0.5), dx, dy);
		base *= vec3(0.10, 0.12, 0.15) + mur*vec3(1.11, 1.32, 1.49);
	} else if (touche == 5.0) {
		vec3 ecorce = teinte(prairie, UV, vec2(0.5), dx, dy);
		base *= vec3(0.046, 0.025, 0.019) + ecorce*vec3(1.06, 1.32, 1.66);
	} else if (touche == 6.0) {
		vec3 rayon = mat3(INV_VIEW_MATRIX) * reflect(-VIEW, NORMAL);
		float liseret = smoothstep(0.48, 0.5, fract(rayon.y*1.72 + rayon.x*0.39));
		base = mix(base * 0.46, vec3(0.37, 0.67, 0.76), clamp(0.21 + rayon.y*0.57, 0.0, 1.0));
		base = mix(base + 0.023*liseret, vec3(1.0,0.49,0.12), soir*0.78);
		EMISSION = base*(0.24+soir*0.79);
	} else if (touche == 7.0) {
		EMISSION = base * (1.13 + soir*1.55);
	} else if (touche == 9.0 || touche == 10.0) {
		vec3 r = mat3(INV_VIEW_MATRIX) * reflect(-VIEW, NORMAL);
		base += smoothstep(0.8, 0.96, r.y)*vec3(0.48,0.31,0.17);
	}
	float pied = mix(0.66, 1.0, smoothstep(2.07, 2.72, monde.y));
	ALBEDO = base * pied;
	ROUGHNESS = 0.95;
}

void light() {
	float nl = dot(NORMAL, LIGHT);
	float diffus = 0.13 + 0.49*smoothstep(-0.15, 0.16, nl) + 0.38*max(nl, 0.0);
	DIFFUSE_LIGHT += LIGHT_COLOR * (diffus * ATTENUATION / PI);
}

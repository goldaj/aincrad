shader_type spatial;
render_mode diffuse_lambert, specular_disabled;

uniform sampler2D prairie : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D masque : filter_linear_mipmap, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform float etendue = 768.0;
uniform float soir = 0.0;
uniform float vent = 1.0;
varying vec3 monde;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

vec3 pinceau(vec2 p, vec2 dec) {
	vec2 f = 1.0 - abs(fract(p*0.5)*2.0-1.0);
	return textureGrad(prairie, dec+0.006+f*0.488, dFdx(p)*0.488, dFdy(p)*0.488).rgb;
}

void fragment() {
	vec2 pos = monde.xz;
	vec2 variations = vec2(texture(bruit, pos*0.022).r, texture(bruit, pos*0.062+0.35).r)-0.5;
	vec2 tc = (pos+variations*0.8)/etendue+0.5;
	vec4 code = texture(masque, tc);
	code *= 1.0-smoothstep(0.492,0.499,max(abs(tc.x-0.5),abs(tc.y-0.5)));
	float maille = texture(bruit, pos*0.0039-vec2(TIME*0.0013,TIME*0.00034)*vent).r;
	vec2 uv = pos * 0.195 + variations*0.12;
	vec3 herbe = pinceau(uv,vec2(0.0));
	herbe = mix(herbe, pinceau(pos.yx*0.082, vec2(0.0)), 0.29);
	herbe *= mix(vec3(0.36,0.66,0.85),vec3(1.29,1.27,0.75),smoothstep(0.15,0.82,maille+variations.x*0.49));
	herbe *= 1.0+variations.y*0.53;
	herbe *= mix(vec3(1.),vec3(1.37,.975,.78),soir);
	vec3 terre = pinceau(pos*0.217+variations*0.061, vec2(0.5,0.0));
	vec3 pierre = pinceau(pos*0.242,vec2(0.0,0.5));
	vec3 chemin = mix(terre*vec3(1.03,1.01,0.94), pierre*vec3(1.25,1.15,1.03), smoothstep(0.05,0.94,code.g+variations.y*0.45));
	float transition = smoothstep(0.052,0.76,code.r+variations.y*0.124);
	vec3 couleur = mix(herbe, chemin, transition);
	float lignes = 0.76+0.212*cos((pos.x*0.99755+pos.y*0.06994)*5.984-1.78);
	vec3 potager = mix(herbe*0.71,terre*0.48,lignes);
	vec3 champ = mix(potager, terre*vec3(1.18,1.07,0.53),smoothstep(0.58,0.87,code.a));
	couleur = mix(couleur,champ,smoothstep(0.02,0.41,code.a));
	float soleil = smoothstep(.226,.587,maille+.074*variations.x);
	couleur *= mix(vec3(.595,.718,.858),vec3(1.14,1.087,1.021),soleil);
	couleur *= mix(vec3(1.0),vec3(0.343,0.434,0.541),code.b);
	ALBEDO = couleur;
	ROUGHNESS = 1.0;
}

shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;

#include "res://rendu/vent.gdshaderinc"
uniform sampler2D diffuse : source_color, filter_linear_mipmap_anisotropic;
uniform sampler2D normales : hint_normal, filter_linear_mipmap_anisotropic;
uniform sampler2D arm : filter_linear_mipmap;
uniform sampler2D contour : filter_linear_mipmap, hint_default_white;
uniform bool pervenche=false;
uniform float vent=1.;
uniform float soir=0.;
uniform float joint=6.85;
varying vec3 monde;
varying float croissance;
varying flat float variation;

void vertex() {
	vec3 base=MODEL_MATRIX[3].xyz;
	VERTEX*=relais_sol(length(base-CAMERA_POSITION_WORLD),-joint);
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	float h=max(0.,monde.y-base.y);
	variation=fract(dot(fract(base.xz*vec2(.157,.531)),vec2(13.71,7.53)));
	croissance=clamp(h*3.74,.0,1.);
	float vague=.41+.213*sin(TIME*1.63-.471*base.x-.392*base.z)
		+.273*sin(TIME*2.48-.619*base.x-.264*base.z+variation);
	vec2 envoi=vec2(1.,.352)*vague*croissance*h*vent*.258;
	monde.xz+=envoi;
	VERTEX+=inverse(mat3(MODEL_MATRIX))*vec3(envoi.x,0.,envoi.y);
}

void fragment() {
	vec3 teinte = texture(diffuse,UV).rgb;
	vec3 classe=texture(arm,UV).rgb;
	float ao=classe.r*.547+.453;
	ALPHA=texture(contour,UV).r;
	ALPHA_SCISSOR_THRESHOLD=.361;
	NORMAL_MAP=texture(normales,UV).rgb;
	if (!FRONT_FACING) {
		NORMAL=-NORMAL;
	}
	teinte*=mix(vec3(.823,1.673,.864),vec3(1.752,1.789,1.046),variation);
	teinte*=.477+.651*croissance;
	BACKLIGHT=teinte*vec3(.571,.588,.482);
	NORMAL_MAP_DEPTH=.713;
	if (pervenche) {
		// De loin, le relief des petites feuilles jetait des points noirs
		// au ras de la route. Garder leur contre-jour jusqu'au dernier relais.
		float loin=smoothstep(5.7,12.5,length(CAMERA_POSITION_WORLD-monde));
		NORMAL_MAP_DEPTH=.713*(1.-.85*loin);
		EMISSION=vec3(.009,.026,.008)*loin*(1.-.665*soir);
	}
	vec3 haut=mat3(VIEW_MATRIX)*vec3(0.,1.,0.);
	NORMAL=normalize(.728*NORMAL+haut*.527);
	ALBEDO=teinte*ao*mix(vec3(1.),vec3(1.124,.935,.857),soir);
	ROUGHNESS=.474+.516*classe.g;
	AO=ao;
	SPECULAR=.321;
}

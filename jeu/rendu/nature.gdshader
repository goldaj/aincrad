shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;

uniform sampler2D diffuse : source_color, filter_linear_mipmap_anisotropic;
uniform sampler2D normales : hint_normal, filter_linear_mipmap_anisotropic;
uniform sampler2D arm : filter_linear_mipmap;
uniform sampler2D contour : filter_linear_mipmap, hint_default_white;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform int famille;
uniform float vent=1.;
uniform float soir=0.;
varying vec3 monde;
varying float croissance;
varying flat float variation;

void vertex() {
	vec3 base=MODEL_MATRIX[3].xyz;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	float h=max(0.,monde.y-base.y);
	variation=fract(dot(fract(base.xz*vec2(.157,.531)),vec2(13.71,7.53)));
	croissance=clamp(h*(famille==0?1.87:3.74),.0,1.);
	if (famille!=0) {
		float vague=.41+.213*sin(TIME*1.63-.471*base.x-.392*base.z)
			+.273*sin(TIME*2.48-.619*base.x-.264*base.z+variation);
		vec2 envoi=vec2(1.,.352)*vague*croissance*h*vent*.258;
		monde.xz+=envoi;
		VERTEX+=inverse(mat3(MODEL_MATRIX))*vec3(envoi.x,0.,envoi.y);
	}
}

void fragment() {
	vec3 teinte = texture(diffuse,UV).rgb;
	vec3 classe=texture(arm,UV).rgb;
	float ao=classe.r*.547+.453;
	ALPHA=texture(contour,UV).r;
	ALPHA_SCISSOR_THRESHOLD=.361;
	NORMAL_MAP=texture(normales,UV).rgb;
	NORMAL_MAP_DEPTH=.936;
	if (!FRONT_FACING) {
		NORMAL=-NORMAL;
	}
	if (famille==0) {
		vec3 haut=mat3(VIEW_MATRIX)*vec3(0.,1.,0.);
		float dessus=max(0.,dot(haut,NORMAL));
		vec2 uv=monde.xz+monde.y*vec2(.37,.69);
		float lichen=texture(bruit,uv*.661).r+.284*texture(bruit,uv*2.64).r;
		float mousse=smoothstep(.821,1.176,lichen+dessus*.409+variation*.124);
		vec3 pierre=teinte*mix(vec3(1.43,1.193,1.03),vec3(.967,1.16,1.374),variation);
		vec3 sphaigne=(.045+dot(teinte,vec3(.25,.65,.1)))*vec3(.796,1.831,.226);
		teinte=mix(pierre,sphaigne,mousse*.832);
		teinte*=.572+.512*smoothstep(.0,.56,croissance+.342*(lichen-.5));
	} else {
		teinte*=mix(vec3(.823,1.673,.864),vec3(1.752,1.789,1.046),variation);
		teinte*=.477+.651*croissance;
		BACKLIGHT=teinte*vec3(.571,.588,.482);
		NORMAL_MAP_DEPTH=.713;
		vec3 haut=mat3(VIEW_MATRIX)*vec3(0.,1.,0.);
		NORMAL=normalize(.728*NORMAL+haut*.527);
	}
	ALBEDO=teinte*ao*mix(vec3(1.),vec3(1.124,.935,.857),soir);
	ROUGHNESS=.474+.516*classe.g;
	AO=ao;
	SPECULAR=.321;
}

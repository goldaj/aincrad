shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D feuillage : source_color, filter_linear_mipmap,repeat_disable;
uniform sampler2D ecorce : source_color, filter_linear_mipmap,repeat_enable;
uniform sampler2D ramures : source_color, filter_linear_mipmap,repeat_disable;
uniform float vent=1.;
uniform float portee=10.7;
varying vec3 monde;
varying flat float touche;
varying float lumiere;
void vertex() {
	touche=round(UV2.x);
	vec3 rel=mat3(MODEL_MATRIX)*VERTEX;
	lumiere=.481+.39*max(.0,dot(normalize(rel+vec3(0.,2.,0.)),soleil))+.158*sin(3.*VERTEX.y);
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz;
	if (touche>=11.) VERTEX.x+=UV2.y*vent*sin(TIME*1.6-.814*monde.x-.424*monde.z);
}

void fragment() {
	vec3 ton=COLOR.rgb;
	ALPHA=1.;
	if (touche>=11.) {
		float distance_branche=length(CAMERA_POSITION_WORLD-monde);
		if(distance_branche<portee*.71 || abs(dot(NORMAL,VIEW))<.223*(1.-smoothstep(39.,92.,distance_branche))) discard;
		vec4 feuilles;
		if (touche>=30.) {
			vec2 coin=vec2(mod(touche,2.),step(31.5,touche))*.5;
			feuilles=texture(ramures,coin+.003+UV*.494);
		} else {
			feuilles=texture(feuillage,.003+UV*.494);
		}
		ton*=feuilles.rgb*vec3(.692,1.254,.789);
		ALPHA=feuilles.a*smoothstep(portee*.71,portee*.978,distance_branche);
		vec3 haut=mat3(VIEW_MATRIX)*vec3(0.,1.,0.);
		NORMAL=normalize(haut+.576*NORMAL*(FRONT_FACING?1.:-1.));
		BACKLIGHT=ton*.325;
	} else {
		ton*=texture(ecorce,UV).rgb*vec3(2.4,2.1,2.236);
	}
	ALPHA_SCISSOR_THRESHOLD=.173;
	ALBEDO=ton*(.673+.423*lumiere);
	ROUGHNESS=.96;
	FOG=aerien(length(monde-CAMERA_POSITION_WORLD),monde-CAMERA_POSITION_WORLD);
}

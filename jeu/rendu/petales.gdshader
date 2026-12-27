shader_type spatial;
render_mode cull_disabled, world_vertex_coords, specular_disabled;
#include "res://rendu/vent.gdshaderinc"

uniform float vent=1.;
uniform float soir=0.;
uniform bool chute=false;
varying float en_vol;

mat2 tour(float a) {
	return mat2(vec2(cos(a),sin(a)),vec2(-sin(a),cos(a)));
}

void vertex(){
	vec4 germe=INSTANCE_CUSTOM;
	en_vol=0.;
	if (chute) {
		vec3 source=MODEL_MATRIX[3].xyz;
		float h=germe.x;
		float temps=fract(germe.y+TIME*(.081+.057*germe.z));
		float a=germe.w*6.2831853;
		float oscillation_laterale=sin(temps*17.74+a);
		vec3 p=VERTEX-source;
		p.xy=tour(temps*(31.+germe.z*13.)+a)*p.xy;
		p.yz=tour(temps*(22.+germe.w*11.))*p.yz;
		float part=smoothstep(0.,.062,temps)*(1.-smoothstep(.877,1.,temps));
		float derive=vent*temps*(3.92+2.581*germe.z);
		vec3 decalage=vec3(derive+.323*(oscillation_laterale-sin(a)),
			-h*temps+.096*sin(32.*temps)*part,
			derive*.269+.651*(cos(temps*13.53+a)-cos(a)));
		VERTEX=source+decalage+part*p;
		en_vol=1.;
	} else {
		VERTEX.xz+=oscillation(VERTEX,germe.x,vent,TIME);
	}
}

void fragment() {
	vec3 ciel=mat3(VIEW_MATRIX)*vec3(.0,1.,.0);
	NORMAL=normalize(ciel*.814+NORMAL*.342);
	ALBEDO=COLOR.rgb*vec3(1.,.926,.936);
	EMISSION=COLOR.rgb*(.176+en_vol*.203)*(1.-.798*soir);
	ROUGHNESS=.861;
}

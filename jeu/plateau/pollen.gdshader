shader_type spatial;
render_mode unshaded, cull_disabled, blend_add, depth_draw_never, fog_disabled;

uniform float soir=0.;
uniform float vent=1.;
varying float eclat;

void vertex() {
	vec4 graine=INSTANCE_CUSTOM;
	float t=TIME*(.367+.73*graine.x)+graine.y*73.;
	vec3 centre=MODEL_MATRIX[3].xyz+vec3(.62*sin(t)*vent,.266*cos(t*1.231),.319*vent*cos(t-.22));
	float d=length(MAIN_CAM_INV_VIEW_MATRIX[3].xyz-centre);
	float r=(.014+.039*graine.z)*clamp(d*.119,.771,1.781);
	vec3 decalage=mat3(MAIN_CAM_INV_VIEW_MATRIX)*vec3(VERTEX.xy*r,.0);
	VERTEX=centre+decalage-MODEL_MATRIX[3].xyz;
	eclat=(.16+.78*smoothstep(-.24,.963,sin(t*1.51+graine.w*53.)))*smoothstep(.42,1.78,d)*(1.-smoothstep(12.,32.,d));
}

void fragment() {
	float r=length(UV*2.-1.);
	ALPHA=eclat*(1.-smoothstep(.0,1.,r));
	ALBEDO=mix(vec3(1.63,1.91,.713),vec3(2.39,1.23,.316),soir);
}

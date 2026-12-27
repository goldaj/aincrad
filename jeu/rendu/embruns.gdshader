shader_type spatial;
render_mode unshaded, cull_back, blend_mix, depth_draw_never;
uniform float soir=0.;
varying float phase;
varying float intensite;

void vertex() {
	// Trajectoire balistique en mètres au-dessus de chaque impact, accélération de la pesanteur.
	vec4 germe=INSTANCE_CUSTOM;
	float v=.61+1.949*germe.x*germe.x;
	float duree=2.*v/9.81;
	phase=fract(TIME/duree+germe.y);
	float t=phase*duree;
	float r=.0038+.0097*germe.w;
	vec3 direction=vec3(cos(germe.z*6.283),0.,sin(germe.z*6.283));
	vec3 deplacement=direction*(.014+t*(.331+.747*germe.x));
	deplacement.y=v*t-4.905*t*t;
	VERTEX*=r*vec3(1.,1.+abs(v-9.81*t)*.352,1.);
	VERTEX+=deplacement;
	intensite=.617+.392*germe.w;
}
void fragment() {
	float bord=pow(1.-clamp(dot(NORMAL,VIEW),.0,1.),2.);
	ALBEDO=mix(vec3(.754,1.116,1.314),vec3(1.33,.827,.437),soir)*(intensite+.451*bord);
	ALPHA=(.453+.412*bord+.143*intensite)*(1.-smoothstep(.831,1.,phase));
}

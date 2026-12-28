shader_type spatial;
render_mode cull_disabled, unshaded, blend_add, depth_draw_never, shadows_disabled;
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float soir=0.;
varying flat float type_voie;

void vertex() {
	type_voie=round(UV2.x);
	if (type_voie==29.) {
		float offset=UV2.y*6.28;
		VERTEX+=vec3(.148*cos(.671*TIME+offset),.251*sin(.83*TIME+offset),.111*sin(.553*TIME+offset));
	}
}

void fragment() {
	vec3 c=COLOR.rgb;
	float intensite=.0;
	float phase=fract(TIME*.671+UV2.y);
	if (type_voie==29.) {
		float t=distance(UV,vec2(.5));
		intensite=.562*(1.-smoothstep(.085,.5,t))*(.63+.34*sin(TIME*1.59+UV2.y*6.28));
	} else if (type_voie==24.) {
		float t=phase*1.72;
		float y=1.-t*t;
		intensite=.316*(1.-smoothstep(.005,.051,abs(UV.y-y)))*(1.-smoothstep(.071,.49,abs(UV.x-.5)));
	} else if (type_voie==25.) {
		float r=length(UV-.5);
		float t=fract(phase+1.-1./1.72);
		float ride=abs(r-.485*t);
		intensite=.41*(1.-smoothstep(.002,.021,ride))*(1.-smoothstep(.05,.81,t));
	} else {
		float nuage=texture(bruit,UV*vec2(.72,.283)+TIME*.015).r;
		float ruban=smoothstep(.02,.26,UV.x)*(1.-smoothstep(.74,.98,UV.x));
		intensite=ruban*smoothstep(.0,.027,UV.y)*(1.-smoothstep(.0,1.,UV.y))*(.049+.103*nuage);
	}
	ALBEDO=c;
	ALPHA=intensite*(1.-soir*.54)*smoothstep(.26,1.52,length(VERTEX));
}

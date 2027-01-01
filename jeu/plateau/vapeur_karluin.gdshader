shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled, blend_mix;

uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform float soir=0.;
varying float phase;
varying float hauteur;

// Le maillage donne la largeur de la source. Une volute se dissipe
// avant que le bord d'un ruban ou son extrémité devienne visible.
void vertex(){
	phase=UV2.y;
	hauteur=UV.y;
	if(phase<12.){
		float t=TIME*.731+phase*2.176+UV.y*1.766;
		VERTEX.xz+=UV.y*UV.y*vec2(.156*sin(t),.163*cos(t*.81));
	}
}

void fragment(){
	vec2 v=UV;
	vec2 p=vec2(phase*.318,phase*.534);
	float t=TIME*(.132+.045*fract(phase*.719));
	vec2 base=p+v*vec2(.876,.661)-vec2(.137*t,t);
	float a=texture(bruit,base).r;
	vec2 volute=base*1.664+vec2(.277*a+.073*sin(phase+v.y*6.28),-.147*a);
	float n=texture(bruit,volute-vec2(.067*t,.677*t)).r;
	float voile=smoothstep(.349,.732,.647*a+.353*n);
	float bord=1.-smoothstep(.056,.496,abs(v.x-.5));
	float estompe=smoothstep(.0,.116,hauteur)*(1.-smoothstep(.152,.984,hauteur));
	if(phase>12.) estompe=1.-smoothstep(.047,.496,abs(v.y-.5));
	float proximite=smoothstep(.163,.823,length(VERTEX));
	float face=smoothstep(.09,.49,abs(dot(normalize(NORMAL),VIEW)));
	ALBEDO=mix(vec3(.741,.794,.717),vec3(.692,.582,.483),soir);
	ALPHA=.283*bord*estompe*voile*proximite*face;
}

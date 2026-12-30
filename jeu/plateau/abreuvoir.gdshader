shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
// Le même maillage porte le jet et la surface. Les UV de cette dernière
// donnent la distance en mètres au point d'impact sous le bec.
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform bool taran=false;
varying flat float jet;

void vertex() {
	jet=UV2.x;
}

void fragment() {
	float t=TIME;
	float ras=pow(1.-abs(dot(NORMAL,VIEW)),3.);
	vec3 eau;
	if(jet>1.) {
		float filet=texture(bruit,vec2(UV.x*2.,UV.y*.69+t*1.41)).r;
		float eclat=smoothstep(.57,.84,filet)*.64+.16;
		eau=mix(vec3(.056,.323,.32),vec3(.86,1.,.96),eclat+ras*.32);
	} else {
		float r=length(UV);
		if (taran) {
			// Distance à la plus proche des cinq chutes, dans le plan de la vasque.
			float a=atan(UV.y,UV.x);
			float d=round(a*5./TAU)*TAU/5.;
			r=length(UV-1.38*vec2(cos(d),sin(d)));
		}
		vec2 grain=vec2(texture(bruit,UV*1.84+vec2(t*.079,t*.132)).r,
				texture(bruit,UV*3.48+vec2(.02,-.158)*t).r)-.5;
		float phase=47.*r-11.*t+.9*grain.x;
		float onde=sin(phase)*(1.-smoothstep(.08,.623,r));
		float ecume=(1.-smoothstep(.032,.119,r+.037*grain.y))*(.48+.92*grain.x);
		float caustique=1.-smoothstep(.02,.104,abs(grain.x+grain.y*.81));
		vec3 fond=mix(vec3(.029,.181,.177),vec3(.066,.312,.264),.53+grain.y);
		eau=fond+vec3(.062,.103,.071)*caustique+vec3(.09,.17,.153)*max(0.,onde);
		eau+=vec3(.49,.69,.76)*(ecume+ras*.32);
		NORMAL=normalize(NORMAL+.178*vec3(grain.x,grain.y+.51*onde,0.));
	}
	ALBEDO=eau;
	SPECULAR=.51;
	ROUGHNESS=.21;
	EMISSION=eau*.103;
}

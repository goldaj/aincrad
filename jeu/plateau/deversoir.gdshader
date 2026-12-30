shader_type spatial;
render_mode cull_disabled, depth_prepass_alpha, diffuse_burley, specular_schlick_ggx;

uniform sampler2D bruit: filter_linear_mipmap,repeat_enable;
varying vec3 pierre;

void vertex() {
	pierre=VERTEX;
}

void fragment() {
	vec2 p=pierre.xz;
	vec2 s=vec2(p.x*1.72,p.y*.648-TIME*1.93);
	float a=texture(bruit,s*.18).r;
	float b=texture(bruit,s*vec2(.418,.301)+vec2(.086,TIME*.11)).g;
	float c=texture(bruit,(s.yx+vec2(TIME*.71,.0))*vec2(.93,.51)).b;
	float n=a*.53+b*.34+c*.13;
	float rive=smoothstep(.71,1.608,abs(p.x)-.185*sin(p.y*.626)+.186*a);
	float actif=smoothstep(41.,46.,p.y)*(1.-smoothstep(77.,80.,p.y));
	float vague=sin(s.y*8.766+2.644*p.x+11.748*n);
	float ecume=smoothstep(.48,.659,n+.104*vague+.115*rive);
	vec3 fond=mix(vec3(.019,.074,.108),vec3(.076,.319,.471),n);
	ALBEDO=mix(fond,vec3(.421,.769,.853),ecume*.847);
	float reflet=pow(max(0.,vague),14.);
	EMISSION=vec3(.086,.355,.603)*(.128+.657*ecume+.42*reflet);
	NORMAL_MAP=vec3(.5+.309*(b-a),.51+.169*(n-c)+.086*vague,1.);
	ROUGHNESS=.178+ecume*.449;
	SPECULAR=.67;
	ALPHA=actif*clamp((1.-rive)*(.41+.38*a)+ecume*.306,.0,.93);
}

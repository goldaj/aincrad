shader_type spatial;
render_mode unshaded,cull_disabled,depth_draw_opaque;
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform float soir=.0;
varying vec3 monde;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}
void fragment() {
	vec2 p=2.*(UV-.5);
	float d=length(p);
	float t=TIME;
	vec2 q=vec2(atan(p.y,p.x+.0001)/6.2831853,d);
	float a=texture(bruit,p*.593+vec2(-.011,.133)*t).r;
	float b=texture(bruit,p*1.873+vec2(.033,.078)*t+a*.25).r;
	float vol=sin(21.*d+.891*t+1.49*a);
	vec3 bleu=mix(vec3(.008,.066,.247),vec3(.143,.811,1.),smoothstep(.21,1.,.51*b+.481*a+.547*d));
	float tracer=smoothstep(.924,.997,sin(56.*d+1.4*q.x+1.33*t+.46*vol));
	float bord=smoothstep(.869,1.,d);
	float petale=abs(d-.66-.136*sin(q.x*75.398+.27*t));
	float cercle=.012+fwidth(petale);
	float flux=1.-smoothstep(.0,cercle,petale);
	float semis=smoothstep(.711,.899,texture(bruit,p*3.31-vec2(.0,.121*t)).r);
	vec3 azur=vec3(.512,1.09,1.814);
	ALBEDO=bleu+azur*(bord*1.12+.125*tracer+.183*flux+.563*semis);
	ALPHA=.742+.21*bord+.086*a;
}

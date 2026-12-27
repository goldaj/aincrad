shader_type spatial;
render_mode cull_disabled, unshaded;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform float soir = 0.0;
varying vec3 p;

void vertex() {
	p = VERTEX;
}

void fragment() {
	vec3 eau;
	if (p.y > 0.658 && p.y < 1.923 && length(p.xz)>1.05) {
		float mousse = smoothstep(0.15,0.82,sin(p.y*24.0+TIME*12.2+p.x+p.z));
		eau = mix(vec3(0.26,0.746,0.837),vec3(1.09,1.08,0.96),mousse);
	} else {
		float d = length(p.xz);
		float a = atan(p.z,p.x);
		float r = length(p.xz-vec2(cos(round(a*1.27324)*0.785398),sin(round(a*1.27324)*0.785398))*1.649);
		vec2 uv = p.xz*0.46;
		float n = texture(bruit,uv+vec2(TIME*.041,TIME*.023)).r;
		float n2 = texture(bruit,uv.yx*0.79+vec2(-TIME*.025,TIME*.016)).r;
		float vague = sin(r*34.0-TIME*6.2+n*1.5);
		float fresnel = pow(1.0-clamp(abs(dot(NORMAL,VIEW)),0.0,1.0),2.6);
		float onde = smoothstep(0.673,0.956,vague)*(1.0-smoothstep(0.13,0.84,r));
		float ecume = max(1.0-smoothstep(0.069,0.192,r+n*.046), smoothstep(2.33,2.428,d));
		eau = mix(vec3(.029,.387,.463),vec3(.125,.697,.679),clamp(n*.76+n2*.32,0.0,1.0));
		eau = mix(eau,vec3(.65,.934,1.0), fresnel+onde*.589);
		eau += vec3(.413,.359,.289)*smoothstep(.648,.697,(n+n2)*.5);
		eau = mix(eau,vec3(.82,1.,1.),ecume);
	}
	ALBEDO = eau * mix(vec3(1.0),vec3(.93,.648,.526),soir);
}

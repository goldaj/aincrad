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
		// Un filet continu. Le reflet reste dans le sens du courant.
		float angle = atan(p.z,p.x);
		float face = sin(angle*8.0);
		float cote = smoothstep(.108,.199,abs(face));
		float filet = texture(bruit,vec2(face*3.1+angle,p.y*.38+TIME*.65)).r;
		float eclat = smoothstep(.66,.79,filet+.18*cos(p.y*9.+TIME*4.8+angle*11.));
		float chute = (1.-smoothstep(.655,.93,p.y))*.89;
		eau = mix(vec3(.088,.448,.713),vec3(.56,.886,.986),.164+.56*filet);
		eau = mix(eau,vec3(.99,1.,.945),clamp(max(cote*.97,eclat*.86)+chute,0.,1.));
	} else {
		float d = length(p.xz);
		float a = atan(p.z,p.x);
		float r = length(p.xz-vec2(cos(round(a*1.27324)*0.785398),sin(round(a*1.27324)*0.785398))*1.649);
		vec2 uv = p.xz*0.46;
		float n = texture(bruit,uv+vec2(TIME*.041,TIME*.023)).r;
		float n2 = texture(bruit,uv.yx*0.79+vec2(-TIME*.025,TIME*.016)).r;
		float vague = sin(r*28.0-TIME*5.2+n*3.5);
		float fresnel = pow(1.0-clamp(abs(dot(NORMAL,VIEW)),0.0,1.0),2.6);
		float onde = smoothstep(0.71,0.962,vague)*(1.0-smoothstep(0.07,0.755,r))*smoothstep(.12,.49,n);
		float ecume = max(1.0-smoothstep(0.069,0.192,r+n*.046), smoothstep(2.33,2.428,d));
		eau = mix(vec3(.013,.263,.34),vec3(.106,.574,.525),clamp(n*.76+n2*.32,0.0,1.0));
		eau = mix(eau,vec3(.65,.934,1.0), clamp(fresnel*.87+onde*.513,0.,1.));
		eau *= .69+.31*smoothstep(.34,.98,d);
		eau += vec3(.413,.359,.289)*smoothstep(.648,.697,(n+n2)*.5);
		eau = mix(eau,vec3(.82,1.,1.),ecume);
	}
	ALBEDO = eau * mix(vec3(1.0),vec3(.93,.648,.526),soir);
}

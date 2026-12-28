shader_type spatial;
render_mode cull_disabled, unshaded, shadows_disabled;
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
varying vec3 monde;
varying vec3 axe;

void vertex() {
	monde = (MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	axe = MODEL_NORMAL_MATRIX*NORMAL;
}

vec2 germe(vec2 id) {
	vec2 cle=vec2(dot(id,vec2(23.41,31.43)),dot(id,vec2(17.37,63.81)));
	return .12+.76*fract(sin(cle)*6578.847);
}

void fragment() {
	vec2 uv=vec2(monde.z+4501.,abs(axe.y)>.6 ? monde.x-2751. : monde.y);
	bool voute=abs(axe.y)>.6;
	vec2 p=uv*(voute ? vec2(.44,.326) : vec2(.51,.37));
	float verre=texture(bruit,uv*.219).r;
	p+=.189*sin(p.yx*2.37)+.264*vec2(verre,texture(bruit,uv*.083).r);
	p.y+=.46*sin(p.x*1.16);
	vec2 c=floor(p);
	vec2 f=fract(p);
	float proche=8.;
	float second=8.;
	vec2 id=c;
	for(int i=-1;i<2;++i){
		for(int j=-1;j<2;++j){
			vec2 w=vec2(float(i),float(j));
			vec2 d=w+germe(c+w)-f;
			float k=dot(d,d);
			if(k<proche){second=proche; proche=k; id=c+w;}
			else if(k<second){ second=k; }
		}
	}
	float fil=sqrt(second)-sqrt(proche);
	float largeur=max(fwidth(fil)*.45,.012);
	float plomb=smoothstep(.047-largeur,.069+largeur,fil);
	vec2 choix=germe(id+23.);
	vec3 ton=mix(vec3(.083,.12,.43),vec3(.113,.443,.667),choix.x);
	ton=mix(ton,vec3(.341,.153,.553),smoothstep(.41,.78,choix.y));
	ton=mix(ton,vec3(.742,.332,.275),smoothstep(.742,.849,choix.y)*.71);
	float lueur=texture(bruit,uv*.065+TIME*.002).r;
	float feu=sin(uv.x*1.01+sin(uv.y*.63+verre*.68)*3.3)*.5+.5;
	vec3 nacre=mix(vec3(.24,.56,.58),vec3(.69,.31,.51),feu);
	ton=mix(ton,nacre,.353);
	ton*=.467+.94*verre+.084*sin(p.x*7.+lueur*8.);
	ton+=vec3(.46,.398,.232)*pow(max(0.,2.2*verre-.558),2.)*(.23+.6*feu);
	float bord=smoothstep(.085,.295,fil);
	vec3 couleur=mix(vec3(.018,.021,.047),ton*(.68+.54*bord),plomb);
	ALBEDO=couleur*.184;
	float eclat=voute ? 1.48 : .475+.27*smoothstep(.04,1.,UV.y);
	EMISSION=couleur*(.373+.913*lueur)*eclat;
}

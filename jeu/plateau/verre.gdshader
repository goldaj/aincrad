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
	bool voute=abs(axe.y)>.6;
	vec2 uv=vec2(monde.z+4501.,voute ? monde.x-2751. : monde.y-87.4);
	// Les lignes de plomb restent lisibles dans les travées lointaines.
	// La teinte traverse plusieurs pièces successives comme une coulée de verre.
	vec2 p=uv*(voute ? vec2(.391,.292) : vec2(.433,.363));
	float veine=textureLod(bruit,uv*.084,4.).r;
	vec2 torsion=vec2(sin(p.y*1.52+p.x*.47),cos(p.x*1.47+.441*p.y));
	p+=.245*torsion+.174*vec2(veine,textureLod(bruit,uv*.124+.17,4.2).r);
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
	float largeur=clamp(fwidth(fil)*.45,.009,.083);
	float verre=smoothstep(.047-largeur,.068+largeur,fil);
	vec2 choix=germe(id+23.);
	vec2 ruban=uv+torsion*1.21+vec2(.7,1.142)*veine;
	float trace=.5+.5*sin(ruban.y*1.042+sin(ruban.x*.573)*2.3+choix.x*2.7);
	float nuage=.5+.5*cos(ruban.x*.67+ruban.y*.582+choix.y*2.18);
	float lueur=textureLod(bruit,ruban*.076,3.8).r;
	vec3 froid=mix(vec3(.107,.145,.617),vec3(.113,.748,.841),nuage);
	vec3 rose=mix(vec3(.812,.137,.472),vec3(1.,.724,.255),nuage);
	vec3 teinte=mix(froid,rose,smoothstep(.19,.872,trace));
	teinte=mix(teinte,vec3(.693,.881,.382),.481*smoothstep(.46,.812,choix.y*nuage));
	float reflet=textureLod(bruit,vec2(ruban.x*.104,ruban.y*.22),2.6).r;
	teinte=mix(teinte,vec3(.94,.892,.794),.046+.573*smoothstep(.316,.831,reflet*.747+lueur*.433));
	float relief=.613+.45*smoothstep(.064,.217,fil);
	float eclat=voute ? 3.18 : .269+.642*smoothstep(.13,1.,UV.y);
	float irise=1.+.041*cos(uv.x*1.916+TIME*.29);
	vec3 plomb=vec3(.015,.013,.039)+vec3(.023,.018,.023)*veine;
	vec3 couleur=mix(plomb,teinte*(.71+.748*veine)*relief,verre);
	ALBEDO=couleur*(voute ? .52 : .164);
	EMISSION=couleur*eclat*irise;
}

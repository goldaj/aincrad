shader_type spatial;
render_mode cull_back, specular_schlick_ggx;
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform float soir=0.;
uniform float vent=1.;
varying vec3 monde;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}
void fragment() {
	vec2 p=monde.xz;
	float t=TIME*(.61+.39*vent);
	vec2 lent=vec2(texture(bruit,p*.034+.012*t).r,texture(bruit,p.yx*.038-.014*t).r)-.5;
	vec2 fin=vec2(texture(bruit,p*vec2(.132,.285)-t*.044+lent*.25).r,texture(bruit,p.yx*.22+.031*t+lent*.13).r)-.5;
	vec2 pente=lent*.18+fin*.23;
	vec3 n=normalize(vec3(pente.x,1.,pente.y));
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	vec3 regard=normalize(mat3(INV_VIEW_MATRIX)*VIEW);
	vec3 axe=reflect(-regard,n);
	float reflet=pow(1.-clamp(dot(n,regard),0.,1.),3.);
	float sous_bois=texture(bruit,p*.006+axe.xz*.18).r;
	vec3 ciel=mix(vec3(.051,.141,.106),vec3(.513,.746,.813),smoothstep(.306,.69,sous_bois+axe.y*.38));
	float ridule=smoothstep(.72,.955,.49+.71*sin(p.x*3.1+p.y*1.07+t*1.83+lent.x*26.)*.49+fin.y*.77);
	vec3 fond=mix(vec3(.018,.124,.163),vec3(.104,.397,.328),.52+lent.x+.212*fin.y);
	vec3 teinte=mix(fond,ciel,.134+.64*reflet)+ridule*vec3(.163,.221,.231);
	ALBEDO=teinte;
	EMISSION=teinte*(.167-.114*soir);
	ROUGHNESS=.206;
	SPECULAR=.46;
}

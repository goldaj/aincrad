shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;

uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
varying vec3 monde;

void vertex(){
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

void fragment(){
	// La face et le chant du même bloc partagent le fil du granite.
	vec2 p=monde.xz+monde.y*vec2(.64,.37);
	float fond=texture(bruit,p*.437).r;
	float fil=texture(bruit,p*vec2(.626,1.321)+fond*.217).r;
	float mica=texture(bruit,p*4.716).r;
	float blanc=smoothstep(.626,.734,mica);
	float charbon=1.-smoothstep(.251,.383,mica);
	float veine=1.-smoothstep(.0,.113,abs(fil-.474));
	vec3 roche=COLOR.rgb*(.679+.437*fond+.237*fil-.269*charbon);
	roche=mix(roche,vec3(.732,.679,.651),blanc*.37+veine*.062);
	ALBEDO=roche;
	NORMAL=normalize(NORMAL)*(FRONT_FACING?1.:-1.);
	NORMAL_MAP=vec3(.5+.037*(mica-.494),.5+.029*(fil-.46),1.);
	ROUGHNESS=.204+.186*fond-.068*blanc;
	SPECULAR=.474;
}

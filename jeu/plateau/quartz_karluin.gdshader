shader_type spatial;
render_mode cull_disabled,specular_schlick_ggx;

// Le plan de clivage reste celui de la taille Blender. Les strates du
// filon traversent plusieurs aiguilles dans le même repère souterrain.
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
varying vec3 monde;
varying float pointe;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	pointe=UV2.y;
}

void fragment() {
	vec3 n=normalize(NORMAL)*(FRONT_FACING?1.:-1.);
	vec3 r=reflect(-VIEW,n);
	vec3 teinte=COLOR.rgb;
	vec3 dir=mat3(INV_VIEW_MATRIX)*r;
	vec2 p=vec2(dot(monde,vec3(.62,-.146,.212)),dot(monde,vec3(-.25,.78,.34)));
	float grain=texture(bruit,p*vec2(.673,2.218)).r;
	float veine=texture(bruit,p*vec2(.513,.266)).r;
	float fracture=smoothstep(.56,.74,grain*.52+veine*.48);
	float lueur=smoothstep(.013,1.,pointe);
	float vernis=pow(1.-clamp(dot(n,VIEW),.0,1.),2.31);
	float h=fract(.32*monde.y+.38*veine+.32*grain+.133*dir.x);
	float reflet=1.-smoothstep(.006,.048+fwidth(h),abs(h-.59));
	float refraction=.5+.5*dir.y;
	float tache=pow(.5+.5*sin(5.*dir.x+8.1*dir.y-2.57*dir.z),21.);
	teinte=mix(teinte,teinte.brg*.826,.16*refraction);
	ALBEDO=teinte*(.137+.381*veine+.182*grain);
	EMISSION=teinte*(.233+lueur*.369+vernis*.433+tache*.241);
	EMISSION+=mix(teinte,vec3(.632,1.,.89),.317)*(.14*lueur+.24*fracture+.144*reflet)*lueur;
	NORMAL=n;
	METALLIC=.121;
	ROUGHNESS=.097+fracture*.122;
	SPECULAR=.64;
}

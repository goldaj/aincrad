shader_type spatial;
render_mode unshaded, cull_disabled, fog_disabled;

uniform sampler2D frondaison : source_color,filter_linear_mipmap,repeat_disable;
uniform sampler2D branches : source_color,filter_linear_mipmap,repeat_disable;
uniform float soir=0.;
uniform bool panorama=false;
uniform int qualite=2;
uniform vec3 origine_piece;
varying vec3 p;
varying vec3 ramure;
varying vec3 teinte;
varying float croissance;
varying flat float sorte;

void vertex(){
	sorte=round(UV2.x);
	vec3 rel=mat3(MODEL_MATRIX)*VERTEX;
	vec3 tronc=MODEL_MATRIX[3].xyz-origine_piece;
	croissance=clamp(rel.y/max(.1,INSTANCE_CUSTOM.w),0.,1.24);
	ramure=normalize(vec3(rel.x,1.538+.286*rel.y,rel.z));
	teinte=COLOR.rgb;
	if(sorte>=11.&&qualite>0){
		float vent=sin(TIME*1.263+tronc.x*.713+tronc.z*.481+rel.y*.237);
		VERTEX.x+=(.016*vent+.006*sin(TIME*1.841+rel.z*2.613))*croissance;
	}
	p=tronc+rel;
}

void fragment(){
	vec3 oeil=CAMERA_POSITION_WORLD-origine_piece;
	float distance_oeil=distance(oeil,p);
	vec3 soleil=normalize(vec3(-.337,.714-.374*soir,.533));
	vec3 ton=teinte;
	if(sorte>=11.){
		vec4 feuilles;
		if(sorte>=30.){
			vec2 coin=vec2(mod(sorte,2.),step(31.5,sorte))*.5;
			feuilles=texture(branches,coin+.003+UV*.494);
		}else{
			feuilles=texture(frondaison,.003+UV*.494);
		}
		if(feuilles.a<.246)discard;
		float grain=.59+dot(feuilles.rgb,vec3(.271,.957,.12));
		ton*=mix(vec3(.213,.376,.438),vec3(1.422,1.383,.917),smoothstep(.119,1.013,croissance));
		float couronne=.728+.951*clamp(dot(normalize(ramure),soleil),.0,1.);
		ton*=grain*couronne;
		if(sorte==33.)ton=mix(ton,vec3(.747,.59,.471),smoothstep(.37,.726,feuilles.r));
	}else{
		ton*=.641+.344*croissance+.088*sin(UV.x*153.);
	}
	float air=1.-exp(-distance_oeil*(panorama?.00272+.0019*soir:.0058+.0023*soir));
	ton*=mix(vec3(1.),vec3(.748,.399,.304),soir);
	if(panorama)ton*=mix(vec3(.823,.955,.861),vec3(.52,.611,.792),soir);
	ALBEDO=mix(ton,mix(vec3(.486,.664,.782),vec3(.256,.151,.142),soir),air*air*(1.52-.52*air));
}

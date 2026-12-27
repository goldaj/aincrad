shader_type spatial;
render_mode cull_disabled, specular_disabled;
uniform sampler2D masque : filter_linear, repeat_disable;
uniform sampler2D hauteurs : filter_nearest, repeat_disable;
uniform float pas=10.;
uniform float etendue=768.;
uniform float prairie=15.;
uniform float froment=6.5;
uniform float vent=1.;
uniform float soir=0.;
varying vec3 ton;
varying float bord;

float hash(vec2 p) {
	vec3 z=fract(p.xyx*vec3(.1031,.103,.0973));
	z+=dot(z,z.yzx+33.33);
	return fract((z.x+z.y)*z.z);
}

float relief(vec2 st) {
	float n=float(textureSize(hauteurs,0).x);
	vec2 uv=st/pas+(n-1.)*.5;
	vec2 f=fract(uv);
	ivec2 a=ivec2(clamp(floor(uv),vec2(0.),vec2(n-2.)));
	float b = texelFetch(hauteurs,a+ivec2(1,0),0).r;
	float c = texelFetch(hauteurs,a+ivec2(0,1),0).r;
	if (f.x+f.y<1.) {
		float h = texelFetch(hauteurs,a,0).r;
		return h+(b-h)*f.x+(c-h)*f.y;
	}
	float h = texelFetch(hauteurs,a+ivec2(1,1),0).r;
	return h+(c-h)*(1.-f.x)+(b-h)*(1.-f.y);
}

void vertex(){
	vec2 origine=MODEL_MATRIX[3].xz;
	vec3 oeil=CAMERA_POSITION_WORLD;
	float x=hash(origine);
	float a=1.57079633*floor(3.999*x);
	mat2 tour=mat2(vec2(cos(a),sin(a)),vec2(-sin(a),cos(a)));
	vec2 xy=tour*UV;
	vec2 racine=origine+xy;
	float hauteur=VERTEX.y;
	bool epi=UV2.x>34.5;
	float rayon=epi?froment:prairie;
	float base=relief(racine);
	float distance_oeil=length(vec3(oeil.x-racine.x,oeil.y-base-1.56,oeil.z-racine.y));
	float enveloppe=1.-smoothstep(.68*rayon,rayon,distance_oeil);
	vec2 tc=racine/etendue+.5;
	vec4 code=textureLod(masque,tc,0.);
	if(max(abs(tc.x-.5),abs(tc.y-.5))>.496) code=vec4(0.);
	float filon=hash(racine);
	float s=.5+.225*sin(racine.x*1.968-racine.y*.832)+.19*sin(racine.x*.816+racine.y*1.13)+.085*sin(racine.x*5.13-racine.y*4.83);
	float jardin=(1.-smoothstep(.02,.74,code.r+filon*.128))*(1.-smoothstep(.0,.28,code.a))*(1.-smoothstep(.54,.91,code.b));
	float densite=epi?smoothstep(.72,.91,code.a):jardin;
	float croissance=epi?.941+.117*s:.331+1.15*s+.273*filon;
	float intensite=densite*enveloppe;
	if (intensite<.023) {
		VERTEX=vec3(.0,-28.,.0);
		ton=vec3(0.);
		bord=0.;
	} else {
		float phase=dot(racine,vec2(.831,.42))-TIME*1.789;
		float vague=.34+.29*sin(phase)+.29*sin(phase*.47+.81)+.083*sin(racine.y*5.14-TIME*3.21);
		float rafale=(1.+.416*sin(phase*1.81+filon))*(vague+sin(TIME*3.2+filon*6.28)*.127);
		float avance=clamp(hauteur*(epi?.972:4.43),0.,1.16);
		float plis=avance*avance*vent*rafale*(epi?.209:.092);
		vec2 local=tour*(VERTEX.xz-UV);
		VERTEX.xz=xy+local*min(1.,intensite*2.7)+vec2(1.,.397)*plis*intensite;
		VERTEX.y=base+hauteur*croissance*intensite-.007-abs(plis)*.154*intensite;
		vec3 n=vec3(tour[0].x*NORMAL.x+tour[1].x*NORMAL.z,NORMAL.y,tour[0].y*NORMAL.x+tour[1].y*NORMAL.z);
		NORMAL=normalize(vec3(.0,1.,.0)+vec3(n.x,.0,n.z)*.474);
		float masse=.763+.179*sin(racine.y*.863+racine.x*.477)+.152*cos(racine.x*1.024-.35);
		vec3 teinte=mix(vec3(.512,.881,.791),vec3(1.121,1.141,.713),s);
		vec3 pigment=COLOR.rgb*(epi?vec3(1.,1.13,1.03):teinte);
		float lumiere=epi?(.29+.761*avance):(.547+.683*avance);
		ton=pigment*lumiere*(.873+.313*filon)*(.638+.556*masse);
		ton*=mix(vec3(1.),vec3(1.21,.921,.76),soir);
		bord=avance;
	}
}

void fragment() {
	NORMAL*=FRONT_FACING?1.:-1.;
	ALBEDO=ton;
	ROUGHNESS=.937;
}

void light() {
	float l=.351+.729*max(dot(NORMAL,LIGHT),.0);
	float translucidite=pow(max(.0,dot(-LIGHT,VIEW)),3.);
	DIFFUSE_LIGHT+=LIGHT_COLOR*ATTENUATION*(l+translucidite*bord*.727)/PI;
}

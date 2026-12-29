// Brouillard attaché au monde. Reconstruction de chaque rayon à partir
// du tampon de profondeur opaque, y compris si l'œil est décentré.
#include "res://rendu/air.gdshaderinc"
uniform sampler2D profondeur : hint_depth_texture, filter_nearest, repeat_disable;
uniform sampler2D scene : hint_screen_texture, filter_linear_mipmap, repeat_disable;
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;

void vertex() {
	POSITION=vec4(VERTEX.xy,1.,1.);
}

vec3 rayon(vec2 uv, mat4 inv_proj, mat4 inv_vue, out float distance_oeil) {
	float z=textureLod(profondeur,uv,0.).r;
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	z=z*2.-1.;
#endif
	vec4 v=inv_proj*vec4(uv*2.-1.,z,1.);
	distance_oeil=length(v.xyz)/max(.000001,v.w);
	return normalize((inv_vue*vec4(v.xyz,0.)).xyz);
}

vec3 face(vec3 p, vec3 r) {
	vec3 n=normalize(cross(dFdx(p),dFdy(p))+vec3(.0000001));
	return dot(n,r)<0. ? n : -n;
}

float derriere(float d) {
	float distance_ciel=limite>12000. ? 3200. : min(1593.,limite+45.);
	return smoothstep(distance_ciel*.85,distance_ciel*1.004,d);
}

float grain(vec2 uv) { return textureLod(bruit,uv,0.).r; }

float fenetre(float x,float a,float b,float bord) {
	return smoothstep(a-bord,a,x)*(1.-smoothstep(b,b+bord,x));
}

float empreinte(float d,float rayon) {
	return 1.-smoothstep(0.,rayon,d);
}

// Vue depuis le sol sous le plateau. L'humidité rend visibles les
// fissures des premières nappes. Les ombres sont portées vers le nord.
float moutons(vec3 oeil,vec3 r) {
	vec2 plan=oeil.xz+r.xz*(188.-oeil.y)/max(.156,.135+r.y);
	vec2 uv=plan*vec2(.00091,.000682)+vec2(.00043,-.00017)*TIME;
	float a=grain(uv);
	float b=grain(uv*3.08+vec2(.148*a,-.072*a));
	float c=grain(uv*11.74+vec2(.029*b,.192*a));
	float e=grain(uv*28.43+vec2(.057*b,.083*c));
	float champ=.451*a+.247*b+.192*c+.11*e;
	float lumiere=.684-abs(a-.557)*1.23;
	return clamp((champ-.5)*2.09+.41+.29*lumiere,0.,1.);
}

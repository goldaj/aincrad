shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://plateau/brumes_rovia.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
// Les pousses sont plissées et ancrées à leurs branches. Les normales
// du bouquet maintiennent sa forme en le regardant depuis le dessous.
uniform sampler2D feuillage : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D ramures : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float vent=1.;
varying vec3 monde;
varying vec3 orientation;
varying flat float code;
varying vec3 teinte;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	orientation=normalize(MODEL_NORMAL_MATRIX*NORMAL);
	code=round(UV2.y);
	teinte=COLOR.rgb;
	float t=TIME;
	float onde=sin(monde.x*.576-monde.z*.844+t*1.391);
	float saute=sin(.37*monde.x+.719*monde.z-1.833*t);
	float prise=pow(1.-clamp(UV.y,0.,1.),1.731);
	float taille=code>=4.?.028:.068;
	vec3 geste=vent*prise*taille*vec3(onde,.15*saute,saute*.635);
	monde+=geste;
	VERTEX+=transpose(mat3(MODEL_MATRIX))*geste/max(.11,dot(MODEL_MATRIX[0].xyz,MODEL_MATRIX[0].xyz));
}
void fragment() {
	vec2 u=.004+.492*UV;
	vec4 image;
	if(code<1.5 || code>3.5) {
		u+=vec2(code==1. || code==5.?.5:.0,code>3.5?.5:.0);
		image=texture(feuillage,u);
	} else {
		image=texture(ramures,u+vec2(code==3.?.5:.0,.0));
	}
	float pres=1.-smoothstep(12.,79.,length(VERTEX));
	float seuil=.225+.129*pres;
	// Alléger les grandes surfaces vues de profil, dont les pointes
	// trahissent les cartes de feuillage depuis le pied du tronc.
	vec3 plan=cross(dFdx(VERTEX),dFdy(VERTEX));
	float face=abs(dot(plan,VIEW))*inversesqrt(max(1.e-17,dot(plan,plan)));
	seuil+=pres*.633*(1.-smoothstep(.056,.293,face));
	if(image.a<seuil) discard;
	vec3 n=normalize(orientation);
	vec3 ambiant=normalize(mat3(VIEW_MATRIX)*n+.19*NORMAL*(FRONT_FACING?1.:-1.));
	float expose=smoothstep(.04,.932,n.y);
	float clair=dot(image.rgb,vec3(.276,.728,.07));
	vec3 pigmentation=mix(vec3(.436,.667,.731),vec3(1.394,1.31,1.007),expose);
	vec3 feuilles=(image.rgb*.419+teinte*(.286+clair*1.46))*pigmentation;
	if(code>=4.) feuilles=mix(image.rgb*vec3(.821,1.151,1.24),teinte*clair*2.15,code==5.?.065:.41);
	feuilles*=mix(vec3(1.),vec3(1.215,.929,.813),soir);
	NORMAL=ambiant;
	ALBEDO=feuilles;
	ALPHA=image.a;
	ALPHA_SCISSOR_THRESHOLD=seuil;
	BACKLIGHT=feuilles*.294;
	EMISSION=feuilles*(.093-.052*soir);
	ROUGHNESS=.961;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	FOG=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,FOG);
}

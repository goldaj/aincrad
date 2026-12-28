shader_type spatial;
render_mode cull_back, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D diffuse : source_color, filter_linear_mipmap_anisotropic;
uniform sampler2D normale_scan : hint_normal, filter_linear_mipmap_anisotropic;
uniform sampler2D arm : filter_linear_mipmap;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform float soir=0.;
uniform float plein_detail=0.;
varying vec3 monde;
varying float croissance;
varying flat float variation;

void vertex() {
	vec3 base=MODEL_MATRIX[3].xyz;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	variation=fract(dot(fract(base.xz*vec2(.157,.531)),vec2(13.71,7.53)));
	croissance=clamp((monde.y-base.y)*1.87,.0,1.);
}

// La forme globale et les accidents du scan sont conservés. Le détail est
// mesuré en mètres, y compris sur les gros blocs et sur leurs flancs.
Surface grain(float rapport, vec2 uv, vec2 dx, vec2 dy, vec2 visee, float detail) {
	float id=7.+step(.5,rapport);
	if (qualite>=2 && detail>0.) uv=creuser(id,uv,dx,dy,visee,.0086*detail);
	if (rapport<=.0 || rapport>=1.) return scan(id,uv,dx,dy);
	return transition(scan(7.,uv,dx,dy),scan(8.,uv,dx,dy),rapport);
}

void fragment() {
	vec3 teinte = texture(diffuse,UV).rgb;
	vec3 classe=texture(arm,UV).rgb;
	vec2 pente=texture(normale_scan,UV).rg*2.-1.;
	float ao=classe.r*.547+.453;
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 oeil=CAMERA_POSITION_WORLD-monde;
	float loin=length(oeil);
	vec2 uv=monde.xz+monde.y*vec2(.37,.69);
	float lichen=texture(bruit,uv*.661).r+.284*texture(bruit,uv*2.64).r;
	float mousse=smoothstep(.821,1.176,lichen+max(0.,n.y)*.409+variation*.124);
	vec3 pierre=teinte*mix(vec3(1.43,1.193,1.03),vec3(.967,1.16,1.374),variation);
	vec3 sphaigne=(.045+dot(teinte,vec3(.25,.65,.1)))*vec3(.796,1.831,.226);
	teinte=mix(pierre,sphaigne,mousse*.832);
	vec3 normal_scan=normalize(NORMAL*sqrt(max(.02,1.-dot(pente,pente)))+TANGENT*pente.x+BINORMAL*pente.y);
	float rugueux=classe.g;
	vec3 pt=monde*1.467;
	vec3 dx=dFdx(pt);
	vec3 dy=dFdy(pt);
	float distance_detail=max(.0,loin-plein_detail);
	if (distance_detail<12. && qualite>0) {
		float part=1.-smoothstep(3.82,12.,distance_detail);
		float relief=1.-smoothstep(1.46,4.52,distance_detail);
		vec3 poids=n*n;
		poids*=poids*poids;
		poids/=max(.001,poids.x+poids.y+poids.z);
		vec3 direction=oeil/max(.01,loin);
		// Réduire la parallaxe sur les flancs rasants.
		direction*=min(1.45,1./max(.17,dot(n,direction)));
		float couche=smoothstep(.219,.687,mousse+.164*max(.0,n.y));
		Surface a=grain(couche,pt.yz,dx.yz,dy.yz,direction.yz,relief);
		Surface b=grain(couche,pt.zx,dx.zx,dy.zx,direction.zx,relief);
		Surface c=grain(couche,pt.xy,dx.xy,dy.xy,direction.xy,relief);
		vec3 motif=poids.x*a.albedo+poids.y*b.albedo+poids.z*c.albedo;
		float occlusion=dot(poids,vec3(a.cavite,b.cavite,c.cavite));
		float rugosite=dot(poids,vec3(a.rugosite,b.rugosite,c.rugosite));
		vec3 detail=poids.x*vec3(0.,a.pente)+poids.y*vec3(b.pente.y,0.,b.pente.x)+poids.z*vec3(c.pente,0.);
		detail-=n*dot(n,detail);
		vec3 accord=mix(vec3(.747,.947,1.247),vec3(.748,1.376,.369),mousse);
		float masse=dot(teinte,vec3(.341,.546,.113));
		teinte=mix(teinte,teinte*.293+motif*accord*(.334+2.92*masse),part*.958);
		normal_scan=normalize(normal_scan+mat3(VIEW_MATRIX)*detail*(part*.891));
		ao*=mix(1.,.452+.548*occlusion,part);
		rugueux=mix(rugueux,rugosite,.613*part);
	}
	teinte*=.572+.512*smoothstep(.0,.56,croissance+.342*(lichen-.5));
	NORMAL=normal_scan;
	ALBEDO=teinte*ao*mix(vec3(1.),vec3(1.124,.935,.857),soir);
	ROUGHNESS=.474+.516*rugueux;
	AO=ao;
	SPECULAR=.321;
}

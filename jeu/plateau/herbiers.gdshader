shader_type spatial;
render_mode cull_disabled,skip_vertex_transform,diffuse_burley,specular_disabled;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/vent.gdshaderinc"
uniform float vent=1.;
uniform float pres=10.;
uniform float portee=29.;
uniform float densite=1.;
uniform vec3 pied;
varying vec3 naturel;
varying vec3 ton;

void vertex() {
	vec3 base=MODEL_MATRIX[3].xyz;
	float d=distance(base,MAIN_CAM_INV_VIEW_MATRIX[3].xyz);
	float h=clamp(UV.y,0.,1.);
	float fine=UV2.y;
	float port=mix(portee,pres,fine);
	vec4 g=INSTANCE_CUSTOM;
	float e=(1.-smoothstep(.644*port,port,d))*(1.-smoothstep(densite-.076,densite,g.a));
	vec3 herbe=VERTEX;
	herbe.y*=e;
	if (e<.001) herbe=vec3(.0);
	vec3 p=(MODEL_MATRIX*vec4(herbe,1.)).xyz;
	vec2 tangente=COLOR.rg*2.-1.;
	float onde=sin(TIME*1.728+base.x*1.317+base.z*.77+g.z+UV2.x);
	vec2 biais=oscillation(base,.094,vent,TIME);
	float pas=1.-smoothstep(.08,.57,distance(pied,base));
	biais+=tangente*.027*onde*vent;
	biais+=pas*.491*(base-pied).xz;
	float avance=h*h*e*(.44+UV2.x*.37);
	p.xz+=avance*biais;
	p.y-=avance*min(.168,dot(biais,biais)*2.46);
	VERTEX=(VIEW_MATRIX*vec4(p,1.)).xyz;
	NORMAL=normalize(mat3(VIEW_MATRIX)*vec3(tangente.x*.313,1.,tangente.y*.313));
	naturel=p;
	float lumiere=.45*g.r+.18*g.b+.23*UV2.x+.092*onde;
	float t=clamp(.17*lumiere+.831*h,0.,1.);
	vec3 vert=mix(vec3(.028,.081,.013),vec3(.269,.542,.054),t);
	vec3 paille=mix(vec3(.069,.099,.022),vec3(.549,.704,.113),t);
	vec3 iris=mix(vec3(.017,.068,.025),vec3(.124,.417,.093),t);
	ton=mix(vert,paille,smoothstep(.542,.916,lumiere));
	ton=mix(iris,ton,smoothstep(1.84,4.77,base.y));
	ton*=.61+.62*lumiere+.27*h;
	ton*=mix(vec3(1.),vec3(1.31,1.05,.799),1.-smoothstep(.0,.882,g.g));
}

void fragment() {
	vec3 c=clamp(ton,vec3(.009),vec3(.724,.87,.389));
	c*=.901+.143*(1.-abs(clamp(UV.x,0.,1.)*2.-1.));
	ALBEDO=c;
	BACKLIGHT=c*.371;
	EMISSION=c*mix(.217,.067,soir);
	ROUGHNESS=.894;
	FOG=air_du_plateau(naturel,CAMERA_POSITION_WORLD);
}

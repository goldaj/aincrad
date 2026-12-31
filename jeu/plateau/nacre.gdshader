shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
// Calcaire, prismes de spath et perles sur une même veine humide.
// La couleur de chaque facette et le rang dans le prisme sont sculptés.
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform float profondeur;
varying vec3 monde;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}
void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if (!FRONT_FACING) {
		NORMAL=-NORMAL;
		n=-n;
	}
	vec3 regard=normalize(CAMERA_POSITION_WORLD-monde);
	vec2 q=monde.xz+monde.y*vec2(.34,-.67);
	vec2 strates=vec2(monde.x*.114+monde.z*.71,monde.y);
	vec3 masquer=pow(abs(n),vec3(3.1));
	masquer/=max(.001,dot(masquer,vec3(1.)));
	vec2 peau=texture(bruit,q*.0087).rg-vec2(.5);
	float v=texture(bruit,q*.032+.164*peau).r;
	float veine=texture(bruit,vec2(q.x*.087,q.y*.093)+.396*peau+.22*v).r;
	float trait=texture(bruit,strates*vec2(.033,.162)+.37*v+.21*peau).r;
	float sec=smoothstep(.86,2.117,monde.y+veine*.56);
	float bord=pow(1.-clamp(dot(n,regard),.0,1.),2.6);
	float loin=length(VERTEX);
	float sous_voute=max(profondeur,1.-smoothstep(.1,.73,v));
	vec3 bleu=vec3(.029,.693,.91);
	vec3 ton=COLOR.rgb;
	float rythme=sin(dot(monde,vec3(.387,.29,.45))+.82*TIME);
	float ressac=(.5+.5*cos(veine*21.05+strates.x*.81+monde.y*4.49-TIME*1.1))*.5;
	if(UV2.x>24.5 && UV2.x<25.5) {
		float coeur=max(.0,UV2.y);
		float etincelle=smoothstep(.691,.947,trait)*.36;
		vec3 pierre=ton*(.68+.46*veine+.32*rythme);
		ALBEDO=ton*.58;
		SPECULAR=.84;
		ROUGHNESS=.144;
		METALLIC=.117;
		EMISSION=pierre*(.19+.23*bord+coeur*.428+etincelle)
			+vec3(.119,.174,.19)*coeur*bord;
	} else if(UV2.x>6.5 && UV2.x<7.5) {
		ALBEDO=ton*.447;
		EMISSION=ton*(1.15+.283*rythme+.221*bord);
		ROUGHNESS=.36;
	} else {
		vec2 u=monde.zy*.127+peau*.186;
		vec2 t=monde.xz*.176+peau*.159;
		vec2 w=monde.xy*.094+peau*.177;
		Surface sx=scan(7.,u,dFdx(u),dFdy(u));
		Surface sy=scan(7.,t,dFdx(t),dFdy(t));
		Surface sz=scan(7.,w,dFdx(w),dFdy(w));
		vec3 teinte=sx.albedo*masquer.x+sy.albedo*masquer.y+sz.albedo*masquer.z;
		vec3 delta=vec3(.0,sx.pente.y,sx.pente.x)*masquer.x+
			vec3(sy.pente.x,.0,sy.pente.y)*masquer.y+vec3(sz.pente.x,sz.pente.y,.0)*masquer.z;
		vec3 lavis=mix(vec3(.58,.631,1.),vec3(.579,.953,.944),v);
		float c=smoothstep(.571,.76,.55*v+.62*trait+.09*veine);
		vec3 calcite=ton*lavis*(.073+.568*teinte)*(.63+.65*veine+.41*trait);
		float lichen=smoothstep(.543,.859,v+.081*trait)*smoothstep(.579,.722,veine);
		float eau=(1.-smoothstep(1.53,4.7,monde.y))*(.36+.19*rythme+.45*ressac);
		ALBEDO=calcite*(.781+.22*sec);
		EMISSION=calcite*(.056+.23*c+.152*eau)*(.62+.44*sous_voute)
			+bleu*(lichen*.049+.005*eau+.042*eau*c);
		NORMAL=normalize(NORMAL+.464*mat3(VIEW_MATRIX)*delta);
		SPECULAR=.59;
		ROUGHNESS=.334+.48*sec-.088*trait;
		AO=mix(.581,1.,v);
	}
	// La lueur de la caverne se diffuse sans éclairer le lit à l’extérieur.
	FOG=vec4(.014,.104,.152,profondeur*.71*smoothstep(8.,124.,loin));
}

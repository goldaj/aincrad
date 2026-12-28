shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://rendu/air.gdshaderinc"
#include "res://plateau/hauts_sol.gdshaderinc"
uniform sampler2D feuillage : source_color, filter_linear_mipmap,repeat_disable;
uniform sampler2D ecorce : source_color, filter_linear_mipmap,repeat_enable;
uniform sampler2D ramures : source_color, filter_linear_mipmap,repeat_disable;
uniform float vent=1.;
uniform float portee=10.7;
uniform float plein_detail=0.;
uniform vec2 portees_bois=vec2(78.,286.);
uniform vec2 fondus=vec2(7.7,17.49);
varying flat vec2 part;
varying flat vec3 teinte_bois;
varying vec3 monde;
varying flat float touche;
varying float lumiere;
void vertex() {
	// Le même centre de ramure sert à chaque instance aux trois degrés.
	// Le passage ne dépend ni de la lumière ni de la position de chaque œil.
	vec3 ramure=MODEL_MATRIX[3].xyz+2.*MODEL_MATRIX[1].xyz;
	float ecart=length(MAIN_CAM_INV_VIEW_MATRIX[3].xyz-ramure);
	vec2 part_avant=1.-smoothstep(-fondus,fondus,vec2(ecart)-portees_bois);
	part=INSTANCE_CUSTOM.w<.5 ? vec2(.0,part_avant.x) :
		(INSTANCE_CUSTOM.w<1.5 ? part_avant : vec2(part_avant.y,1.));
	teinte_bois=INSTANCE_CUSTOM.rgb;
	touche=round(UV2.x);
	vec3 rel=mat3(MODEL_MATRIX)*VERTEX;
	lumiere=.481+.39*max(.0,dot(normalize(rel+vec3(0.,2.,0.)),soleil))+.158*sin(3.*VERTEX.y);
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz;
	if (touche<11. && VERTEX.y<.239) {
		// Fléchir les extrémités des racines sans déplacer le départ du tronc.
		float sol=hauteur_balcon(jardin_haut(monde.xz));
		float base=hauteur_balcon(jardin_haut(MODEL_MATRIX[3].xz));
		float dy=clamp(sol-base,-.46,.46)*(1.-smoothstep(.021,.239,VERTEX.y));
		VERTEX.y+=dy/length(MODEL_MATRIX[1].xyz);
		monde.y+=dy;
	}
	if (touche>=11.) VERTEX.x+=UV2.y*vent*sin(TIME*1.6-.814*monde.x-.424*monde.z);
	if (part.y<=part.x) VERTEX=vec3(0.);
}

void fragment() {
	// Un seul niveau contribue à chaque échantillon de l'écran.
	if (part.x>.0 || part.y<1.) {
		float d=fract(52.982*fract(dot(floor(FRAGCOORD.xy),vec2(.06711056,.00583715))));
		if (d<part.x || d>=part.y) discard;
	}
	vec3 ton=COLOR.rgb;
	ALPHA=1.;
	if (touche>=11.) {
		float distance_branche=max(.0,length(CAMERA_POSITION_WORLD-monde)-plein_detail);
		if(distance_branche<portee*.71 || abs(dot(NORMAL,VIEW))<.223*(1.-smoothstep(39.,92.,distance_branche))) discard;
		vec4 feuilles;
		if (touche>=30.) {
			vec2 coin=vec2(mod(touche,2.),step(31.5,touche))*.5;
			feuilles=texture(ramures,coin+.003+UV*.494);
		} else {
			feuilles=texture(feuillage,.003+UV*.494);
		}
		ton*=feuilles.rgb*vec3(.692,1.254,.789)*teinte_bois;
		ALPHA=feuilles.a*smoothstep(portee*.71,portee*.978,distance_branche);
		vec3 haut=mat3(VIEW_MATRIX)*vec3(0.,1.,0.);
		NORMAL=normalize(haut+.576*NORMAL*(FRONT_FACING?1.:-1.));
		BACKLIGHT=ton*.325;
	} else {
		ton*=texture(ecorce,UV).rgb*vec3(2.4,2.1,2.236);
	}
	ALPHA_SCISSOR_THRESHOLD=.173;
	ALBEDO=ton*(.673+.423*lumiere);
	ROUGHNESS=.96;
	FOG=aerien(length(monde-CAMERA_POSITION_WORLD),monde-CAMERA_POSITION_WORLD);
}

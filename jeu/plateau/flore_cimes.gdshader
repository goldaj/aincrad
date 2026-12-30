shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://plateau/flore_vent.gdshaderinc"
#include "res://plateau/flore_relief.gdshaderinc"
#include "res://plateau/flore_pays.gdshaderinc"
#include "res://plateau/flore_racines.gdshaderinc"
#include "res://plateau/brumes_rovia.gdshaderinc"
uniform bool au_bord_des_lacs=false;
uniform sampler2D feuillage : source_color,filter_linear_mipmap,repeat_disable;
uniform sampler2D ramures : source_color,filter_linear_mipmap,repeat_disable;
uniform sampler2DArray pigments : source_color,filter_linear_mipmap,repeat_enable;
uniform bool cimes=false;
varying vec3 nuance;
varying vec2 ancrage;

void vertex() {
	vec3 pied=MODEL_MATRIX[3].xyz;
	float r=max(.01,length(MODEL_MATRIX[0].xyz));
	float h=INSTANCE_CUSTOM.w;
	float dist=distance_flore(MAIN_CAM_INV_VIEW_MATRIX[3].xyz,pied,r,h);
	espece=round(UV2.x);
	hasard=choix_flore(pied.xz);
	croissance=.0;
	monde=pied;
	nuance=COLOR.rgb;
	ancrage=vec2(0.,-.1);
	rameau=vec3(.0,1.,.0);
	bool sans_pousse=abs(UV2.y+1.)<.5 && hasard<.494;
	float debut=relais_bouquet(relais.x,UV2.y);
	if (dist<debut || dist>=relais.y || sans_pousse) {
		VERTEX=vec3(0.);
	} else {
		if (cimes) {
			VERTEX.y*=h/(2.696*length(MODEL_MATRIX[1].xyz));
			if (espece>=11.) nuance=INSTANCE_CUSTOM.rgb*vec3(1.364,1.311,1.152);
		}
		vec3 rel=mat3(MODEL_MATRIX)*VERTEX;
		if (!cimes && espece>=11.) ancrage.x=1.-smoothstep(11.,44.,dist-plein_detail);
		croissance=clamp(rel.y/max(.1,h),.0,1.2);
		rameau=normalize(vec3(rel.x,.53*r+.29*rel.y,rel.z));
		vec3 mouvement=courbure_flore(pied+rel,rel.y,h,hasard);
		bool souche=!cimes && espece==5. && UV2.y>.5;
		bool rejet=!cimes && espece==46. && UV2.y>4.5;
		if (souche || rejet) {
			float ornee;
			float e=max(.01,length(MODEL_MATRIX[1].xyz));
			VERTEX=collet_flore(VERTEX,UV2.y,pied,rel.xz,e,ornee);
			ancrage=vec2(ornee,rel.y);
			if (souche) mouvement*=smoothstep(.0,.184,rel.y/e);
			if (rejet) {
				float flexion=.019*smoothstep(.0,.177,rel.y/e);
				mouvement.xz+=oscillation(pied+rel,flexion,vent,TIME);
				if (suspendu) mouvement=vec3(.0);
			}
		}
		VERTEX.xz+=vec2(dot(MODEL_MATRIX[0].xyz,mouvement)/(r*r),
			dot(MODEL_MATRIX[2].xyz,mouvement)/dot(MODEL_MATRIX[2].xyz,MODEL_MATRIX[2].xyz));
		monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	}
}

void fragment() {
	vec3 ton=nuance;
	float a=1.;
	if (espece==46. && UV2.y>4.5) {
		ton*=teinte_levee(UV.y,ancrage.x,hasard);
		NORMAL=normalize(mat3(VIEW_MATRIX)*rameau+.68*NORMAL*(FRONT_FACING?1.:-1.));
		BACKLIGHT=ton*.353;
	} else if (espece>=11.) {
		vec4 feuilles;
		if (espece>=30.) {
			vec2 coin=vec2(mod(espece,2.),step(31.5,espece))*.5;
			feuilles=texture(ramures,coin+.003+UV*.494);
		} else {
			feuilles=texture(feuillage,.003+UV*.494);
		}
		a=feuilles.a;
		// À la relève des feuilles en volume, conserver de petites fenêtres
		// sur le ciel. La couverture se referme à mesure que le bois s'éloigne.
		if (a<.213+.192*ancrage.x) discard;
		float grain=.547+dot(feuilles.rgb,vec3(.271,.957,.12));
		ton*=dominante_flore(hasard)*grain;
		vec3 degrade=mix(vec3(.318,.484,.567),vec3(1.186,1.282,.924),smoothstep(.108,1.09,croissance));
		vec3 proche=mix(vec3(.408,.613,.739),vec3(1.139,1.139,.964),smoothstep(.08,.981,croissance));
		ton*=mix(degrade,proche,ancrage.x);
		if (espece==33.) ton=mix(ton,vec3(.99,.713,.657),smoothstep(.429,.671,feuilles.r));
		NORMAL=normalize(mat3(VIEW_MATRIX)*rameau+.38*NORMAL*(FRONT_FACING?1.:-1.));
		BACKLIGHT=ton*.325;
	} else {
		vec3 bois=texture(pigments,vec3(UV+vec2(hasard,.19*hasard),1.)).rgb;
		ton*=vec3(.33)+bois*vec3(4.22,4.4,4.751);
		if (UV2.y>.5) ton=pied_moyen(ton,bois,ancrage.y,ancrage.x,hasard);
	}
	ALBEDO=ton*mix(vec3(1.),vec3(1.121,.944,.84),soir);
	ALPHA=a;
	ALPHA_SCISSOR_THRESHOLD=.213;
	ROUGHNESS=.96;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	if (au_bord_des_lacs) FOG=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,FOG);
}

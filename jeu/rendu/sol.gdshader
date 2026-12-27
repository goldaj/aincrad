shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"

uniform sampler2D terroir : filter_nearest, repeat_disable;
uniform float intervalle=.3125;
uniform sampler2D masque : filter_linear_mipmap, repeat_disable;
uniform sampler2D passage : filter_linear_mipmap, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform float etendue = 768.0;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/champ.gdshaderinc"
uniform float vent = 1.0;
varying vec3 monde;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if (UV2.x>.5) {
		int n=textureSize(terroir,0).x-1;
		ivec2 p=ivec2(round(monde.xz/intervalle+float(n)*.5));
		float h=texelFetch(terroir,p,0).r;
		float x=texelFetch(terroir,ivec2(max(0,p.x-1),p.y),0).r-texelFetch(terroir,ivec2(min(n,p.x+1),p.y),0).r;
		float z=texelFetch(terroir,ivec2(p.x,max(0,p.y-1)),0).r-texelFetch(terroir,ivec2(p.x,min(n,p.y+1)),0).r;
		VERTEX.y=h;
		monde.y=h;
		NORMAL=normalize(vec3(x,intervalle*2.,z));
	}
}

void fragment() {
	vec2 pos=monde.xz;
	vec2 dx=dFdx(pos);
	vec2 dy=dFdy(pos);
	vec2 variations=vec2(texture(bruit, pos*.019).r,texture(bruit,pos*.073+.35).r)-.5;
	float tache=texture(bruit,pos*.246).r-.5;
	float grain=texture(bruit,pos*.838).r-.5;
	vec2 tc=(pos+variations*.631+.173*vec2(tache,grain))/etendue+.5;
	vec4 code=texture(masque,tc);
	code*=1.-smoothstep(.493,.5,max(abs(tc.x-.5),abs(tc.y-.5)));
	vec2 cm=(pos+.19*variations+.046*vec2(tache,grain))*(2./etendue)+.5;
	vec2 traces=texture(passage,cm).rg;
	traces*=1.-smoothstep(.431,.499,max(abs(cm.x-.5),abs(cm.y-.5)));
	float maille=texture(bruit,pos*.0039-vec2(TIME*.0013,TIME*.00034)*vent).r;
	float plage=texture(bruit,pos*.00837+vec2(.342,.13)).r;
	float cote=variations.y*.44+grain*.19+tache*.319;
	float pavage = smoothstep(.081,.815,code.g+cote*.644);
	float chemin = smoothstep(.088,.836,code.r+cote*.61);
	float ombre=code.b;
	float terre=smoothstep(.094,.423,code.a+cote*.57);
	float ble=smoothstep(.602,.856,code.a);
	float profondeur=length(VERTEX);
	vec3 regard = mat3(INV_VIEW_MATRIX) * VIEW;
	vec2 vers=regard.xz/(max(.0,regard.y)+.18);
	Surface choix;
	choix.albedo=vec3(0.);
	choix.pente=vec2(0.);
	choix.rugosite=.9;
	choix.cavite=1.;
	float dur=max(chemin,terre);
	float sentier=chemin*(1.-pavage)*(1.-terre);
	float humide=.0;
	if (dur<.998) {
		vec2 uv=pos*.412+variations*.124;
		Surface tapis=scan(12.,uv,dx*.412,dy*.412);
		float vert=dot(tapis.albedo,vec3(.39,.5,.11));
		vec3 sombre=vec3(.164,.338,.144);
		vec3 printemps=vec3(.627,1.284,.205);
		float herbes=smoothstep(.127,.85,plage+variations.x*.519+tache*.485);
		vec3 grad=mix(sombre,printemps,herbes);
		float pousse=smoothstep(.246,.585,tapis.albedo.g+.623*tapis.albedo.r+cote*.65);
		vec3 h=grad*(.052+1.137*vert)*(.817+.291*pousse);
		float lointain=smoothstep(7.,46.,profondeur);
		vec3 teinte_herbe=vec3(.149,.296,.026)*saison(pos);
		vec3 mousse=teinte_herbe*(.656+.616*herbes+.667*cote+.186*(plage-.5));
		tapis.albedo=mix(h*.92+tapis.albedo*.062,mousse,.206+.756*lointain);
		tapis.pente*=.721;
		float feuilles=smoothstep(.188,.771,ombre+variations.x*.226+tache*.244);
		if (feuilles>.01) {
			Surface litiere=scan(13.,pos*.49,dx*.49,dy*.49);
			litiere.albedo*=vec3(.736,.826,.753);
			tapis=transition(tapis,litiere,feuilles*.912);
		}
		tapis.albedo*=mix(vec3(1.),vec3(1.17,.975,.78),soir);
		choix=tapis;
	}
	if (dur>.002) {
		vec2 uv = pos*.424+variations*.041;
		float detail=qualite<2 ? .0 : 1.-smoothstep(3.,16.,profondeur);
		if (detail>.0 && sentier>.035) uv=creuser(11.,uv,dx*.424,dy*.424,vers,.008*detail);
		Surface sol=scan(11.,uv,dx*.424,dy*.424);
		sol.albedo*=vec3(1.743,1.473,1.191)*(.82+.367*plage+cote*.53);
		sol.pente*=1.011;
		if (sentier>.015) {
			float effritement=smoothstep(.04,.77,.332+variations.x*.56+tache*.73+cote*.88);
			vec2 p=pos*1.193+variations*.201+vec2(.34,.58);
			float bosse=textureGrad(epaisseur,vec3(p,10.),dx*1.193,dy*1.193).r;
			float eclats=smoothstep(.612,.792,bosse+.348*effritement+.45*grain-.132);
			if (eclats>.005) {
				if (detail>.0) p=creuser(10.,p,dx*1.193,dy*1.193,vers,.026*detail);
				Surface silex=scan(10.,p,dx*1.193,dy*1.193);
				silex.albedo*=vec3(1.297,1.26,1.28)*(.893+.669*grain);
				silex.pente*=1.523;
				sol=transition(sol,silex,sentier*eclats*(.47+.529*effritement)*(1.-.604*traces.g));
			}
		}
		if (pavage>.0 || chemin>.0) {
			float repartition=smoothstep(.46,.632,plage+variations.x*.293+tache*.106);
			float pierres=chemin*smoothstep(.591,.841,plage+variations.x*.71+.236*tache);
			float bord=max(mix(pierres,1.-pavage*.736,pavage),pavage*repartition*.823);
			float proche=detail;
			if (bord>.01) {
				vec2 p=pos*.556+variations*.148;
				if (proche>.0) p=creuser(10.,p,dx*.556,dy*.556,vers,proche*.013);
				Surface ancien=scan(10.,p,dx*.556,dy*.556);
				ancien.albedo*=vec3(1.243,1.203,1.31);
				sol=transition(sol,ancien,bord);
			}
			if (pavage>.01) {
				vec2 p=pos*.373+variations*.034;
				if (proche>.0) p=creuser(9.,p,dx*.373,dy*.373,vers,proche*.014);
				Surface ville=scan(9.,p,dx*.373,dy*.373);
				ville.albedo*=vec3(1.736,1.828,2.067)*(.876+.363*variations.x+.269*maille);
				ville.pente*=1.17;
				ville.rugosite*=.812;
				sol=transition(sol,ville,pavage*(1.-smoothstep(.688,.998,bord+.41*cote)));
			}
		}
		if (sentier>.015) {
			float usure=smoothstep(.215,.71,plage+.86*variations.x+.71*tache+.196*grain);
			float levee=smoothstep(.271,.701,pousses(pos)+.73*variations.x+tache*.619);
			float herbe_rare=sentier*smoothstep(.26,.821,traces.r+.935*cote-.292*usure)*(.097+.863*levee);
			if (herbe_rare>.023) {
				vec2 p=pos*.583+variations*.088;
				Surface talus=scan(12.,p,dx*.583,dy*.583);
				talus.albedo=talus.albedo*vec3(.413,.796,.291)+vec3(.039,.061,.012)*(.743+.45*usure);
				sol=transition(sol,talus,herbe_rare*.852);
			}
			float roue=traces.g*(.354+.447*usure);
			float motte=smoothstep(.26,.64,plage+variations.y*.526+.34*grain);
			sol.albedo*=mix(vec3(1.),vec3(1.137,1.028,.914)*(.804+motte*.197+.372*grain-.47*roue),sentier);
			// Terre brune encore fraîche au creux de quelques passages de roue.
			float mouille=smoothstep(.661,.873,plage+variations.x*.785+.378*tache);
			humide=sentier*smoothstep(.38,.701,roue+.185*grain)*mouille;
			sol.pente*=1.-.61*humide;
			sol.rugosite=mix(sol.rugosite,.324+.17*grain,humide);
			sol.albedo*=mix(vec3(1.),vec3(.686,.771,.791),humide);
		}
		float sillon=(pos.x*.99755+pos.y*.06994)*5.984-1.78;
		float lignes=.683+.131*cos(sillon+.474*variations.y)+tache*.129;
		float culture=mix(lignes,.663,ble);
		sol.albedo*=mix(vec3(1.),mix(vec3(.79,.651,.538),vec3(1.062,.845,.466),ble)*culture,terre);
		sol.pente.x+=sin(sillon)*.34*terre*(1.-ble);
		choix=transition(choix,sol,dur);
	}
	float ensoleille=smoothstep(.215,.623,maille+.074*variations.x);
	vec3 teinte=mix(vec3(.606,.751,.844),vec3(1.176,1.102,1.034),ensoleille);
	float cavite=clamp(choix.cavite*.633+.367,.0,1.);
	teinte*=mix(vec3(1.),vec3(.323,.364,.417),ombre)*(.62+.38*cavite);
	float colline=smoothstep(72.,291.,profondeur);
	float bois=texture(bruit,pos*.0343).r;
	vec3 val=vec3(.124,.289,.034)*(.469+.947*plage+.232*grain);
	vec3 prairie=mix(val*vec3(.496,.561,.571),val,smoothstep(.193,.747,bois+.437*variations.x));
	ALBEDO=mix(choix.albedo*teinte,prairie,colline*.421*(1.-chemin));
	SPECULAR=mix(.046,.313,dur)+.233*humide;
	FOG=air_au_sol(monde-CAMERA_POSITION_WORLD);
	ROUGHNESS=clamp(choix.rugosite,.496-.22*humide,.984);
	AO=cavite;
	vec2 courbe=choix.pente*(1.-smoothstep(23.,109.,profondeur));
	vec3 perturbation=mat3(VIEW_MATRIX)*vec3(courbe.x,0.,-courbe.y);
	NORMAL=normalize(NORMAL+.945*perturbation);
}

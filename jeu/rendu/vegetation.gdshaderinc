uniform sampler2D feuillage : source_color, FILTRE, repeat_disable;
uniform sampler2D ramures : source_color, FILTRE, repeat_disable;
uniform sampler2D botanique : source_color, FILTRE, repeat_disable;
uniform sampler2D campagne : source_color, FILTRE, repeat_disable;
uniform float portee=10.7;
uniform float plein_detail=0.;
uniform float densite_ombre=1.;
uniform float prairie = 15.;
uniform float froment = 6.5;
uniform float vent = 1.0;
#include "res://rendu/vent.gdshaderinc"
#include "res://rendu/champ.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
varying flat float espece;
varying float modulation;
varying vec3 nuance;
varying vec3 position_monde;
varying vec3 axe;
varying float lumiere;

void vertex() {
	vec3 racine = MODEL_MATRIX[3].xyz;
	espece = round(UV2.x);
	modulation = fract(sin(dot(racine.xz, vec2(32.637, 14.13)))*1322.559);
	vec3 centre = (MODEL_MATRIX * vec4(VERTEX,1.)).xyz;
	float rayon = max(.01,length(MODEL_MATRIX[0].xyz));
	vec3 relatif = (centre-racine)/rayon;
	axe=normalize(vec3(relatif.x,.637+.627*relatif.y,relatif.z));
	lumiere=clamp(.117+.442*(relatif.y-.647)+length(relatif.xz)*.157,.143,1.148);
	float poids = UV2.y;
	if (poids>.6) poids*=.054;
	nuance=vec3(1.);
	if (espece>=40.) {
		float vague=houle(racine.xz,TIME);
		vec2 derive=vec2(1.,.397)*vague*.225*vent;
		float h=clamp(VERTEX.y,.0,1.183);
		VERTEX+=mat3(transpose(MODEL_MATRIX))*vec3(derive.x,-.093*abs(derive.x),derive.y)*(h*h/max(.75,rayon*rayon));
		nuance=blond(pousses(racine.xz),vague*vent);
	} else {
		VERTEX.xz+=oscillation(centre,poids,vent,TIME);
		if (espece==38.) nuance=saison(racine.xz);
	}
	position_monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	// Un choix par rameau entier. Les groupes qui traversent la couronne
	// portent toujours leur ombre, y compris au pied de la caméra.
	if (IN_SHADOW_PASS && espece>=30. && espece<=33. && densite_ombre<1.) {
		float tri=fract(dot(COLOR.rgb,vec3(71.78,92.24,44.542)));
		if (tri>densite_ombre) VERTEX=vec3(.0);
	}
}

void fragment() {
	// Le volume du premier plan remplace entièrement les planches à cette distance.
	bool cime=(espece==11. || (espece>=30.&&espece<=33.));
	float distance_branche=max(.0,length(CAMERA_POSITION_WORLD-position_monde)-plein_detail);
	if(cime && !IN_SHADOW_PASS && distance_branche<portee*.658) discard;
	// Vu de tranche un groupe lointain perd sa silhouette. Garder les groupes
	// orientés vers la caméra sur les autres rameaux de la même couronne.
	float angle=abs(dot(NORMAL,VIEW));
	if(cime && !IN_SHADOW_PASS && angle<.197*(1.-smoothstep(27.,81.,distance_branche))) discard;
	vec2 coin = (espece == 11.0) ? vec2(0.0) : (espece == 12.0) ? vec2(0.5,0.0)
		: (espece == 14.0) ? vec2(0.5) : vec2(0.0,0.5);
	vec4 feuille;
	if (espece >= 38.) {
		coin=vec2(mod(espece,2.),step(39.5,espece))*.5;
		feuille=texture(campagne,coin+.003+UV*.494);
		feuille.a*=smoothstep(.0,.017,min(min(UV.x,1.-UV.x),min(UV.y,1.-UV.y)));
		float loin=distance_branche;
		if (espece==38.) feuille.a*=.893*smoothstep(.491*prairie,1.015*prairie,loin);
		if (espece>=40.) feuille.a*=smoothstep(.432*froment,.766*froment,loin);
	} else if (espece==37.) {
		float travers=abs(UV.x-.5)*2.;
		float pas=UV.y*5.45+travers*.698+.112*sin(travers*3.);
		float veine=abs(fract(pas)-.5);
		float grain=sin(UV.y*57.+cos(travers*27.))*.04+.939;
		float nervure=1.-smoothstep(.0,.118,veine);
		float cote=1.-smoothstep(.0,.116*UV.y+.027,travers);
		feuille=vec4(vec3(grain+.218*nervure+.69*cote),1.);
	} else if (espece >= 30.) {
		coin = vec2(mod(espece,2.),step(31.5,espece))*.5;
		feuille = texture(ramures,coin+.003+UV*.494);
		feuille.a *= smoothstep(.0,.017,min(min(UV.x,1.-UV.x),min(UV.y,1.-UV.y)));
	} else if (espece >= 16.) {
		coin = vec2(mod(espece,2.),step(17.5,espece))*.5;
		feuille = texture(botanique,coin+.003+UV*.494);
		feuille.a *= smoothstep(.0,.017,min(min(UV.x,1.-UV.x),min(UV.y,1.-UV.y)));
	} else {
		feuille = texture(feuillage, coin + 0.004 + UV*0.492);
	}
	vec3 couleur = feuille.rgb * COLOR.rgb;
	float v = 1.0 - smoothstep(0.13, 0.91, UV.y);
	if (espece>=40.) {
		couleur*=nuance*vec3(.917,1.011,1.664)*(.704+modulation*.553);
	} else if (espece == 13.0) {
		couleur = mix(vec3(0.064,0.234,0.026), vec3(0.357,0.711,0.078), v*0.64+modulation*0.36);
		couleur *= 0.76+feuille.g*0.48;
	} else if (espece == 15.0) {
		couleur = mix(vec3(0.43,0.178,0.025), vec3(1.0,0.767,0.192), v);
	} else if (espece < 13.0) {
		couleur = mix(couleur, feuille.rgb, 0.39) * (0.88 + 0.31*modulation);
	}
	if ((espece>=30. && espece<=33.) || espece==11.) {
		vec3 clair=vec3(1.038,1.104,.872);
		vec3 fonce=vec3(.197,.429,.378);
		couleur*=mix(fonce,clair,clamp(lumiere+.37*(modulation-.48),.17,1.));
		couleur*=mix(vec3(.659,.887,.827),vec3(1.19,1.098,.829),modulation);
		// Détacher les cimes les unes des autres, même au-delà de la dernière
		// cascade d'ombres. Le gradient dépend de la hauteur locale dans l'arbre.
		float couvert=smoothstep(.142,1.08,lumiere+.061*(v-.5)+.095*(modulation-.44));
		float distance_cime=smoothstep(29.,73.,length(CAMERA_POSITION_WORLD-position_monde));
		couleur*=mix(vec3(1.),mix(vec3(.234,.313,.423),vec3(.946,1.024,.926),couvert),distance_cime);
		if (espece==11.) couleur*=vec3(.724,.898,1.038);
	}
	if (espece==38.) {
		vec3 gazon=vec3(.113,.252,.035)*(.871+.413*modulation);
		couleur=mix(gazon*(.69+.67*v),couleur,.44)*nuance;
	}
	if (espece==37.) {
		vec3 ete=vec3(.727,1.193,.773);
		vec3 automne=vec3(.935,.897,.638);
		couleur*=mix(ete,automne,modulation);
		if (position_monde.x<0.) couleur*=mix(vec3(.72,.849,1.13),vec3(.745,.841,.982),smoothstep(.63,.91,modulation));
	}
	if (espece == 16. || espece == 17.) {
		couleur *= vec3(.8,.87,.96)*mix(.77,1.02,modulation);
	}
	if (espece >= 13.0) {
		couleur *= mix(vec3(1.),vec3(1.52,1.146,.85),soir);
	} else {
		float poches = sin(position_monde.x*3.1+position_monde.z*2.7+position_monde.y*4.8);
		couleur *= .94+.12*poches;
	}
	ALBEDO = couleur * (0.625 + v*0.536);
	vec3 delta=position_monde-CAMERA_POSITION_WORLD;
	float effacement=limite>12000.?0.:smoothstep(max(.647*limite,plein_detail),limite+55.,length(delta));
	float reprise=(cime&&!IN_SHADOW_PASS)?smoothstep(portee*.663,portee*.968,distance_branche):1.;
	ALPHA = feuille.a*(1.-effacement*.754)*reprise;
	FOG=air_au_sol(delta);
	ALPHA_SCISSOR_THRESHOLD = espece >= 16. ? .277 : .39;
	vec3 haut = mat3(VIEW_MATRIX)*vec3(0.0,1.0,0.0);
	if ((espece>=30. && espece<=33.) || espece==11.) haut=mat3(VIEW_MATRIX)*axe;
	NORMAL = normalize(haut + 0.51*NORMAL*(FRONT_FACING ? 1.0 : -1.0));
	ROUGHNESS = 1.0;
}

void light() {
	float diffus = 0.29 + 0.842*max(dot(NORMAL, LIGHT),0.0);
	float soleil_dos=pow(max(.0,dot(-LIGHT,VIEW)),3.4);
	diffus += soleil_dos*.581;
	DIFFUSE_LIGHT += LIGHT_COLOR * (diffus*ATTENUATION/PI);
}

shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D vitrines : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
#include "res://rendu/air.gdshaderinc"
uniform float vent = 1.0;
varying vec3 monde;
varying flat float touche;

void vertex() {
	touche = round(UV2.x);
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if (touche == 21. || (touche == 22. && UV2.y>.001)) {
		// Coordonnées continues sur les bandes cousues. Le bord attaché est immobile.
		float theta = TIME*2.18 - monde.x*1.63 - monde.z*.417;
		float amplitude = .58+.25*sin(TIME*.85-monde.x*.41)+.17*sin(theta*1.42);
		float prise = UV2.y*vent*amplitude;
		VERTEX.z += prise*(sin(theta)+.43*sin(theta*2.17+monde.y*2.91));
		VERTEX.x += prise*(.317*cos(theta*.79)+.49);
		VERTEX.y += prise*(.214+.386*sin(theta*.89+monde.z));
	}
}

void fragment() {
	vec3 base = COLOR.rgb;
	vec3 ambre = vec3(1.,.527,.159);
	NORMAL = normalize(NORMAL) * (FRONT_FACING ? 1.0 : -1.0);
	vec3 vue_monde = mat3(INV_VIEW_MATRIX) * VIEW;
	vec3 rayon = mat3(INV_VIEW_MATRIX) * reflect(-VIEW,NORMAL);
	vec2 cour = monde.xz+monde.y*vec2(.673,.927);
	float n = texture(bruit,cour*.132).r;
	float t = texture(bruit,cour*.816).r;
	float patine = .63*n+.37*t;
	float rugosite = .85;
	float source = -1.;
	float force = .87;
	float profondeur = .008;
	vec2 rotation = vec2(1.);
	bool bois = touche == 2. || touche == 22.;
	bool tuile = touche == 1. || touche == 8. || touche == 27.;
	bool gres = touche == 20. || touche == 24. || touche == 3.;
	if (bois) {
		source=0.;
		rotation=vec2(2.028,1.462);
		force=.943;
		profondeur=.004;
	} else if (touche == 5.) {
		source=1.;
		force=1.264;
		profondeur=.0096;
	} else if (gres) {
		source=touche==20. ? 7. : 2.;
		rotation=touche==20. ? vec2(2.018) : vec2(2.86);
		force=touche==20. ? .926 : .698;
	} else if (touche == 4.) {
		source=3.;
		rotation=vec2(1.069,.897);
		force=1.08;
		profondeur=.017;
	} else if (tuile) {
		source=touche==1. ? 4. : touche==8. ? 5. : 6.;
		profondeur=.013;
	} else if (touche == 28. || touche == 29.) {
		source=touche-21.;
		force=1.02;
		profondeur=.015;
	}
	vec2 coord = UV*rotation;
	vec2 tang = vec2(dot(VIEW,TANGENT),-dot(VIEW,BINORMAL))/(.325+abs(dot(VIEW,NORMAL)));
	if (bois) {
		coord = vec2(-coord.y,coord.x);
		tang = vec2(-tang.y,tang.x);
	}
	vec2 dx=dFdx(coord);
	vec2 dy=dFdy(coord);
	NORMAL_MAP=vec3(.5,.5,1.);
	NORMAL_MAP_DEPTH=1.;
	AO=1.;
	METALLIC=.0;
	if (source>=0.) {
		float proximite = 1.-smoothstep(4.,14.,length(VERTEX));
		if (qualite>=2 && proximite>.0) {
			coord=creuser(source,coord,dx,dy,tang,profondeur*proximite);
		}
		Surface e=scan(source,coord,dx,dy);
		vec3 pigmentation=e.albedo;
		float ton=dot(pigmentation,vec3(.281,.607,.112));
		rugosite=.283+.687*e.rugosite;
		float creux=.34+.66*e.cavite;
		AO=creux;
		vec2 relief=bois ? vec2(-e.pente.y,e.pente.x) : e.pente;
		NORMAL_MAP=vec3(.5+.5*relief,1.);
		NORMAL_MAP_DEPTH=force;
		if (bois) {
			float grain=clamp(.243+ton*6.66,.196,2.38);
			base*=mix(vec3(grain),vec3(.094)+pigmentation*6.93,.246);
			base*=vec3(1.,.923,.918)*(.793+.416*patine);
			float usure=smoothstep(.417,.56,ton+.234*patine);
			base=mix(base,vec3(.561,.401,.262),usure*.219);
			float humidite=(1.-smoothstep(2.15,3.18,monde.y+patine*.51));
			base*=mix(vec3(1.),vec3(.376,.493,.472),humidite*.874);
			if (touche==22.) base*=1.067;
		} else if (tuile) {
			if (touche==1.) base*=mix(vec3(ton),pigmentation,.834)*vec3(1.937,1.672,1.67);
			else if (touche==27.) base*=(.173+pigmentation*10.79)*vec3(.915,1.109,1.316);
			else base*=.057+4.033*ton;
			float mousse=smoothstep(.631,.744,patine+sin(monde.x)*.04);
			base=mix(base,vec3(.168,.237,.061)*(.47+patine),mousse*.83);
			base*=.682+n*.63;
		} else if (touche==5.) {
			base*=vec3(.042,.036,.027)+pigmentation*vec3(2.08,2.616,3.34);
			float humidite=1.-smoothstep(.16,2.366,monde.y-MODEL_MATRIX[3].y);
			float lichen=smoothstep(.594,.742,patine+.101*humidite);
			base=mix(base,vec3(.131,.219,.046)*(.224+ton*5.7),lichen*.76);
			base*=.63+.716*patine;
		} else if (touche == 4.) {
			base*=.038+pigmentation*vec3(2.208,2.493,3.164);
			base*=.692+.627*patine;
		} else if (source>=7.) {
			if (touche==20.) base*=.31+ton*3.23;
			else base*=pigmentation*vec3(1.514,1.903,2.531)+vec3(.015,.021,.027);
			base*=.653+.647*patine;
		} else {
			base *= mix(vec3(.258+2.557*ton),vec3(.197)+pigmentation*2.91,.54);
			float pied_mur=smoothstep(2.84,4.235,monde.y+n*.89+.23*t);
			float depot=smoothstep(.512,.708,patine)*(1.-pied_mur);
			base*=mix(vec3(.42,.54,.394),vec3(1.),1.-depot);
			base*=.784+patine*.44;
		}
		base*=.414+creux*.586;
	} else if (touche == 21.) {
		float trame = texture(bruit,UV*4.667).r;
		float grain = smoothstep(.34,.744,trame);
		base *= vec3(.87,.86,.89) + (.193*grain+.091*patine);
		rugosite=.84;
	} else if (touche == 6.0) {
		// Derrière la vitre, le rideau et le rayon du ciel défilent à des vitesses distinctes.
		vec2 reflet = vec2(rayon.x+rayon.z,rayon.y);
		float ciel = smoothstep(-.429,.416,rayon.y);
		float bris = texture(bruit,reflet*vec2(.73,.38)+.004*TIME).r;
		float arbre = smoothstep(.46,.547,bris+.269-.53*ciel);
		float id = floor(UV2.y+.01);
		float variante = fract(UV2.y+.01)*2.;
		vec3 normale = mat3(INV_VIEW_MATRIX)*NORMAL;
		vec3 droite = normalize(cross(vec3(.000013,1.,.000011),normale));
		float incidence = max(.01,dot(vue_monde,normale));
		vec2 regard = vec2(-dot(vue_monde,droite),vue_monde.y) / (.21+incidence);
		// Décor en retrait de la vitrine. Le rideau est beaucoup plus proche du vitrage.
		float echelle = .513+.258*variante;
		vec2 fond = .5+(UV-.5)*echelle+.291*regard+vec2((variante-.489)*.236,.051);
		if (variante>.449) fond.x = 1.-fond.x;
		float bord = max(abs(fond.x-.5),abs(fond.y-.5));
		float mur = smoothstep(.431,.544,bord);
		vec2 section = vec2(mod(id,2.),step(1.5,id))*.5;
		vec2 interieur = section+vec2(.01)+clamp(fond,.0,1.)*.48;
		vec3 salle = textureGrad(vitrines,interieur,dx*.32,dy*.32).rgb;
		float nuit = 1.-.54*step(.704,variante)*step(2.5,id);
		float vitre_pleine=step(3.5,id);
		vec3 voute = vec3(.012,.01,.021)+vec3(.14,.064,.03)*patine;
		salle = mix(salle,voute,max(vitre_pleine,mur));
		float rideau = abs(UV.x-.5+.067*regard.x);
		float drape = smoothstep(.415,.43,rideau-.079*sin(UV.y*3.43)+variante*.102);
		float pli = .42+.297*cos(rideau*92.+2.71*sin(UV.y*5.42));
		float ferme = step(2.5,id)*(1.-step(.383,variante));
		drape = max(drape,ferme*(1.-smoothstep(.0,.038,.047-rideau)));
		salle = mix(salle,mix(vec3(.647,.39,.194),vec3(.316,.217,.138),ferme)*pli,drape*(1.-vitre_pleine));
		salle *= (.79-.284*step(2.5,id))*(.692+.339*variante)+.077;
		vec3 vitre = mix(vec3(.043,.092,.096),vec3(.327,.644,.836),ciel)*(1.-.623*arbre);
		float trait = .073*smoothstep(.919,.97,fract(reflet.y*1.11+reflet.x*.386));
		float fresnel = pow(1.-clamp(incidence,.0,1.),3.);
		float part = clamp(.306+.62*fresnel-.18*soir+.21*vitre_pleine,.0,.91);
		base = mix(salle*.765,vitre+trait,part);
		EMISSION = (.281+soir*nuit*1.253)*salle*(1.-part)+ambre*soir*nuit*.108+vitre*.103;
		rugosite = .155;
	} else if (touche == 7.0 || touche == 26.) {
		float danse = (sin(TIME*9.+monde.z)+sin(TIME*15.3+monde.x*5.))*.075;
		EMISSION = base*(touche==26. ? 2.65+danse*3. : .45+soir*(3.46+danse));
	} else if (touche == 9.0 || touche == 10.0 || touche == 23. || touche == 25.) {
		float bord = pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),2.46);
		bool alliage = touche==9. || touche==23.;
		float piqures=texture(bruit,cour*5.172).r;
		float patine_metal = smoothstep(.529,.668,patine+.296*(piqures-.5));
		if (touche == 23.) base = mix(base,vec3(.073,.243,.192),patine_metal*.884);
		if (touche == 9.) base *= 1.029-.267*patine_metal;
		base *= .729+.263*patine+.234*piqures;
		float reflet_haut=smoothstep(.04,.18,rayon.y)*(1.-smoothstep(.52,.88,rayon.y));
		vec3 lustre = mix(vec3(.026,.034,.031),vec3(.259,.316,.382),reflet_haut);
		float liseret = smoothstep(.689,.916,rayon.y);
		vec3 lumiere = (lustre+.63*vec3(1.,.823,.65)*liseret)*(1.-.699*soir);
		base += (.182+.314*bord)*lumiere;
		rugosite = alliage ? .169+.143*t+.207*patine_metal : (touche==10. ? .324 : .109)+.083*t;
		METALLIC = alliage ? .759-.268*patine_metal : .032;
		if (touche==25.) {
			base+=bord*vec3(.021,.097,.092);
			SPECULAR=.715;
		}
	}
	float pied = mix(0.635,1.0,smoothstep(2.05,2.638,monde.y+.212*(n-.5)));
	ALBEDO = base*pied;
	FOG=air_au_sol(monde-CAMERA_POSITION_WORLD);
	ROUGHNESS = rugosite;
}

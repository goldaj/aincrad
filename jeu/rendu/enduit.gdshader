shader_type spatial;
render_mode cull_disabled, specular_disabled;

uniform sampler2D architecture : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D prairie : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D vitrines : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform float soir = 0.0;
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

vec3 teinte(sampler2D atlas, vec2 p, vec2 dec, vec2 dx, vec2 dy) {
	return textureGrad(atlas, dec + vec2(0.006) + fract(p)*0.488, dx*0.488, dy*0.488).rgb;
}

void fragment() {
	vec3 base = COLOR.rgb;
	vec2 dx = dFdx(UV);
	vec2 dy = dFdy(UV);
	vec3 ambre = vec3(1.,.527,.159);
	NORMAL = normalize(NORMAL) * (FRONT_FACING ? 1.0 : -1.0);
	vec3 vue_monde = mat3(INV_VIEW_MATRIX) * VIEW;
	vec3 rayon = mat3(INV_VIEW_MATRIX) * reflect(-VIEW,NORMAL);
	vec2 cour = monde.xz+monde.y*vec2(.673,.927);
	float n = texture(bruit,cour*.132).r;
	float t = texture(bruit,cour*.816).r;
	float patine = .63*n+.37*t;
	float rugosite = .92;
	if (touche == 1.0 || touche == 8.0) {
		vec3 tuile = teinte(architecture, UV, vec2(0.0), dx, dy);
		if (touche == 1.0) {
			base *= tuile * vec3(1.05, 1.35, 1.38);
		} else {
			base *= 0.18 + 1.69*dot(tuile, vec3(0.51, 0.34, 0.15));
		}
		float lichen = smoothstep(.605,.763,patine+sin(monde.x)*.04);
		base = mix(base,vec3(.21,.286,.07)*(.47+patine),lichen*.61);
		base *= .68+n*.59;
	} else if (touche == 2.0 || touche == 22.) {
		vec3 chene = teinte(architecture, UV, vec2(0.5, 0.0), dx, dy);
		float grain = dot(chene, vec3(0.5, 0.4, 0.1));
		float ombre = mix(.76,1.19,smoothstep(.25,.683,patine));
		float fibre = (.41+grain*1.82)*ombre;
		base *= vec3(1.023,.968,.965)*fibre;
		base += .022*smoothstep(.626,.734,t)*vec3(1.0,.789,.56);
		if (touche == 22.) base *= 1.02+.18*sin(UV.y*105.+n*9.2);
		rugosite = .728;
	} else if (touche == 3.0 || touche == 20. || touche == 24.) {
		vec3 mur = teinte(architecture, UV, vec2(0.0, 0.5), dx, dy);
		base *= mix(vec3(.534)+mur*.499,vec3(.224)+mur*.86,step(19.5,touche));
		float pied_mur = smoothstep(2.84,3.8,monde.y+n*.89+.23*t);
		float depot = smoothstep(.526,.698,patine)*(1.-pied_mur);
		base *= mix(vec3(.505,.65,.477),vec3(1.),1.-depot);
		base *= .855+patine*.312;
	} else if (touche == 4.0) {
		vec3 mur = teinte(architecture, UV, vec2(0.5, 0.5), dx, dy);
		base *= vec3(0.081, 0.098, 0.131) + mur*vec3(1.09, 1.24, 1.42);
		base *= .76+n*.47;
	} else if (touche == 5.0) {
		vec3 ecorce = teinte(prairie, UV, vec2(0.5), dx, dy);
		base *= vec3(.068,.033,.026) + ecorce*vec3(1.09,1.36,1.67);
		base = mix(base,vec3(.103,.158,.046),smoothstep(.597,.721,patine)*.74);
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
		float patine_metal = smoothstep(.552,.686,patine);
		if (touche == 23.) base = mix(base,vec3(.097,.284,.242),patine_metal*.91);
		base *= .87+.246*patine;
		base += smoothstep(.73,.94,rayon.y)*vec3(.335,.247,.157)+vec3(.202,.214,.18)*bord;
		rugosite = .256;
	}
	float pied = mix(0.635,1.0,smoothstep(2.05,2.638,monde.y+.212*(n-.5)));
	ALBEDO = base*pied;
	ROUGHNESS = rugosite;
}

void light() {
	float nl = dot(NORMAL,LIGHT);
	float diffus = .074 + .464*smoothstep(-.1,.19,nl)+.462*max(nl,0.);
	if (!LIGHT_IS_DIRECTIONAL) diffus = .1+.9*max(nl,0.);
	DIFFUSE_LIGHT += LIGHT_COLOR*(diffus*ATTENUATION/PI);
	if (ROUGHNESS < .5) {
		float reflet = pow(max(dot(NORMAL,normalize(VIEW+LIGHT)),.0),45.);
		SPECULAR_LIGHT += LIGHT_COLOR*(reflet*ATTENUATION*.193);
	}
}

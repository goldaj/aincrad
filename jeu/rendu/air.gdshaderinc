// Même profondeur atmosphérique pour relief et silhouettes végétales.
uniform float soir=0.;
uniform vec3 soleil=vec3(-.72,.62,.32);

uniform float limite=750.;

vec4 aerien(float distance_oeil, vec3 point) {
	vec3 direction=normalize(point);
	float axe=max(.0,dot(soleil,direction));
	float soleil_bas=pow(axe,6.);
	// Garder le contraste de la promenade jusqu’à 300 m. Décaler ensuite
	// la nappe de fond en même temps que l’horizon, sans masquer le rebord.
	float echelle=1500./max(1500.,limite-300.);
	float trajet=min(distance_oeil,300.)+max(distance_oeil-300.,0.)*echelle;
	// Au-dessus de la couche de brume, la traversée du ciel reste limpide.
	if (limite>12000.) trajet=min(trajet,1080.)*(1.-.84*smoothstep(400.,2800.,abs(point.y)));
	float voile=1.-exp(-trajet*mix(.000666,.000701,soir));
	vec3 lait=mix(vec3(.439,.741,.824),vec3(.967,.467,.22),soir);
	lait+=soleil_bas*vec3(.199,.127,.072);
	float fuite=smoothstep(1483.,2789.,trajet);
	vec3 pale=mix(vec3(.609,.868,.917),vec3(.994,.549,.237),soir);
	return vec4(mix(lait,pale,fuite*.68),mix(voile,1.,fuite*.977));
}

vec4 air_au_sol(vec3 point) {
	float d=length(point);
	vec4 air=aerien(d,point);
	float v=1.-exp(-d*.738/limite);
	air.a=mix(max(air.a,v),air.a,smoothstep(316.,976.,d));
	return air;
}

// La vue du plateau charge un disque en XZ. Son dernier carré doit déjà
// se confondre avec le ciel, quelle que soit la pente de la caméra.
vec4 air_du_plateau(vec3 monde, vec3 oeil) {
	vec3 point=monde-oeil;
	vec4 air=air_au_sol(point);
	float rayon=length(point.xz);
	if (limite>12000. || rayon<.72*limite) return air;

	// La réserve de 75 m des tuiles absorbe les 14 m entre deux mises à jour.
	// Ne pas blanchir le rebord réel lorsqu’il passe avant cette réserve.
	float fin=limite+45.;
	vec2 bord=oeil.xz-vec2(2834.,-218.)+point.xz*(fin/rayon);
	float plongee=smoothstep(13.,88.,-point.y);
	float voile=smoothstep(limite*mix(.94,.72,plongee),fin,rayon);
	if (dot(bord,point.xz)>.0) voile*=1.-smoothstep(5000.,5045.,length(bord));

	// Même teinte que la base du ciel, y compris au soleil couchant.
	vec3 dir=normalize(point);
	float angle=max(.0,dot(dir,soleil));
	vec3 ciel=mix(vec3(.611,.901,.93),vec3(1.033,.516,.198),soir);
	float lueur=smoothstep(-.007,.054,dir.y);
	ciel+=vec3(1.,.813,.574)*(.22*pow(angle,7.)*lueur);
	ciel+=vec3(.585,.253,.061)*pow(angle,12.)*soir;
	return mix(air,vec4(ciel,1.),voile);
}

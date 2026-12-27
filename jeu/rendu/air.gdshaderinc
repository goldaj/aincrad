// Même profondeur atmosphérique pour relief et silhouettes végétales.
uniform float soir=0.;
uniform vec3 soleil=vec3(-.72,.62,.32);

uniform float limite=750.;

vec4 aerien(float distance_oeil, vec3 point) {
	vec3 direction=normalize(point);
	float axe=max(.0,dot(soleil,direction));
	float soleil_bas=pow(axe,6.);
	float voile=1.-exp(-distance_oeil*mix(.000666,.000701,soir));
	vec3 lait=mix(vec3(.439,.741,.824),vec3(.967,.467,.22),soir);
	lait+=soleil_bas*vec3(.199,.127,.072);
	float fuite=smoothstep(1483.,2789.,distance_oeil);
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

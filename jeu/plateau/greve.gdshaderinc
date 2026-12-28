// Niveau relatif sur le même triangle, en mètres. L'eau entame la grève
// en petites langues. Garder le raccord en coordonnées du monde pour les
// deux yeux, le sol et la nappe. Aucun accès à la profondeur de l'image.
float marais_rata(vec2 p) {
	return 1.-smoothstep(.72,1.12,length((p-vec2(2524.,-556.))/vec2(540.,384.)));
}

vec4 laisses(vec2 p,float cote,float t) {
	float banc=texture(bruit,p*.217+vec2(.219,.517)).r;
	float grain=texture(bruit,p*1.196).r;
	float galet=texture(bruit,p*2.844+.071*banc).r;
	float fil=smoothstep(.555,.769,grain*.54+galet*.46);
	float brisure=.057*sin(t*1.26+banc*4.+.934*sin(.791*p.y)-.271*p.x);
	float front=cote+brisure+(banc-.5)*.188+(grain-.5)*.115;
	float sec=1.-smoothstep(-.171,-.051,front);
	float mer=smoothstep(-.068,.107,front);
	vec3 sable=mix(vec3(.184,.152,.093),vec3(.409,.321,.196),sec);
	sable*=(.442+.334*grain+.57*galet+.144*banc);
	sable=mix(sable,vec3(.296,.273,.242)*(.47+.79*galet),fil);
	vec3 teinte=mix(sable,vec3(.058,.216,.186)*(.668+.416*banc+.329*grain),mer);
	float filet=1.-smoothstep(.007,.032,abs(front-.043));
	teinte+=vec3(.332,.539,.506)*filet*smoothstep(.342,.84,grain+.346*banc);
	float mare=marais_rata(p);
	if (mare>.0) {
		float pres=smoothstep(.394,.707,banc+.352*(grain-.5)+.413*(galet-.5));
		vec3 tourbe=mix(vec3(.103,.078,.042),vec3(.241,.184,.078),sec);
		tourbe=mix(tourbe,vec3(.115,.172,.037),pres*(.41+.538*sec));
		tourbe*=.38+.427*grain+.637*galet+.197*banc;
		vec3 vase=mix(tourbe,vec3(.051,.125,.082)*(.613+.577*banc+.469*grain),mer);
		vase+=vec3(.207,.287,.203)*filet*smoothstep(.47,.81,grain+.113*banc);
		teinte=mix(teinte,vase,mare);
	}
	return vec4(teinte,mer);
}

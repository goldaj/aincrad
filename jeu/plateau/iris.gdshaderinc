// La pierre du vestibule, les plombs et l’émail réagissent à la même traversée.
// X et Z sont ceux du plan du dernier niveau. Les trois transitions sont
// continues dans les deux sens et indépendantes de la direction du regard.
vec2 jour_nef(vec3 eye) {
	float veille=smoothstep(25.71,32.01,eye.z)*(1.-smoothstep(42.,47.2,eye.z));
	float verriere=smoothstep(-18.27,-5.51,eye.z)*(1.-smoothstep(10.27,21.8,eye.z));
	return vec2(veille,verriere);
}

vec3 palette_nef(vec2 q,float k) {
	vec2 t=q*vec2(.489,.698);
	float ruban=sin(t.y+.743*t.x+1.548*sin(.677*t.x+1.713*k)+k*2.7+.51);
	float archi=cos(.631*t.x-.431*t.y-.758+1.742*sin(t.y*.657)-1.522*k);
	vec3 azur=mix(vec3(.172,.153,.667),vec3(.113,.95,.878),.5+.5*archi);
	vec3 velours=mix(vec3(.97,.061,.419),vec3(1.,.693,.198),.5+.5*archi);
	vec3 ton=mix(azur,velours,smoothstep(-.73,.79,ruban));
	float emeraude=.5+.5*cos(.873*t.y-.816*t.x+k*4.283);
	return mix(ton,vec3(.493,1.036,.315),.864*smoothstep(.57,.987,emeraude));
}

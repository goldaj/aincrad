// Le sol, les bouquets éloignés et leurs brins partagent les mêmes
// variations à grande échelle. Les coordonnées restent fixes dans le monde.
float pousses(vec2 p) {
	float pli = 2.26*sin(dot(p,vec2(.132,.31)))+.95*sin(p.x*.94-p.y*.27);
	float val = sin(p.x*.242-p.y*.151+pli*.51);
	float pente = sin(p.y*.377+p.x*.173+val*2.15);
	return clamp(.5+.287*val+.194*pente+.117*sin(dot(p,vec2(-.763,.573))+pli),.0,1.);
}

vec3 saison(vec2 p) {
	return mix(vec3(.594,.819,.822),vec3(1.244,1.091,.621),pousses(p));
}

float houle(vec2 p,float temps) {
	float phase=dot(p,vec2(.876,.381))-temps*1.83;
	float filet=sin(p.y*.853-p.x*.371+temps*.43);
	float vague=sin(phase+.841*filet)+.64*sin(.476*phase+.751)+.212*sin(2.417*phase+filet);
	return .231+.423*vague;
}

vec3 blond(float motte,float vague) {
	vec3 maturation=mix(vec3(.56,.449,.221),vec3(.895,.801,.548),motte);
	return maturation*(.926+.177*vague);
}

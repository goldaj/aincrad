// Niveau des nappes et des feuilles flottantes sur les mêmes triangles.
float onde_eau(vec2 p,float t) {
	return .039*sin(.32*p.x+.091*p.y-1.6*t)+.014*sin(.179*p.y-.117*p.x+.917*t);
}

float onde_feuille(vec2 p,float t) {
	vec2 uv=(p+vec2(2240.,5280.))*.4;
	vec2 origine=floor(uv)*2.5-vec2(2240.,5280.);
	vec2 decalage=fract(uv);
	float b=onde_eau(origine+vec2(2.5,0.),t);
	float c=onde_eau(origine+vec2(0.,2.5),t);
	if (decalage.x+decalage.y<1.) {
		float a=onde_eau(origine,t);
		return a+decalage.x*(b-a)+decalage.y*(c-a);
	}
	float d=onde_eau(origine+vec2(2.5),t);
	return d+(1.-decalage.x)*(c-d)+(1.-decalage.y)*(b-d);
}

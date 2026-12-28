uniform sampler2D usure : filter_linear,repeat_disable;

// Distance à l'axe en mètres. L'autre canal est nul aux carrefours,
// positif sur une voie charretière et négatif sur les sentes.
vec2 usure_piste(vec2 p) {
	vec2 uv=(p+vec2(2240.,5280.))/10240.;
	return (textureLod(usure,uv,0.).rg*255.-128.)/vec2(14.,127.);
}


float axe_piste(vec2 p,vec2 piste) {
	// Plus de liberté dans les chemins battus, une courbure plus ample
	// à l'échelle de l'essieu. Garder l'ondulation commune aux deux roues.
	vec2 q=vec2(dot(p,vec2(.073,.112)),dot(p,vec2(-.171,.093)));
	float d=.542*sin(q.x+.981*sin(q.y*.417))+.373*cos(q.y+.421*sin(q.x))+.103*sin(2.42*q.x-q.y);
	return piste.x+d*(piste.y<.0?.891:.348);
}

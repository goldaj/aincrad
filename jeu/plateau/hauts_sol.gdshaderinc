// Le plateau et les îlots se superposent. Une grille distincte par sommet,
// 200 m par côté, dans le repère horizontal du jeu sans rotation ni étirement.
uniform sampler2D sol_balcons : filter_linear,repeat_disable;
uniform vec4 balcons_nord;
uniform vec4 balcons_sud;

vec4 jardin_haut(vec2 pied) {
	vec4 centres=pied.y>0. ? balcons_sud : balcons_nord;
	vec2 origine=pied.x<0. ? centres.zw : centres.xy;
	vec2 coin=vec2(pied.x<0.? .5 : .0, pied.y>0.? .5 : .0);
	vec2 lieu=(pied-origine)*.0025;
	// Un grand carreau du mode plein détail peut dépasser sa case.
	return textureLod(sol_balcons,coin+.25+clamp(lieu,vec2(-.249),vec2(.249)),0.);
}

float hauteur_balcon(vec4 q) {
	return 56.+dot(q.rg,vec2(256.,1.))*(255./3200.);
}

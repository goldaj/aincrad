// Seuils et emprises des bourgs. Le masque R8 vaut zéro
// dans les jardins, 0,34 sur terre battue, 0,5 sur les dalles,
// un sous les bâtiments.
uniform sampler2D parvis : filter_linear_mipmap,repeat_disable;

// 2 560 lignes pour la ville, puis quatre encarts de 384 m à la même
// échelle. Les marges restent vides dans tous les cas de débordement.
const vec2 TAILLE_PARVIS=vec2(5760.,4224.);
vec2 adresse_parvis(vec2 sol) {
	vec2 p=sol+vec2(46.,-982.);
	if (p.x>=0. && p.y>=0.) return clamp(p,vec2(0.),vec2(5758.,3838.))/TAILLE_PARVIS;
	// Le chemin de la corniche est l'unique encart en haut à l'ouest
	// du centre, entre les trois bourgs. L'adresse reste en mètres.
	vec2 sentier=sol-vec2(1834.,-1875.);
	if (max(abs(sentier.x),abs(sentier.y))<191.) return (sentier+vec2(1344.,4032.))/TAILLE_PARVIS;
	bool ouest=p.x<0.;
	bool nord=sol.y< -2418.;
	vec2 centre=ouest ? vec2(-1238.,2508.) : (nord ? vec2(3100.,-3301.) : vec2(3659.,-668.));
	p=sol-centre;
	if (max(abs(p.x),abs(p.y))>=191.) return vec2(0.);
	return (p+vec2(ouest ? 192. : (nord ? 576. : 960.),4032.))/TAILLE_PARVIS;
}

float sol_parvis(vec2 sol) {
	return textureLod(parvis,adresse_parvis(sol),.0).r;
}

// Une face de verre porte un indice d'usage et une variation de travée.
// Les ateliers d'Horunka conservent leurs quatre cases. Dans les autres
// quartiers, la pose de la maison gouverne l'assortiment de la devanture.
uniform sampler2D devantures : source_color, filter_linear_mipmap_anisotropic, repeat_disable;

float assortiment(float usage, float trav, float maison) {
	// 0 à 3 pour le premier atlas. 6 à 14 pour les neuf nouveaux fonds.
	if (usage<5.5) return usage;
	float fen=fract(maison*3.437+trav*1.637);
	if (usage==7.) {
		// Étages. Des fauteuils, une armoire ou des livres dominent la pièce.
		if (fen<.181) return 3.;
		if (fen<.436) return 11.;
		return floor(2.*fract(fen*1.827+maison))+12.;
	}
	if (usage==8.) return 1.;
	if (usage==9.) return 2.;
	if (usage==10.) return fen<.38 ? 7. : 11.;
	if (usage==11.) return fen<.58 ? 0. : 14.;
	if (usage==12.) return fen<.34 ? 9. : (fen<.78 ? 0. : 14.);
	// Une même palette sur une façade. Alterner deux ou trois étalages
	// d'un atelier, ou les meubles d'une salle à vivre.
	if (maison<.119) return fen<.56 ? 6. : 9.;
	if (maison<.238) return fen<.62 ? 8. : 13.;
	if (maison<.361) return fen<.401 ? 7. : 11.;
	if (maison<.514) return fen<.642 ? 10. : (fen<.837 ? 2. : 6.);
	if (maison<.679) return fen<.357 ? 0. : (fen<.731 ? 9. : 14.);
	if (maison<.784) return fen<.637 ? 11. : 8.;
	return fen<.383 ? 12. : (fen<.716 ? 9. : 13.);
}

vec3 fonds_baies(float id, vec2 fond, vec2 dx, vec2 dy) {
	if (id<5.5) {
		vec2 section=vec2(mod(id,2.),step(1.5,id))*.5;
		vec2 interieur=section+vec2(.01)+clamp(fond,.0,1.)*.48;
		return textureGrad(vitrines,interieur,dx*.32,dy*.32).rgb;
	}
	vec2 case_atlas=vec2(mod(id-6.,3.),floor((id-6.)/3.));
	// Laisser une garde tout autour des neuf cases avant le filtrage.
	vec2 uv=(case_atlas+vec2(.036)+clamp(fond,.0,1.)*.928)/3.;
	return textureGrad(devantures,uv,dx*.213,dy*.213).rgb;
}

// La voûte, sa corniche et la bague de la tour suivent la même visée.
// La visibilité borne les pièces en plan. La brume laisse voir l'horizon.
// Au-dessus de la forêt, la brume rasante passe sous la voûte.
// Adoucir le raccord sur toute la portion visible, en revenant peu à peu
// au voile ordinaire loin du fût. La promenade au sol garde son éclaircie.
float sous_voute(vec3 oeil) {
	return smoothstep(44.,83.,oeil.y)*(1.-smoothstep(545.,1130.,distance(oeil.xz,vec2(2751.,-4501.))));
}
float brume_sous_face(float rayon, float fuite, float detail, float elevation,
		vec3 oeil, float tour, float r, float horizon_vue) {
	float rasante=.63*(1.-smoothstep(.0,.512,elevation));
	float profondeur=max(fuite*(1.-.825*detail),rasante);
	float densite=mix(.999,.016,smoothstep(.254,.576,profondeur));
	float epaisseur=sous_voute(oeil)*(1.-smoothstep(.275,.751,fuite*(1.-.52*detail)));
	densite=max(densite,epaisseur);
	densite=mix(densite,1.,tour);
	if (horizon_vue<=12000.) densite*=1.-smoothstep(1.,92.,rayon-horizon_vue);
	return densite*smoothstep(1.,13.,100.-oeil.y)*(1.-smoothstep(4820.,4950.,r)*.129);
}

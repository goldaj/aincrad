// La voûte, sa corniche et la bague de la tour suivent la même visée.
// La visibilité borne les pièces en plan. La brume laisse voir l'horizon.
float brume_sous_face(float rayon, float fuite, float detail, float elevation,
		float hauteur, float tour, float r, float horizon_vue) {
	float rasante=.63*(1.-smoothstep(.0,.512,elevation));
	float profondeur=max(fuite*(1.-.825*detail),rasante);
	float densite=mix(.999,.016,smoothstep(.254,.576,profondeur));
	densite=mix(densite,1.,tour);
	if (horizon_vue<=12000.) densite*=1.-smoothstep(1.,92.,rayon-horizon_vue);
	return densite*smoothstep(1.,13.,100.-hauteur)*(1.-smoothstep(4820.,4950.,r)*.129);
}

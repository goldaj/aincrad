vec2 oscillation(vec3 centre,float poids, float vitesse, float temps) {
	float rafale=.46+.54*smoothstep(-.8,1.,sin(temps*1.08+centre.x*.321+centre.z*.123));
	float force=(.26+.42*sin(temps*1.73+centre.x*.51+centre.z*.38)
		+.29*sin(temps*2.71+centre.y*2.1+centre.z*.42))*rafale;
	return vec2(1.,.38)*force*poids*vitesse;
}

// Les deux silhouettes se relaient en gardant toujours l'une d'elles entière.
// La fin du modèle proche doit rester dans la couronne préparée par Frondaison.
float relais_sol(float distance_oeil,float joint) {
	float d=distance_oeil-abs(joint);
	return joint<0.?smoothstep(-1.06,-.265,d):1.-smoothstep(-.265,.394,d);
}

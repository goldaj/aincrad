// Intersection du rayon réfléchi avec le corps, l'encorbellement et la
// toiture de l'un des quatre clochetons. Paramètres en mètres du modèle.
float beffroi(vec2 delta,vec3 r,float rayon,float haut) {
	float t=dot(delta,r.xz)/max(.001,dot(r.xz,r.xz));
	float h=r.y*t/haut;
	if (t<=.0 || h<.0 || h>1.035) return .0;
	float l=length(delta-r.xz*t);
	float mur=.895+.243*smoothstep(.64,.72,h);
	float couverture=1.36*(1.-smoothstep(.691,1.003,h));
	float volume=rayon*mix(mur,couverture,smoothstep(.688,.714,h));
	return (1.-smoothstep(volume-.147,volume+.181,l))*(1.-smoothstep(19.,59.,t));
}

float ombre_des_fleches(vec2 surface_eau,vec3 r) {
	vec2 d=vec2(14.78,68.042)-surface_eau;
	vec2 u=vec2(.963,-.269);
	vec2 v=vec2(.269,.963);
	float t=beffroi(d,r,1.459,13.41);
	t=max(t,beffroi(d-4.29*u+.87*v,r,.996,8.48));
	t=max(t,beffroi(d+4.17*u+.77*v,r,1.051,9.41));
	t=max(t,beffroi(d-1.6*u-2.62*v,r,.983,11.02));
	return t;
}

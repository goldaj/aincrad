// Vue au-dessus des touffes. Le vent, les milieux et les dominantes des
// pétales sont communs aux brins de premier plan et à la couleur des prés.
uniform float ombres_jardins = 0.;
uniform vec4 plans_jardins[3];
uniform vec3 niveaux_jardins;
uniform float limite_touffes = 65.;

vec3 foin(vec3 fond, vec3 point, vec2 dx, vec2 dy, float distance_oeil,
		vec3 pre, vec4 milieu, vec4 pres, float maille, float plage, vec2 variations) {
	vec2 p=point.xz;
	vec2 champ=vec2(dot(p,vec2(.842,.539)),dot(p,vec2(-.539,.842)));
	// Les plages de maturité s'allongent sans suivre la grille des secteurs.
	// Les limons descendent vers les zones basses et les pâtures sont plus
	// sèches sur les hauts. Le bruit de petite taille reste filtré en vol.
	float age=textureGrad(bruit,champ*.000618,dx*.000618,dy*.000618).r;
	vec2 s=champ+vec2(age-.5,maille-.5)*vec2(29.3,14.18);
	s+=vec2(point.y*.71,-point.y*1.14)+variations*2.7;
	vec2 u=vec2(.00161,.00407);
	float val=textureGrad(bruit,s*u+vec2(.572,.284),dx*u,dy*u).r;
	float pente=textureGrad(bruit,(s-vec2(1.73,2.18)*val)*.026,dx*.026,dy*.026).r;
	float humidite=smoothstep(.241,.721,.477*age+.42*val+.125*plage+.19*milieu.y-.162*pres.x-.12*pres.z+.072*pres.y);
	float vert=clamp(.61*humidite+.18*val+.234*age+.092*pre.y,.0,1.);
	vec3 brun=mix(vec3(.286,.237,.046),vec3(.198,.277,.037),.796*pre.x);
	vec3 emeraude=mix(vec3(.054,.189,.026),vec3(.039,.153,.083),.731*age+.246*val);
	vec3 sature=mix(brun,emeraude,smoothstep(.215,.866,vert));
	float courant=smoothstep(.384,.641,.561*maille+.23*val+.146*age+.052*variations.x);
	sature*=mix(vec3(.645,.789,.872),vec3(1.137,1.31,1.043),courant);
	float taupin=.563+.437*val+.359*pente+.166*plage+.231*variations.y;
	vec3 ton=mix(fond,sature*taupin,.806);
	// Les reflets des épis suivent la vague des brins. Sur un grand angle,
	// faire progressivement la moyenne des petites taches et des fleurs.
	float pas=max(length(dx),length(dy));
	float fin=1.-smoothstep(.212,1.041,pas);
	float houle=houle_prairie(p,TIME)*vent;
	vec2 t=vec2(.065,.113);
	vec2 cible=vec2(dot(p,vec2(.916,.401)),dot(p,vec2(-.401,.916)));
	cible+=vec2(pente*.31,val*.39)+variations*.59;
	float epillets=textureGrad(bruit,cible*t,dx*t,dy*t).r;
	float clair=smoothstep(.273,.692,epillets+.39*variations.y+.103*pre.y);
	ton*=.77+.311*pente+.085*pre.y+.318*(clair-.5)*fin;
	ton*=1.+fin*.064*houle*(.337+.717*pre.y);
	float fauche=smoothstep(.506,.694,.581*pente+.41*val+.073*pre.y);
	ton=mix(ton,ton*vec3(1.257,1.158,.792),fauche*.716);
	if (distance_oeil<432. && pas<.88) {
		// Quelques épis clairs dans l'herbe haute et des îlots de fleurs
		// sur les mêmes bandes que les groupes de géométrie.
		float semis=textureGrad(bruit,(p+variations*.287)*.335,dx*.396,dy*.396).r;
		float couvert_fleuri=smoothstep(.327,.781,.56*val+.47*plage+variations.y*.3);
		float grappes=smoothstep(.246,.855,.221*pre.z+.34*pente+.18*variations.x+.431*couvert_fleuri);
		float germe=smoothstep(.584,.728,semis+.054*clair);
		vec3 fleur=teinte_petales(p,semis,pres,milieu);
		float bouquets=smoothstep(.316,.584,.304*age+.643*val+.51*variations.y);
		float amas=bouquets*grappes*grappes*(.012+.784*germe)*(1.-smoothstep(.26,.66,pas));
		ton=mix(ton,fleur,amas*(1.-smoothstep(269.,432.,distance_oeil)));
	}
	return ton;
}

float ombre_table(vec3 point, vec3 oeil) {
	if (ombres_jardins<=.0 || point.x>43. || point.x< -1212. || point.z<1190. || point.z>2131.) return .0;
	float valeur=.0;
	for (int i=0;i<3;i++) {
		vec4 plan=plans_jardins[i];
		float hauteur=niveaux_jardins[i];
		vec2 q=point.xz+soleil.xz*((hauteur-point.y)/max(.093,soleil.y));
		float ecart=length((q-plan.xy)/plan.zw);
		if (ecart>1.196) continue;
		float regard=distance(oeil.xz,plan.xy)-max(plan.z,plan.w);
		float ombre=(1.-smoothstep(.907,1.138,ecart))*(1.-smoothstep(limite-25.,limite+11.,regard));
		float loin=distance(oeil,point);
		float relais=smoothstep(.76*ombres_jardins,.99*ombres_jardins,loin);
		valeur=max(valeur,relais*ombre);
	}
	return valeur;
}

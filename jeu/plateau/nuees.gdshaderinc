// Volume attaché au plateau. Même incidence et même déplacement aux deux yeux.
uniform int strates_nues=52;
uniform sampler3D bancs : filter_linear, repeat_enable;

vec3 mer_de_nuages(vec3 origine,vec3 d,vec3 fond,float eclat,float temps,vec2 pixel) {
	float plongee=max(.003,-d.y);
	vec2 approche=origine.xz+d.xz*(max(.0,origine.y)/plongee);
	float seuil=4750.-1450.*smoothstep(185.,1583.,origine.y);
	float dehors=smoothstep(seuil,5009.+785.*smoothstep(338.,2620.,origine.y),length(approche));
	dehors=mix(dehors,1.,1.-smoothstep(-146.,-37.,origine.y));
	float poids=dehors*smoothstep(.018,.138,plongee);
	if (poids<.002) return fond;
	vec3 ombre=mix(vec3(.121,.262,.567),vec3(.269,.079,.231),soir);
	vec3 lin=mix(vec3(1.253,1.319,1.234),vec3(1.74,.703,.246),soir);
	vec3 berceau=mix(vec3(.055,.242,.565),vec3(.427,.147,.245),soir);
	float lueur=pow(eclat,6.);
	float haut=min(-401.,origine.y);
	float coupes=float(strates_nues)*mix(1.81,1.,smoothstep(.101,.58,plongee));
	int rangs=int(ceil(coupes));
	float pas=max(.0,haut+892.)/coupes;
	float reste=1.;
	float alea=.5+.28*(fract(52.982*fract(dot(pixel,vec2(.06711,.005837))))-.5);
	float altitude=haut-pas*alea;
	vec3 couleur=vec3(0.);
	// Continuité au changement de cycle du temps de matériau.
	float cycle=temps/3600.;
	vec3 derive=vec3(3584.*cycle,.0,135.*sin(TAU*cycle));
	for (int i=0;i<rangs;i++) {
		float trajet=(origine.y-altitude)/plongee;
		if (reste<.021 || trajet>10658. || pas<.001) break;
		vec3 p=origine+d*trajet+derive;
		vec3 q=vec3(p.x,p.z,-p.y-387.)/vec3(3584.,3584.,534.);
		vec4 nuage=textureLod(bancs,q,0.);
		if (nuage.r>.041) {
			float grain=smoothstep(710.,4688.,trajet)*2.8;
			vec2 irreg=p.xz*(5./3584.)+.019*nuage.r+altitude*.000257;
			float dechirure=textureLod(bruit,irreg,grain).r-.5;
			float crete=textureLod(bruit,irreg.yx*3.4+.027*dechirure,grain).r-.5;
			dechirure+=.621*crete;
			float epaisseur=smoothstep(.262,.529,nuage.r+.375*dechirure);
			float opacite=1.-exp(-.079*pas*epaisseur/max(.19,plongee));
			float diffuse=mix(nuage.g,nuage.b,soir);
			float eclairage=.632*diffuse+.192*nuage.a+.39*dechirure;
			eclairage+=.084*(1.-smoothstep(-1174.,-328.,altitude))-.076*(1.-diffuse);
			vec3 phase=mix(ombre,lin,smoothstep(.18,.923,eclairage));
			phase+=vec3(.063,.147,.206)*nuage.a*(1.-diffuse);
			phase+=vec3(.33,.213,.159)*lueur*(.23+.72*diffuse);
			phase=mix(phase,fond,.966*smoothstep(548.,7114.,trajet));
			couleur+=phase*(opacite*reste);
			reste*=1.-opacite;
		}
		altitude-=pas;
	}
	couleur+=mix(berceau,fond,smoothstep(2510.,8930.,max(.0,origine.y+1360.)/plongee))*reste;
	return mix(fond,couleur,poids);
}

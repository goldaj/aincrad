// Deux couches distinctes. Les bancs au ras de la surface glissent
// au pied des falaises. La nappe épaisse à l’ouest reste au même seuil.
float lac_blanc(vec3 p) {
	vec2 q=(p.xz-vec2(2610.,2670.))*vec2(.0013495,.0014793);
	return (1.-smoothstep(.72,1.31,length(q)))*(1.-smoothstep(74.,241.,p.y));
}

float eau_du_croissant(vec3 p) {
	vec2 q=(p.xz-vec2(-2130.,1650.))*vec2(.001713,.00238);
	return (1.-smoothstep(.83,1.29,length(q)))*(1.-smoothstep(49.,161.,p.y));
}

float volute_rase(vec2 q,float t) {
	float pli=sin(q.x*.033+q.y*.025-t*.089)+.67*cos(q.x*.067-q.y*.082+.072*t);
	return .49+.196*pli+.157*sin(q.x*.101+q.y*.069+pli-.042*t);
}

// Intersection du rayon avec la frontière elliptique. Le rideau est
// limité au goulet ouest et se voit aussi depuis la rive opposée.
// Offset de surface en mètres, sans pas de marche dans le shader.
float rideau_de_yofel(vec3 oeil,vec3 u,float parcours,float t) {
	if (oeil.x>2630. || oeil.z>2890. || oeil.z<1760. || parcours<2.) return .0;
	vec2 e=vec2(.934,1.);
	vec2 q=(oeil.xz-vec2(2610.,2670.))*e;
	vec2 d=u.xz*e;
	float a=max(.00001,dot(d,d));
	float b=dot(q,d);
	float c=dot(q,q)-584.*584.;
	float delta=b*b-a*c;
	float bord=sqrt(max(.0,delta));
	float s=(-b+(c>.0 ? -bord : bord))/a;
	// La densité locale atteint un maximum sur la crête et s'atténue
	// de part et d'autre. Le sommet s'enroule au-dessus du regard.
	float interieur=1.-smoothstep(3.,43.,abs(length(q)-584.));
	float entree=(c<.0 && b<.0) ? .0 : clamp(s,.0,parcours);
	vec3 p=oeil+u*entree;
	float loquet=1.-smoothstep(86.,217.,abs(p.z-2363.));
	loquet*=1.-smoothstep(2174.,2317.,p.x);
	loquet*=1.-smoothstep(167.,338.,entree);
	if (loquet<.0001) return .0;
	float pli=volute_rase(p.xz,t);
	float ecart=abs(length((p.xz-vec2(2610.,2670.))*e)-584.);
	float rayon=smoothstep(-4.,31.,delta)*(1.-smoothstep(6.,22.+9.*pli,ecart));
	float nappe=max(interieur,rayon);
	float cran=sin(p.x*.122-p.z*.172+t*.037)+cos(p.z*.264+t*.173);
	float dessus=12.+18.*pli+2.42*cran;
	float haut=1.-smoothstep(1.,dessus+5.73,p.y);
	float masse=1.-exp(-.094*max(.0,parcours-2.24));
	return clamp(loquet*nappe*haut*masse*(.951+.057*pli),.0,.993);
}

vec4 banc_du_lac(vec3 echantillon_lac,vec3 oeil,float t,float soir_lac,vec3 jour,vec4 air) {
	float chateau=lac_blanc(oeil);
	float baie=eau_du_croissant(oeil);
	float presence_lac=chateau+baie;
	if (presence_lac<.001) return air;
	vec3 axe=echantillon_lac-oeil;
	float trajet=max(.015,length(axe));
	vec3 u=axe/trajet;
	float tache=pow(max(.0,dot(u,jour)),8.);
	vec2 ancre=oeil.xz+u.xz*min(trajet,186.);
	float pli=volute_rase(ancre,t);
	float niveau=1.-smoothstep(1.7,5.9+pli*8.81,echantillon_lac.y);
	float distance_basse=smoothstep(18.,165.,trajet);
	vec3 azur=mix(vec3(.469,.727,.852),vec3(.439,.347,.521),soir_lac);
	vec3 rayon=mix(vec3(.868,.938,1.06),vec3(1.08,.614,.419),soir_lac);
	float vapeur=distance_basse*niveau*(.127+.37*pli);
	vapeur*=1.-smoothstep(14.,55.,oeil.y);
	// La brume de frontière se franchit en barque sur la branche nord-ouest.
	// Laisser les premiers mètres de coque et de plage lisibles.
	float front=chateau*rideau_de_yofel(oeil,u,trajet,t);
	float traverse=smoothstep(.04,.87,front);
	vec3 ciel=mix(azur,rayon,tache*(.52+.16*pli));
	vec3 lait=mix(vec3(.693,.877,1.),vec3(.729,.548,.652),soir_lac);
	vec4 profondeur_v=vec4(mix(air.rgb,ciel,.83*presence_lac),air.a);
	vec3 blanc=mix(lait,rayon,.139+.46*tache);
	vec3 voile=mix(blanc,mix(vec3(.929,1.,1.04),vec3(.92,.805,.76),soir_lac),traverse);
	float brume=1.-(1.-vapeur*presence_lac)*(1.-front);
	float alpha=profondeur_v.a*(1.-brume)+brume;
	vec3 cumul=profondeur_v.rgb*profondeur_v.a*(1.-brume)+voile*brume;
	return vec4(cumul/max(.0001,alpha),alpha);
}

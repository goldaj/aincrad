// Traces locales à hauteur d'œil. Repère de jeu, Y de vec2 vers le sud.
// La paroi au pied des deux grottes et le fond des niches gardent une ombre
// même avec la projection dynamique à courte portée.
vec2 seuil_sombre(vec2 point) {
	vec2 q;
	vec2 taille;
	if (point.x<0.) {
		q=point.y>-1518. ? point-vec2(-441.,-1360.) : vec2(-1.)*(point-vec2(-283.,-1701.));
		taille=vec2(8.7,10.1);
	} else {
		bool haut=point.y< -1913.;
		q=point-(haut ? vec2(4964.,-2009.) : vec2(5126.,-1810.));
		float a=haut ? .55 : .68;
		q=mat2(vec2(cos(a),-sin(a)),vec2(sin(a),cos(a)))*q*(haut?-1.:1.);
		taille=vec2(10.21,9.37);
	}
	float au_sol=1.-smoothstep(.72,1.3,length((q+vec2(.0,2.1))/taille));
	float ombre=(1.-smoothstep(-2.31,5.02,q.y))*(1.-smoothstep(.62,1.12,abs(q.x)/taille.x));
	if (point.x<0. && point.y< -1518.) {
		vec2 marches=abs(point-vec2(-283.,-1711.58))-vec2(3.2,4.58);
		vec2 delta=point-vec2(-272.105,-1712.912);
		vec2 terrasse=abs(mat2(vec2(.973666,.227978),vec2(-.227978,.973666))*delta)-vec2(5.96,4.02);
		float taille_pierre=min(max(marches.x,marches.y),max(terrasse.x,terrasse.y));
		au_sol=max(au_sol,1.-smoothstep(.03,1.21,taille_pierre));
	}
	return vec2(au_sol,ombre*au_sol);
}

vec2 fond_abri(vec2 point) {
	if (point.y< -1325. && point.y> -2040. && ((point.x< -251. && point.x> -481.) ||
			(point.x>4912. && point.x<5178.))) return seuil_sombre(point);
	return vec2(.0);
}

float fond_pont(vec2 p) {
	// Le chemin de la carte franchit le vide, sans former une seconde
	// chaussée dans le talweg. Les accotements reprennent la pente du fond.
	if (abs(p.y+3301.)<14.) return 1.-smoothstep(10.,19.5,length((p-vec2(3074.,-3301.))*vec2(1.,1.61)));
	if (p.x<118. && p.y>746. && p.y<822.) {
		vec2 q=p-vec2(81.73,781.48);
		return 1.-smoothstep(11.,23.,length(vec2(dot(q,vec2(.398,.917)),dot(q,vec2(-.917,.398))*2.)));
	}
	if (p.x>4495. && p.x<4565. && abs(p.y-530.)<20.)
		return 1.-smoothstep(7.,15.,distance(p,vec2(4530.,530.)));
	if (p.x>4968. && p.x<5024. && abs(p.y+1964.)<38.)
		return 1.-smoothstep(10.,19.,distance(p,vec2(4994.,-1964.)));
	return 0.;
}

// Origine sur la première planche. La sente part en biais de la porte
// de la cabane. Le chemin de halage s'évase devant les barques.
float entree_jetee(vec2 p) {
	bool lac=abs(p.x+514.)<5. && abs(p.y-2686.)<12.;
	bool port=abs(p.x-4616.)<12. && abs(p.y-382.)<6.;
	if (!lac && !port) return 0.;
	vec2 q=lac ? vec2(p.y-2689.,-514.-p.x) : p-vec2(4621.,382.);
	float d=clamp(-q.x/(lac ? 11. : 12.),0.,1.);
	float axe=lac ? .79*d-.643*d*(1.-d)*4. : -.393*4.*d*(1.-d);
	float trace=abs(q.y-axe);
	float bord=1.-smoothstep(.0,4.46,q.x);
	float entree=smoothstep(-14.,lac ? -12.6 : -11.,q.x);
	float largeur=(lac ? .738 : 1.174)+(lac ? .465 : 1.115)*smoothstep(-3.35,.72,q.x);
	return (1.-smoothstep(.68*largeur,largeur+.765,trace))*entree*bord;
}

// L026, terrain vague derrière le commerce d'occasion. La façade arrière
// borne l'ouest. À l'est, la terre s'arrête sur le trottoir du boulevard.
float terre_arriere(vec2 p) {
	vec2 q=p-vec2(3963.,3404.5);
	float est=7.73-.293*max(.0,q.y-1.42);
	float nord=abs(q.y)-26.51;
	float ouest=-q.x-18.92;
	float jardin=max(max(nord,ouest),q.x-est);
	vec2 coulisse=abs(q+vec2(19.2,9.5))-vec2(7.21,17.1);
	float porte=max(coulisse.x,coulisse.y);
	float seuil=length((q+vec2(14.3,25.9))/vec2(7.5,6.32))-1.;
	float axe=length((q+vec2(12.,-12.5))/vec2(8.76,9.742))-1.;
	float delta=min(min(porte,jardin),min(seuil*6.32,axe*8.76));
	return smoothstep(-.44,1.1,p.x-3936.78)*(1.-smoothstep(-2.04,1.19,delta));
}

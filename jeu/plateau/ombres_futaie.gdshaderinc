// Relais du dernier partage d'ombres sur le sol du plateau.
// R = enveloppe des houppiers (0 à 40 m), G = distance au carré moins
// le rayon au carré des pierres (-6 à 26 m²), dans le repère du relief.
uniform sampler2D empreinte_futaie : filter_linear_mipmap,repeat_disable;
uniform vec4 portees_futaie=vec4(0.);
uniform float fin_bois_futaie=0.;

float couvert_futaie(vec2 uv,vec2 pas,vec2 du,vec2 dv,float h,float libre) {
	// Une coupe du rayon vers le soleil. Les cimes épaisses filtrent davantage
	// le jour que les fûts à leur pied. Éteindre la coupe avant la fin des lots.
	float hauteur=40.*textureGrad(empreinte_futaie,uv+pas*h,du,dv).r;
	float feuille=smoothstep(h*.69+.34,h*1.27+2.25,hauteur);
	float vide=smoothstep(h*1.6,h*3.93+1.,hauteur);
	return .795*feuille*(1.-.437*vide)*smoothstep(h,h+5.,libre);
}

vec3 ombres_futaie(vec3 sol_f,vec3 vue_f,float eau_f,float rive_f,vec2 dx_f,vec2 dy_f,vec3 n_f) {
	// Les cascades portent selon la profondeur dans l'œil. Les derniers
	// arbres et les pierres, eux, se retirent à distance sphérique.
	vec4 bornes=portees_futaie;
	if (bornes.z==0. || rive_f>=.0 || eau_f>=.46) return vec3(1.);
	float vue=length(vue_f);
	float marge=bornes.z-vue;
	float cascades=smoothstep(bornes.x,max(bornes.x+.01,bornes.y),-vue_f.z);
	float bois=max(cascades,smoothstep(fin_bois_futaie,fin_bois_futaie+9.,vue));
	if (bois<=.0 || marge<1. || vue>3980.) return vec3(1.);
	float sec=(1.-smoothstep(.15,.46,eau_f))*(1.-smoothstep(-.21,.0,rive_f));
	float reserve=smoothstep(335.,359.,length(sol_f.xz));
	float relief=smoothstep(.57,.91,n_f.y)*smoothstep(.016,.265,dot(n_f,soleil));
	float gain=reserve*sec*relief*(1.-smoothstep(1340.,3980.,vue));
	if (gain<=.0) return vec3(1.);
	vec2 uv=(sol_f.xz+vec2(2240.,5280.))/10240.;
	vec2 du=dx_f/10240.;
	vec2 dv=dy_f/10240.;
	// Approximer le dévers local par le plan tangent. La borne évite de
	// projeter très loin par soleil rasant ou sur la pente opposée.
	float pente=dot(n_f.xz,soleil.xz)/max(.57,n_f.y);
	vec2 decalage=soleil.xz/max(.477,soleil.y+clamp(pente,-.22,.28));
	vec2 pas=decalage/10240.;
	float libre=(marge-1.)/max(1.,length(decalage));
	vec2 axe=uv+vec2(.000089,-.00011)*(textureGrad(bruit,sol_f.xz*.243,dx_f*.243,dy_f*.243).r-.5);
	float cime=.426*couvert_futaie(axe,pas,du,dv,1.3,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,3.8,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,6.6,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,9.9,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,13.8,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,18.3,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,23.5,libre);
	cime+=(1.-cime)*couvert_futaie(axe,pas,du,dv,29.3,libre);
	// Au couchant, rapprocher les coupes d'un demi-pas dans les espaces
	// entre deux projections du même houppier pour garder une ombre liée.
	float bas=smoothstep(1.33,1.98,length(decalage));
	if (bas>.0) {
		float entre=.74*couvert_futaie(axe,pas,du,dv,2.55,libre);
		entre+=(1.-entre)*couvert_futaie(axe,pas,du,dv,5.2,libre);
		entre+=(1.-entre)*couvert_futaie(axe,pas,du,dv,8.25,libre);
		entre+=(1.-entre)*couvert_futaie(axe,pas,du,dv,11.85,libre);
		entre+=(1.-entre)*couvert_futaie(axe,pas,du,dv,16.05,libre);
		entre+=(1.-entre)*couvert_futaie(axe,pas,du,dv,20.9,libre);
		cime=mix(cime,.81*(cime+(1.-cime)*entre),bas);
	}
	float pierre=.0;
	float reste=bornes.w-vue;
	if (cascades>.0 && reste>1.) {
		// La variable quadratique se reconstitue exactement sous le texel
		// pour un rocher isolé en soustrayant la variance du filtre linéaire.
		vec2 point=uv+pas*.44;
		vec2 f=fract(point*3840.-.5);
		float d2=32.*textureLod(empreinte_futaie,point,.0).g-6.-(64./9.)*dot(f,1.-f);
		pierre=(1.-smoothstep(-.64,.483,d2))*smoothstep(1.,9.,reste);
	}
	float ombrage=max(.768*cascades*pierre,bois*cime);
	return vec3(1.)-mix(vec3(.701,.663,.561),vec3(.765,.635,.413),soir)*(ombrage*gain);
}

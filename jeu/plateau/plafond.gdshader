shader_type spatial;
// Sous-face du plateau supérieur. Le dessus n'est pas un sol jouable.
render_mode cull_front, unshaded, shadows_disabled, fog_disabled, depth_draw_never;
#include "brume_voute.gdshaderinc"
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
uniform float soir;
uniform vec3 soleil;
uniform float limite=750.;
uniform vec2 axe_tour=vec2(2751.,-4501.);
uniform float plein_detail=0.;
uniform bool decouper=false;
uniform bool atmosphere_des_lacs=false;
uniform vec2 centre_plateau=vec2(2834.,-218.);
uniform float rayon_plafond=4933.5;
varying vec3 monde;
varying float irregularite;

varying float lumiere;

float parement(vec2 p,float r) {
	float veine = textureLod(bruit,p*.00081,1.).r*.72+textureLod(bruit,p*.0037,1.).r*.28;
	float creux = 1.-smoothstep(.085,.44,veine);
	float maille=textureLod(bruit,p*.0053,2.).r;
	float ecaille=textureLod(bruit,p*.0206,3.).r;
	float gorge=abs(fract(r/142.+.5)-.5);
	float assise=1.-smoothstep(.073,.151,gorge);
	float roche=(.428-maille)*4.3+(.454-ecaille)*2.1;
	float relief=(.478-veine)*12.+sin(r*.0673+2.84)*.341-6.1*creux;
	return mix(relief+roche,-3.75+.047*relief,assise);
}

void vertex() {
	// Grille continue de 256 intervalles. Les 184 centraux font 3 m.
	// Les autres vont progressivement jusqu'au bord du carré. Décaler
	// d'un pas entier préserve les hauteurs sous chacun des deux yeux.
	if (!decouper) {
		vec2 indice=round(VERTEX.xz*(256./10006.));
		vec2 pivot=3.*round((CAMERA_POSITION_WORLD.xz-MODEL_MATRIX[3].xz)/3.);
		vec2 dispo=max(vec2(.0),vec2(5003.-384.)-sign(indice)*pivot);
		vec2 facteur=max(vec2(.0),(abs(indice)-92.)/36.);
		VERTEX.xz=pivot+indice*3.+sign(indice)*dispo*facteur*facteur*facteur;
	}
	monde = (MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	vec2 p = monde.xz;
	float d = distance(p,axe_tour);
	float r = length(p-centre_plateau);
	// La transition avec le fond dépend du regard continu et s'achève
	// dans la grille fine. Aucun relief proche ne suit le pivot par bonds.
	float hauteur=max(6.,100.-CAMERA_POSITION_WORLD.y);
	float trajet=distance(CAMERA_POSITION_WORLD.xz,p);
	float proche=1.-smoothstep(min(183.,hauteur*1.35),min(268.,hauteur*2.88),trajet);
	if (plein_detail>.0) proche=max(proche,1.-smoothstep(.0,76.,trajet-plein_detail));
	vec2 decale=p+soleil.xz*2.6;
	float h=parement(p,r);
	float cote=parement(decale,distance(decale,centre_plateau));
	irregularite=h*proche;
	lumiere=clamp((cote-h)*.366,-.44,.44)*proche;
	VERTEX.y = mix(-.09*proche,clamp(irregularite,-9.6,4.35),smoothstep(185.,263.,d));
	// Le dernier anneau rentre dans le profil de la corniche.
	VERTEX.y*=1.-smoothstep(4913.,4930.,r);
	monde.y += VERTEX.y;
}

// Conserver la largeur dans le monde et effacer le motif sous le pixel.
float filet(float s, float demi) {
	float passage=max(.001,fwidth(s));
	float largeur=max(demi,.63*passage);
	float trait=1.-smoothstep(largeur-.5*passage,largeur+.5*passage,abs(fract(s+.5)-.5));
	return trait*(demi/largeur)*(1.-smoothstep(.3,.57,passage));
}

void fragment() {
	vec2 xz=monde.xz-centre_plateau;
	float r=length(xz);
	if (r>rayon_plafond || CAMERA_POSITION_WORLD.y>103.75) discard;
	vec3 dir=normalize(monde-CAMERA_POSITION_WORLD);
	float d=length(monde-CAMERA_POSITION_WORLD);
	// Les couches de brume font disparaître le dessin des plaques en vue rasante.
	float rayon=length(monde.xz-CAMERA_POSITION_WORLD.xz);
	float detail=plein_detail>.0 ? 1.-smoothstep(.0,76.,rayon-plein_detail) : .0;
	float fuite=1.-exp(-d*.00164);
	float a=texture(bruit,monde.xz*.0032).r;
	float b=texture(bruit,monde.xz*.0093-vec2(a*.037)).r;
	float lit=pow(max(.0,dot(soleil,dir)),9.);
	float support=distance(monde.xz,axe_tour);
	float tour=1.-smoothstep(149.,206.,support);
	float fractal=texture(bruit,monde.xz*.042+vec2(b*.052,a*.027)).r;
	// Un réseau de voussoirs accompagne la roche, avec une seule bague
	// d'appui près du fût. Le quadrillage s'efface au-delà des premiers pans.
	float azimut=atan(xz.y,xz.x)/TAU;
	float couronne=r/142.;
	float assise=filet(couronne,.036)+.7*filet(couronne-.053,.005);
	float bloc=azimut*mix(79.,181.,step(17.,floor(couronne)));
	float arrete=filet(bloc+.5*mod(floor(couronne),2.),.012)*smoothstep(106.,612.,r);
	float couvre=filet((r+2.7*(a-.5))/35.5,.008);
	float petit=texture(bruit,monde.xz*.147+vec2(.278,.191)).r;
	// Un rebord érodé garde de la profondeur lorsque la promenade
	// passe d'une trouée de la forêt au sommet des tables.
	vec2 retrait=soleil.xz*.009;
	float voisin=texture(bruit,monde.xz*.0093-vec2(a*.037)+retrait).r;
	float rampe=clamp(5.4*(b-voisin),-.46,.46);
	float erosion=(a-.51)*.655+(b-.5)*.371+(fractal-.5)*.28+(petit-.5)*.106;
	float pan=smoothstep(.239,.368,a*.621+b*.288+fractal*.13);
	float creux=(smoothstep(.318,.714,a+.116*b)-.5)*.242+irregularite*.024;
	vec3 ombre=mix(vec3(.061,.053,.132),vec3(.069,.048,.126),soir);
	vec3 haut=mix(vec3(.282,.311,.528),vec3(.384,.132,.273),soir);
	vec3 voile=mix(vec3(.499,.544,.779),vec3(.744,.342,.443),soir);
	float valeur=clamp(.454+creux*.816+erosion*.711+rampe*.36+lumiere*.815,0.,1.);
	vec3 pierre=mix(ombre,haut,valeur);
	pierre*=.714+.286*pan;
	// Une rive de la nervure prend la lumière rasante. Les deux lignes
	// étroites du joint sont filtrées à l'échelle du pixel.
	float pres=max(detail,1.-smoothstep(.198,.52,fuite));
	float fissure=filet(couronne+.044,.009)+filet(couronne-.044,.009);
	float rive=filet(couronne+.026,.005)+filet(couronne-.051,.003);
	float clef=filet(bloc+.5*mod(floor(couronne),2.)+.021,.003)*smoothstep(106.,612.,r);
	float structure=clamp(.532*assise+.376*arrete+.136*couvre+.281*fissure,0.,.756);
	pierre*=1.-structure*pres;
	pierre+=pres*(.236*clef+rive)*vec3(.154,.136,.122);
	pierre+=lit*mix(vec3(.145,.141,.196),vec3(.587,.216,.13),soir);
	float collerette=1.-smoothstep(.2,1.3,abs(support-158.));
	float plots=1.-smoothstep(.125,.24,abs(fract(atan(monde.z-axe_tour.y,monde.x-axe_tour.x)*72./TAU+.5)-.5));
	pierre=mix(pierre,vec3(.081,.096,.178)*(1.+plots*.395),tour*.887);
	pierre+=collerette*vec3(.425,.301,.148);
	float survol=sous_voute(CAMERA_POSITION_WORLD);
	float appui=(1.-smoothstep(148.,312.,support))*survol;
	ALBEDO=mix(pierre,voile,smoothstep(.046,.568,fuite)*(.985-.46*max(detail,.62*survol)-.108*appui));
	// Conserver la fente d'horizon et la lumière basse latérale. Une visée
	// haute aboutit sur la pierre, même en contre-jour.
	ALPHA=brume_sous_face(rayon,fuite,detail,dir.y,CAMERA_POSITION_WORLD,tour,r,limite);
	if (atmosphere_des_lacs) {
		// Depuis l'eau, contre-jour bleu sur le calcaire suspendu. Les
		// voyageurs sous la tour et au ras de la voûte voient la roche.
		float bas=(1.-smoothstep(.324,.758,dir.y))*(1.-smoothstep(27.,78.,CAMERA_POSITION_WORLD.y))*(1.-tour);
		ALBEDO=mix(ALBEDO,ALBEDO*vec3(.397,.818,1.284),bas*.69*(1.-soir));
		ALPHA*=1.-bas*.841;
	}
}

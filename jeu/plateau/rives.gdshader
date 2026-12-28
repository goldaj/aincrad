shader_type spatial;
render_mode cull_back, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/air.gdshaderinc"
#include "res://plateau/clapot.gdshaderinc"
uniform sampler2D plateau : filter_nearest, repeat_disable;
uniform sampler2D nappes : filter_nearest, repeat_disable;
uniform sampler2D regions : filter_linear_mipmap, repeat_disable;
uniform sampler2D arc_ilot : filter_linear, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
#include "res://plateau/greve.gdshaderinc"
uniform float vent=1.;
// Origine et largeur réelle de chaque lèvre. Les coordonnées sont en mètres.
uniform vec4 seuil_lac;
uniform vec4 seuil_ravin;
uniform vec3 saut_lac;
uniform vec3 saut_ravin;

float sous_le_jet(vec2 p,float h,float sol,vec4 seuil,vec3 choc) {
	vec2 jet=choc.xz-seuil.xz;
	vec2 q=p-seuil.xz;
	float inv=1./max(.01,dot(jet,jet));
	float t=clamp(dot(q,jet)*inv,.0,1.);
	float travers=abs(dot(q,vec2(jet.y,-jet.x)))*sqrt(inv);
	float part=(1.-smoothstep(.513,.609,travers/seuil.w))*smoothstep(.0,.126,t);
	// La grille se retire sous la parabole sans entamer le fond. Le
	// niveau réel reste celui du chenal hors de la zone de recouvrement.
	float crete=mix(seuil.y,choc.y,t*t)-.137;
	return mix(h,min(h,max(crete,sol+.059)),part);
}
// Îlots de lentilles au bord des mares. L'épaisseur en pixels commande
// la moyenne entre les feuilles précises et la teinte du tapis lointain.
vec3 lentilles(vec2 p,float largeur,vec2 derive,float temps) {
	vec2 centre=p-vec2(2524.,-556.);
	vec2 q=mat2(vec2(.6,.8),vec2(-.8,.6))*centre;
	q+=.036*sin(temps*vec2(.424,.647)+q.yx*.762+derive);
	vec2 case_uv=q*vec2(18.,21.);
	vec2 h=fract(floor(case_uv)*vec2(.1031,.11369));
	h+=dot(h,h.yx+19.19);
	vec2 semis=fract(vec2(h.x*h.y,(h.x+h.y)*h.x));
	vec2 local=fract(case_uv)-.5+(semis-.5)*.371;
	float rayon=length(local);
	float bord=.183+.162*semis.x;
	float fin=1.-smoothstep(.009,.027,largeur);
	float aa=clamp(largeur*11.,.029,.365);
	float disque=1.-smoothstep(bord-aa,bord+aa,rayon);
	float lueur=1.-smoothstep(.057,.133+aa,length(local-vec2(.096,.061)));
	return vec3(mix(.211,disque,fin),mix(.5,semis.y,fin),lueur*fin);
}

varying vec3 monde;
varying float profondeur;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX,1.)).xyz;
	ivec2 cellule = ivec2(round((monde.xz+vec2(2240.,5280.))*.4));
	float h = texelFetch(nappes,cellule,0).r;
	float sol = texelFetch(plateau,cellule,0).r;
	profondeur = h-sol;
	// La frange est dissimulée dans la grève. Les bords de maille coïncident.
	h = max(h,sol-.6);
	if (abs(monde.x-seuil_lac.x)<23. && abs(monde.z-seuil_lac.z)<19.)
		h=sous_le_jet(monde.xz,h,sol,seuil_lac,saut_lac);
	if (abs(monde.x-seuil_ravin.x)<20. && abs(monde.z-seuil_ravin.z)<19.)
		h=sous_le_jet(monde.xz,h,sol,seuil_ravin,saut_ravin);
	float t=TIME*vent;
	h+=onde_eau(monde.xz,t)*smoothstep(.0,.69,profondeur);
	monde.y=h;
	VERTEX.y=h;
	NORMAL=vec3(0.,1.,0.);
}

void fragment() {
	vec2 p=monde.xz;
	if (distance(p,vec2(2834.,-218.))>5000. || profondeur<-.09) discard;
	float temps=TIME*vent;
	float loin=length(VERTEX);
	// Briser les deux axes de la grille, notamment dans le reflet du soleil.
	vec2 derive=vec2(texture(bruit,p*.0037+temps*.004).r,texture(bruit,p*.0079-temps*.002).r)-.5;
	vec2 a=mat2(vec2(.84,-.54),vec2(.54,.84))*(p+vec2(.073,.32)*temps)*vec2(.106,.212);
	vec2 b=mat2(vec2(.94,.339),vec2(-.339,.94))*(p-vec2(.39,.14)*temps)*vec2(.063,.124);
	a+=.62*derive;
	b-=.48*derive;
	vec2 n=vec2(texture(bruit,a).r,texture(bruit,b).r)-.5;
	float lent=texture(bruit,.011*p+.09*n).r;
	// L'orientation des longues rides s'interrompt dans les veines d'eau calme.
	vec2 plis=vec2(texture(bruit,b*.31+a*.018-.01*temps).r,texture(bruit,a*.189+b*.058+temps*.004).r)-.5;
	float rides=sin(p.x*.327+p.y*.63+temps+derive.y*8.+plis.x*5.)*(1.-smoothstep(41.,223.,loin));
	vec2 onde = n*.223+plis*.208+vec2(.015*rides,.051*rides+.096*derive.x);
	float mare=marais_rata(p);
	float largeur=length(fwidth(p));
	onde*=1.-.529*mare;
	NORMAL=normalize(NORMAL + mat3(VIEW_MATRIX)*vec3(onde.x,0.,onde.y));
	float biais=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),3.);
	float fond=smoothstep(.04,1.9,profondeur+.31*lent);
	vec3 azur=mix(vec3(.044,.336,.268),vec3(.009,.113,.171),fond);
	azur*=.861+.32*lent;
	float couvert=texture(regions,(p+vec2(2240.,5280.))/10240.).b;
	azur=mix(azur,vec3(.071,.164,.094)+.036*lent,clamp(mare+.844*couvert,0.,1.));
	vec3 reflet=mix(vec3(.341,.721,.841),vec3(.919,.514,.267),soir);
	float bord=1.-smoothstep(.022,.229,abs(profondeur-.151+.041*sin(temps*1.41)+n.x*.247));
	float mousse=smoothstep(.517,.837,texture(bruit,a*.63+.41*n.y).r+.118*bord)*bord;
	float traits=smoothstep(.351,.409,n.y*.59+n.x)*smoothstep(.151,.523,profondeur);
	vec3 teinte=mix(azur,reflet,biais*.413);
	// Les courants partent du point de contact réel de chaque jet.
	// Des remous courts et froids dans le ravin, un retour plus lent au lac.
	float ravin=1.-smoothstep(8.,34.,distance(p,saut_ravin.xz));
	float lac=1.-smoothstep(9.,42.,distance(p,saut_lac.xz));
	if (ravin+lac>.0) {
		vec2 aval=p-(ravin>.0 ? saut_ravin.xz : saut_lac.xz);
		float rayon=length(aval);
		float trajet_mousse=rayon-.921*n.y-.89*plis.x;
		float voile=smoothstep(.33,1.,lac+ravin);
		vec2 lit=vec2(trajet_mousse,atan(aval.y,aval.x+.00001));
		float courbe=sin(lit.x*(2.492+.846*ravin)-TIME*3.23+.375+cos(lit.y*7.)*.898);
		float bulles=smoothstep(.573,.838,.5+n.x+.127*courbe+.763*plis.x);
		float bras=1.-smoothstep(6.,14.,abs(aval.x+.23*aval.y));
		mousse=max(mousse,bras*voile*bulles*(.582+.361*ravin));
		vec3 local=mix(vec3(.067,.443,.39),vec3(.043,.144,.204),ravin);
		teinte=mix(teinte,local*(.829+.173*lent+.121*plis.x)+vec3(.379,.512,.601)*biais*.22,(.399*lac+.621*ravin));
	}
	float couvert_lentilles=0.;
	if (mare>.0) {
		float frais=smoothstep(346.,517.,-p.y);
		vec3 vert=mix(vec3(.133,.184,.064),vec3(.041,.177,.158),frais);
		vec3 eau=mix(vert,mix(vec3(.043,.106,.064),vec3(.018,.083,.086),frais),fond);
		eau*=.827+.413*lent+.246*derive.x;
		teinte=mix(teinte,mix(eau,reflet,biais*.19),mare);
		traits*=1.-.916*mare;
		mousse*=1.-.932*mare;
		// Une frange discontinue suit les faibles profondeurs. Laisser
		// l'eau libre au milieu et le pied des joncs dans la vase.
		float cote=smoothstep(.064,.31,profondeur)*(1.-smoothstep(.488,1.27,profondeur));
		float ride=texture(bruit,p*.058+.18*derive+.038*plis).r;
		float grain=texture(bruit,p*.571+.014*sin(temps*.436+derive)).r;
		float ilot=smoothstep(.536,.684,ride*.818+grain*.427-.103+.157*plis.y);
		float pres=1.-smoothstep(19.,48.,loin);
		vec3 feuille=lentilles(p,largeur,derive,temps);
		float tapis=mare*ilot*cote;
		couvert_lentilles=tapis*(.256+.735*feuille.x);
		vec3 vert_clair=mix(vec3(.117,.256,.023),vec3(.448,.561,.103),feuille.y);
		teinte=mix(teinte,vert_clair*(.47+.725*grain+.429*feuille.z),couvert_lentilles*(.827+.173*pres));
	}
	float transition=1.-smoothstep(.027,.237,profondeur);
	// Au pied de la margelle verticale, l'assise se reflète dans l'eau.
	// La grève reste intacte autour des trois îlots et dans les autres lacs.
	float abri=.0;
	if (abs(p.x-2834.)<207. && abs(p.y-3842.)<93.) {
		float nord=textureLod(arc_ilot,vec2((p.x-2618.5)/256.,.5),.0).r;
		float rive=min(205.-abs(p.x-2834.),min(p.y-nord,3933.-p.y));
		if(rive<3.8) {
			float rayon=max(.0,rive-.089);
			abri=1.-smoothstep(.07,.67,rayon+.146*n.x+.054*plis.y);
			float filet=1.-smoothstep(.019,.071,abs(rayon-.076-.072*n.y-.012*sin(temps*1.52)));
			float arc=1.-smoothstep(.09,.17,abs(rayon-.41-.297*n.x-.159*plis.x));
			float reflet_pierre=arc*smoothstep(.023,.367,plis.y+n.y)*biais;
			float proche=1.-smoothstep(.48,3.8,rayon);
			teinte=mix(teinte,vec3(.036,.202,.192)*(.78+.46*lent)+reflet*biais*.247,proche*.76);
			teinte=mix(teinte,vec3(.484,.391,.226),reflet_pierre*.55);
			teinte*=1.-abri*.44;
			mousse=mousse*(1.-proche)+filet*smoothstep(.027,.325,n.x+.834*plis.y+.268*derive.y)*.45;
			transition*=1.-proche;
			traits*=1.-.84*abri;
		}
	}
	if (transition>.0) teinte=mix(teinte,laisses(p,profondeur,temps).rgb,transition);
	ALBEDO=mix(teinte,vec3(.612,.826,.731),clamp(mousse*.46+traits*.436,0.,.75)*(1.-transition));
	SPECULAR=(.51-.25*transition)*(1.-.338*mare-.441*couvert_lentilles-.52*abri);
	ROUGHNESS=.257+.151*lent+.185*transition+.098*mare+.218*couvert_lentilles;
	EMISSION=vec3(.044,.118,.123)*(traits+mousse);
	// À incidence rasante, on distingue le ciel et ses couleurs entre les
	// rides de la surface. Les berges peu profondes gardent leur grève.
	float rasant=smoothstep(.71,.97,biais)*smoothstep(27.,233.,loin);
	float argent=smoothstep(.21,1.26,profondeur)*rasant*(1.-.719*mare);
	float reflet_ondule=clamp(.304+n.y*.83+n.x*.43+.61*plis.y+.391*derive.x,.048,.8);
	vec2 trajet=monde.xz-CAMERA_POSITION_WORLD.xz;
	float incidence=clamp(dot(trajet,soleil.xz)/max(1.,length(trajet)),.0,1.);
	float lumiere=smoothstep(.18,.964,incidence);
	vec3 ciel_au_loin=mix(vec3(.526,.818,1.033),vec3(1.122,.721,.569),soir);
	float passe=texture(bruit,p*vec2(.000981,.00363)+derive*.037+temps*.0007).r;
	float eclair=smoothstep(.451,.764,passe+reflet_ondule*.24-.093);
	EMISSION+=argent*(reflet_ondule*.483+eclair*(.357+.836*lumiere))*ciel_au_loin;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}

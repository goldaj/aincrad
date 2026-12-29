shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
#include "res://plateau/flore_relief.gdshaderinc"
#include "res://plateau/flore_vent.gdshaderinc"
#include "res://plateau/flore_pays.gdshaderinc"
#include "res://plateau/flore_racines.gdshaderinc"

uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform bool sous_bois=false;
uniform bool jardin=false;
uniform bool pierre=false;
varying flat float dore;
varying flat float proche_releve;
varying float hauteur;

void vertex() {
	vec3 pied=MODEL_MATRIX[3].xyz;
	float r=max(.01,length(MODEL_MATRIX[0].xyz));
	float e=max(.01,length(MODEL_MATRIX[1].xyz));
	float h=INSTANCE_CUSTOM.w;
	// La treille emprunte au mirabellier son ancrage et sa hauteur de flexion.
	bool greffe=sous_bois && INSTANCE_CUSTOM.r<-.5;
	float dist=distance_flore(MAIN_CAM_INV_VIEW_MATRIX[3].xyz,pied,(jardin || greffe)?7.:r,h);
	espece=round(UV2.x);
	hasard=choix_flore(pied.xz);
	dore=.0;
	proche_releve=.0;
	hauteur=VERTEX.y*e;
	croissance=clamp(hauteur/max(.015,h),0.,1.22);
	monde=pied;
	rameau=vec3(.0,1.,.0);
	bool sans_pousse=!sous_bois && abs(UV2.y+1.)<.5 && hasard<.494;
	// 41 et 42 ferment la plate-bande, 43 et 44 sont ses feuilles d'ourlet.
	float rive=jardin?round(UV2.y):.0;
	bool ferme=rive==41. || rive==43.?INSTANCE_CUSTOM.x>.5:INSTANCE_CUSTOM.y>.5;
	if ((rive==41. || rive==42.) && !ferme) sans_pousse=true;
	float fin=sous_bois?relais.y:relais_bouquet(relais.y,UV2.y);
	if (dist<relais.x || dist>=fin || sans_pousse) {
		VERTEX=vec3(0.);
	} else {
		if (ferme && (rive==43. || rive==44.)) VERTEX.z+=rive==43.?.337:-.337;
		vec3 rel=mat3(MODEL_MATRIX)*VERTEX;
		if (jardin || (sous_bois && !greffe && (espece==5. || espece==29.))) {
			VERTEX.y+=(pied_flore(pied.xz+rel.xz)-pied.y)/e;
		} else if (pierre) {
			// Étirer les strates supérieures différemment d'une pierre à sa voisine.
			VERTEX.xz+=vec2(hasard-.5,.5-choix_flore(pied.zx+.7))*.29*croissance;
		} else {
			bool souche=!sous_bois && espece==5. && UV2.y>.5;
			bool rejet=!sous_bois && espece==46. && UV2.y>4.5;
			if (souche || rejet) {
				float ornee;
				VERTEX=collet_flore(VERTEX,UV2.y,pied,rel.xz,e,ornee);
				dore=ornee;
			}
			vec3 mouvement=courbure_flore(pied+rel,hauteur,h,hasard);
			// Les petites tiges plient dans la même direction que les herbes.
			if (sous_bois && !greffe) mouvement*=vec3(1.31,1.,1.31);
			float flexion=espece>=46.?.015*UV.y:.0;
			if (rejet) flexion=.019*smoothstep(.0,.177,hauteur/e);
			mouvement.xz+=oscillation(pied+rel,flexion,vent,TIME);
			if (souche) {
				mouvement*=smoothstep(.0,.184,hauteur/e);
				if (!suspendu && relais.y<limite-1.21) {
					proche_releve=smoothstep(relais.y-4.25,relais.y,dist);
				}
			}
			if (rejet && suspendu) mouvement=vec3(.0);
			VERTEX+=transpose(mat3(MODEL_MATRIX))*mouvement/vec3(r*r,e*e,dot(MODEL_MATRIX[2].xyz,MODEL_MATRIX[2].xyz));
			rameau=normalize(vec3(rel.x,.53*r+.29*hauteur,rel.z));
		}
		monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	}
}

Surface strate(float plan, vec3 point, vec3 normale) {
	// Réserver le plan le plus lisible à chaque pan de la pierre. Les trois
	// projections se superposent aussi sur la mousse qui la recouvre.
	vec3 poids=normale*normale;
	poids*=poids;
	poids/=max(.001,poids.x+poids.y+poids.z);
	vec3 dx=dFdx(point);
	vec3 dy=dFdy(point);
	Surface x=scan(plan,point.zy,dx.zy,dy.zy);
	Surface y=scan(plan,point.xz,dx.xz,dy.xz);
	Surface z=scan(plan,point.xy,dx.xy,dy.xy);
	return transition(transition(x,y,poids.y/max(.0001,poids.x+poids.y)),z,poids.z);
}

void fragment() {
	vec3 ton=COLOR.rgb;
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL)*(FRONT_FACING?1.:-1.);
	vec3 vue=CAMERA_POSITION_WORLD-monde;
	float distance_oeil=max(.0,length(vue)-plein_detail);
	vec3 oeil=normalize(vue);
	float relief=1.-smoothstep(2.15,7.36,distance_oeil);
	float cavite=1.;
	float rugosite=.923;
	if (espece==5. || espece==28. || espece==29. || (jardin && espece<46.)) {
		bool fut=espece==5.;
		bool lit=jardin && espece==24.;
		// Écorce dans le fil du tronc, rupture de strate en coordonnées monde
		// sur les pierres, joint des bordures suivi par le maillage lui-même.
		vec2 motif=monde.xz+monde.y*vec2(.471,.816);
		vec2 st=fut?UV+vec2(hasard,.19*hasard):jardin?monde.xz*1.35:motif*1.124;
		vec2 dx=dFdx(st),dy=dFdy(st);
		// Répartir le lichen sur trois plans. Une seule projection oblique
		// dessinait des zébrures à la jonction du tronc et des contreforts.
		vec3 poids=n*n;
		vec3 echantillon=monde*vec3(.641,.407,.621);
		// Au ras des parterres, les trois anciennes projections se lisent
		// à plat. Échelles et orientations indépendantes brisent le quadrillage.
		vec2 humus=mat2(vec2(.119,.086),vec2(-.086,.119))*monde.xz;
		vec2 feuilles=mat2(vec2(.773,-1.052),vec2(1.052,.773))*monde.xz;
		vec3 nappes=vec3(texture(bruit,lit?humus:echantillon.yz).r,texture(bruit,echantillon.xz).r,
			texture(bruit,lit?feuilles:echantillon.xy).r);
		float grain=dot(poids,nappes)+.252*texture(bruit,1.3*motif).r;
		float face=dot(n,normalize(vec3(-.6,.993,-.88)));
		float couche=grain+.219*face+.269*hasard;
		float pied=1.-smoothstep(.0,1.539+3.912*dore,hauteur);
		float mousse=fut?smoothstep(1.042-.206*dore,1.299-.177*dore,couche+.264*pied)*(.14+.86*pied):
			jardin?.0:smoothstep(.884,1.207,couche+.229*max(.0,n.y));
		if (espece==29.) mousse=1.;
		float plan=fut?1.:lit?13.:jardin?(ton.r>ton.g?3.:12.):7.;
		Surface peau;
		if (pierre) {
			peau=strate(plan,monde*1.124,n);
		} else {
			if (qualite>=2 && relief>.0) st=creuser(plan,st,dx,dy,oeil.xz,.012*relief);
			peau=scan(plan,st,dx,dy);
		}
		vec3 base=ton*(fut?vec3(.33)+peau.albedo*vec3(4.22,4.4,4.751):
			vec3(.254)+peau.albedo*vec3(3.82,3.54,3.12));
		if (lit) {
			// Fond de terre assourdi sous les coussinets de mousse.
			float vert=smoothstep(.279,.722,dot(nappes,vec3(.481,.327,.192)));
			base*=mix(vec3(.717,1.14,.912),vec3(.439,1.353,.913),vert);
			base=mix(base,vec3(dot(base,vec3(.292,.58,.128))),.229);
			mousse=.167+vert*(.437+.206*relief);
		}
		// Avant le changement de distance, reprendre la teinte de l'écorce
		// et de la mousse du modèle suivant avec le même échantillon de bois.
		vec3 loin=vec3(.0);
		if (proche_releve>.0) loin=pied_moyen(base,peau.albedo,hauteur,dore,hasard);
		if (pierre && abs(monde.z-1702.)<24. && abs(monde.x+204.)<21.) {
			// Éclats calcaires de la prairie ouest. La mousse reste au collet.
			float clair=1.-smoothstep(.53,1.,length((monde.xz-vec2(-204.,1702.))/vec2(19.,23.)));
			float pli=clamp(.05+.13*grain+.72*dot(base,vec3(.3,.56,.14)),.087,.491);
			base=mix(base,pli*vec3(1.09,.908,.813),clair);
			mousse*=1.-.946*clair;
		}
		if (mousse>.0) {
			Surface tapis;
			if (pierre) tapis=strate(8.,monde*1.295,n);
			else tapis=scan(8.,st*1.152,dx*1.152,dy*1.152);
			vec3 vert=vec3(.547,1.28,.319);
			float rehaut=smoothstep(.363,1.121,grain+.113*hasard);
			vec3 or=mix(vec3(1.057,1.227,.231),vec3(2.218,1.597,.241),rehaut);
			mousse*=1.-dore*(.218-.197*smoothstep(.471,.963,grain));
			float valeur=.18+dot(tapis.albedo,vec3(.541,.772,.095));
			vec3 lichen=mix(vert,or,dore)*valeur*(.373+.315*grain);
			lichen*=1.-.116*dore*max(.0,dot(n,soleil));
			base=mix(base,lichen,(.814-.081*dore+.067*dore*rehaut)*mousse);
			peau=transition(peau,tapis,mousse);
		}
		cavite=.532+.468*peau.cavite;
		rugosite=.391+.538*peau.rugosite;
		vec3 droite=cross(vec3(.0,1.,.0),n);
		if (dot(droite,droite)<.001) droite=vec3(1.,.0,.0);
		droite=normalize(droite);
		vec3 relief_scan=droite*peau.pente.x+cross(n,droite)*peau.pente.y;
		n=normalize(n+relief_scan*(.487+.431*relief)*(1.-proche_releve));
		ton=base*(.71+.347*smoothstep(-.05,.47,hauteur+.211*(grain-.5)));
		ton=mix(ton,loin,proche_releve);
		if (fut && !suspendu) {
			// Mousses du bois de la tour. Garder les aspérités et le lichen
			// doré dans les rais de jour, assombrir le revers des troncs.
			vec2 lieu=(monde.xz-vec2(2854.,-3918.))/vec2(98.,212.);
			float bois=1.-smoothstep(.057,.989,dot(lieu,lieu));
			float pli=smoothstep(.319,.886,grain+.113*n.y+.092*hasard);
			float ombre=clamp(.467+.53*dot(n,soleil),.0,1.);
			vec3 ecorce=mix(vec3(.372,.692,1.137),vec3(.773,1.03,.921),pli*ombre);
			ton*=mix(vec3(1.),ecorce,bois);
			ton+=vec3(.016,.052,.025)*bois*mousse*pli;
		}
		cavite=mix(cavite,1.,proche_releve);
		rugosite=mix(rugosite,.96,proche_releve);
	} else if (espece>=46.) {
		float travers=abs(UV.x-.5)*2.;
		float cote=1.-smoothstep(.0,.038+.059*(1.-UV.y),travers);
		float nervure=abs(fract(UV.y*5.76-.648*travers)-.5);
		float veine=(1.-smoothstep(.0,.116,nervure))*(1.-travers);
		ton*=.986+relief*(.231*cote+.174*veine+.059*sin(UV.y*74.+UV.x*77.));
		if (!sous_bois && espece==46. && UV2.y>4.5) {
			ton*=teinte_levee(UV.y,dore,hasard);
		} else if (espece==46.) {
			ton*=dominante_flore(hasard);
			ton*=mix(vec3(.408,.613,.739),vec3(1.139,1.139,.964),smoothstep(.08,.981,croissance));
			if (UV2.y>2.5) {
				float roux=smoothstep(.03,.13,COLOR.r-COLOR.g);
				ton*=mix(vec3(1.),vec3(1.431,.982,.792),roux);
				EMISSION=ton*(.171+.127*roux+.126*cote);
			}
		} else if (sous_bois && UV2.y>6.5) {
			// Pétales des massifs de la place, satinés au bord de la coupe.
			float pli=.5+.5*cos((UV.x-.5)*(28.+6.*UV.y));
			ton*=mix(vec3(1.076,.835,.794),vec3(.923,1.015,1.076),hasard);
			ton*=.75+.173*smoothstep(.06,.91,UV.y)+.109*relief*pli;
			EMISSION=ton*.037;
		} else {
			ton*=vec3(1.104,1.057,1.089);
			EMISSION=ton*.072;
		}
		n=normalize(.68*n+rameau);
		BACKLIGHT=ton*(espece==47.?.516:.353);
	} else if (espece==10.) {
		rugosite=.612;
		BACKLIGHT=ton*.179;
		if (!sous_bois || (ton.r>.481 && ton.g>.154 && ton.b<.157)) EMISSION=ton*.206;
	} else {
		ton*=dominante_flore(hasard)*(.641+.394*smoothstep(.0,.69,croissance));
	}
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	ALBEDO=ton*cavite*mix(vec3(1.),vec3(1.119,.946,.83),soir);
	ROUGHNESS=rugosite;
	AO=cavite;
	SPECULAR=.238;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}

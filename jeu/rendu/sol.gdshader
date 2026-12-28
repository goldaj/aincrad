shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"

uniform sampler2D terroir : filter_nearest, repeat_disable;
uniform sampler2D plateau : filter_nearest, repeat_disable;
uniform sampler2D nappes : filter_nearest, repeat_disable;
uniform sampler2D regions : filter_linear_mipmap, repeat_disable;
uniform float plein_detail = 0.;
uniform float intervalle=.3125;
uniform sampler2D masque : filter_linear_mipmap, repeat_disable;
uniform sampler2D passage : filter_linear_mipmap, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
uniform float etendue = 768.0;
#include "res://rendu/air.gdshaderinc"
#include "res://plateau/ombres_futaie.gdshaderinc"
#include "res://plateau/greve.gdshaderinc"
#include "res://rendu/champ.gdshaderinc"
#include "res://plateau/flore_pays.gdshaderinc"
#include "res://plateau/parvis.gdshaderinc"
#include "res://plateau/usure.gdshaderinc"
#include "res://plateau/empreintes.gdshaderinc"
#include "res://plateau/sol_local.gdshaderinc"
uniform float vent = 1.0;
#include "res://plateau/herbages.gdshaderinc"
varying vec3 monde;
varying float cote_greve;

void vertex() {
	cote_greve=-64.;
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if (UV2.y>.5 && UV2.x<.5) {
		int n=textureSize(plateau,0).x-1;
		ivec2 p=ivec2(round((monde.xz+vec2(2240.,5280.))*.4));
		float h=texelFetch(plateau,p,0).r;
		cote_greve=min(2.5,texelFetch(nappes,p,0).r-h);
		float x=texelFetch(plateau,ivec2(max(0,p.x-1),p.y),0).r-texelFetch(plateau,ivec2(min(n,p.x+1),p.y),0).r;
		float z=texelFetch(plateau,ivec2(p.x,max(0,p.y-1)),0).r-texelFetch(plateau,ivec2(p.x,min(n,p.y+1)),0).r;
		VERTEX.y=h;
		monde.y=h;
		NORMAL=normalize(vec3(x,5.,z));
	} else if (UV2.x>.5) {
		int n=textureSize(terroir,0).x-1;
		ivec2 p=ivec2(round(monde.xz/intervalle+float(n)*.5));
		float h=texelFetch(terroir,p,0).r;
		float x=texelFetch(terroir,ivec2(max(0,p.x-1),p.y),0).r-texelFetch(terroir,ivec2(min(n,p.x+1),p.y),0).r;
		float z=texelFetch(terroir,ivec2(p.x,max(0,p.y-1)),0).r-texelFetch(terroir,ivec2(p.x,min(n,p.y+1)),0).r;
		VERTEX.y=h;
		monde.y=h;
		NORMAL=normalize(vec3(x,intervalle*2.,z));
	}
}

void fragment() {
	vec2 pos=monde.xz;
	if (distance(pos,vec2(2834.,-218.))>5000.) discard;
	vec2 dx=dFdx(pos);
	vec2 dy=dFdy(pos);
	vec2 dh=vec2(dFdx(monde.y),dFdy(monde.y));
	vec2 variations=vec2(texture(bruit, pos*.019).r,texture(bruit,pos*.073+.35).r)-.5;
	float tache=texture(bruit,pos*.246).r-.5;
	float grain=texture(bruit,pos*.838).r-.5;
	vec2 tc=(pos+variations*.631+.173*vec2(tache,grain))/etendue+.5;
	vec4 code=texture(masque,tc);
	code*=1.-smoothstep(.493,.5,max(abs(tc.x-.5),abs(tc.y-.5)));
	vec2 region_uv=(pos+vec2(2240.,5280.)+.94*variations+.21*vec2(tache,grain))/10240.;
	vec4 zone=texture(regions,region_uv);
	float raccord=smoothstep(316.,363.,length(pos));
	vec4 grand=vec4(zone.r,zone.g,zone.b*.777,.0);
	code=mix(code,grand,raccord);
	float parcelle=textureGrad(parvis,adresse_parvis(pos+.131*variations),
		dx/TAILLE_PARVIS,dy/TAILLE_PARVIS).r;
	float dalle=smoothstep(.145,.409,parcelle+.039*grain);
	float trottoir=dalle*(1.-smoothstep(.64,.99,code.g));
	code.r=max(code.r,dalle);
	code.g=max(code.g,pos.y>=982. || pos.y< -2418. ? dalle : dalle*smoothstep(.372,.471,parcelle));
	vec2 localite=pos+variations*.451;
	vec2 abri=fond_abri(localite);
	float ravin=fond_pont(localite);
	float cour=0.;
	if (abs(pos.x-3956.)<36. && abs(pos.y-3404.)<38.) cour=terre_arriere(localite);
	code.rg*=1.-ravin;
	code.r=max(code.r,max(abri.x,cour));
	code.g*=1.-max(abri.x,cour);
	vec2 cm=(pos+.19*variations+.046*vec2(tache,grain))*(2./etendue)+.5;
	vec2 traces=texture(passage,cm).rg;
	traces*=1.-smoothstep(.431,.499,max(abs(cm.x-.5),abs(cm.y-.5)));
	float maille=texture(bruit,pos*.0039-vec2(TIME*.0013,TIME*.00034)*vent).r;
	float plage=texture(bruit,pos*.00837+vec2(.342,.13)).r;
	float cote=variations.y*.44+grain*.19+tache*.319;
	// La litière avance jusqu'au pied du marcheur dans les bois. Les
	// sentes gardent un seul passage et les routes une banquette centrale.
	float sentier_frais=.0;
	float sentier_humide=.0;
	if (raccord>.0 && code.r>.018 && code.g<.82) {
		vec2 profil=usure_piste(pos);
		float effet=raccord*(1.-max(max(ravin,dalle),max(abri.x,cour)))*(1.-smoothstep(.07,.82,code.g));
		float roulage=smoothstep(.15,.83,profil.y)*effet;
		float sente=smoothstep(.15,.74,-profil.y)*effet;
		float lateral=abs(axe_piste(pos,profil)+.29*variations.x+.17*tache+.041*grain);
		float largeur=lateral+.83*cote-.592*variations.y+.792*(plage-.5)*sente;
		float bord=sente*smoothstep(.61,1.72,largeur)+.719*roulage*smoothstep(1.13,2.52,largeur);
		code.r*=1.-.91*bord;
		// Litière sur les bords sous la voûte, trous d'eau peu profonds au marais.
		vec4 milieu=milieux_flore(pos);
		float couvert=max(milieu.z,max(milieu.x,
			1.-smoothstep(.722,1.04,length((pos-vec2(65.,802.))/vec2(558.,763.)))));
		float humus=smoothstep(.142,.862,plage+variations.x+tache*.686);
		code.b=max(code.b,bord*max(zone.b,.718*couvert*humus)*.971);
		sentier_humide=sente*milieu.y*(1.-smoothstep(.713,1.521,largeur));
		sentier_frais=sente*(1.-smoothstep(.11,.982,largeur));
		float axe=abs(lateral-(.743+.103*variations.y+.04*grain));
		float empreinte=(1.-smoothstep(.063,.236+.18*plage,axe))*(.74+.28*variations.y+.451*tache);
		float median=1.-smoothstep(.147,.558,largeur);
		float talus=smoothstep(1.07,1.57,largeur);
		traces.r+=roulage*max(median*.91,talus)+sente*smoothstep(.425,1.13,largeur);
		traces.g+=roulage*empreinte+.381*sentier_frais;
	}
	float abord=entree_jetee(localite+.194*vec2(tache,grain));
	code.r=max(code.r,abord*(.775+.162*grain+.261*variations.x));
	traces.g+=abord*.438;
	float pavage = smoothstep(.081,.815,code.g+cote*.644);
	float chemin = smoothstep(.088,.836,code.r+cote*.61);
	float ombre=code.b;
	float terre=smoothstep(.094,.423,code.a+cote*.57);
	float ble=smoothstep(.602,.856,code.a);
	float profondeur=max(0.,length(VERTEX)-plein_detail);
	vec3 regard = mat3(INV_VIEW_MATRIX) * VIEW;
	vec2 vers=regard.xz/(max(.0,regard.y)+.18);
	Surface choix;
	choix.albedo=vec3(0.);
	choix.pente=vec2(0.);
	choix.rugosite=.9;
	choix.cavite=1.;
	float dur=max(chemin,terre);
	float sentier=chemin*(1.-pavage)*(1.-terre);
	float humide=.0;
	if (dur<.998) {
		vec2 uv=pos*.412+variations*.124;
		Surface tapis=scan(12.,uv,dx*.412,dy*.412);
		float vert=dot(tapis.albedo,vec3(.39,.5,.11));
		vec3 sombre=vec3(.164,.338,.144);
		vec3 printemps=vec3(.627,1.284,.205);
		float herbes=smoothstep(.127,.85,plage+variations.x*.519+tache*.485);
		vec3 grad=mix(sombre,printemps,herbes);
		float pousse=smoothstep(.246,.585,tapis.albedo.g+.623*tapis.albedo.r+cote*.65);
		vec3 h=grad*(.052+1.137*vert)*(.817+.291*pousse);
		float lointain=smoothstep(7.,46.,profondeur);
		vec3 teinte_herbe=vec3(.149,.296,.026)*saison(pos);
		vec3 mousse=teinte_herbe*(.656+.616*herbes+.667*cote+.186*(plage-.5));
		tapis.albedo=mix(h*.92+tapis.albedo*.062,mousse,.206+.756*lointain);
		tapis.pente*=.721;
		float feuilles=smoothstep(.188,.771,ombre+variations.x*.226+tache*.244);
		if (feuilles>.01) {
			Surface litiere=scan(13.,pos*.49,dx*.49,dy*.49);
			litiere.albedo*=vec3(.736,.826,.753);
			tapis=transition(tapis,litiere,feuilles*.912);
		}
		tapis.albedo*=mix(vec3(1.),vec3(1.17,.975,.78),soir);
		choix=tapis;
	}
	if (dur>.002) {
		vec2 uv = pos*.424+variations*.041;
		float detail=qualite<2 ? .0 : 1.-smoothstep(3.,16.,profondeur);
		if (detail>.0 && sentier>.035) uv=creuser(11.,uv,dx*.424,dy*.424,vers,.008*detail);
		Surface sol=scan(11.,uv,dx*.424,dy*.424);
		sol.albedo*=vec3(1.743,1.473,1.191)*(.82+.367*plage+cote*.53);
		sol.pente*=1.011;
		if (sentier>.015) {
			float effritement=smoothstep(.04,.77,.332+variations.x*.56+tache*.73+cote*.88);
			vec2 p=pos*1.193+variations*.201+vec2(.34,.58);
			float bosse=textureGrad(epaisseur,vec3(p,10.),dx*1.193,dy*1.193).r;
			float eclats=smoothstep(.612,.792,bosse+.348*effritement+.45*grain-.132);
			if (eclats>.005) {
				if (detail>.0) p=creuser(10.,p,dx*1.193,dy*1.193,vers,.026*detail);
				Surface silex=scan(10.,p,dx*1.193,dy*1.193);
				silex.albedo*=vec3(1.297,1.26,1.28)*(.893+.669*grain);
				silex.pente*=1.523;
				sol=transition(sol,silex,sentier*eclats*(.47+.529*effritement)*(1.-.604*traces.g));
			}
		}
		if (pavage>.0 || chemin>.0) {
			float repartition=smoothstep(.46,.632,plage+variations.x*.293+tache*.106);
			float pierres=chemin*smoothstep(.591,.841,plage+variations.x*.71+.236*tache);
			float bord=max(mix(pierres,1.-pavage*.736,pavage),pavage*repartition*.823);
			float proche=detail;
			if (bord>.01) {
				vec2 p=pos*.556+variations*.148;
				if (proche>.0) p=creuser(10.,p,dx*.556,dy*.556,vers,proche*.013);
				Surface ancien=scan(10.,p,dx*.556,dy*.556);
				ancien.albedo*=vec3(1.243,1.203,1.31);
				sol=transition(sol,ancien,bord);
			}
			if (pavage>.01) {
				vec2 p=pos*.373+variations*.034;
				if (proche>.0) p=creuser(9.,p,dx*.373,dy*.373,vers,proche*.014);
				Surface ville=scan(9.,p,dx*.373,dy*.373);
				ville.albedo*=vec3(1.736,1.828,2.067)*(.876+.363*variations.x+.269*maille);
				// La bordure claire des boutiques et des patios change le sens
				// de pose des pierres au bord du grand axe.
				if (trottoir>.01) {
					vec2 trame=(pos.yx+.016*variations)*vec2(.64,.516);
					Surface seuil=scan(9.,trame,dx.yx*vec2(.64,.516),dy.yx*vec2(.64,.516));
					seuil.albedo*=vec3(2.15,1.936,1.77)*(.773+.365*plage+.21*variations.y);
					seuil.pente=seuil.pente.yx;
					ville=transition(ville,seuil,trottoir);
				}
				ville.pente*=1.17;
				ville.rugosite*=.812;
				sol=transition(sol,ville,pavage*(1.-smoothstep(.688,.998,bord+.41*cote)));
			}
		}
		if (sentier>.015) {
			float use=smoothstep(.215,.71,plage+.86*variations.x+.71*tache+.196*grain);
			float levee=smoothstep(.271,.701,pousses(pos)+.73*variations.x+tache*.619);
			float herbe_rare=sentier*smoothstep(.26,.821,traces.r+.935*cote-.292*use)*(.097+.863*levee);
			if (herbe_rare>.023) {
				vec2 p=pos*.583+variations*.088;
				Surface talus=scan(12.,p,dx*.583,dy*.583);
				talus.albedo=talus.albedo*vec3(.413,.796,.291)+vec3(.039,.061,.012)*(.743+.45*use);
				sol=transition(sol,talus,herbe_rare*.852);
			}
			float roue=traces.g*(.354+.447*use);
			sol.albedo*=mix(vec3(1.),vec3(.766,.843,.893),sentier_frais);
			float motte=smoothstep(.26,.64,plage+variations.y*.526+.34*grain);
			sol.albedo*=mix(vec3(1.),vec3(1.137,1.028,.914)*(.804+motte*.197+.372*grain-.47*roue),sentier);
			// Terre brune encore fraîche au creux de quelques passages de roue.
			float mouille=smoothstep(.661,.873,plage+variations.x*.785+.378*tache);
			humide=sentier*smoothstep(.38,.701,roue+.185*grain)*mouille;
			if (sentier_humide>.0) {
				float tourbe=smoothstep(.27,.58,plage+.843*variations.y+.561*tache+.226*grain);
				float flaque=smoothstep(.713,.842,plage+.59*variations.y+.377*tache+.128*grain);
				sol.albedo*=mix(vec3(1.),vec3(.573,.653,.721),tourbe*sentier_humide);
				humide=max(humide,flaque*sentier_humide);
			}
			sol.pente*=1.-.61*humide;
			sol.rugosite=mix(sol.rugosite,.324+.17*grain,humide);
			sol.albedo*=mix(vec3(1.),vec3(.686,.771,.791),humide);
		}
		float sillon=(pos.x*.99755+pos.y*.06994)*5.984-1.78;
		float lignes=.683+.131*cos(sillon+.474*variations.y)+tache*.129;
		float culture=mix(lignes,.663,ble);
		sol.albedo*=mix(vec3(1.),mix(vec3(.79,.651,.538),vec3(1.062,.845,.466),ble)*culture,terre);
		sol.pente.x+=sin(sillon)*.34*terre*(1.-ble);
		choix=transition(choix,sol,dur);
	}
	float ensoleille=smoothstep(.215,.623,maille+.074*variations.x);
	vec3 teinte=mix(vec3(.606,.751,.844),vec3(1.176,1.102,1.034),ensoleille);
	float cavite=clamp(choix.cavite*.633+.367,.0,1.);
	teinte*=mix(vec3(1.),vec3(.323,.364,.417),ombre)*(.62+.38*cavite);
	float colline=smoothstep(72.,291.,profondeur);
	float bois=texture(bruit,pos*.0343).r;
	vec3 val=vec3(.124,.289,.034)*(.469+.947*plage+.232*grain);
	vec3 prairie=mix(val*vec3(.496,.561,.571),val,smoothstep(.193,.747,bois+.437*variations.x));
	vec3 couleur=mix(choix.albedo*teinte,prairie,colline*.421*(1.-chemin));
	if (raccord>.0) {
		float berge=smoothstep(.019,.63,zone.a);
		vec3 pierre=vec3(.237,.227,.216)*(.73+.487*plage+.44*tache+.49*grain);
		vec3 n=mat3(INV_VIEW_MATRIX)*NORMAL;
		float pente=1.-smoothstep(.69,.963,n.y);
		float part=pente*(1.-chemin)*(1.-smoothstep(42.,139.,profondeur))*raccord;
		if (part>.004) {
			// Sur le dévers, garder la hauteur dans les deux projections.
			// L'axe horizontal du scan tourne au passage d'un éperon.
			vec2 poids=n.xz*n.xz;
			poids*=poids;
			poids/=max(.001,poids.x+poids.y);
			vec3 p=monde*vec3(.371,.473,.371);
			Surface a=scan(7.,p.yz,vec2(dh.x*.473,dx.y*.371),vec2(dh.y*.473,dy.y*.371));
			Surface b=scan(7.,p.xy,vec2(dx.x*.371,dh.x*.473),vec2(dy.x*.371,dh.y*.473));
			vec3 motif=poids.x*a.albedo+poids.y*b.albedo;
			vec3 accent=poids.x*vec3(0.,a.pente)+poids.y*vec3(b.pente,0.);
			accent-=n*dot(n,accent);
			pierre*=mix(vec3(1.),.416+2.71*motif,part*.837);
			float strate=sin(monde.y*3.86+pos.x*.342+pos.y*.257+variations.y*.86);
			float mousse=smoothstep(.57,.872,.132*strate+plage+.212*tache+.618*grain+.376*(n.y-.72));
			pierre*=mix(vec3(1.),vec3(.636,1.012,.338),mousse*.733);
			pierre*=.912+.092*strate+.056*grain;
			NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*accent*(part*.928));
			choix.pente*=1.-part;
		}
		vec3 pre=prairie_flore(pos);
		vec4 milieu=milieux_flore(pos);
		vec4 pres=pres_flore(pos);
		float relais=smoothstep(.22*limite_touffes,.812*limite_touffes,max(.0,profondeur));
		float prairie_libre=1.-smoothstep(.072,.61,max(max(zone.a,zone.b),max(chemin,dalle)));
		relais*=prairie_libre*(1.-pente)*(1.-pente_rezeru(pos));
		if (relais>.002) {
			vec3 fauche=foin(couleur,monde,dx,dy,profondeur,pre,milieu,pres,maille,plage,variations);
			couleur=mix(couleur,fauche,relais);
		}
		vec3 fond=nuances_flore(couleur,pos,zone,pre,milieu,pres);
		fond=couchant_prairie(pos,fond,soir,prairie_libre*(.541+.377*pre.y+.171*pre.x+.237*variations.x));
		fond=mix(fond,pierre,pente*(1.-chemin)*.943);
		fond=mix(fond,vec3(.223,.207,.144)*(.84+.51*tache+.37*grain),berge*.88);
		fond=mix(fond,pierre*vec3(.552,.611,.751),ravin*(.89-.473*plage));
		if (abri.x>.001) {
			Surface roc=scan(7.,pos*.537,dx*.537,dy*.537);
			vec3 fraiche=roc.albedo*vec3(.769,.859,.928);
			fond=mix(fond,fraiche,abri.x*(.728+.261*grain))*(1.-abri.y*.877);
			if (localite.x<.0) {
				float profondeur_niche=localite.y< -1518. ? localite.y+1701. : -1360.-localite.y;
				// Au droit des fissures, l'argile s'assombrit puis cède
				// au gravier. Les filets d'humidité suivent les deux rives.
				float cote=abs(localite.x+(localite.y< -1518. ? 283. : 441.));
				float roche=smoothstep(-5.42,1.26,profondeur_niche+1.83*tache);
				float bande=abs(cote-2.141+1.13*variations.x-.31*grain);
				float eau=smoothstep(.326,.772,.46+grain+.317*variations.y)*(1.-smoothstep(.096,1.19,bande));
				eau*=abri.x*smoothstep(-5.18,1.52,profondeur_niche);
				Surface menu=scan(10.,pos*.762,dx*.762,dy*.762);
				vec3 lit=menu.albedo*vec3(.678,.774,.831)*(1.-eau*.593);
				fond=mix(fond,lit,abri.x*roche*.592);
				fond*=1.-.642*smoothstep(-.5,5.41,profondeur_niche)*abri.y;
				roc.pente=mix(roc.pente,menu.pente,roche*.692);
				humide=max(humide,eau);
				choix.rugosite=mix(choix.rugosite,.254,eau);
			}
			choix.pente=mix(choix.pente,roc.pente,abri.x);
		}
		if (abs(pos.x-2602.5)<74. && abs(pos.y-4503.)<16.)
			promenade_sud(pos,dx,dy,variations,tache,grain,teinte,fond,choix.pente,choix.rugosite,cavite);
		if (abs(pos.x-3179.)<9. && abs(pos.y-2803.)<9.)
			couronne_de_pierre(pos-vec2(3179.,2803.),false,dx,dy,variations,tache,grain,
					teinte,fond,choix.pente,choix.rugosite,cavite);
		if (cour>.001) {
			// Terre battue, gravillons clairs et mince liseré d'humidité au puisage.
			vec2 ecart=pos-vec2(3951.,3417.);
			float zone_puits=length(ecart);
			float joint=1.-smoothstep(3.88,4.23,zone_puits);
			float limon=1.-smoothstep(3.974,5.252,zone_puits+.481*variations.x-.211*grain+.52*tache);
			limon*=smoothstep(.279,.748,.738*plage+.572*tache+.42*grain+.153*ecart.x-.107*ecart.y);
			float poudre=smoothstep(.22,.67,plage+variations.y*.479+grain*.22);
			float eclats=smoothstep(.567,.716,tache*.41+grain*.81+.079*variations.x);
			vec3 sec=mix(fond*vec3(1.036,1.082,.887),vec3(.397,.281,.154)*teinte,.39)*(.813+.341*poudre);
			sec=mix(sec,vec3(.662,.571,.377)*teinte,eclats*.388);
			fond=mix(fond,sec*(1.-.647*joint-.29*limon),cour);
			choix.rugosite=mix(choix.rugosite,.386,limon*cour);
		}
		if (pos.x< -1042. && abs(pos.y-2508.)<196.)
			rezeru(pos,dx,dy,variations,grain,tache,plage,profondeur,dalle,chemin,n.y,monde.y,teinte,
					fond,choix.pente,choix.rugosite,cavite);
		if (cote_greve>-.421 && zone.a>.0 && profondeur<94.) {
			float bande=smoothstep(-.421,-.083,cote_greve+.119*variations.x+.17*grain);
			bande*=1.-smoothstep(45.,94.,profondeur);
			vec4 sable=laisses(pos,cote_greve,TIME*vent);
			fond=mix(fond,sable.rgb,bande);
			humide=max(humide,bande*(.48+.515*sable.a));
			choix.pente*=1.-bande*.71;
		}
		if (profondeur<56. && abs(pos.x-4209.4)<22. && abs(pos.y-3580.73)<22.)
			fin_de_rue(pos,dx,dy,variations,grain,tache,chemin,profondeur,teinte,
					fond,choix.pente,choix.rugosite);
		fond*=mix(vec3(1.),vec3(.397,.525,.674),ombre_table(monde,CAMERA_POSITION_WORLD));
		fond*=ombres_futaie(monde,VERTEX,zone.a,cote_greve,dx,dy,n);
		couleur=mix(couleur,fond,raccord);
	}
	ALBEDO=couleur;
	SPECULAR=mix(.046,.313,dur)+.233*humide;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	ROUGHNESS=clamp(choix.rugosite,.496-.22*humide,.984);
	AO=cavite;
	vec2 courbe=choix.pente*(1.-smoothstep(23.,109.,profondeur));
	vec3 perturbation=mat3(VIEW_MATRIX)*vec3(courbe.x,0.,-courbe.y);
	NORMAL=normalize(NORMAL+.945*perturbation);
}

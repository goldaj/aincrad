shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/relief.gdshaderinc"
uniform sampler2D vitrines : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
#include "res://rendu/air.gdshaderinc"
uniform float vent = 1.0;
varying vec3 monde;
varying flat float touche;
varying flat vec4 glacis;
// Un MultiMesh regroupe plusieurs arbres. Transmettre le repère du pied
// depuis le sommet afin de conserver l’échelle et la position de chaque sujet.
varying flat vec3 ancrage;
varying flat vec2 proportions;

void vertex() {
	touche = round(UV2.x);
	glacis = INSTANCE_CUSTOM;
	ancrage=MODEL_MATRIX[3].xyz;
	proportions=vec2(length(MODEL_MATRIX[0].xyz),length(MODEL_MATRIX[1].xyz));
	if (touche == 20. && UV2.y>5.) UV+=INSTANCE_CUSTOM.xy;
	if ((touche == 1. || touche == 8. || touche == 27.) && UV2.y>7.5) {
		UV += INSTANCE_CUSTOM.xy;
	}
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if (touche==5. && UV2.y>.55 && UV2.y<2.5) {
		// 1 pour l'empattement du tronc, 2 pour les racines qui suivent la terre.
		float poids=(1.-smoothstep(.015,.251,VERTEX.y))*smoothstep(.018,.158,length(VERTEX.xz));
		if(poids>.0001){
			float delta=(relief(monde.xz)-MODEL_MATRIX[3].y)*poids;
			VERTEX.y+=delta/max(.016,length(MODEL_MATRIX[1].xyz));
			monde.y+=delta;
		}
	}
	if (touche==46.) {
		// Les feuilles mortes sont ancrées à la surface sous chaque nervure.
		float delta=relief(monde.xz)+.0016+VERTEX.y*proportions.y-monde.y;
		VERTEX.y+=delta/max(.016,proportions.y);
		monde.y+=delta;
	}
	if (touche == 21. || touche==44. || (touche == 22. && UV2.y>.001)) {
		// Coordonnées continues sur les bandes cousues. Le bord attaché est immobile.
		float theta = TIME*2.18 - monde.x*1.63 - monde.z*.417;
		float amplitude = .58+.25*sin(TIME*.85-monde.x*.41)+.17*sin(theta*1.42);
		float prise = UV2.y*vent*amplitude;
		VERTEX.z += prise*(sin(theta)+.43*sin(theta*2.17+monde.y*2.91));
		VERTEX.x += prise*(.317*cos(theta*.79)+.49);
		VERTEX.y += prise*(.214+.386*sin(theta*.89+monde.z));
	}
}

// Motif d'atelier répété autour du profil, atténué à distance.
vec3 decor_poterie(vec2 p, float grain) {
	float n=7.+2.*glacis.w;
	float theta=6.2831853*p.x*n;
	float v=p.y;
	float bande=abs(v-.5);
	float ondulation=cos(theta)*.136;
	float a=abs(v-.518+ondulation);
	float b=abs(v-.518-ondulation);
	float cadre=abs(bande-.36);
	float losange=abs(.31*abs(fract(p.x*n)-.5)+bande-.127);
	float aa=clamp(fwidth(p.y)*.87,.002,.25);
	float fleur=(glacis.w<1.6) ? min(a,b) : losange;
	float ivoire=1.-smoothstep(.016,.016+aa,min(fleur,abs(bande-.283)));
	float fil=1.-smoothstep(.017,.017+aa,min(cadre,abs(cadre-.061)));
	float pepin=1.-smoothstep(.026,.026+aa,length(vec2(sin(theta)*.174,bande)));
	float force=1.-smoothstep(.063,.21,aa);
	vec3 fond=glacis.rgb*(.794+grain*.461);
	vec3 or=vec3(.923,.582,.139);
	fond=mix(fond,vec3(.932,.823,.48),ivoire*force);
	fond=mix(fond,or,max(fil,pepin)*force);
	return fond*(.628+.54*smoothstep(.04,.881,v));
}

void fragment() {
	vec3 base = COLOR.rgb;
	vec3 ambre = vec3(1.,.527,.159);
	NORMAL = normalize(NORMAL) * (FRONT_FACING ? 1.0 : -1.0);
	vec3 vue_monde = mat3(INV_VIEW_MATRIX) * VIEW;
	vec3 rayon = mat3(INV_VIEW_MATRIX) * reflect(-VIEW,NORMAL);
	vec2 cour = monde.xz+monde.y*vec2(.673,.927);
	float n = texture(bruit,cour*.132).r;
	float t = texture(bruit,cour*.816).r;
	float patine = .63*n+.37*t;
	float rugosite = .85;
	float source = -1.;
	float force = .87;
	float profondeur = .008;
	vec2 rotation = vec2(1.);
	bool bois = touche == 2. || touche == 22.;
	bool tuile = touche == 1. || touche == 8. || touche == 27.;
	bool gres = touche == 20. || touche == 24. || touche == 3.;
	if (bois) {
		source=0.;
		rotation=vec2(2.028,1.462);
		force=.943;
		profondeur=.004;
	} else if (touche == 5.) {
		source=1.;
		force=1.264;
		profondeur=.0096;
	} else if (gres) {
		source=touche==20. ? 7. : 2.;
		rotation=touche==20. ? vec2(2.018) : vec2(2.86);
		force=touche==20. ? .926 : .698;
	} else if (touche == 4.) {
		source=3.;
		rotation=vec2(1.069,.897);
		force=1.08;
		profondeur=.017;
	} else if (tuile) {
		source=touche==1. ? 4. : touche==8. ? 5. : 6.;
		profondeur=UV2.y>7.5 ? .002 : .013;
		force=UV2.y>7.5 ? .618 : .901;
	} else if (touche == 45.) {
		source=7.;
		profondeur=.001;
		rotation=vec2(.079);
		force=.512;
	} else if (touche == 28. || touche == 29.) {
		source=touche-21.;
		force=1.02;
		profondeur=.015;
	}
	vec2 coord = UV*rotation;
	if (touche==45.) coord+=ancrage.xz*.817;
	vec2 tang = vec2(dot(VIEW,TANGENT),-dot(VIEW,BINORMAL))/(.325+abs(dot(VIEW,NORMAL)));
	if (bois) {
		coord = vec2(-coord.y,coord.x);
		tang = vec2(-tang.y,tang.x);
	}
	vec2 dx=dFdx(coord);
	vec2 dy=dFdy(coord);
	NORMAL_MAP=vec3(.5,.5,1.);
	NORMAL_MAP_DEPTH=1.;
	AO=1.;
	METALLIC=.0;
	SPECULAR=.5;
	if (source>=0.) {
		float proximite = 1.-smoothstep(4.,14.,length(VERTEX));
		if (qualite>=2 && proximite>.0) {
			coord=creuser(source,coord,dx,dy,tang,profondeur*proximite);
		}
		// Projection cylindrique commune aux contreforts et aux racines.
		// Le grain vertical s'infléchit vers le sol puis rejoint l'UV de la fibre.
		float jonction=.0;
		vec2 collet=coord;
		vec3 contour=NORMAL;
		if (touche==5. && UV2.y>.55 && UV2.y<2.5 && proximite>.0) {
			vec3 p=monde-ancrage.xyz;
			float echelle=max(.015,proportions.x);
			float r=length(p.xz)/echelle;
			float h=p.y/max(.015,proportions.y);
			jonction=proximite*(1.-smoothstep(.143,.267,r))*(1.-smoothstep(.162,.314,h));
			vec2 ecart=p.xz/max(.001,length(p.xz));
			vec3 radial=normalize(vec3(ecart.x,.173+.55*smoothstep(.061,.177,r),ecart.y));
			contour=normalize(mat3(VIEW_MATRIX)*radial);
			float phase=atan(ecart.y,ecart.x+.00001)*.318309886;
			float courbe=max(.0,r-.096);
			collet=vec2(phase,(-h+1.123*courbe)*3.47)+fract(ancrage.xz*vec2(.31,.67));
		}
		vec2 ddx=dFdx(collet);
		vec2 ddy=dFdy(collet);
		ddx.x-=2.*round(ddx.x*.5);
		ddy.x-=2.*round(ddy.x*.5);
		Surface e=scan(source,coord,dx,dy);
		if (jonction>.001) {
			e=transition(e,scan(1.,collet,ddx,ddy),jonction);
			base=mix(base,vec3(.785,.703,.586)*(.677+.323*smoothstep(.032,.472,monde.y-ancrage.y)),jonction);
			NORMAL=normalize(mix(NORMAL,contour,jonction*.684));
		}
		vec3 pigmentation=e.albedo;
		float ton=dot(pigmentation,vec3(.281,.607,.112));
		rugosite=.283+.687*e.rugosite;
		float creux=.34+.66*e.cavite;
		AO=creux;
		vec2 relief_local=bois ? vec2(-e.pente.y,e.pente.x) : e.pente;
		NORMAL_MAP=vec3(.5+.5*relief_local,1.);
		NORMAL_MAP_DEPTH=force;
		if (bois) {
			if (glacis.w>11.5 && glacis.w<12.5) base*=glacis.rgb;
			float grain=clamp(.243+ton*6.66,.196,2.38);
			base*=mix(vec3(grain),vec3(.094)+pigmentation*6.93,.246);
			base*=vec3(1.,.923,.918)*(.793+.416*patine);
			float usure=smoothstep(.417,.56,ton+.234*patine);
			base=mix(base,vec3(.561,.401,.262),usure*.219);
			float humidite=(1.-smoothstep(2.15,3.18,monde.y+patine*.51));
			base*=mix(vec3(1.),vec3(.376,.493,.472),humidite*.874);
			if (touche==22.) base*=1.067;
		} else if (tuile) {
			if (touche==1.) base*=mix(vec3(ton),pigmentation,.834)*vec3(1.937,1.672,1.67);
			else if (touche==27.) base*=(.091+pigmentation*6.663)*vec3(.922,.867,1.207);
			else base*=.057+4.033*ton;
			float herbe=texture(bruit,cour*2.612).r;
			float mousse=smoothstep(.633,.813,patine+sin(monde.x)*.023+.186*(herbe-.46));
			base=mix(base,vec3(.112,.127,.047)*(.32+patine)*(.348+.853*herbe+ton*1.038),mousse*.872);
			base*=.682+n*.63;
		} else if (touche==5.) {
			base*=vec3(.042,.036,.027)+pigmentation*vec3(2.08,2.616,3.34);
			float humidite=1.-smoothstep(.16,2.366,monde.y-ancrage.y);
			float lichen=smoothstep(.594,.742,patine+.101*humidite);
			float sous_ecorce=1.-smoothstep(2.2,9.,length(VERTEX));
			if (sous_ecorce>.001 && UV2.y<5.5) {
				vec2 detail=vec2(coord.x*3.06,coord.y*2.83)+vec2(.124,.917);
				Surface vaisseau=scan(1.,detail,dx*3.06,dy*2.83);
				if (jonction>.001) {
					Surface grain=scan(1.,collet*vec2(3.,2.83),ddx*vec2(3.,2.83),ddy*vec2(3.,2.83));
					vaisseau=transition(vaisseau,grain,jonction);
				}
				float fibre=dot(vaisseau.albedo,vec3(.317,.546,.137));
				base*=mix(1.,clamp(.721+fibre*2.82,.69,1.547),sous_ecorce);
				NORMAL_MAP.xy=clamp(NORMAL_MAP.xy+vaisseau.pente*.184*sous_ecorce,vec2(.02),vec2(.98));
				lichen*=.63+.614*smoothstep(.041,.15,fibre);
				if (UV2.y>.55 && UV2.y<2.5) {
					// Coussinets humides sur les replats du collet. Les deux parties
					// partagent les mêmes coordonnées pour que les plaques se raccordent.
					vec2 sol=monde.xz+monde.y*vec2(.269,.451);
					vec2 mousse_uv=sol*1.178;
					vec2 largeur=dFdx(mousse_uv);
					vec2 hauteur=dFdy(mousse_uv);
					Surface mousse=scan(8.,mousse_uv,largeur,hauteur);
					float replat=clamp((mat3(INV_VIEW_MATRIX)*NORMAL).y,.0,1.);
					float duvet=texture(bruit,sol*.443).r;
					float bord=texture(bruit,sol*3.23).r;
					float masque=smoothstep(.543,.743,.62*duvet+.253*bord+.092*n+.234*replat-.039*fibre);
					float proche=1.-smoothstep(.19,.984,monde.y-ancrage.y);
					float manchon=masque*proche*sous_ecorce;
					vec3 tapis=mousse.albedo*vec3(1.03,1.51,.91)*(.796+.833*bord);
					base=mix(base,tapis,manchon*.838);
					NORMAL_MAP.xy=mix(NORMAL_MAP.xy,.5+mousse.pente*.299,manchon*.821);
					lichen*=1.-manchon*.857;
				}
			}
			if (UV2.y>5.5) {
				// Écorce sciée et séchée sous abri. Éviter la mousse humide du tronc vivant.
				lichen=0.;
				base=base*vec3(1.34,1.219,1.124)+vec3(.039,.017,.007);
			}
			base=mix(base,vec3(.131,.219,.046)*(.224+ton*5.7),lichen*.76);
			base*=.63+.716*patine;
		} else if (touche == 4.) {
			base*=.038+pigmentation*vec3(2.208,2.493,3.164);
			base*=.692+.627*patine;
		} else if (touche==45.) {
			float nature=fract(sin(dot(ancrage.xz,vec2(12.014,32.13)))*3231.34);
			base*=mix(vec3(.197,.164,.12),vec3(.947,.92,.886),nature);
			base*=.439+ton*3.418;
			rugosite=.84;
		} else if (source>=7.) {
			if (touche==20. && UV2.y>5.5) {
				float vase=smoothstep(.632,.773,patine+t*.061);
				float pluie=smoothstep(.475,.746,patine-.192*(glacis.x-.5));
				base*=mix(vec3(1.),vec3(.601,.684,.699),pluie)*(.432+ton*2.82);
				base*=mix(vec3(1.),vec3(.727,.831,.679),vase);
				rugosite=mix(.914,.389,pluie);
				NORMAL_MAP_DEPTH=.713;
			} else if (touche==20.) base*=.31+ton*3.23;
			else base*=pigmentation*vec3(1.514,1.903,2.531)+vec3(.015,.021,.027);
			base*=.653+.647*patine;
		} else {
			base *= mix(vec3(.258+2.557*ton),vec3(.197)+pigmentation*2.91,.54);
			float pied_mur=smoothstep(2.84,4.235,monde.y+n*.89+.23*t);
			float depot=smoothstep(.512,.708,patine)*(1.-pied_mur);
			base*=mix(vec3(.42,.54,.394),vec3(1.),1.-depot);
			base*=.784+patine*.44;
		}
		base*=.414+creux*.586;
	} else if (touche==43.) {
		float croute=texture(bruit,cour*13.).r;
		float grain=texture(bruit,cour*24.).r;
		float farine=smoothstep(.636,.774,.72*croute+.274*grain);
		base*=.739+.28*croute+.247*grain;
		base=mix(base,vec3(.987,.86,.585),farine*.392);
		rugosite=.48+.221*croute;
		RIM = .15;
		RIM_TINT=.847;
	} else if (touche == 21. || touche==44.) {
		if (touche==44.) {
			float lignes=.326*(smoothstep(-.068,.064,sin(UV.x*91.14))+smoothstep(-.068,.064,sin(UV.y*91.14)));
			base=mix(base,vec3(.984,.934,.799),lignes);
		}
		float trame = texture(bruit,UV*4.667).r;
		float grain = smoothstep(.34,.744,trame);
		base *= vec3(.87,.86,.89) + (.193*grain+.091*patine);
		float finesse=1.-smoothstep(1.48,4.27,length(VERTEX));
		vec2 motif=sin(UV*vec2(216.,301.));
		base*=1.+.043*finesse*(motif.x+motif.y);
		RIM = .272;
		RIM_TINT = .869;
		rugosite=.84;
	} else if (touche == 6.0) {
		// Derrière la vitre, le rideau et le rayon du ciel défilent à des vitesses distinctes.
		vec2 reflet = vec2(rayon.x+rayon.z,rayon.y);
		float ciel = smoothstep(-.429,.416,rayon.y);
		float bris = texture(bruit,reflet*vec2(.73,.38)+.004*TIME).r;
		float arbre = smoothstep(.46,.547,bris+.269-.53*ciel);
		float id = floor(UV2.y+.01);
		float variante = fract(UV2.y+.01)*2.;
		vec3 normale = mat3(INV_VIEW_MATRIX)*NORMAL;
		vec3 droite = normalize(cross(vec3(.000013,1.,.000011),normale));
		float incidence = max(.01,dot(vue_monde,normale));
		vec2 regard = vec2(-dot(vue_monde,droite),vue_monde.y) / (.21+incidence);
		// Décor en retrait de la vitrine. Le rideau est beaucoup plus proche du vitrage.
		float echelle = .513+.258*variante;
		vec2 fond = .5+(UV-.5)*echelle+.291*regard+vec2((variante-.489)*.236,.051);
		if (variante>.449) fond.x = 1.-fond.x;
		float bord = max(abs(fond.x-.5),abs(fond.y-.5));
		float mur = smoothstep(.431,.544,bord);
		vec2 section = vec2(mod(id,2.),step(1.5,id))*.5;
		vec2 interieur = section+vec2(.01)+clamp(fond,.0,1.)*.48;
		vec3 salle = textureGrad(vitrines,interieur,dx*.32,dy*.32).rgb;
		float nuit = 1.-.54*step(.704,variante)*step(2.5,id);
		float vitre_pleine=step(3.5,id);
		vec3 voute = vec3(.012,.01,.021)+vec3(.14,.064,.03)*patine;
		salle = mix(salle,voute,max(vitre_pleine,mur));
		float rideau = abs(UV.x-.5+.067*regard.x);
		float drape = smoothstep(.415,.43,rideau-.079*sin(UV.y*3.43)+variante*.102);
		float pli = .42+.297*cos(rideau*92.+2.71*sin(UV.y*5.42));
		float ferme = step(2.5,id)*(1.-step(.383,variante));
		drape = max(drape,ferme*(1.-smoothstep(.0,.038,.047-rideau)));
		salle = mix(salle,mix(vec3(.647,.39,.194),vec3(.316,.217,.138),ferme)*pli,drape*(1.-vitre_pleine));
		salle *= (.79-.284*step(2.5,id))*(.692+.339*variante)+.077;
		vec3 vitre = mix(vec3(.043,.092,.096),vec3(.327,.644,.836),ciel)*(1.-.623*arbre);
		float trait = .073*smoothstep(.919,.97,fract(reflet.y*1.11+reflet.x*.386));
		float fresnel = pow(1.-clamp(incidence,.0,1.),3.);
		float part = clamp(.306+.62*fresnel-.18*soir+.21*vitre_pleine,.0,.91);
		base = mix(salle*.765,vitre+trait,part);
		EMISSION = (.281+soir*nuit*1.253)*salle*(1.-part)+ambre*soir*nuit*.108+vitre*.103;
		rugosite = .155;
	} else if (touche == 7.0 || touche == 26.) {
		float danse = (sin(TIME*9.+monde.z)+sin(TIME*15.3+monde.x*5.))*.075;
		if (touche==26.) {
			float pulsation=sin(TIME*3.+monde.z*10.+monde.x*14.)*.5+.5;
			float eclat=smoothstep(.15,.83,t+.253*pulsation-.146);
			base*=mix(.48,1.08,eclat);
			EMISSION=base*(.96+eclat*2.85+danse);
			rugosite=.663;
		} else {
			vec2 verre=UV-vec2(.5,.53+.08*danse);
			float centre=1.-smoothstep(.0,.618,length(verre*vec2(.57,1.183)));
			float reflet=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),2.84);
			float bulle=texture(bruit,cour*4.529).r;
			float foyer=centre*(.61+.56*bulle+.72*danse);
			base=mix(vec3(.286,.104,.033),vec3(1.,.817,.449),foyer)*(.829+.28*t);
			base+=.49*reflet*vec3(.39,.562,.832);
			EMISSION=base*(.12+foyer*.449+soir*(.8+2.617*foyer));
			rugosite=.135+.089*bulle;
			SPECULAR=.812;
		}
	} else if (touche==42.) {
		// Acier brossé et poli. Les fines rayures suivent les coordonnées de la forge.
		float effleure=1.-clamp(dot(NORMAL,VIEW),0.,1.);
		float traits=texture(bruit,UV*vec2(1.37,19.87)+.04*t).r;
		float grain=texture(bruit,cour*6.79).r;
		float usure=smoothstep(.531,.872,.6*patine+.307*traits+.16*grain);
		base*=.814+.184*traits+.103*grain;
		base=mix(base,vec3(.176,.093,.069),.392*usure);
		float arete=smoothstep(.392,.853,dot(rayon,soleil));
		base+=vec3(.72,.814,.95)*(.081*effleure*effleure+.089*arete);
		rugosite=clamp(.318+.141*t-.182*traits+.234*usure-.201*base.r,.118,.681);
		METALLIC=.782-.183*usure;
		// Fin liseré de lumière froide sur les pans tournés vers le sol.
		float clairiere=smoothstep(-.986,-.21,rayon.y);
		float chanfrein=smoothstep(.087,.82,base.r);
		EMISSION=vec3(.62,.774,.922)*(.031+.093*clairiere)*chanfrein*(1.-.798*soir);
	} else if (touche == 9.0 || touche == 10.0 || touche == 23. || touche == 25.) {
		float bord = pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),2.46);
		if (touche==10. && UV2.y>1.5) {
			float joue=sin(UV.x*6.283+glacis.x*6.283)*.48+.5;
			vec2 epiderme=(UV+glacis.xy)*vec2(1.0,.62);
			float presse=texture(bruit,epiderme*vec2(3.21,.723)).r;
			float taches=smoothstep(.735,.851,texture(bruit,epiderme*3.13).r);
			base=mix(base,vec3(.943,.348,.039),smoothstep(.527,.937,joue+.39*(presse-.56))*.748);
			base*=.937+.116*presse;
			base=mix(base,vec3(.77,.512,.214),taches*.441);
		}
		if (touche==25. && UV2.y>3.5) base=decor_poterie(UV,patine);
		bool alliage = touche==9. || touche==23.;
		float piqures=texture(bruit,cour*5.172).r;
		float patine_metal = smoothstep(.529,.668,patine+.296*(piqures-.5));
		if (touche == 23.) base = mix(base,vec3(.073,.243,.192),patine_metal*.884);
		if (touche == 9.) base *= 1.029-.267*patine_metal;
		base *= .729+.263*patine+.234*piqures;
		float reflet_haut=smoothstep(.04,.18,rayon.y)*(1.-smoothstep(.52,.88,rayon.y));
		vec3 lustre = mix(vec3(.026,.034,.031),vec3(.259,.316,.382),reflet_haut);
		float liseret = smoothstep(.689,.916,rayon.y);
		vec3 lumiere = (lustre+.63*vec3(1.,.823,.65)*liseret)*(1.-.699*soir);
		base += (.182+.314*bord)*lumiere;
		rugosite = alliage ? .169+.143*t+.207*patine_metal : (touche==10. ? .324 : .109)+.083*t;
		METALLIC = alliage ? .759-.268*patine_metal : .032;
		if (touche==25.) {
			base+=bord*vec3(.021,.097,.092);
			SPECULAR=.715;
		}
	}
	if (touche==46.) {
		float x=abs(2.*UV.x-1.);
		float axe=1.-smoothstep(.014,.093,x);
		float ride=abs(fract(UV.y*6.46-.842*x)-.5);
		float veine=1.-smoothstep(.013,.109,ride);
		base*=.632+.448*texture(bruit,cour*4.85).r+.417*axe+.17*veine;
		base*=mix(vec3(.74,.83,.62),vec3(1.19,1.121,.974),patine);
		rugosite=.913;
	}
	float pied = mix(0.635,1.0,smoothstep(2.05,2.638,monde.y+.212*(n-.5)));
	ALBEDO = base*pied;
	FOG=air_au_sol(monde-CAMERA_POSITION_WORLD);
	ROUGHNESS = rugosite;
}

shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/relief.gdshaderinc"
#include "res://plateau/clapot.gdshaderinc"
uniform sampler2D vitrines : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
#include "res://plateau/baies.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap, repeat_enable;
#include "res://plateau/brumes_rovia.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
uniform float vent = 1.0;
uniform float plein_detail = 0.;
uniform bool patine_des_canaux=false;
uniform bool feuillage_des_ruines=false;
// Le sol du 001 ne donne les altitudes que pour sa propre végétation.
// Les autres plateaux placent feuilles et racines dans le repère du décor.
uniform bool ancrage_sur_001=true;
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
	if (touche == 20. && UV2.y>5. && UV2.y<17.5) UV+=INSTANCE_CUSTOM.xy;
	if ((touche == 1. || touche == 8. || touche == 27.) && UV2.y>7.5) {
		UV += INSTANCE_CUSTOM.xy;
	}
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	if (ancrage_sur_001 && touche==5. && UV2.y>.55 && UV2.y<2.5) {
		// 1 pour l'empattement du tronc, 2 pour les racines qui suivent la terre.
		float poids=(1.-smoothstep(.015,.251,VERTEX.y))*smoothstep(.018,.158,length(VERTEX.xz));
		if(poids>.0001){
			float delta=(relief(monde.xz)-MODEL_MATRIX[3].y)*poids;
			VERTEX.y+=delta/max(.016,length(MODEL_MATRIX[1].xyz));
			monde.y+=delta;
		}
	}
	if (touche==.0 && UV2.y>11.5 && UV2.y<12.5) {
		// Feuilles en eau libre. L'origine du maillage reste sur le tablier.
		float hausse=onde_feuille(monde.xz,vent*TIME);
		VERTEX.y+=hausse;
		monde.y+=hausse;
	}
	if (touche==.0 && UV2.y>=31.5) {
		// Épis et tiges de Rata. La hauteur au-dessus de la souche
		// pilote le mouvement, y compris au sommet des ramifications.
		float h=clamp(UV2.y-32.,0.,1.62);
		float souffle=sin(.967*TIME-.66*monde.x+.428*monde.z);
		vec3 geste=vec3(.031,-.003,.018)*souffle*vent*h*h;
		VERTEX+=transpose(mat3(MODEL_MATRIX))*geste;
		monde+=geste;
	}
	if (touche==25. && (abs(UV2.y-15.)<.1 || abs(UV2.y-16.)<.1)) {
		vec2 p=monde.xz-ancrage.xz;
		float sec=TIME*vent;
		float dy=.0042*sin(dot(p,vec2(4.4,1.76))-2.3*sec)+.0023*sin(dot(p,vec2(-2.87,6.12))+2.91*sec);
		VERTEX.y+=dy/max(.016,proportions.y);
		monde.y+=dy;
	}
	if (touche==46. && UV2.y>12.5) {
		// 13 pour les feuilles suspendues. L'attache suit sa tige,
		// seule la pointe joue dans le vent.
		float souffle=sin(.967*TIME-.66*monde.x+.428*monde.z);
		float prise=UV2.y>13.5 ? .227 : 1.;
		vec3 geste=vec3(.039,.017,.024)*souffle*vent*prise*pow(clamp(UV.y,0.,1.),1.81);
		VERTEX+=geste;
		monde+=geste;
	} else if (ancrage_sur_001 && touche==46.) {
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

// Le pavement reste aligné d'une travée à l'autre. Trois ponts de la
// Cité portent une marqueterie dans l'épaisseur des mêmes dalles.
vec3 motif_du_pont(vec2 p, float pont, vec3 pierre, float grain, float cavite, float largeur_px) {
	float r=length(p);
	if (r>4.5 || !(pont==1. || pont==6. || pont==8.)) return pierre;
	float a=atan(p.y,p.x+.00001);
	float n=pont==6. ? 6. : pont==1. ? 4. : 8.;
	float t=cos(n*a);
	float bord=smoothstep(.86,1.,sin(a*n*3.));
	float feuille=pow(max(.0,.5+.5*t),.69);
	float contour=2.58+.552*t;
	float fleur=r-(1.14+1.328*feuille);
	float trait=abs(r-contour);
	float cerne=min(abs(r-3.676),abs(r-3.197));
	float bande=abs(r-3.432);
	float aa=clamp(largeur_px*.58,.004,.32);
	float lisere=1.-smoothstep(.043-aa,.043+aa,min(min(trait,cerne),abs(r-.662)));
	float clair=1.-smoothstep(.052-aa,.052+aa,abs(fleur));
	float aureole=1.-smoothstep(.249-aa,.249+aa,bande);
	float jardin=1.-smoothstep(-aa,aa,fleur);
	vec3 couleur=pont==1. ? vec3(.702,.346,.226) :
	    pont==6. ? vec3(.177,.552,.631) : vec3(.509,.564,.174);
	float tige=1.-smoothstep(.045-aa,.045+aa,abs(sin(a*n*.5))*r);
	float coeur=1.-smoothstep(.653-aa,.653+aa,r);
	vec3 incrustation=mix(vec3(1.),couleur,aureole*(.863+.124*bord));
	incrustation=mix(incrustation,couleur*(.721+.354*feuille),jardin);
	incrustation=mix(incrustation,vec3(1.47,1.34,.961),max(clair,tige*jardin));
	incrustation=mix(incrustation,vec3(1.131,.764,.217),max(lisere,coeur));
	incrustation=mix(incrustation,couleur,(1.-smoothstep(.273-aa,.273+aa,r)));
	float usure=(.598+.426*grain)*(1.-smoothstep(.087,.441,largeur_px));
	usure*=.371+.629*smoothstep(.285,.913,cavite);
	return pierre*mix(vec3(1.),incrustation,usure);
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
	bool tablier = touche==20. && UV2.y>17.5 && UV2.y<18.75;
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
	} else if (tablier) {
		source=9.;
		rotation=vec2(.332,.361);
		force=1.018;
		profondeur=.012;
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
		float proximite = 1.-smoothstep(4.,14.,max(.0,length(VERTEX)-plein_detail));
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
			float sous_ecorce=1.-smoothstep(2.2,9.,max(.0,length(VERTEX)-plein_detail));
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
		} else if (tablier) {
			float dalle_px=max(length(dx),length(dy))*2.91;
			vec3 dalle=base*(vec3(.039)+pigmentation*vec3(2.054,2.52,3.051));
			dalle*=.768+.51*patine;
			base=motif_du_pont(coord/rotation,round((UV2.y-18.)*16.),dalle,patine,e.cavite,dalle_px);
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
		if (patine_des_canaux) {
			// Distinguer le mortier jointé, le lait de chaux et le calcaire.
			// L'eau remonte dans la pierre au bas des soubassements.
			if (touche==3.) {
				float platre=.924+.143*patine+.113*(t-.5);
				base=mix(base,COLOR.rgb*vec3(1.076,1.,.945)*platre,.736);
				NORMAL_MAP_DEPTH*=.462;
				AO=mix(creux,1.,.524);
			} else if (touche==4.) {
				float humidite=1.-smoothstep(.986,2.218,monde.y+.683*t-.325);
				base=mix(base,COLOR.rgb*vec3(1.053,1.,.95)*(.658+.426*patine),.284);
				base*=mix(vec3(1.),vec3(.327,.452,.381),humidite);
				rugosite=mix(rugosite,.284,humidite);
			} else if (touche==5.) {
				// Les houppiers coupent la lumière directe. Sous les branches,
				// rendre le grain de l'écorce imprégnée de lumière diffuse.
				vec3 fibre=COLOR.rgb*(.43+.496*patine+.143*t);
				base=mix(base,fibre,.341);
				EMISSION=base*vec3(.081,.091,.119)*(1.-.651*soir);
				AO=mix(creux,1.,.254);
			} else if (touche==28.) {
				// Les corniches statiques reçoivent le rebond de l'eau,
				// y compris sur les pans opposés à la lumière du ciel.
				float bas=1.-smoothstep(.82,3.791,monde.y+.719*n);
				vec3 gres_clair=COLOR.rgb*(.643+.462*t+.224*n);
				gres_clair*=mix(vec3(.896,1.,1.073),vec3(.558,.724,.678),bas);
				base=mix(base,gres_clair,.717);
				AO=mix(creux,1.,.317);
				NORMAL_MAP_DEPTH=.657;
				EMISSION=gres_clair*vec3(.062,.095,.134)*(1.-.633*soir);
			} else if (touche==20.) {
				float sec=smoothstep(.859,2.264,monde.y+.476*n-.272);
				base=mix(base,COLOR.rgb*(.82+.335*patine),.29*sec);
				EMISSION=base*vec3(.047,.063,.071)*sec*(1.-.852*soir);
			}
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
		float finesse=1.-smoothstep(1.48,4.27,max(.0,length(VERTEX)-plein_detail));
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
		float usage = floor(UV2.y+.01);
		float variante = fract(UV2.y+.01)*2.;
		float maison=fract(dot(floor(ancrage.xz*4.),vec2(.1271,.7518)));
		float id=assortiment(usage,variante,maison);
		bool quartier=usage>=5.5;
		if (quartier) variante=fract(variante+maison*2.174);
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
		vec3 salle=fonds_baies(id,fond,dx,dy);
		float habitation=quartier ? float(usage==7.) : step(2.5,id);
		float nuit = 1.-.54*step(.704,variante)*habitation;
		float vitre_pleine=quartier ? .0 : step(3.5,id);
		vec3 voute = vec3(.012,.01,.021)+vec3(.14,.064,.03)*patine;
		salle = mix(salle,voute,max(vitre_pleine,mur));
		float rideau = abs(UV.x-.5+.067*regard.x);
		float drape = smoothstep(.415,.43,rideau-.079*sin(UV.y*3.43)+variante*.102);
		float pli = .42+.297*cos(rideau*92.+2.71*sin(UV.y*5.42));
		float ferme = habitation*(1.-step(.383,variante));
		drape = max(drape,ferme*(1.-smoothstep(.0,.038,.047-rideau)));
		vec3 tissu=mix(vec3(.647,.39,.194),vec3(.316,.217,.138),ferme);
		if (quartier) {
			if (maison<.24) tissu=vec3(.079,.247,.233);
			else if (maison>.771) tissu=vec3(.44,.108,.086);
			else if (maison>.473) tissu=vec3(.519,.464,.297);
		}
		salle=mix(salle,tissu*pli,drape*(1.-vitre_pleine));
		salle *= (.79-.284*habitation)*(.692+.339*variante)+.077;
		vec3 vitre = mix(vec3(.043,.092,.096),vec3(.327,.644,.836),ciel)*(1.-.623*arbre);
		float trait = .073*smoothstep(.919,.97,fract(reflet.y*1.11+reflet.x*.386));
		float fresnel = pow(1.-clamp(incidence,.0,1.),3.);
		float part = clamp(.306+.62*fresnel-.18*soir+.21*vitre_pleine,.0,.91);
		base = mix(salle*.765,vitre+trait,part);
		EMISSION = (.281+soir*nuit*1.253)*salle*(1.-part)+ambre*soir*nuit*.108+vitre*.103;
		rugosite = .155;
	} else if (touche==7. && UV2.y>13.5) {
		// Disques opalins des tables. Le croissant reste visible de jour.
		float biais=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),2.);
		base*=.891+.15*patine;
		EMISSION=base*(.87+.792*soir+.536*biais);
		rugosite=.228;
		SPECULAR=.74;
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
	} else if (touche==25. && (abs(UV2.y-15.)<.1 || abs(UV2.y-16.)<.1)) {
		// La grande margelle et celle de Medai partagent le même module.
		// Le treuil du terrain vague surplombe un puits plus étroit.
		vec2 local=monde.xz-ancrage.xz;
		float rive=(UV2.y>15.5 ? 2.459 : 4.707)*proportions.x-length(local);
		float sec=TIME*vent;
		float loin=1.-smoothstep(12.,36.,max(.0,length(VERTEX)-plein_detail));
		vec2 ondes=vec2(dot(local,vec2(4.4,1.76))-2.3*sec,dot(local,vec2(-2.87,6.12))+2.91*sec);
		vec2 pente=.0042*cos(ondes.x)*vec2(4.4,1.76)+.0023*cos(ondes.y)*vec2(-2.87,6.12);
		// Les petites rides se réfléchissent sur le mur de la margelle.
		// Décaler les deux trains d'ondes par une dérive plus lente.
		// Un motif de carreaux se lisait depuis le haut de la margelle.
		float rides_claires=texture(bruit,local*vec2(.115,.268)+sec*vec2(.031,.01)).r;
		vec2 courant=local+vec2(.317,-.228)*(rides_claires-.5);
		vec2 vitesse_a=vec2(dot(courant,vec2(.458,.377)),dot(courant,vec2(-.631,1.32)));
		vec2 vitesse_b=vec2(dot(courant,vec2(-.291,.314)),dot(courant,vec2(1.37,.625)));
		vec2 rides=vec2(texture(bruit,vitesse_a+sec*vec2(.031,-.072)).r,
		                texture(bruit,vitesse_b+sec*vec2(.022,.106)).r)-.5;
		// Réserver l'écho circulaire au parement. Au centre, les lignes de
		// lumière suivent les petites vagues obliques, sans foyer de rayons.
		float echo=cos(17.23*rive-3.26*sec+rides.x*3.47+.744*sin(ondes.x))
				*(1.-smoothstep(.213,1.542,rive));
		float eclat_front=sin(ondes.x*1.173+2.35*sin(ondes.y*.313)+rides.y*5.58+rides_claires*5.12);
		float eclat_travers=cos(ondes.y*1.854+.172*sec+rides.x*4.796-rides_claires*4.982);
		float croisement=(.761*eclat_front+.511*eclat_travers);
		pente+=loin*(.227*rides+.021*echo*local/(.014+length(local)));
		vec3 normale=normalize(vec3(-pente.x,1.,-pente.y));
		NORMAL=mat3(VIEW_MATRIX)*normale;
		vec3 reflet_puits=reflect(-vue_monde,normale);
		float effleure=1.-clamp(dot(normale,vue_monde),.0,1.);
		float bord=smoothstep(-.06,.431,rive);
		float cerne=1.-smoothstep(.006,.026,abs(rive-.061+.014*echo+.023*rides.y));
		vec3 ciel=mix(vec3(.377,.651,.723),vec3(.149,.416,.517),smoothstep(.057,.84,reflet_puits.y));
		// Une trouée de ciel, interrompue au ras de la margelle.
		float pan=smoothstep(.134,.258,reflet_puits.y+.186*rides.x+.068*echo+.047*croisement);
		vec3 lueur=mix(vec3(.064,.074,.047),mix(ciel,vec3(.931,.523,.296),soir),pan);
		float lisere=smoothstep(.48,.92,echo*.425+.482*croisement+.2+rides.y+.28*rides.x);
		float soleil_eau=pow(max(.0,dot(soleil,reflet_puits)),231.);
		EMISSION=(lueur*(.028+.267*effleure*effleure)+vec3(.92,.983,.976)*(.188*cerne+.127*lisere*loin*smoothstep(.28,.725,rides_claires)+.821*soleil_eau))*
				(.487+.513*bord)*(1.-.779*soir);
		base*=vec3(.509,.731,.818)*(.363+.298*bord+.33*rides_claires+.257*(rides.x+rides.y));
		rugosite=.216+.043*echo;
		SPECULAR=.317;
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
			if (abs(UV2.y-2.75)<.05) {
				// Verres montés au plomb de la nef. U va du bord au
				// cœur de la pièce. L'enchâssement s'efface au loin.
				float filtre_vitrail=fwidth(UV.x);
				float epaisseur_joint=clamp(.035+.41*filtre_vitrail,.035,.28);
				float serti=(1.-smoothstep(.0,epaisseur_joint,UV.x))*(1.-smoothstep(.19,.62,filtre_vitrail));
				float bulles_verre=.85+.33*piqures+.19*(patine-.5);
				base*=bulles_verre*(.896+.26*UV.x);
				EMISSION=base*(.137+.486*soir)*(1.-serti);
				base=mix(base,vec3(.021,.034,.049),serti);
				rugosite=mix(.151+.041*piqures,.578,serti);
			}
		}
	}
	if (touche==.0 && UV2.y>11.5 && UV2.y<12.5) {
		base*=1.24+.39*t;
		rugosite=.397;
		SPECULAR=.371;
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
	// Bacs en relief, à distinguer du tapis de feuilles mortes (46)
	// et des autres fleurs de la scène (47). La teinte dépend de la
	// plantation, pas du secteur ou de la représentation chargée.
	if ((touche==46. || touche==47.) && abs(UV2.y-15.)<.1) {
		float germe=fract(52.982*fract(dot(ancrage.xz,vec2(.06711056,.00583715))));
		float pres=1.-smoothstep(3.,16.,length(VERTEX));
		float x=2.*UV.x-1.;
		float y=clamp(UV.y,0.,1.);
		if (touche==47.) {
			float veinule=cos(17.1*x/(.41+y)+2.36*y+2.7*t);
			float variation=.91+.156*t+.072*veinule*pres;
			float coeur=1.-smoothstep(.0,.53,y);
			base*=variation*mix(vec3(1.,.839,.86),vec3(.959,1.094,1.114),germe);
			base=mix(base,vec3(.926,.344,.024),coeur*.44);
			EMISSION=base*(.113+.094*y)*(1.-.295*soir);
			rugosite=.719;
			RIM=.279;
		} else {
			base*=mix(vec3(.81,1.,1.14),vec3(1.13,1.031,.768),germe);
			base*=1.141+.191*patine;
			EMISSION=base*(.076+.047*y)*(1.-.417*soir);
			rugosite=.776;
			RIM=.156;
		}
		RIM_TINT=.913;
	}
	float pied = mix(0.635,1.0,smoothstep(2.05,2.638,monde.y+.212*(n-.5)));
	// Le lierre à deux faces reçoit le jour à travers la feuille mince.
	// Ne pas toucher aux racines, aux pétales ni aux jardinières (code 15).
	if (feuillage_des_ruines && touche==46. && abs(UV2.y-14.)<.1) {
		BACKLIGHT=base*vec3(.39,.54,.32);
		EMISSION+=base*vec3(.135,.182,.098)*(1.-.75*soir);
	}
	if (patine_des_canaux && (touche==46. || touche==47.)) {
		BACKLIGHT=base*vec3(.32,.43,.294);
		EMISSION+=base*vec3(.094,.133,.079)*(1.-.613*soir);
	}
	ALBEDO = base*pied;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	if (patine_des_canaux) FOG.a*=mix(.623,1.,smoothstep(.37,.88,FOG.a));
	if (patine_des_canaux) FOG=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,FOG);
	ROUGHNESS = rugosite;
}

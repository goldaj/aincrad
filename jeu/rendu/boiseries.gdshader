shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;

#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/air.gdshaderinc"

uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float plein_detail = 0.;
// Rouge = dégagement, vert = jour des vitrages, bleu et alpha = air éclairé.
uniform sampler3D air_piece : filter_linear,repeat_disable;
uniform vec3 coin;
uniform vec3 taille_piece;
uniform sampler2D ombre_jour : filter_nearest,repeat_disable;
uniform sampler2D ombre_soir : filter_nearest,repeat_disable;
uniform vec4 rayon_jour;
uniform vec4 rayon_soir;
uniform float pas_jour;
uniform float pas_soir;

varying vec3 ici;
varying vec3 monde;
varying vec3 normale_locale;
varying flat vec3 regard;
varying flat float touche;
varying flat vec2 bordure;

void vertex() {
	ici=VERTEX;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	normale_locale=NORMAL;
	regard=transpose(mat3(MODEL_MATRIX))*(CAMERA_POSITION_WORLD-MODEL_MATRIX[3].xyz);
	touche=round(UV2.x);
	bordure=abs(UV);
}

// Comparer les cotes, puis filtrer les résultats. Interpoler les profondeurs
// avant la comparaison collerait le barreau au plancher sous la baie.
float eclaire(sampler2D carte, vec4 axe, float pas, vec3 point, vec3 n) {
	vec3 dir=normalize(vec3(axe.x,1.,axe.y));
	float angle=dot(n,dir);
	vec3 p=point+n*(.016+pas*.52)+dir*.009;
	vec2 q=(p.xz-axe.zw-axe.xy*p.y)/pas-.5;
	ivec2 d=textureSize(carte,0);
	ivec2 i=clamp(ivec2(floor(q)),ivec2(0),d-ivec2(2));
	vec4 haut=vec4(texelFetch(carte,i,0).r,texelFetch(carte,i+ivec2(1,0),0).r,
		texelFetch(carte,i+ivec2(0,1),0).r,texelFetch(carte,i+ivec2(1,1),0).r);
	vec4 reponse_ombre=1.-smoothstep(vec4(.006),vec4(.023),haut-p.y);
	vec2 f=fract(q);
	vec2 milieu=mix(reponse_ombre.xz,reponse_ombre.yw,f.x);
	return mix(milieu.x,milieu.y,f.y)*max(.0,angle);
}


// Rectangle en mètres, métier à franges de la taille de chaque pièce.
// La densité du galon reste indépendante de la longueur d'un tapis.
float trait_tisse(float d, float rayon, float pixel){
	return 1.-smoothstep(max(.0,rayon-pixel),rayon+pixel,abs(d));
}

vec3 velours(vec3 laine, vec2 p, vec2 demi, float style) {
	float n=mod(style,10.);
	bool chemin=mod(style,20.)>=10.;
	float metier=floor(style/20.);
	float pixel=clamp(.65*length(fwidth(p)),.0009,.059);
	vec2 q=abs(p);
	vec2 bord=demi-q;
	float court=min(demi.x,demi.y);
	float d=min(bord.x,bord.y);
	float l=min(.263,court*.31);
	vec3 galon=vec3(.895,.482,.149);
	vec3 lin=vec3(.903,.749,.477);
	vec3 indigo=mix(laine*.342,vec3(.021,.055,.079),.618);
	vec3 fond=laine*(.743+.281*smoothstep(l,court,d));
	float a=abs(d-l*.482);
	float u=bord.x<bord.y?p.y:p.x;
	float t=fract(u/(l*.982)+.5)-.5;
	float chevron=abs(t)*.706+a/l;
	float piqure=trait_tisse(a-l*.32,.019,pixel);
	float chaine=trait_tisse(chevron*l-.087,.014,pixel);
	float rets=trait_tisse(abs(a-l*.428)-.012,.004,pixel);
	float oeil=trait_tisse(length(vec2(t*l,a)),.027,pixel);
	fond=mix(fond,indigo,1.-smoothstep(l*.28,l*.28+pixel,a));
	fond=mix(fond,galon,max(rets,piqure));
	fond=mix(fond,lin,chaine);
	fond=mix(fond,laine*1.23,oeil);
	// Composition dans le champ libre. Les points des angles rejoignent
	// un fleuron différent selon le métier, sans étirer la bordure.
	vec2 e=max(vec2(.12),demi-l);
	vec2 xy=p/e;
	float grosseur=min(e.x,e.y);
	float maille=pixel/grosseur;
	float champ=length(xy);
	float theta=atan(xy.y,xy.x+.00001);
	float dent=cos(theta*n);
	float feston=champ-.629-.086*dent-.020*cos(3.*n*theta);
	float etoile=champ-.343-.21*dent;
	float fleur=champ-(.218+.129*cos(n*theta+3.1416));
	float lobes=trait_tisse(feston,.019,maille);
	float fil=trait_tisse(abs(feston)-.058,.007,maille);
	float rosette=trait_tisse(etoile,.028,maille);
	float pistil=trait_tisse(fleur,.022,maille);
	float coins=length((e-q)/grosseur);
	float pointe=trait_tisse(coins-.284,.028,maille);
	float tour=trait_tisse(coins-.219,.014,maille);
	// Des branches de laurier sur les longs passages et un médaillon
	// brodé en plein pour les tapis de salon.
	vec3 dessin=mix(fond,indigo,(1.-smoothstep(-maille,maille,feston))*.716);
	dessin=mix(dessin,laine*1.25,1.-smoothstep(-maille,maille,etoile));
	dessin=mix(dessin,lin,max(max(lobes,tour),rosette));
	dessin=mix(dessin,galon,max(max(fil,pistil),pointe));
	dessin=mix(dessin,galon,trait_tisse(champ-.092,.026,maille));
	// Le motif suit le sens de pose. Une boussole conserve son cercle
	// sur le petit côté, les navettes et les épis occupent la longueur.
	vec2 libre=e.x>e.y?p.yx:p;
	vec2 fuseau=e.x>e.y?xy.yx:xy;
	float long_cote=max(e.x,e.y);
	float rapport=long_cote/grosseur;
	if(metier==1.) {
		float compte=rapport>2.42?3.:1.;
		vec2 motif=abs(vec2(fuseau.x,fract(fuseau.y*.5*compte+.5)*2.-1.));
		float losange=motif.x+motif.y;
		float croisillon=min(motif.x,motif.y);
		float fer=losange+1.23*croisillon;
		float cadre=abs(losange-.762);
		float galons=trait_tisse(abs(cadre-.058),.016,maille);
		float dentelle=trait_tisse(losange-.754-.043*cos(35.35*motif.x),.014,maille);
		float demi_croix=trait_tisse(fer-.514,.019,maille);
		float navette=trait_tisse(losange-.218,.035,maille);
		float noeud=trait_tisse(length(motif-vec2(.418)),.044,maille);
		float clou=trait_tisse(abs(losange-1.42),.016,maille);
		dessin=mix(fond,indigo,1.-smoothstep(.694-maille,.694+maille,losange));
		dessin=mix(dessin,laine*1.35,1.-smoothstep(.49-maille,.49+maille,fer));
		dessin=mix(dessin,lin,max(max(dentelle,demi_croix),clou));
		dessin=mix(dessin,galon,max(max(galons,navette),max(noeud,trait_tisse(losange,.096,maille))));
	} else if(metier==2.) {
		vec2 point=libre/grosseur;
		float r=length(point);
		float a0=atan(point.x,point.y+.00001);
		float arceau=abs(r-.601);
		float rose=min(abs(point.x),abs(point.y))*3.27+max(abs(point.x),abs(point.y));
		vec2 biais=vec2(point.x+point.y,point.x-point.y)*.7071;
		float oblique=min(abs(biais.x),abs(biais.y))*2.305+max(abs(biais.x),abs(biais.y));
		float rayon=min(rose-.788,oblique-.474);
		float carre=trait_tisse(arceau-.031,.009,maille);
		float cercle_interne=trait_tisse(r-.472,.011,maille);
		float crans=trait_tisse(arceau+abs(cos(16.*a0))*.153,.029,maille);
		float lune=length(vec2(point.x,abs(point.y)-.849));
		float ciel=trait_tisse(lune,.071,maille);
		float partage=trait_tisse(min(abs(point.x),abs(point.y)),.009,maille);
		float facet=min(1.,.51+sign(sin(4.*a0))*.36);
		dessin=mix(fond,indigo,1.-smoothstep(.626-maille,.626+maille,r));
		dessin=mix(dessin,galon,max(carre,max(cercle_interne,partage)));
		dessin=mix(dessin,lin,max(max(tour,crans),ciel));
		dessin=mix(dessin,mix(galon,lin,facet),1.-smoothstep(-maille,maille,rayon));
		dessin=mix(dessin,indigo,trait_tisse(r,.132,maille));
		dessin=mix(dessin,galon,trait_tisse(r,.074,maille));
		if(rapport>1.43) {
			vec2 cap=vec2(point.x,(abs(point.y)-.99)/(rapport-.99));
			float pique=abs(cap.x)*2.02+abs(cap.y-.36);
			dessin=mix(dessin,lin,trait_tisse(pique-.324,.024,maille));
			dessin=mix(dessin,galon,trait_tisse(pique-.184,.029,maille));
		}
	} else if(metier==3.) {
		vec2 champ_ble=abs(fuseau);
		// Deux palmes montent des liens vers la bordure. Le fil clair
		// passe derrière les graines inclinées sur un rang sur deux.
		float tige=champ_ble.x-.577*sin(champ_ble.y*3.54);
		float lien=champ_ble.x+.6*champ_ble.y;
		float gerbe=trait_tisse(tige,.012,maille);
		float nervure=trait_tisse(lien-.187,.023,maille);
		float pulse=champ_ble.y-.114;
		float noeuds=fract(pulse*6.92)-.5;
		vec2 v=vec2(abs(tige)-.076,noeuds*.168);
		float feuille=length(vec2(.482*(v.x+v.y),1.37*(v.x-v.y)));
		float epillet=trait_tisse(feuille,.039,maille);
		float verdure=smoothstep(.058,.17,champ_ble.y)*(1.-smoothstep(.739,.817,champ_ble.y));
		float graine=abs(champ_ble.x)+.652*abs(champ_ble.y-.46);
		dessin=mix(fond,indigo,1.-smoothstep(.234-maille,.234+maille,graine));
		dessin=mix(dessin,lin,max(gerbe,max(tour,trait_tisse(graine-.268,.013,maille))));
		dessin=mix(dessin,galon,max(max(pointe,nervure),max(epillet*verdure,trait_tisse(graine-.167,.017,maille))));
	}
	if(chemin) {
		float vrille=.136+.046*cos(u*18.);
		float rameau=(d-l)-vrille;
		float feuille=length(vec2(abs(rameau)-.041,.083*sin(8.99*u)));
		float vr=trait_tisse(rameau,.006,pixel);
		float feu=trait_tisse(feuille,.019,pixel);
		dessin=mix(dessin,galon,max(feu,vr));
	}
	float degrade=1.-smoothstep(.013,.052,pixel);
	return mix(laine*.838,mix(fond,dessin,smoothstep(l,l+pixel,d)),degrade);
}

void fragment() {
	vec3 vers_oeil=regard-ici;
	float distance_oeil=length(vers_oeil);
	vec3 v=normalize(vers_oeil);
	vec3 n=normalize(normale_locale);
	if(dot(n,v)<.0) n=-n;
	NORMAL=normalize(NORMAL)*(FRONT_FACING?1.:-1.);
	vec3 r=reflect(-v,n);
	float incidence=clamp(dot(n,v),.0,1.);
	float fresnel=pow(1.-incidence,3.);
	vec2 s=vec2(ici.x+.427*ici.y,ici.z+.716*ici.y);
	float tache=texture(bruit,s*.295).r;
	float grain=texture(bruit,s*3.351+.013*tache).r;
	float pres=1.-smoothstep(3.,12.,max(.0,distance_oeil-plein_detail));
	vec3 base=COLOR.rgb;
	vec3 emission=vec3(.0);
	float metal=.0;
	float relief=.0;
	float rug=.793;
	float creux=1.;
	bool bois=touche==2.||touche==22.;
	bool pierre=touche==4.||touche==20.||touche==3.||touche==24.;
	vec2 st=bois?vec2(-UV.y*1.462,UV.x*2.028):UV*(touche==4.?1.:2.173);
	vec2 dx=dFdx(st);
	vec2 dy=dFdy(st);
	vec2 decal=vec2(.0);
	vec2 uv=UV;
	if(bois||pierre) {
		float nature=bois?.0:(touche==4.?3.:(touche==20.?7.:2.));
		vec2 pente=vec2(dot(VIEW,TANGENT),-dot(VIEW,BINORMAL))/(.325+incidence);
		if(qualite>=2 && pres>.0) st=creuser(nature,st,dx,dy,bois?vec2(-pente.y,pente.x):pente,(bois?.004:.013)*pres);
		Surface matiere=scan(nature,st,dx,dy);
		vec3 pigment=matiere.albedo;
		float ton=dot(pigment,vec3(.283,.613,.104));
		if(bois){
			vec3 fibre=mix(vec3(clamp(.238+ton*6.37,.214,2.284)),.133+pigment*6.913,.213);
			base*=fibre*vec3(1.,.951,.932)*(.729+.415*tache);
			base+=smoothstep(.392,.613,ton+.153*grain)*vec3(.097,.066,.044);
			relief=touche==2.?.731:.91;
			decal=vec2(-matiere.pente.y,matiere.pente.x);
			rug=.263+.521*matiere.rugosite;
		} else {
			base*=(touche==20.?.34+ton*3.143:.243+ton*2.875)*(.827+.338*tache);
			relief=touche==4.?1.08:.693;
			decal=matiere.pente;
			rug=.268+.674*matiere.rugosite;
		}
		creux=.393+.607*matiere.cavite;
		base*=.443+.557*creux;
	} else if(touche==9. || touche==23. || touche==42. || touche==25. || touche==10.) {
		bool forge=touche==9.||touche==23.||touche==42.;
		float usure=smoothstep(.454,.749,.423*grain+.577*tache);
		// Le tour laisse des sillons concentriques sur l'émail. Les bords de
		// la frise sont filtrés dans l'espace du pot, quelle que soit sa taille.
		if(touche==25. && UV2.y>3.5) {
			float bande=abs(uv.y-.49);
			float theta=6.283185*(UV2.y>5.5?7.:11.)*uv.x;
			float aa=clamp(.65*length(fwidth(uv)),.002,.156);
			float feston=abs(bande-.129-.063*cos(theta));
			float fil=abs(abs(bande-.336)-.034);
			float feuille=length(vec2(sin(theta)*.095,(bande-.12)*.479));
			float spire=sin(uv.y*497.)*(1.-smoothstep(.005,.016,aa));
			float blanc=1.-smoothstep(.019,.019+aa,min(feston,abs(bande-.242)));
			float or=1.-smoothstep(.014,.014+aa,min(fil,feuille));
			float fin=1.-smoothstep(.027,.11,aa);
			base*=.958+.067*spire;
			base=mix(base,vec3(.959,.815,.55),blanc*fin);
			base=mix(base,vec3(.978,.583,.132),or*fin);
			SPECULAR=.673;
		}
		if(touche==10. && UV2.y>1.5) {
			float roux=.5+.5*cos(uv.x*6.283+COLOR.x*5.);
			float marque=smoothstep(.435,.94,roux+.61*(grain-.533));
			float tavelure=smoothstep(.687,.827,texture(bruit,uv*vec2(4.542,1.52)).r);
			base=mix(base,vec3(.892,.181,.019),.736*marque);
			base=mix(base,vec3(.728,.367,.099),.527*tavelure);
		}
		if(touche==23.) base=mix(base,vec3(.059,.214,.193),usure*.557);
		if(touche==42.) base*=.642+.718*grain;
		base*=.735+.273*tache+.195*grain;
		float liseron=smoothstep(.607,.945,r.y);
		float ciel=smoothstep(.026,.195,r.y)*(1.-smoothstep(.45,.817,r.y));
		vec3 lustre=mix(vec3(.073,.035,.017),vec3(.307,.384,.434),ciel);
		base+=(.136+.324*fresnel)*(lustre+vec3(.617,.525,.354)*liseron);
		rug=(forge?.173:touche==10.?.296:.272)+.174*grain;
		metal=forge?.763-.217*usure:.032;
	} else if(touche==21.||touche==44.){
		if(touche==21. && UV2.y>=32.) base=velours(base,UV,bordure,round(UV2.y)-32.);
		float trame=texture(bruit,UV*4.549).r;
		vec2 fil=sin(UV*vec2(478.,391.));
		float fin=(1.-smoothstep(.002,.006,max(length(fwidth(UV)),.0001)));
		if(touche==44.) {
			float carreaux=.27*(smoothstep(-.13,.14,sin(UV.x*91.14))+smoothstep(-.13,.14,sin(UV.y*91.14)));
			base=mix(base,vec3(.961,.913,.827),carreaux);
		}
		base*=.788+.249*trame+.177*grain+.078*fin*(fil.x+fil.y);
		base+=sqrt(base)*.257*fresnel;
		rug=.94;
		RIM=.311;
		RIM_TINT=.864;
	} else if(touche==7.||touche==26.) {
		if(touche==7.) {
			float centre=1.-smoothstep(.09,.731,length((UV-.5)*vec2(.66,1.17)));
			base=mix(base*vec3(.724,.44,.187),vec3(1.,.823,.463),centre*(.567+.34*grain));
			base+=.167*fresnel;
			rug=.138+.087*grain;
		}
		float danse=.47+.31*sin(TIME*4.5+ici.x)+.22*sin(TIME*6.17+ici.z);
		emission=base*((touche==7.?1.73:2.367)+.42*danse+1.184*soir);
	} else if(touche==46.||touche==47.) {
		base*=(.738+.27*tache+.326*grain);
		base+=sqrt(base)*fresnel*.217;
		emission=base*(touche==46.?.08:.123);
		rug=.739;
	} else if(touche==43. || touche==27.) {
		base*=.654+.534*grain+.159*tache;
		// Longs brins dans l'axe du ballot, section courte et plus
		// sombre aux attaches. Éteindre les stries avant le moiré.
		if(touche==27.) {
			float biais=ici.y+.053*ici.x+.012*tache;
			float fibre=mix(biais,ici.z+.037*ici.x,abs(n.y));
			float meche=texture(bruit,vec2(ici.x*.74,fibre*11.54)).r;
			float toron=sin(fibre*473.+4.12*grain+1.714*tache);
			float fin=1.-smoothstep(.003,.017,fwidth(fibre));
			float chaume=.687+.485*meche+.15*grain+.172*toron*fin;
			base*=mix(chaume,.604+.597*grain,abs(n.x));
		}
		rug=.896;
	} else base*=.769+.304*tache+.158*grain;

	vec3 coord=(ici+n*.131-coin)/taille_piece;
	vec4 ambiance=texture(air_piece,coord);
	float cavite=mix(.329,1.,smoothstep(.018,.904,ambiance.r));
	float ciel=ambiance.g;
	float jour=1.-smoothstep(.0,.963,soir);
	vec3 teinte=mix(vec3(1.,.528,.239),vec3(1.,.852,.564),jour);
	float soleil_direct=.0;
	if(jour>.001) soleil_direct+=jour*eclaire(ombre_jour,rayon_jour,pas_jour,ici,n);
	if(jour<.999) soleil_direct+=(1.-jour)*eclaire(ombre_soir,rayon_soir,pas_soir,ici,n);
	float etincelle=mix(ambiance.a,ambiance.b,jour);
	float plancher=smoothstep(.32,.844,n.y);
	float accent=pow(max(.0,dot(r,normalize(vec3(-.25,.573,.764)))),8.);
	vec3 rebond=mix(vec3(.88,.514,.237),vec3(.881,.882,.739),jour);
	emission+=base*cavite*(rebond*(.076+.659*ciel)*(.731+.346*jour)+vec3(.122,.061,.027)*(1.-plancher));
	emission+=(base+.046)*teinte*(2.49*soleil_direct+.229*etincelle);
	emission+=teinte*(.013+.033*accent+.149*metal+.062*plancher)*soleil_direct;

	// Quelques échantillons de la seule portion d'air intérieure.
	// L'axe change avec l'œil. Une poutre continue à couper les rais
	// après qu'elle est sortie du champ.
	if(qualite>0 && distance_oeil>.51 && distance_oeil<28.){
		float trajet=min(8.7,distance_oeil);
		vec3 vers=v*trajet/taille_piece;
		vec3 origine=(ici-coin)/taille_piece;
		vec2 air=vec2(.0);
		float j=.5+.153*(grain-.5);
		for(int i=0;i<6;i++) {
			vec3 pos=origine+vers*((float(i)+j)/6.);
			vec3 centre=abs(pos-.5);
			float dedans=1.-smoothstep(.44,.49,max(centre.x,max(centre.y,centre.z)));
			air+=texture(air_piece,pos).ba*dedans;
		}
		float front=dot(-v,normalize(vec3(mix(rayon_soir.x,rayon_jour.x,jour),1.,mix(rayon_soir.y,rayon_jour.y,jour))));
		emission+=teinte*mix(air.y,air.x,jour)*trajet*(.0028+.0095*smoothstep(-.05,1.,front));
	}
	NORMAL_MAP=vec3(.5+.5*decal,1.);
	NORMAL_MAP_DEPTH=relief;
	ALBEDO=base*(.71+.28*ciel)*mix(.636,1.,cavite);
	AO=creux*cavite;
	AO_LIGHT_AFFECT=.481;
	EMISSION=emission;
	ROUGHNESS=rug;
	METALLIC=metal;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}

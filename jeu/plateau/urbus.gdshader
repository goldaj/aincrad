shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
varying vec3 monde;
// Dans la même base que les échantillons de la carte 002. Un départ et
// un vecteur par branche pour conserver les trois largeurs au carrefour.
uniform vec4 croix;
uniform vec4 ravin;
uniform vec4 marome;
uniform vec4 largeurs;
uniform vec2 ouest;
uniform vec3 midi;
uniform float soir_taran;
uniform vec4 emprise;
uniform sampler2D chemins : filter_linear, repeat_disable;
uniform sampler2D adresses : filter_nearest, repeat_disable;
uniform float pas_tuile;
uniform vec2 source;

float orniere(vec2 p, vec4 axe, float largeur) {
	vec2 v=p-axe.xy;
	float t=clamp(dot(v,axe.zw)/dot(axe.zw,axe.zw),0.,1.);
	return length(v-t*axe.zw)*4.76/largeur;
}

void vertex() {
	monde = (MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

void fragment() {
	float humidite=0.;
	vec2 xz=monde.xz;
	vec2 rue=xz+vec2(1000.,3950.);
	float rayon=length(rue);
	vec2 pente=dFdx(xz);
	vec2 pente_y=dFdy(xz);
	float ep=texture(bruit,xz*.066).r;
	float grain=texture(bruit,xz*.833).r;
	float lande=texture(bruit,xz*.011).r;
	vec3 paroi=monde*.201;
	vec3 dx=dFdx(paroi);
	vec3 dy=dFdy(paroi);
	vec3 relief=vec3(0.);
	Surface m;
	vec3 teinte;
	if (rayon<148.3) {
		bool centre=rayon<26.;
		vec2 uv=xz*.237;
		m=scan(9.,uv,pente*.237,pente_y*.237);
		// Joints en assises concentriques à l'aplomb des sept passerelles.
		// Compenser l'étirement tangentiel pour une largeur de joint constante.
		float angle=atan(rue.y,rue.x+.00001);
		float rang=floor(rayon/.784);
		float compte=max(7.,7.*floor(.69+rang*.69));
		vec2 taille=centre?vec2(6.283185*(rang+.5)*.784/compte,.784):vec2(.81,.543);
		vec2 joint=centre?vec2(angle*compte/6.283185+.5*mod(rang,2.),rayon/.784):rue/taille;
		if(!centre) joint.x+=floor(joint.y)*.5;
		vec2 b=(.5-abs(fract(joint)-.5))*taille;
		float l=min(b.x,b.y);
		float largeur=max(length(pente),length(pente_y));
		float marge=min(.078,largeur*.644);
		float filet=smoothstep(.005-marge,.019+marge,l);
		float net=1.-smoothstep(.05,.242,largeur);
		vec2 cle=floor(joint);
		float bloc=fract(sin(dot(cle,vec2(19.126,6.803)))*261.791);
		teinte=mix(vec3(.563,.361,.196),vec3(.864,.757,.53),.53*ep+.38*float(centre));
		teinte*=.35+2.36*dot(m.albedo,vec3(.24,.56,.2));
		teinte*=mix(.96,(.84+.241*bloc)*mix(.426,1.,filet),net);
		vec2 sens=b.x<b.y?vec2(1.,0.):vec2(0.,1.);
		sens*=sign(fract(joint)-.5);
		if(centre) sens=mat2(vec2(-sin(angle),cos(angle)),vec2(cos(angle),sin(angle)))*sens;
		m.pente+=sens*(1.-smoothstep(.006,.034,l))*.47*net;
		// Usure du grès sous les pieds et caniveaux qui suivent les axes.
		float route=min(abs(rue.x),abs(rue.y));
		float caniveau=abs(route-3.74);
		float bordure=1.-smoothstep(.082,.156+fwidth(route),caniveau);
		float scorie=smoothstep(.57,.848,ep*.66+grain*.51)*smoothstep(4.,8.,route);
		float dehors=smoothstep(29.,34.,rayon);
		teinte*=1.-dehors*(.326*bordure+.318*scorie);
		teinte=mix(teinte,vec3(.341,.196,.081),.153*dehors*ep);
		if(centre) {
			// Pétales en pierre verte, âme en terre cuite et deux fils de cuivre.
			float az=cos(7.*angle+1.570796);
			float ruban=abs(rayon-12.-1.24*az);
			float entree=abs(rayon-12.+1.24*az);
			float trait=min(min(ruban,entree),min(abs(rayon-9.83),abs(rayon-14.17)));
			float cuivre=1.-smoothstep(.022-marge,.047+marge,abs(trait-.173));
			float vert=1.-smoothstep(.064-marge,.114+marge,trait);
			float fuseau=1.-smoothstep(.86-marge,1.+marge,abs(rayon-12.)+1.02*(1.-abs(az)));
			float disque=1.-smoothstep(.094-marge,.184+marge,min(abs(rayon-5.64),abs(rayon-7.45)));
			vec3 pierre=teinte*vec3(.315,.693,.833);
			teinte=mix(teinte,teinte*vec3(.872,.396,.251),fuseau*.957);
			teinte=mix(teinte,pierre,max(vert,disque));
			teinte=mix(teinte,vec3(.672,.326,.079)*(.514+.636*grain),cuivre*.904*net);
		} else {
			// Les roues affleurent dans les joints. La patine s'interrompt
			// au bas du grand escalier et au pavage circulaire de la place.
			float marche=smoothstep(42.,46.,rue.y)*(1.-smoothstep(133.,148.,rue.y));
			float sillons=abs(abs(rue.x+.104*(ep-.5))-.932-.46*(lande-.5));
			float roues=1.-smoothstep(.049,.179+marge,sillons);
			float damier=1.-smoothstep(.05,.085+marge,abs(abs(rue.x)-3.479));
			float jambage=1.-smoothstep(.012,.026+marge,abs(abs(rue.x)-3.301));
			float usure=smoothstep(.19,.62,grain*.54+lande*.57);
			teinte*=1.-marche*roues*(.144+.168*usure);
			teinte=mix(teinte,teinte*vec3(.243,.692,.741),damier*marche*.95);
			teinte=mix(teinte,teinte*vec3(.936,.587,.242),jambage*marche);
			float eau=smoothstep(.43,.731,.6*ep+.458*grain)*bordure;
			teinte*=1.-.516*eau;
			m.rugosite=mix(m.rugosite,.04,eau);
			float herbe=smoothstep(.613,.81,.39*ep+.38*lande+.33*grain)*smoothstep(4.,9.,min(abs(rue.x),abs(rue.y)));
			teinte=mix(teinte,vec3(.201,.285,.081),herbe*.76);
		}
	} else {
		Surface gazon=scan(12.,xz*.264,pente*.264,pente_y*.264);
		float ecart=abs(UV.x);
		vec2 local_pont=rue-vec2(-830.,1130.);
		vec2 coupe=vec2(local_pont.y-local_pont.x,local_pont.y+local_pont.x)*.70710678;
		bool sud_ouest=rue.y>max(415.,-rue.x*.709+132.) && rue.x<81.;
		if(sud_ouest) {
			float largeur=mix(largeurs.y,midi.x,smoothstep(-62.,-51.,coupe.x));
			largeur=mix(largeur,midi.y,smoothstep(51.,62.,coupe.x));
			largeur=mix(largeur,midi.z,smoothstep(1375.,1386.,rue.y));
			ecart*=4.76/largeur;
		} else if(rue.x < -140.) {
			float largeur=mix(largeurs.w,ouest.x,smoothstep(1063.,1077.,-rue.x));
			ecart*=4.76/mix(largeur,ouest.y,smoothstep(1633.,1647.,-rue.x));
		}
		ecart=mix(ecart,12.,smoothstep(5.,9.,UV.y));
		if (rue.y>143. && rue.x<175.) {
			float sud=min(orniere(rue,croix,largeurs.x),orniere(rue,ravin,largeurs.y));
			ecart=min(ecart,min(sud,orniere(rue,marome,largeurs.z)));
		}
		vec2 relatif=rue-emprise.xy;
		vec2 marge_pistes=min(relatif,emprise.zw-relatif);
		if (min(marge_pistes.x,marge_pistes.y)>0.) {
			// Les bords reprennent les voisins du monde avant le rangement.
			// Les zones sans piste partagent la première tuile, entièrement blanche.
			vec2 pixel=relatif*2.;
			vec2 bloc=floor(pixel/pas_tuile);
			vec2 origine=floor(texelFetch(adresses,ivec2(bloc),0).rg*255.+.5);
			float axe=12.;
			if (origine.x+origine.y>.0) {
				vec2 local=origine*(pas_tuile+2.)+(pixel-bloc*pas_tuile)+1.;
				axe=textureLod(chemins,local/vec2(textureSize(chemins,0)),0.).r*12.;
			}
			ecart=mix(ecart,axe,smoothstep(1.,11.,min(marge_pistes.x,marge_pistes.y)));
		}
		// Au droit du pont les deux sols partagent la même vue de dessus.
		if(abs(coupe.y)<15. && abs(coupe.x)<21. && monde.y<5.92) ecart=14.;
		coupe.x-=44.*smoothstep(250.,490.,coupe.y);
		float sentier=max(smoothstep(151.,194.,-rue.x),
				smoothstep(161.,237.,rue.y)*(1.-smoothstep(153.,205.,abs(rue.x))));
		sentier=max(sentier,smoothstep(251.,352.,rue.y)*smoothstep(80.,161.,rue.x));
		vec2 village=rue-vec2(2121.,2121.);
		float place=length(village*vec2(.846,1.));
		ecart=min(ecart,max(0.,place-7.5));
		float piste=ecart+.791*(ep-.5)+.452*(grain-.5);
		piste+=sentier*((.63*lande+.37*ep-.5)*1.59+(grain-.5)*.49);
		float trace=abs(ecart-.983+.239*(ep-.5));
		float chemin=1.-smoothstep(1.86,2.9,piste);
		chemin=max(chemin,1.-smoothstep(3.,5.,length((rue-vec2(917.,-375.))*vec2(1.,.34))));
		// Hors piste, seul le petit halo de terre mouillée autour de la
		// source réutilise la poudre. Ailleurs éviter les lectures de sol
		// dont le poids serait exactement nul, sans changer les dégradés.
		Surface terre=gazon;
		if(chemin>0. || length(rue-source)<4.1)
			terre=scan(11.,xz*.298,pente*.298,pente_y*.298);
		m=transition(gazon,terre,chemin);
		vec3 prairie=mix(vec3(.109,.225,.043),vec3(.407,.557,.124),smoothstep(.122,.843,.48*lande+.34*ep+.18*grain));
		prairie*=clamp(.24+3.16*dot(gazon.albedo,vec3(.25,.5,.25)),.3,1.53);
		vec3 poudre=vec3(.642,.435,.229)*(.31+2.21*dot(terre.albedo,vec3(.25,.5,.25)));
		float sillon=(1.-smoothstep(.061,.218,trace))*(.44+.56*ep);
		poudre*=.918+.164*grain-.244*sillon;
		poudre=mix(poudre,prairie,.324*smoothstep(.52,.795,grain)*smoothstep(1.48,2.52,piste));
		float motte=(1.-smoothstep(.09,.684,ecart))*smoothstep(.44,.8,.44*lande+.644*ep);
		poudre=mix(poudre,prairie,motte*.531);
		float prairie_humide=smoothstep(.4,.8,texture(bruit,xz*.034).r);
		prairie=mix(prairie,prairie*vec3(.68,.91,1.21),prairie_humide*.95);
		// Couches de petites graminées orientées par le vent. Le même
		// dessin continue du fond de la prairie au talus vu en vol.
		vec2 vent=vec2(.833*xz.x+.553*xz.y,.833*xz.y-.553*xz.x);
		float foin=texture(bruit,vent*vec2(.049,.139)+.363*ep).r;
		float frais_sol=smoothstep(.267,.776,.38*lande+.233*ep+.43*foin);
		vec3 teinte_tige=mix(vec3(1.24,1.06,.747),vec3(.474,.823,.967),frais_sol);
		float venelle=1.-smoothstep(.059,.397,abs(foin*.63+ep*.24+grain*.13-.61));
		prairie*=teinte_tige*(.748+.31*venelle+.093*grain);
		float tapis=1.-smoothstep(8.,58.,length(VERTEX));
		float lit=texture(bruit,vent*vec2(.923,3.433)+.17*ep).r;
		float tige=smoothstep(.502,.821,.67*lit+.39*grain);
		prairie*=1.+tapis*(tige-.29)*.367;
		float herbes_route=smoothstep(1.463,2.799,ecart)*smoothstep(.45,.766,.631*foin+.443*grain);
		poudre=mix(poudre,prairie,herbes_route*.831);
		float roche=smoothstep(.596,.74,grain*.727+.338*ep);
		poudre*=.813+.19*roche+.214*lande;
		float paille=smoothstep(188.,286.,-rue.x+26.*(ep-.5))*smoothstep(-128.,-53.,rue.y)
				*(1.-smoothstep(137.,253.,rue.y));
		prairie=mix(prairie,prairie*vec3(1.62,1.025,.87)+vec3(.039,.004,.003),paille*(.4+.6*lande));
		poudre*=mix(vec3(1.),vec3(1.08,.91,.73),paille);
		if(sentier>.0) {
			float sable=texture(bruit,xz*vec2(.362,.259)+grain*.019).r;
			float gravier=texture(bruit,xz*3.79).r;
			float galet=smoothstep(.72,.884,gravier*.72+.28*sable);
			float bord=smoothstep(.51,.81,sable*.49+grain*.541);
			poudre*=1.+sentier*((sable-.446)*.411+.53*galet-.148*sillon);
			float centre_piste=(1.-smoothstep(.31,.82,ecart))*smoothstep(.42,.794,ep);
			poudre=mix(poudre,prairie,sentier*(.38*centre_piste+.678*bord*smoothstep(1.05,2.38,piste)));
			prairie*=1.+sentier*.44*(sable-.371);
			// Terre tassée et humide à l'abord des dalles de la source.
			float frais=1.-smoothstep(.69,2.69,length((rue-source)*vec2(.841,.67))+.52*grain);
			prairie=mix(prairie,poudre*vec3(.439,.53,.572),frais);
			vec2 rigole=rue-source;
			float rigole_d=abs(rigole.x-.36*rigole.y+.243*(sable-.4));
			float ruisselet=(1.-smoothstep(.06,.31,rigole_d))*smoothstep(.31,1.21,rigole.y)
					*(1.-smoothstep(2.4,4.52,rigole.y));
			prairie=mix(prairie,prairie*vec3(.471,.554,.674),ruisselet);
			m.rugosite=mix(m.rugosite,.141,max(ruisselet,frais*.55));
		}
		if (rue.x>3780. && rue.y>4960. && rue.y<6230.) {
			// Le dépôt de craie déborde du bord des gours en plaques
			// irrégulières. L'eau assombrit les couronnes d'herbe.
			vec2 cuve=rue-vec2(4081.,5508.);
			cuve=vec2(cuve.x-.51*cuve.y,cuve.y*.32);
			vec2 chute=(rue-vec2(3886.,6095.))*vec2(.73,.463);
			float eau=min(length(cuve),length(chute)*.74);
			float rive=eau+5.4*(foin-.52)+4.28*(grain-.49);
			float depot=1.-smoothstep(6.,14.,rive);
			float mousse=1.-smoothstep(12.,22.,rive);
			prairie=mix(prairie,prairie*vec3(.446,.673,.864),mousse);
			prairie=mix(prairie,vec3(.45,.352,.207)*(.27+.77*ep+.52*grain),depot*(.28+.648*lit));
			poudre*=1.-depot*(.148+.3*foin);
			// Sous les pitons, un éventail de sable roux se mêle au gazon.
			float graviers=length((rue-vec2(4450.,5090.))*vec2(1.,.863))+11.*(grain-.5)+23.*(ep-.5);
			float roux=1.-smoothstep(22.,58.,graviers);
			prairie=mix(prairie,vec3(.421,.194,.079)*(.24+.81*lit+.39*foin),roux*(.43+.47*grain));
		}
		if(rue.x < -389. && !sud_ouest) {
			// Les plages de paille se défont devant les bancs de grès,
			// puis les derniers brins roux cèdent la place au sable.
			float sec=smoothstep(390.,1090.,-rue.x+76.*(lande-.54));
			float rives=smoothstep(1110.,1610.,-rue.x+112.*(lande-.5));
			float ocre=smoothstep(.35,.759,.5*foin+.275*ep+.35*lande);
			prairie=mix(prairie,prairie*vec3(2.07,1.31,.815)+vec3(.118,.054,.009),sec*(.283+.717*ocre));
			poudre*=mix(vec3(1.),vec3(1.14,.841,.71),rives);
			// Les écoulements coupent la pente et rejoignent le fond.
			// Des plages de gravier et des liserés clairs longent les lits.
			float val=smoothstep(1180.,1520.,-rue.x);
			vec2 lit_sec=vec2(.992*rue.x+.178*rue.y,rue.y);
			float zone=texture(bruit,lit_sec*vec2(.091,.027)+ep*.129).r;
			float alluvion=texture(bruit,lit_sec*vec2(1.37,.603)+.33*zone).r;
			float argile=smoothstep(.33,.697,.471*zone+.295*ep+.23*alluvion+.139*grain);
			float chenal=1.-smoothstep(.043,.134,abs(.64*zone+.29*ep+.17*lande-.53));
			vec3 brique=mix(vec3(.39,.17,.078),vec3(.813,.512,.236),(.73*zone+.34*grain));
			brique*=.562+1.94*dot(gazon.albedo,vec3(.25,.5,.25));
			prairie=mix(prairie,brique,val*(.17+.54*argile+.17*chenal));
			prairie*=1.+val*(.436*(alluvion-.473)+.943*(grain-.533)-.183*chenal);
			poudre*=1.+val*(.649*(alluvion-.479)+.23*(ep-.38)-.113*chenal);
			float sable=smoothstep(1582.,1724.,-rue.x+62.*(ep-.5));
			prairie=mix(prairie,vec3(.63,.38,.185)*(.327+.777*grain+.272*lande+.273*alluvion),sable*(.46+.263*foin));
		}
		if(sud_ouest) {
			float pres=smoothstep(441.,611.,rue.y)*(1.-smoothstep(1220.,1356.,rue.y));
			float paille_seche=smoothstep(.287,.746,foin*.522+ep*.246+lande*.311);
			prairie=mix(prairie,prairie*vec3(1.73,1.08,.706),pres*(.13+.757*paille_seche));
			float lit_pont=(1.-smoothstep(5.41,6.,monde.y))*(1.-smoothstep(13.,23.,abs(coupe.x)))
					*(1.-smoothstep(174.,238.,-coupe.y))*(1.-smoothstep(524.,603.,coupe.y));
			// Talweg à sec. Les sables clairs soulignent le bord d'un bras
			// sinueux. Les éclats plus sombres s'accumulent au pied des lits.
			if(lit_pont>.001) {
				float fil=coupe.x+1.452*sin(.136*coupe.y)+.761*cos(.279*coupe.y)+.64*(ep-.43);
				float ruisseau=abs(fil)+.647*foin+.429*grain;
				float argile=1.-smoothstep(.88,2.52,ruisseau);
				float lisere=1.-smoothstep(.071,.621,abs(ruisseau-2.27));
				float flanc=smoothstep(3.,9.,abs(coupe.x)+1.597*ep);
				float alluvions=texture(bruit,coupe*vec2(.638,.176)+.113*grain).r;
				float galets=texture(bruit,coupe*vec2(4.29,3.54)+.213*alluvions).r;
				float gris=smoothstep(.454,.816,galets*.636+.481*alluvions);
				vec3 gres=mix(vec3(.496,.31,.173),vec3(.286,.157,.088),flanc);
				vec3 gravier=mix(gres,vec3(.187,.107,.081),.85*argile);
				gravier=mix(gravier,vec3(.676,.442,.271),.471*lisere);
				gravier*=.246+.371*grain+.413*lande+.512*alluvions+.421*gris;
				prairie=mix(prairie,gravier,lit_pont);
				m.rugosite=mix(m.rugosite,.552,lit_pont*argile);
			}
			float sous_bois=1.-smoothstep(11.,52.,length(rue-vec2(-1110.,1380.))+9.*(lande-.5));
			prairie*=mix(vec3(1.),vec3(.438,.769,.756),sous_bois*(.617+.59*ep));
		}
		if (rue.x>3130. && rue.x<3280. && rue.y>2085. && rue.y<2210.) {
			vec2 front=(rue-vec2(3205.,2149.))*vec2(.787,1.36);
			float copeaux=1.-smoothstep(27.,54.,length(front)+8.*(ep+lande-1.));
			float eclats=smoothstep(.71,.836,grain*.72+ep*.28);
			vec3 gres=mix(vec3(.595,.271,.131),vec3(.87,.615,.313),eclats);
			prairie=mix(prairie,gres*(.323+.3*ep+.45*grain+.3*lande),copeaux*(.86+.12*grain));
		}
		if (rue.x< -1020. && rue.y>4780.) {
			float rouille=1.-smoothstep(27.,52.,length(rue-vec2(-1375.,5474.))+6.*(ep+lande-1.));
			prairie=mix(prairie,vec3(.69,.247,.089)*(.247+.35*ep+.51*grain+.39*lande),rouille*(.63+.32*grain));
			float kiosque=1.-smoothstep(9.,19.,length(rue-vec2(-2136.,6949.))+2.*(ep+lande-1.));
			prairie=mix(prairie,poudre*vec3(.91,.859,.66),kiosque*.76);
		}
		if (rue.x< -1560.) {
			float terre_seche=1.-smoothstep(-2010.,-1630.,rue.x+81.*(lande-.5)+32.*(grain-.5));
			float strate=.45+.21*sin(.41*rue.x+.113*rue.y+5.*ep)+.34*grain;
			vec3 gres_sec=mix(vec3(.579,.227,.098),vec3(.764,.493,.218),smoothstep(.06,.9,strate));
			vec3 beige=mix(gres_sec,vec3(.861,.728,.44),smoothstep(.481,.798,lande*.52+grain*.48));
			float sable=1.-smoothstep(41.,73.,abs(dot(rue-vec2(-3382.,4798.),vec2(-.31456,.94924)))+16.*(ep-.5));
			vec2 ecoulement=rue-vec2(-3382.,4798.);
			float le_long=dot(ecoulement,vec2(.94924,.31456));
			float sillon=dot(ecoulement,vec2(-.31456,.94924))-.3-2.6*sin(.082*le_long)+1.2*(ep-.5);
			float chenaux=1.-smoothstep(.77,2.4,abs(abs(sillon)-(.61+1.12*lande)));
			float cailloux=smoothstep(.563,.724,grain*.61+ep*.39);
			float sec=1.-smoothstep(8.,13.,abs(sillon)+2.*lande);
			float sable_fin=1.-smoothstep(10.,17.,min(distance(rue,vec2(-2621.,1581.)),distance(rue,vec2(-2737.,2175.)))+3.*(ep-.5));
			beige=mix(beige,vec3(.891,.679,.38),sable*.62);
			beige=mix(beige,vec3(.58,.305,.154)+cailloux*vec3(.34,.354,.21),(.28*sec+.6*chenaux)*sable);
			beige=mix(beige,vec3(.407,.387,.157),sable_fin*(.07+.517*smoothstep(.52,.77,ep*.43+lande*.57)));
			prairie=mix(prairie,beige*(.409+.429*grain+.372*ep+.29*lande),terre_seche);
			poudre=mix(poudre,beige*vec3(.714,.572,.545),terre_seche*.71);
		}
		if (rue.x>4190. && rue.x<4700.) {
			if (rue.y>3960. && rue.y<4190.) {
				// Les trois auréoles du plan de travertin se rejoignent.
				float rayon=2.;
				for(int j=0;j<3;j++){
					vec2 q=rue-vec2(4487.,4037.)-float(j)*vec2(50.,32.);
					vec2 axes=vec2(dot(q,vec2(.9759,-.2182)),dot(q,vec2(.2182,.9759)));
					vec2 taille=vec2(1.34,1.7)*(vec2(38.,22.)-float(j)*vec2(4.,2.));
					rayon=min(rayon,length(axes/taille));
				}
				float plaques=1.-smoothstep(.85,1.08,rayon+.19*(grain-.5)+.22*(ep-.5));
				vec3 tuf=mix(vec3(.39,.267,.132),vec3(.864,.78,.546),smoothstep(.28,.65,.56*grain+.44*ep));
				prairie=mix(prairie,tuf,plaques);
				poudre=mix(poudre,tuf,plaques*.527);
			}
			if (rue.y>1830. && rue.y<2090.) {
				vec2 cour=rue-vec2(4380.,1960.);
				float battu=1.-smoothstep(.72,1.07,length(vec2(cour.x*.041,(cour.y+.56*cour.x)*.068))+.29*(grain-.5)+.31*(ep-.5));
				prairie=mix(prairie,poudre*vec3(.87,.774,.72),battu*(.68+.21*lande));
			}
		}
		if (rue.x< -425. && rue.x> -846. && rue.y>8056. && rue.y<8362.) {
			float cave=smoothstep(8064.,8085.,rue.y)*(1.-smoothstep(-15.,2.,dot(rue-vec2(-450.,8330.),vec2(.729,.684))));
			vec3 schiste=mix(vec3(.124,.161,.169),vec3(.497,.381,.269),smoothstep(.24,.763,.78*ep+.22*lande));
			prairie=mix(prairie,schiste*(.32+.54*grain+.51*lande),cave);
			poudre=mix(poudre,schiste*vec3(.532,.745,.751),cave);
		}
		teinte=mix(prairie,poudre,chemin);
		// La prairie continue dans l’ovale, plus verte en contrebas.
		if(rue.y>4050. && rue.y<4380.) {
			float cuvette=length((rue-vec2(160.,4220.))/vec2(25.,100.));
			float fond=1.-smoothstep(.85,1.3,cuvette+(lande-.5)*.24);
			float ourlet=1.-smoothstep(.02,.31,abs(cuvette-.96+.22*(ep-.5)));
			teinte*=mix(vec3(1.),vec3(.51,1.12,.84),fond*(1.-chemin*.92));
			teinte*=1.+.34*ourlet*(.61+foin)*(1.-chemin);
			float flanc=smoothstep(1.05,1.62,cuvette)*(1.-smoothstep(2.2,3.8,cuvette));
			flanc*=smoothstep(3.64,6.,monde.y);
			teinte*=mix(vec3(1.),vec3(.73,.65,.56),flanc*(.64+.65*lande));
		}
		if(rue.y>3970. && rue.y<4190. && rue.x>54. && rue.x<147.) {
			float pente_mesa=smoothstep(3982.,4041.,rue.y)*(1.-smoothstep(4160.,4180.,rue.y));
			teinte=mix(teinte,prairie,pente_mesa*chemin*(.43+.263*grain));
		}
		if(rue.y>4280. && rue.x<480.) {
			float coude=smoothstep(4280.,4354.,rue.y)*(1.-smoothstep(4.,9.,monde.y))*(1.-chemin);
			float talus=smoothstep(3.,10.,ecart+1.45*grain+ep);
			vec3 gravats=mix(vec3(.242,.146,.081),vec3(.539,.312,.189),.45*grain+.62*lande);
			teinte=mix(teinte,gravats*(.342+.684*lit+.33*grain),coude*talus*(.53+.47*ep));
		}
		// Depuis le haut, suivre les cailloux jusqu’au premier décrochement du lit.
		if(coupe.y>535. && coupe.y<653. && abs(coupe.x)<55.) {
			float entree=coupe.x+29.8578644*smoothstep(576.,636.3961,coupe.y);
			float trace_fond=abs(entree)+1.373*foin+.694*grain+.557*ep;
			float fond=smoothstep(535.,573.,coupe.y)*(1.-smoothstep(629.,640.,coupe.y));
			float limon=(1.-smoothstep(2.139,4.039,trace_fond))*fond;
			vec3 terre_fond=vec3(.503,.338,.202)*(.517+.317*ep+.331*grain+.267*lit);
			teinte=mix(teinte,terre_fond,limon*.937);
		}
		// Calcaire de la place et du puits, puis terre tassée vers les clos.
		if (place<104.) {
			float cour=chemin*(1.-smoothstep(68.,96.,place));
			vec3 terre_cour=vec3(.497,.315,.16)*(.56+.52*grain+.223*foin+.14*ep);
			teinte=mix(teinte,terre_cour,cour*(.26+.54*lit));
			float sol_halle=max(abs(village.x+9.)-4.,abs(village.y-18.)-7.);
			float devant=max(abs(village.x-14.)-6.,abs(village.y+11.)-4.);
			vec2 seau=village-vec2(6.5,6.65);
			float cercle=length(seau);
			float etal=1.-smoothstep(.85,2.52,min(sol_halle,devant)+.61*(ep+grain-1.));
			float coeur=1.-smoothstep(6.6,10.8,place+ep+grain-1.);
			float place_puits=1.-smoothstep(3.83,4.27,cercle+.32*(ep+grain-1.));
			float pavage=max(etal,max(coeur,place_puits));
			if(pavage>.0) {
				bool rond=cercle<3.682;
				float rang=floor(cercle/.46);
				float compte=7.+floor(rang*1.94)*2.;
				float angle=atan(seau.y,seau.x+.00001);
				vec2 taille=rond?vec2(6.283185*(rang+.5)*.46/compte,.46):vec2(.765,.48);
				vec2 joint=rond?vec2(angle*compte/6.283185+.5*mod(rang,2.),cercle/.46):village/taille;
				if(!rond) joint.x+=floor(joint.y)*.5;
				vec2 b=(.5-abs(fract(joint)-.5))*taille;
				float l=min(b.x,b.y);
				float loin=max(length(pente),length(pente_y));
				float net=1.-smoothstep(.042,.181,loin);
				float marge=loin*.48;
				float creux=net*(1.-smoothstep(.004-marge,.019+marge,l));
				float bloc=fract(sin(dot(floor(joint),vec2(7.23,1.653)))*642.861);
				vec3 gres=mix(vec3(.414,.289,.199),vec3(.689,.518,.318),ep*.46+net*bloc*.37+.104);
				if(rond && rang==7.) gres*=vec3(.45,.741,.935);
				gres*=(.446+.821*grain+.246*lit)*(1.-.604*creux);
				gres*=1.-.36*place_puits*(1.-smoothstep(1.7,3.8,cercle+grain+ep-1.));
				teinte=mix(teinte,gres,pavage);
				vec2 sens=b.x<b.y?vec2(1.,0.):vec2(0.,1.);
				sens*=sign(fract(joint)-.5);
				if(rond) sens=mat2(vec2(-sin(angle),cos(angle)),vec2(cos(angle),sin(angle)))*sens;
				m.pente+=sens*(1.-smoothstep(.005,.039,l))*.48*net*pavage;
			}
		}
		// Au pied du filon les éclats de roche freinent la repousse.
		if (rue.x>2460. && rue.y>2310.) {
			vec2 abri=rue-vec2(2540.,2411.);
			float front=length(vec2(abri.x*.162,(abri.y-1.5)*.912));
			float argile=1.-smoothstep(5.2,12.6,front+4.1*(foin-.52)+2.7*(ep+grain-1.));
			vec3 deblais=mix(vec3(.281,.183,.118),vec3(.571,.394,.238),.58*ep+.362*grain);
			deblais=mix(deblais,vec3(.192,.213,.184),roche*.733);
			teinte=mix(teinte,deblais*(.52+.43*lit+.56*grain),argile);
		}
		// Depuis le défilé, la prairie cède la place à un sol de litière.
		if(rue.y>5600.) {
			float bois=smoothstep(5650.,6450.,rue.y);
			bois*=smoothstep(27.,72.,length(rue-vec2(460.,7170.))+.3*foin);
			float repli=smoothstep(.35,.68,.44*foin+.34*lit+.271*grain);
			vec3 terre_humide=mix(vec3(.09,.073,.042),vec3(.103,.187,.062),repli);
			vec3 litiere=terre_humide*(.561+.55*ep+.39*lit);
			float feuille=smoothstep(.775,.871,lit*.68+grain*.27+.19*foin);
			litiere=mix(litiere,vec3(.374,.193,.054),feuille*.71);
			teinte=mix(teinte,litiere,bois*(1.-.73*chemin));
			// La chaussée part de l’éclaircie, raccordée à la terre battue.
			float taran=length(rue-vec2(1160.,7880.));
			float bourg=1.-smoothstep(85.,90.,taran);
			vec2 auvent=rue-vec2(1194.,7880.);
			float cour=length(auvent);
			float rond=1.-smoothstep(23.86,24.21,cour);
			vec3 gravier=mix(vec3(.244,.158,.099),vec3(.474,.369,.247),.27*ep+.39*lit+.35*grain);
			if(bourg>0.) {
				// Au pied des maisons, les bandes de sable, petits galets,
				// repousses et dalles disjointes ont des échelles différentes.
				float touffe=smoothstep(.485,.812,.48*foin+.627*ep+.165*(lit-.5));
				touffe*=smoothstep(2.84,5.87,ecart)*(1.-rond);
				float bord=smoothstep(69.,86.,taran);
				float oxydes=.284+grain*.347+foin*.181+lit*.228;
				gravier*=oxydes*(.686+.394*lande);
				gravier=mix(gravier,vec3(.117,.139,.048)*(.58+1.16*lit),max(touffe,bord*.832)*(1.-chemin));
				float ruisseau=length(rue-vec2(1132.,7856.));
				humidite=(1.-smoothstep(3.256,12.9,ruisseau))*(.62+smoothstep(.68,.872,lit*.68+ep*.36+grain*.239)*.38);
				float place_humide=.543*smoothstep(.73,.982,.78*foin+.291*lit+.192*grain);
				humidite=max(humidite,place_humide*rond);
			}
			teinte=mix(teinte,gravier,bourg);
			// La chaussée reste au sud de la rosace. Au nord, les roseaux
			// bordent une piste en terre, ponctuée de gravillons de craie.
			float embranchement=smoothstep(2120.,2155.,rue.x)*(1.-smoothstep(8031.,8047.,rue.y));
			vec3 terre_claire=vec3(.317,.23,.118)*(.561+.56*ep+.54*grain+.23*lit);
			float caillou=smoothstep(.641,.745,.66*grain+.39*lit);
			teinte=mix(teinte,terre_claire*mix(.92,1.52,caillou),embranchement*chemin*.868);
			if(distance(rue,vec2(3470.,7050.))<143.) {
				float eau_basse=monde.y+.16*(lit-.5)+.086*grain;
				float vase=1.-smoothstep(.774,1.28,eau_basse);
				float trempe=1.-smoothstep(.561,.695,eau_basse);
				vec3 berge=mix(vec3(.238,.174,.086),vec3(.48,.411,.217),.528*ep+.528*lit);
				berge*=.485+.77*grain+.28*caillou;
				teinte=mix(teinte,berge*(1.-.39*trempe),vase);
				m.rugosite=mix(m.rugosite,.254,trempe);
			}
			float pave=smoothstep(7169.,7177.,rue.y)*max(chemin,rond)*(1.-embranchement)*smoothstep(250.,414.,rue.x);
			if(pave>.0) {
				vec2 taille=vec2(.89,.46);
				vec2 uv=vec2(dot(rue,vec2(.783,-.622)),dot(rue,vec2(.622,.783)));
				if(rue.y>7710.) uv=rue;
				// Les assises concentriques suivent la place, à joints décalés.
				if(rond>0. && cour>.82){
					float rang=floor(cour/.484);
					float nb=floor(TAU*(rang+.5)*.484/.825);
					uv=vec2(atan(auvent.y,auvent.x)*nb/TAU,cour/.484)*taille;
				}
				uv/=taille;
				uv.x+=.52*mod(floor(uv.y),2.);
				vec2 joint=(.5-abs(fract(uv)-.5))*taille;
				float pierre=smoothstep(.006,.044,min(joint.x,joint.y)+.018*(grain-.5));
				float usure=.78+.282*grain+.191*sin(13.13*floor(uv.x)+14.98*floor(uv.y));
				vec3 gres=mix(vec3(.326,.268,.221),vec3(.492,.35,.207),bourg)*usure;
				if (rond>0.) {
					// Sur le sol de la place, dix pétales de turquoise suivent
					// les dix lanternes. La rosace reprend la table de la chambre.
					if(cour<10.15) {
						float a=atan(auvent.y,auvent.x+.00001);
						float pointe=cos(10.*a);
						float etoile=cour-(5.162+2.606*pointe);
						float filet=1.-smoothstep(.046,.124,abs(etoile));
						float fleur=1.-smoothstep(-.08,.06,etoile);
						float coeur=1.-smoothstep(1.795,1.928,cour);
						vec3 email=mix(vec3(.051,.165,.161),vec3(.132,.322,.283),.46+.47*cos(20.*a));
						gres=mix(gres,email*usure,fleur);
						gres=mix(gres,vec3(.772,.545,.246)*usure,max(filet,coeur));
						float rosace=1.-smoothstep(.11,.18,abs(cour-1.42+.537*abs(sin(a*5.))));
						gres=mix(gres,vec3(.105,.156,.148)*usure,rosace);
					}
					float anneau=abs(mod(cour+.242,4.84)-.242);
					gres=mix(gres,vec3(.136,.225,.21)*usure,1.-smoothstep(.41,.46,anneau));
					gres=mix(gres,vec3(.69,.492,.264)*usure,1.-smoothstep(.021,.051,abs(anneau-.378)));
				}
				gres*=mix(1.,.457+.3*lit+.339*foin+.188*grain,bourg);
				teinte=mix(teinte,mix(vec3(.082,.069,.061),gres,pierre),pave);
			}
			// Les bandes de laiton suivent le couloir sous le portail,
			// y compris après le dernier échantillon de la route extérieure.
			if (distance(rue,vec2(2245.,8120.))<32.) {
				vec2 delta=rue-vec2(2245.,8120.);
				vec2 seuil=vec2(dot(delta,vec2(.8,-.6)),dot(delta,vec2(.6,.8)));
				float flanc=abs(seuil.x);
				float dalle=length(vec2(seuil.x,max(0.,-seuil.y)));
				float tablier=1.-smoothstep(9.78,10.03,dalle+.08*grain);
				vec2 taille=vec2(.92,.678);
				vec2 grille=seuil/taille;
				grille.x+=mod(floor(grille.y),2.)*.5;
				vec2 joint=(.5-abs(fract(grille)-.5))*taille;
				float bloc=smoothstep(.008,.028,min(joint.x,joint.y)+.015*(grain-.5));
				float nuage=.76+.295*ep+.18*lit+.165*sin(dot(floor(grille),vec2(9.57,6.1)));
				vec3 pierre=mix(vec3(.109,.13,.166),vec3(.269,.312,.362),bloc*nuage);
				float cerne=min(abs(dalle-9.16),abs(dalle-9.56));
				float filet=min(abs(flanc-1.85),abs(flanc-2.06));
				cerne=min(cerne,filet+max(-seuil.y-6.12,0.));
				vec3 laiton=vec3(.653,.398,.15)*(.72+.335*lit+.08*grain);
				pierre=mix(pierre,laiton,1.-smoothstep(.028,.06,cerne));
				pierre*=mix(1.,.693,smoothstep(-1.,4.,seuil.y));
				teinte=mix(teinte,pierre,tablier);
			}
			// Rosace V1, trois rayons concentriques et vingt-deux pointes.
			vec2 croisee=rue-vec2(2140.,8060.);
			float r=length(croisee);
			if(r<17.5) {
				float a=atan(croisee.x,croisee.y+.00001)*3.501409;
				float k=floor(a+.5);
				vec2 motif=vec2(abs(sin((a-k)*.2855993)),cos((a-k)*.2855993))*r;
				float bord=min((motif.y-1.7)*.21233,(13.-motif.y)*.3875)-motif.x;
				vec3 pierre=vec3(.107,.078,.084);
				if(r<15.5) pierre=vec3(.659,.453,.235);
				if(r<12.) pierre=vec3(.144,.112,.09);
				vec3 branche=mix(vec3(.794,.657,.394),vec3(.388,.217,.092),mod(k,2.));
				pierre=mix(pierre,branche,smoothstep(.01,.08,bord));
				float ligne=min(min(abs(r-12.),abs(r-15.5)),abs(r-1.68));
				float sable=(.52+.36*ep+.27*lit+.27*grain);
				pierre*=sable*(.34+.66*smoothstep(.022,.082,ligne));
				teinte=mix(teinte,pierre,1.-smoothstep(16.92,17.1,r+.21*(grain-.5)));
			}
			if(bourg>0.) {
				teinte*=vec3(1.)-vec3(.391,.247,.186)*humidite;
				float lampe=length(auvent)-21.21;
				float lueur=1.-smoothstep(.0,7.63,abs(lampe));
				teinte+=vec3(.152,.065,.016)*lueur*soir_taran*(humidite+.18);
			}
		}
		if(rue.y>7730. && rue.x< -247. && rue.x> -1060.) {
			// Le chemin de la mesa est en terre, puis en schiste sous la voûte.
			float pres=1.-smoothstep(2.07,3.54,piste+1.62*(foin-.52));
			vec3 gravier=mix(vec3(.244,.12,.054),vec3(.601,.367,.184),.51*lit+.56*grain);
			vec3 herbe=mix(vec3(.056,.118,.016),vec3(.367,.449,.047),.43*lande+.51*ep+.12*grain);
			vec3 talus=mix(herbe,gravier,pres*(.64+.29*lit))*(.36+.73*foin+.41*grain);
			float val=length((rue-vec2(-400.,8360.))/vec2(84.,77.));
			float prairie_claire=1.-smoothstep(.72,1.08,val+.068*(lit-.5));
			float avance=smoothstep(7770.,8036.,rue.y)*(1.-smoothstep(18.,43.,abs(rue.x+745.)));
			teinte=mix(teinte,talus,max(prairie_claire,avance*.82));
			float sombre=smoothstep(8058.,8079.,rue.y)*(1.-smoothstep(-10.,4.,dot(rue-vec2(-450.,8330.),vec2(.729,.684))));
			sombre*=smoothstep(-812.,-776.,rue.x)*(1.-smoothstep(-455.,-417.,rue.x));
			if(sombre>0.) {
				Surface ardoise=scan(7.,paroi.xz*1.83,dx.xz*1.83,dy.xz*1.83);
				float eau=1.-smoothstep(.57,2.1,ecart+.78*(lit-.5)+.447*(foin-.5));
				float det=dot(ardoise.albedo,vec3(.212,.714,.074));
				float lichen=smoothstep(.57,.84,.49*grain+.39*lande+.24*foin)*(1.-eau);
				vec3 fond=mix(vec3(.21,.149,.106),vec3(.048,.236,.234),eau);
				fond=mix(fond,vec3(.081,.189,.033),lichen);
				teinte=mix(teinte,fond*(.197+3.36*det)*(.52+.641*lit+.186*grain),sombre);
				humidite=max(humidite,sombre*(.23+.72*eau)*(.71+.273*lit));
				m.pente=mix(m.pente,ardoise.pente,sombre);
			}
		}
		vec3 n=mat3(INV_VIEW_MATRIX)*NORMAL;
		float versant=max(smoothstep(1049.,1321.,-rue.x),smoothstep(734.,806.,rue.x)*(1.-smoothstep(-339.,-288.,rue.y)));
		versant=max(versant,smoothstep(3730.,3940.,rue.y));
		if(abs(n.y)<.8){
			float k=smoothstep(.34,.81,abs(n.y));
			teinte=mix(vec3(.372,.193,.085)*(.44+.79*ep+.26*grain),teinte,k);
		}
		// Surligner les lits de grès qui ressortent des pentes de la falaise.
		// La prairie garde son grain dans le plan horizontal, la pierre entre
		// par les deux autres axes, sans étirement à la naissance de la paroi.
		float pente_roc=versant*(1.-smoothstep(.59,.929,abs(n.y)+.154*(lande-.5)+.07*(ep-.5)));
		if(pente_roc>.001) {
			float est=abs(n.x)/max(.001,abs(n.x)+abs(n.z));
			est=smoothstep(.15,.85,est);
			Surface est_ouest=scan(7.,paroi.zy,dx.zy,dy.zy);
			Surface nord_sud=scan(7.,paroi.xy,dx.xy,dy.xy);
			Surface gres=transition(nord_sud,est_ouest,est);
			float joint=monde.y+.133*rue.x+.079*rue.y+ep*.32+grain*.08;
			float strate=smoothstep(.48,.98,sin(joint*2.137+lande*4.8));
			float oxyde=smoothstep(.36,.79,.53*lande+.317*ep+.263*grain);
			vec3 pierre=mix(vec3(.314,.178,.105),vec3(.558,.351,.175),oxyde);
			pierre*=.56+2.35*dot(gres.albedo,vec3(.25,.55,.2));
			pierre*=.801+.19*strate+.291*ep+.127*grain;
			float mousse=smoothstep(.55,.817,.39*ep+.34*grain+.327*lande)*smoothstep(.32,.68,abs(n.y));
			teinte=mix(teinte,pierre,pente_roc*(1.-.84*mousse));
			float k=pente_roc*(1.-mousse);
			m.cavite=mix(m.cavite,gres.cavite,k);
			m.rugosite=mix(m.rugosite,gres.rugosite,k);
			relief=mix(vec3(nord_sud.pente,0.),vec3(0.,est_ouest.pente.yx),est)*k;
			m.pente*=1.-k;
		}
	}
	ALBEDO=teinte;
	ROUGHNESS=mix(.57+.35*m.rugosite,.14,humidite);
	AO=.42+.58*m.cavite;
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*(vec3(m.pente.x,0.,m.pente.y)+relief)*.55);
}

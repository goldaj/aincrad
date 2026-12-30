shader_type spatial;
// Parois à la chaux, ferrures, feuillage et lumière des deux rues.
render_mode cull_disabled, unshaded, fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

float abri(float x, float z, float y) {
	return pan(z,-4.911,12.702,.333)*pan(x,2.351,5.977,.283)*(1.-smoothstep(3.43,4.173,y));
}

void fragment() {
	vec3 p=position_locale;
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 r=normalize(oeil-monde);
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(n,r)<0.)n=-n;
	bool est=monde.x>3000.;
	float x=est?p.x+7.973:p.x;
	float cour=est?smoothstep(-10.741,-7.442,p.z):0.;
	float venelle=1.-cour;
	float plein=pan(x,-2.14,2.14,.271);
	float toit=smoothstep(2.937,6.102,p.y);
	float sol=(1.-smoothstep(.096,.126,p.y))*smoothstep(.582,.834,n.y);
	float galerie=est?0.:abri(p.x,p.z,p.y);
	float jour=soleil_local(p,n);
	float e=dot(n,normalize(vec3(incidence.x,1.,incidence.y)));
	float acces=jour*smoothstep(-.026,.117,e);
	float lumiere=acces*(.616+.477*e);
	// Le soleil rasant le haut de la venelle est intercepté au niveau de la seconde corniche.
	float puits_jour=smoothstep(.441,5.981,p.y);
	float rebord=est?0.:pan(p.z,-3.82,2.781,.387)*pan(p.x,2.121,2.759,.103)*pan(p.y,2.719,5.515,.163);
	float embrasure=est?0.:pan(p.z,6.401,10.123,.932)*pan(p.x,2.006,2.672,.149)*pan(p.y,.018,3.951,.163);
	float couvert=est?smoothstep(-3.481,-.622,p.z)*(1.-smoothstep(-11.14,-8.712,p.x)):0.;
	float rive=est?pan(p.z,5.421,7.144,.821)*(1.-smoothstep(-4.39,-3.133,p.x)):0.;
	lumiere*=mix(.018+.109*puits_jour,cour,cour);
	lumiere*=1.-.963*max(couvert,rive);
	vec3 pierre=pinceau(COLOR.rgb,p,n,UV);
	vec2 mur=p.xy+p.z*vec2(.831,.019);
	vec2 uv=mix(mur,p.xz,abs(n.y));
	float grain=poussiere(uv*.467);
	float veine=poussiere(uv*vec2(1.454,.796)+grain*.073);
	float erosion=poussiere(uv*3.149+veine*.108);
	float salissure=poussiere(uv*vec2(.078,.113));
	float mousse=smoothstep(.372,.866,salissure+.219*(veine-.5))*(1.-smoothstep(.258,2.792,p.y));
	float coin=smoothstep(1.553,2.212,abs(x))*venelle;
	float muret=pan(p.z,-8.33,-7.817,.133);
	float racine=length(p.xz-vec2(10.842,-4.862));
	float jardin=1.-smoothstep(1.271,1.871,racine);


	float face=smoothstep(-.524,.219,-n.x);
	float fraicheur=(1.-smoothstep(.1,2.271,p.y));
	vec3 bain=vec3(.126,.164,.135)+vec3(.011,.028,.05)*fraicheur;
	bain*=.687+.524*face;
	bain*=1.-.313*smoothstep(-.068,.217,n.x);
	bain+=vec3(.087,.084,.093)*toit;
	bain=mix(bain,vec3(.208,.251,.212)+.019*toit,cour);
	bain*=1.-.542*couvert;
	bain*=1.-.182*rive;
	bain*=1.-.218*venelle*smoothstep(-.883,-.321,n.x);
	bain+=vec3(.041,.047,.029)*venelle*(.932-.436*toit);
	bain*=mix(vec3(1.),vec3(.742,.946,.933),smoothstep(.988,2.973,p.y)*venelle);
	float clair=pan(p.z,-23.79,-21.324,.182)*step(1.829,p.y)*venelle;
	bain+=vec3(.034,.043,.039)*clair;
	// Un rebond vert traverse la rue à hauteur des fenêtres.
	bain+=vec3(.014,.025,.018)*venelle*pan(p.y,1.732,3.546,.382);
	float partie_haute=est?pan(p.x,-10.51,-9.984,.267)*pan(p.z,-27.922,-23.564,.516)*smoothstep(2.146,3.582,p.y):.0;
	bain*=mix(vec3(1.),vec3(.667,.826,.824),partie_haute);
	bain+=vec3(.114,.115,.107)*clair*smoothstep(3.783,6.167,p.y);
	bain+=vec3(.046,.036,.034)*pan(p.z,-28.433,-23.611,.57)*pan(p.x,-10.51,-9.991,.217)*venelle;
	bain+=vec3(.118,.126,.089)*embrasure;
	bain*=1.-.309*pan(p.z,-3.729,2.681,.442)*pan(p.x,-2.61,-2.081,.058);
	float abattu=est?pan(p.z,-26.692,-21.617,.66)*pan(p.x,-5.931,-5.273,.213):.0;
	bain*=1.-.241*abattu;
	bain*=1.-.118*pan(p.z,-20.765,-15.925,.54)*pan(p.x,-5.831,-5.233,.212);
	bain+=vec3(.017,.015,.006)*pan(p.x,-2.41,-2.,.063)*pan(p.z,3.126,12.41,.532);
	bain+=vec3(.038,.076,.064)*rive;
	bain+=vec3(.038,.044,.023)*embrasure;
	float sous_arc=est?pan(p.z,-23.25,-21.446,1.266):0.;
	bain*=1.-.497*sous_arc;
	bain*=1.-.652*galerie;
	float contact=1.-smoothstep(.02,.718,p.y);
	bain*=1.-.306*contact*(1.-sol);
	vec3 direct=vec3(.874,.857,.732)*lumiere;
	direct*=mix(.53+.387*toit,1.,cour);
	direct*=1.-.66*venelle*sol;
	direct+=vec3(.238,.271,.231)*toit*jour*(.387+.613*cour)*(1.-max(couvert,rive));
	direct+=vec3(.096,.096,.061)*smoothstep(.691,3.771,p.y)*embrasure;
	vec3 ton=pierre*(bain+direct);
	if(touche==20.||touche==4.){
		float ruissellement=poussiere(vec2(mur.x*.93,mur.y*.044));
		ton*=mix(vec3(1.),vec3(.645,.883,.641),mousse*.87);
		ton*=.749+.277*veine+.214*erosion;
		ton*=1.-.129*ruissellement*(1.-toit);
		ton*=1.-.622*(1.-smoothstep(-.456,-.068,n.y));
		ton+=vec3(.035,.031,.023)*smoothstep(.342,.546,n.y)*acces;
		ton*=1.-.42*(1.-smoothstep(.027,.153,p.y))*(1.-sol);
		ton*=1.-.311*galerie*(1.-smoothstep(1.188,1.553,p.y));
		ton+=pierre*vec3(.293,.344,.396)*rebord*(.887+.327*veine);
		float joint=1.-smoothstep(.267,.381,pierre.r);
		ton*=1.-.736*joint;
		ton*=1.-.321*smoothstep(3.2,5.193,p.y)*cour*pan(p.x,-12.18,-10.96,.381)*step(-.7,p.z);
		ton+=vec3(.137,.142,.118)*cour*smoothstep(7.796,8.678,p.y);
		float tablette=smoothstep(.031,.457,n.y)*smoothstep(2.31,4.173,p.y);
		ton+=vec3(.033,.033,.026)*tablette;
		if(est) {
			float voute=pan(p.z,-23.12,-21.762,.06)*smoothstep(3.256,5.384,p.y);
			ton+=vec3(.057,.042,.027)*voute*step(2.64,p.y);
			ton*=mix(vec3(1.),vec3(.811,.898,.893),partie_haute);
			float proche_grille=partie_haute*pan(p.z,-25.225,-23.754,.018);
			ton*=mix(vec3(1.),vec3(.958,.989,1.012),proche_grille);
		}
		// Des reprises claires et des joints plus sombres restent à l'échelle
		// de l'assise, y compris au pied de la grille haute.
		ton*=1.+(.357-.152*venelle)*(erosion-.5);
		ton*=1.-.214*pan(p.x,13.631,14.61,.251)*smoothstep(2.87,4.1,p.y);
		float tacheur=poussiere((mur+vec2(.045*veine,.018*grain))*vec2(.167,.248));
		ton*=1.+(.367-.116*venelle)*(smoothstep(.03,.943,tacheur)-.5);
		ton*=1.-.538*joint*cour;
		ton*=1.-.411*cour*smoothstep(1.476,3.712,p.y)*smoothstep(-2.,-.641,p.z)*step(6.39,p.z);
		ton+=vec3(.017,.015,.013)*pan(p.z,-23.08,-21.875,.076)*smoothstep(1.464,2.097,abs(x))*venelle;
		float detail=pan(p.y,2.911,4.963,.207)*rebord;
		ton*=1.-.319*detail*smoothstep(.262,.771,grain)*smoothstep(.334,.624,veine);
		// Ombres de contact sur la tablette. Axes des six fers du plateau
		// sud, puis pas régulier dans le grand jour au nord.
		float porte_haute=pan(p.x,2.218,2.638,.036)*pan(p.z,-3.978,2.385,.024)*pan(p.y,3.126,3.171,.016);
		if(porte_haute>.001 && !est){
			float empreinte=p.z+.565*(p.x-2.403);
			float axe=min(abs(empreinte-.75086),abs(empreinte-1.04071));
			axe=min(axe,min(abs(empreinte-1.33657),abs(empreinte-1.60043)));
			axe=min(axe,min(abs(empreinte-1.86129),abs(empreinte-2.10014)));
			float distance_fer=p.z>.371?axe:abs(fract((empreinte+3.978)/.228+.5)-.5)*.228;
			ton*=1.-.796*porte_haute*(1.-smoothstep(.013,.031,distance_fer))*smoothstep(2.382,2.413,p.x);
		}
		float meneau=pan(p.z,.113,.532,.015)*rebord;
		ton*=1.-.614*meneau*smoothstep(2.515,2.604,p.x);
		ton*=1.-.396*meneau*joint;
		ton*=1.+.416*meneau*(veine-.53)+.245*meneau*(erosion-.52);
		if(est) {
			float derriere=smoothstep(7.42,11.816,p.x)*muret;
			float mouche=poussiere(mur*1.022+vec2(.12*grain,.041*veine));
			float racines=(1.-smoothstep(.51,1.22,racine))*smoothstep(.096,.124,p.y);
			ton*=1.-.449*racines;
			ton*=1.-.852*jardin*smoothstep(10.142,11.167,p.x+.51*(p.z+4.862));
			ton*=mix(vec3(1.),vec3(.782,1.,.844),jardin);
			float parement=pan(racine,1.012,1.334,.018)*pan(p.y,.018,.155,.018);
			if(parement>.001){
				float anneau=atan(p.x-10.842,p.z+4.862)*(19./6.28318530718);
				ton*=1.-.816*parement*(1.-smoothstep(.009,.042,abs(fract(anneau+.5)-.5)));
				ton+=vec3(.016,.028,.022)*parement*smoothstep(.307,.927,n.y);
			}
			ton*=1.-.426*derriere*smoothstep(.201,.913,mouche);
			ton*=1.-.466*muret*smoothstep(8.173,9.693,p.x)*smoothstep(.466,2.041,p.y);
			ton*=1.-.362*joint;
			ton+=vec3(.014,.012,.007)*pan(p.x,1.997,4.962,.121)*muret;
			ton*=1.-.457*joint*muret*pan(p.x,1.991,5.251,.037);
			ton+=vec3(.181,.153,.102)*muret*pan(p.x,5.302,8.225,.082)*smoothstep(1.043,2.788,p.y);
			float haut_mur=pan(p.x,8.161,12.44,.311)*smoothstep(-8.33,-7.952,p.z);
			ton*=1.-.171*haut_mur*joint;
			ton*=1.-.275*joint*smoothstep(3.196,4.68,p.y);
			ton*=1.-.219*derriere*pow(veine,2.);
			ton*=1.-.138*step(.347,pierre.r)*cour*smoothstep(3.21,6.12,p.y)*smoothstep(12.741,13.89,p.x);
			ton*=1.-.126*muret*pan(p.x,5.264,8.231,.027);
			ton*=mix(vec3(1.),vec3(.923,.864,1.114),muret*smoothstep(.864,1.872,p.y));
			ton*=mix(vec3(1.),vec3(.794,.889,.717),muret);
			ton*=mix(vec3(1.),vec3(.571,.641,.472),muret*(1.-smoothstep(.297,1.927,p.y)));
			ton*=mix(vec3(1.),vec3(.356,.434,.417),smoothstep(11.822,13.55,p.x)*cour);
			ton+=vec3(.047,.056,.076)*muret*smoothstep(.742,2.759,p.y)*(.413+.872*grain);
			ton*=mix(vec3(1.),vec3(.764,.691,.642),cour*smoothstep(2.237,4.72,p.y)*smoothstep(13.137,13.994,p.x));
			ton+=vec3(.197,.211,.242)*muret*(1.-smoothstep(5.234,5.651,p.x))*smoothstep(3.621,5.84,p.y);
			ton*=1.-.369*muret*smoothstep(9.229,13.906,p.x);
			ton*=1.-.472*step(6.571,p.z)*cour*(1.-toit);
		}
		if(sol>.001) {
			float lit=1.-smoothstep(.246,1.023,salissure);
			vec3 eau=vec3(.098,.141,.129)*(.791+.424*grain)*(.921+.117*lit);
			eau*=1.-.478*coin;
			vec3 midi=vec3(.151,.211,.125)+vec3(.689,.804,.673)*lumiere;
			float abri_cour=smoothstep(3.54,4.173,p.z);
			// Ombre de la galerie méridionale et du retour de mur à côté de la margelle.
			abri_cour=max(abri_cour,pan(p.x,-2.841,12.158,1.246)*smoothstep(-.339,-.102,p.z));
			midi*=1.-.892*abri_cour;
			midi*=1.-.632*smoothstep(10.937,12.328,p.x+.897*(p.z+4.328));
			midi*=vec3(.914,.961,.871);
			midi*=.741+.531*grain;
			midi+=vec3(.005,.013,.017)*abri_cour;
			midi*=1.-.413*smoothstep(.844,1.,erosion);
			midi*=1.-.154*pan(p.z,-6.544,-6.263,.113);
			midi*=.85+.291*salissure;
			vec3 pavage=pierre*mix(eau,midi,cour);
			pavage*=.501+.499*veine+.436*erosion;
			pavage*=1.-.16*venelle*pan(p.x,-2.16,2.15,.297);
			pavage*=1.-.451*joint;
			pavage*=1.-.11*pan(p.z,-7.812,-7.419,.121)*cour;
			pavage*=1.-.703*galerie;
			pavage*=1.-.902*max(jardin,1.-smoothstep(5.38,5.889,length(p.xz)))*cour;
			pavage*=1.-.57*pan(p.z,-8.2,-7.988,.323)*cour;
			pavage*=1.-.57*sous_arc;
			if(!est){
				float fenil=pan(p.z,-4.,2.,.547)*plein;
				pavage+=pierre*vec3(.112,.119,.099)*fenil*smoothstep(-2.,1.243,p.x);
				float gorge=pan(p.z,-4.,2.,.689)*pan(abs(p.x),1.584,2.026,.018);
				pavage+=vec3(.009,.017,.009)*gorge*(.431+.67*veine);
				pavage*=1.-.357*fenil*joint;
				pavage*=1.-.521*pan(p.z,8.081,9.931,.267)*pan(p.x,2.213,3.54,.192);
			}
			ton=mix(ton,pavage,sol);
		}
	} else if(touche==25.) {
		float verre=step(1.701,abs(p.x))*step(.071,p.y);
		float v=smoothstep(.257,.692,abs(dot(n,r)));
		ton+=vec3(.051,.069,.069)*v;
		ton+=vec3(.124,.163,.138)*poussiere(uv*.091)*v;
		ton*=.722+.48*grain;
		ton*=1.-.63*galerie*verre;
		ton*=1.-.754*partie_haute*smoothstep(4.151,4.229,p.y);
		ton+=vec3(.039,.037,.019)*partie_haute*pan(p.y,2.47,4.089,.082);
		ton*=mix(vec3(.375,.393,.354),vec3(.445,.504,.436),smoothstep(-.448,.121,n.x));
		ton*=1.-.616*cour*step(-8.14,p.z)*step(1.043,p.y);
		float eclair=cour*pan(p.x,-12.051,-11.542,.014)*(1.-smoothstep(3.267,4.691,p.z));
		float croisillon=smoothstep(.02,.054,abs(fract(p.z/.198)-.5));
		float miroir=smoothstep(.12,.86,poussiere(p.zy*.651));
		ton+=vec3(.337,.541,.515)*eclair*smoothstep(5.107,5.668,p.y)*croisillon*(.089+.856*miroir);
	} else if(touche==42. || touche==9.) {
		float metal=pow(max(.0,dot(n,normalize(vec3(-.483,.737,.465)))),3.);
		float dessus=pow(1.-abs(dot(n,r)),2.);
		ton+=vec3(.044,.045,.054)*metal+.032*dessus;
		ton+=vec3(.087,.102,.107)*smoothstep(.101,.221,pierre.r);
		ton*=1.-.241*venelle;
		ton+=vec3(.013,.015,.013)*rebord;
		ton+=vec3(.008,.012,.014)*embrasure;
		ton+=vec3(.031,.041,.018)*smoothstep(.04,.148,pierre.r);
		ton*=1.-.662*step(.01,cour)*smoothstep(1.,4.986,p.y);
		float fer_clair=pow(max(.0,dot(n,normalize(vec3(.116,.17,-.374)))),2.86)*rebord;
		ton+=vec3(.049,.058,.042)*fer_clair;
		float fonte=pow(max(.0,dot(n,normalize(vec3(.901,-.023,-.853)))),3.114);
		ton+=vec3(.037,.042,.049)*fonte*rebord;
		ton+=vec3(.009,.013,.012)*rebord;
		ton*=1.-.478*pan(p.z,3.412,10.879,.112)*pan(p.x,-2.621,-1.993,.027);
		ton*=1.-.141*partie_haute;
		float liseret=pow(max(.0,dot(n,normalize(vec3(.421,.14,-.793)))),5.24)*rebord;
		ton+=vec3(.121,.126,.094)*liseret;
		ton*=1.-.268*galerie;
	} else if(touche==5.) {
		vec2 peau=vec2(atan(p.z+4.862,p.x-10.842)*.496,p.y*.209);
		float fente=poussiere(peau*vec2(1.347,.67));
		float ecaille=poussiere(peau*vec2(4.614,.438)+vec2(.206*fente,.118*grain));
		ton*=.536+.485*ecaille+.561*fente+.245*veine;
		ton+=vec3(.084,.104,.029)*smoothstep(.426,.914,ecaille);
		ton*=1.-.739*contact;
		ton=ton*vec3(.511,.676,.698)+vec3(.041,.045,.009)*(.511+grain);
		ton*=.687+.492*ecaille+.163*veine;
		ton*=.831+.204*poussiere(peau*vec2(12.,.29)+fente*.06);
		ton*=1.-.38*smoothstep(10.77,11.316,p.x);
		ton*=1.-.61*(1.-smoothstep(.156,.296,p.y));
		ton*=1.-.438*smoothstep(10.631,11.087,p.x-.167*veine);
		ton=ton*vec3(.835,.876,.879)+vec3(.016,.03,.021)*smoothstep(.134,.406,p.y);
		ton+=vec3(.036,.054,.032)*smoothstep(.167,.814,p.y)*smoothstep(.34,.939,ecaille);
		float noeuds=poussiere(peau*vec2(4.37,.272)+.143*veine);
		float rigole=1.-smoothstep(.023,.16,abs(ecaille-.392));
		ton*=.761+.329*noeuds+.154*ecaille;
		ton*=1.-.271*rigole;
		ton+=vec3(.059,.046,.017)*smoothstep(.541,.764,ecaille);
		ton*=mix(vec3(1.),vec3(.434,.452,.237),smoothstep(.416,.824,jour)*.67);
		float contre_jour=smoothstep(10.785,10.96,p.x+.104*(fente-.51));
		ton*=mix(vec3(1.),vec3(.294,.425,.508),contre_jour);
		ton+=vec3(.123,.078,.044)*smoothstep(.063,.993,-n.x)*(1.-contre_jour)*smoothstep(.071,.327,p.y);
		ton*=mix(vec3(1.),vec3(.38,.539,.45),smoothstep(10.523,11.284,p.x-.187*noeuds));
	} else if(touche==24. && est && jardin>.0) {
		ton*=vec3(.398,.534,.517)*(.742+.396*veine);
		ton*=1.-.727*(1.-smoothstep(.63,1.101,racine));
	} else if(touche==46.) {
		float trouee=jour*smoothstep(3.721,7.921,p.y+.26*veine);
		float gauche=1.-smoothstep(9.977,13.13,p.x);
		float contre=pow(max(.0,dot(r,normalize(vec3(-.46,-.821,.63)))),7.17);
		float hauteur=smoothstep(2.63,7.674,p.y);
		ton=pierre*(vec3(.074,.106,.061)+vec3(.891,.936,.974)*jour*(.846+.238*e));
		ton*=.379+.696*gauche;
		ton*=1.-.746*(1.-gauche)*(1.-hauteur);
		ton+=pierre*(.047+.313*hauteur)*gauche*(.247+.923*trouee);
		ton+=vec3(.127,.173,.041)*contre*jour;
		ton+=vec3(.281,.216,.038)*smoothstep(.8,1.042,e)*trouee;
		ton*=.459+.614*grain+.406*erosion;
		ton+=vec3(.112,.165,.117)*jour*gauche*smoothstep(.611,.89,erosion);
		float nervure=1.-smoothstep(.017,.062,abs(UV.y-.5));
		float pointe=smoothstep(.51,1.033,UV.x);
		ton*=.852+grain*.154+.093*veine+.135*nervure;
		ton+=vec3(.247,.246,.149)*trouee*smoothstep(.187,.63,gauche)*pointe;
		float ramille=.5+.5*dot(n,normalize(vec3(-.486,.353,.988)));
		ton*=.622+.661*ramille;
		float etage=poussiere(p.xz*.08+p.y*.214);
		float contrejour=smoothstep(.266,.769,etage+.206*(grain-.561));
		float exposition=clamp(.19*jour+.584*gauche+.274*hauteur-.156,.0,1.);
		ton*=.296+.483*exposition+.626*contrejour;
		ton+=pierre*vec3(.831,.839,.309)*trouee*gauche*(.384+.924*exposition)*contrejour;
		ton+=vec3(.019,.004,.012)*(.742-.632*contrejour);
	}
	if(est) {
		// De l'arche jusqu'au puits, l'enduit se refroidit sous les deux coursives.
		float cote=pan(p.z,-32.344,-20.913,.783);
		float ouest=pan(p.x,-10.492,-9.984,.199);
		float front=pan(p.y,1.128,4.663,.614);
		ton*=1.-.221*cote*front;
		if(touche==9. || touche==42.) {
			float poli=pow(max(.0,dot(n,normalize(vec3(.544,.663,.517)))),1.74);
			ton*=1.-.617*ouest*cote;
			ton+=vec3(.156,.173,.147)*poli*ouest*cote*front;
			float diamants=pan(p.z,-26.847,-24.122,.048)*pan(p.y,2.184,3.862,.024);
			float bord=pow(1.-clamp(abs(dot(n,r)),.0,1.),2.);
			ton*=1.-.53*diamants*ouest*(.49+.51*bord);
			// Le plat forgé capte la lumière sur le chant, sa face reste brunie.
			float face=abs(n.x);
			float angle=pow(abs(dot(n,normalize(vec3(.129,.793,.601)))),1.49);
			float oppose=pan(p.z,-20.873,-19.02,.08)*pan(p.y,2.079,3.519,.057);
			ton*=1.-.895*diamants*ouest;
			ton+=vec3(.407,.386,.324)*(1.-face*.972)*(.58+.42*angle)*(.146+.854*smoothstep(.096,.72,-r.y))*diamants*ouest;
			ton+=vec3(.093,.113,.108)*oppose*(.48+.52*angle);
			ton+=vec3(.059,.066,.059)*oppose*pan(p.y,2.97,3.094,.021);
		}
		if(touche==25.)ton+=vec3(.029,.037,.03)*ouest*front*cote;
		if(touche==4. || touche==20.){
			float bandeau=pan(p.y,4.841,5.022,.026)*ouest*pan(p.z,-27.41,-22.444,.091);
			ton*=mix(vec3(1.),vec3(.671,.804,.763),bandeau);
			ton+=vec3(.063,.074,.061)*bandeau*smoothstep(.329,.612,pierre.r)*(.84+n.y*.54);
			float courante=pan(p.z,-22.236,-17.413,.639)*pan(abs(x),1.987,2.349,.148);
			ton+=vec3(.042,.044,.031)*courante*smoothstep(1.017,3.422,p.y)*smoothstep(.336,.612,pierre.r);
		}
		if(touche==25. && ouest>.0 && p.z>-26.81 && p.z< -24.137) {
			// Les trois fers portent leur ombre sur le verre, en retrait de 57 mm.
			float a=p.z< -26.018? -26.499:(p.z< -24.994? -25.536: -24.452);
			vec2 uv_baie=vec2(p.z-a,p.y-2.208);
			float vitre=pan(uv_baie.y,.0,1.91,.013)*pan(uv_baie.x,-.275,.275,.008);
			float reflet_oblique=1.-smoothstep(.0,.137,abs(uv_baie.x+.141*uv_baie.y-.177+r.z*.091));
			vec2 q=uv_baie-vec2(.014,-.034);
			float montant=abs(q.x-.13475*round(q.x/.13475));
			float traverse=abs(mod(q.y-.101+.175,.3495)-.175);
			float losange=abs(abs(q.x)+.363*abs(q.y-.7995)-.253);
			float ombre=1.-smoothstep(.004,.016,min(montant,min(traverse,losange)));
			float pente=smoothstep(.0,.19,.236-abs(q.x))*smoothstep(.17,1.167,q.y);
			float repli=smoothstep(1.379,1.737,q.y-.249*q.x);
			vec3 vitre_jour=vec3(.149,.161,.127)*(.568+.522*pente+.184*reflet_oblique+.281*grain);
			vitre_jour*=1.-.413*ombre;
			vitre_jour*=1.-.546*repli;
			ton=mix(ton,vitre_jour,vitre*.883);
		}
		if(touche==25.) ton*=1.-.548*ouest*cote*smoothstep(3.82,4.081,p.y);
		float auvent=pan(p.z,-32.491,-27.597,.097)*ouest*smoothstep(4.821,6.627,p.y);
		ton*=mix(vec3(1.),vec3(.61,.47,.387),auvent);
		if(touche==20. || touche==4.) {
			float estacade=pan(p.x,-11.944,-11.51,.261)*pan(p.z,-1.339,7.61,.14);
			ton*=1.-.294*estacade;
			ton*=1.-.36*pan(p.z,-32.81,-25.531,.182)*pan(p.x,-10.672,-9.831,.151)*smoothstep(4.638,5.291,p.y);
			ton+=pierre*vec3(.137,.134,.116)*smoothstep(5.58,8.231,p.y)*pan(p.z,-8.332,-7.884,.221);
			ton+=vec3(.169,.184,.198)*smoothstep(8.852,9.712,p.y)*pan(p.x,13.631,14.618,.081);
			ton+=pierre*vec3(.037,.041,.046)*smoothstep(1.362,2.426,p.y)*muret;
			ton*=1.-.842*cour*pan(p.z,-8.481,-7.792,.051)*(1.-smoothstep(.14,.46,pierre.r));
		}
	} else {
		float plage=pan(p.z,-4.,11.761,.715)*pan(p.x,-2.691,-1.98,.081);
		ton*=1.-.113*plage;
		// Réflexion du calcaire de la rue au-dessus de la rigole.
		if(touche==20. || touche==4.){
			float remontee=.218+.782*smoothstep(.419,1.226,p.y);
			ton+=pierre*vec3(.047,.048,.036)*plage*remontee*(.761+.329*grain);
			float embrun=pan(p.x,1.913,2.64,.073)*pan(p.z,3.686,12.432,.207);
			float corniche=smoothstep(1.434,3.979,p.y)*embrun;
			float parement_clair=smoothstep(.363,.381,pierre.r);
			ton+=vec3(.25,.201,.114)*corniche*parement_clair*(.412+.583*grain);
			ton+=vec3(.023,.026,.013)*embrun*pan(p.y,.641,1.652,.181)*parement_clair;
		}
		if(touche==42. || touche==9.) ton*=1.-.319*(1.-galerie);
		ton+=vec3(.017,.017,.024)*pan(p.z,-4.291,2.716,.569)*pan(p.x,-2.524,-2.044,.157)*pow(max(.0,n.x),3.)*step(1.39,p.y)*step(24.5,touche);
		if(touche==9. || touche==42.) ton+=vec3(.092,.113,.109)*pan(p.x,-2.496,-2.001,.05)*pan(p.z,-4.1,10.552,.141)*smoothstep(.172,.264,pierre.r);
	}
	if(!est && soir>.001) {
		float bouche=pan(p.z,5.361,14.315,1.78);
		float rai=smoothstep(-.055,.046,(1.705-.364*(p.z-6.341))-p.y);
		rai*=smoothstep(.0,.038,8.133-p.z)*smoothstep(-2.723,-2.202,p.x)*(1.-smoothstep(-1.847,-.332,p.x));
		rai*=smoothstep(.0,.142,p.y);
		vec3 cuivre=ton*vec3(.379,.236,.241);
		cuivre=mix(cuivre,ton*vec3(.091,.091,.119)+vec3(.00461,.00478,.0072),bouche);
		cuivre+=pierre*vec3(.171,.061,.084)*rai*bouche*(.628+.671*veine);
		float interieur=pan(p.x,2.27,5.953,.46)*bouche;
		float baie=pan(p.z,7.939,9.87,.383);
		float fuite=pan(p.z,6.046,8.448,.672)*pan(p.x,-2.16,-1.944,.086)*pan(p.y,.486,1.419,.066);
		cuivre+=vec3(.031,.012,.013)*fuite*rai*smoothstep(.318,.739,pierre.r);
		cuivre+=vec3(.047,.031,.011)*interieur*baie*pan(p.y,.0,1.286,.39)*smoothstep(3.441,3.912,p.x)*(.41+.98*veine);
		if(touche==42.)cuivre+=vec3(.251,.204,.156)*rai*smoothstep(.095,.167,pierre.r);
		if(touche==25.)cuivre+=vec3(.113,.041,.039)*rai;
		if(touche==2. || touche==25. || touche==9.){
			float retour=pow(max(.0,dot(n,normalize(vec3(-.734,.398,.333)))),1.94);
			cuivre+=pierre*vec3(.176,.173,.169)*retour*galerie;
			cuivre+=pierre*vec3(.044,.075,.069)*galerie;
		}
		if(touche==2.){
			cuivre*=vec3(.529,.621,.794);
			cuivre+=vec3(.012,.008,.003)*pan(p.y,1.219,1.238,.036)*baie;
			cuivre+=pierre*vec3(.136,.117,.127)*smoothstep(-.433,.118,n.x)*galerie;
			cuivre*=1.-.938*baie*pan(p.x,2.58,3.443,.135);
			cuivre*=.813+.481*grain;
			cuivre+=vec3(.003,.002,.001)*smoothstep(.57,.831,veine)*pan(p.y,1.183,1.211,.022)*baie;
		}
		float emeraude=galerie*pan(p.y,1.202,1.588,.066);
		if(touche==43. || touche==25.){
			float reflet=pow(max(.0,dot(n,normalize(vec3(-.386,.409,-.832)))),2.8);
			cuivre+=emeraude*vec3(.139,.145,.136)*reflet;
			cuivre+=emeraude*vec3(.035,.024,.031)*pow(max(.0,n.y),4.);
			float couchant=pow(max(.0,dot(n,normalize(vec3(.326,.211,-.872)))),9.54);
			cuivre+=emeraude*vec3(.091,.083,.061)*couchant;
			if(touche==43.){
				float rayon=pan(p.z-.792*(p.x-2.527),8.167,8.311,.018);
				cuivre*=.091+.759*rayon;
			} else {
				cuivre+=vec3(.0,.013,.002)*pan(p.z,9.491,9.59,.04)*galerie;
			}
		}
		cuivre*=1.-.647*pan(p.z,9.558,12.371,.759)*bouche;
		if(touche==20.||touche==4.){
			float rainure=1.-smoothstep(.177,.324,pierre.r);
			cuivre*=1.-.782*rainure;
			cuivre*=.889+.203*erosion;
			cuivre+=vec3(.148,.091,.081)*smoothstep(.346,.758,n.y)*fuite;
			cuivre+=vec3(.016,.004,.006)*smoothstep(.015,.114,pierre.r)*bouche*pan(p.z,6.26,9.42,.321)*(1.-galerie);
		}
		if(touche==25.)cuivre*=1.-.392*galerie;
		if(touche==2.)cuivre+=vec3(.021,.009,.006)*pan(p.y,1.17,1.217,.041)*smoothstep(.361,.971,n.x);
		float barriere=pan(p.x,-2.337,-1.823,.01)*pan(p.z,5.922,8.067,.151);
		if(touche==20.||touche==4.)cuivre*=1.-.241*barriere*(1.-smoothstep(.189,.717,pierre.r));
		cuivre+=vec3(.021,.009,.004)*barriere*pan(p.y,.418,.497,.269);
		if(touche==42.)cuivre+=vec3(.019,.024,.029)*pan(p.x,2.231,2.568,.061)*(.269+.661*max(.0,n.y));
		ton=mix(ton,cuivre,soir);
	} else ton=mix(ton,ton*vec3(.779,.357,.191)+vec3(.015,.006,.003),soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}

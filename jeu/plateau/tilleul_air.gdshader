shader_type spatial;
// La place s'ouvre en plein soleil entre deux rues hautes.
// Éclairage de la promenade par profondeur et distance aux massifs.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;

#include "res://plateau/atmosphere.gdshaderinc"

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 lieu=vec3(3038.,13.4,-3291.);
	vec3 p=oeil-lieu+d*r;
	vec3 vue=oeil-lieu;
	float air=1.-smoothstep(27.,67.,length(vue.xz));
	air*=fenetre(vue.y,-1.,8.,12.);
	float dalle=1.-smoothstep(.113,.238,p.y);
	float rue=fenetre(p.z,-20.,-7.91,1.76)+.75*fenetre(p.x,-21.86,-18.,2.34);
	float voile=grain(vec2(p.x-.411*p.z,p.y+.901*p.z)*.047);
	vec3 fin=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 grain1=textureLod(scene,SCREEN_UV,1.181).rgb;
	vec3 grain2=textureLod(scene,SCREEN_UV,2.426).rgb;
	vec3 large=textureLod(scene,SCREEN_UV,3.519).rgb;
	// À chaque extrémité de la transition, économiser l'autre éclairage.
	vec3 c=fin;
	if (soir<1.) {
		c=mix(fin,grain1,.13+.317*smoothstep(18.,51.,d));
		c=mix(c,grain2,.077*smoothstep(12.,60.,d));
		c+=vec3(.049,.046,.039)*max(large-.344,vec3(.0));
		float place=smoothstep(6.32,22.,d)*(1.-smoothstep(51.,81.,d));
		float soleil_rue=rue*dalle*place*smoothstep(13.,31.,d)*(1.-fenetre(p.z,-6.76,9.212,.76)*fenetre(p.x,-16.3,7.61,.91));
		c+=vec3(.251,.278,.209)*soleil_rue*(.844+.426*voile);
		float fond=smoothstep(12.,51.,d);
		float bas=fond*exp(-abs(p.y-.083)*1.48);
		float arbuste=1.-smoothstep(4.5,8.48,length(p.xz-vec2(-10.8,-1.65)));
		float buis=fenetre(p.y,.1,1.82,.38)*dalle;
		float est=fenetre(p.x,-6.,2.794,1.74)*fenetre(p.z,1.,7.53,1.771);
		float dais=(1.-smoothstep(.783,4.946,length(p.xz-vec2(-5.146,2.179))));
		c*=1.-.656*dais*dalle;
		c+=vec3(.024,.049,.043)*bas*(1.-arbuste);
		c+=vec3(.023,.037,.053)*fond*(.19+.57*(1.-smoothstep(.1,7.23,p.y)));
		c*=1.-.391*arbuste*dalle;
		c+=vec3(.029,.067,.002)*est*buis;
		c*=1.-.214*dalle*fenetre(p.x,-10.318,-6.132,.64)*fenetre(p.z,14.01,15.99,.23);
		// Friselis dans les ombres et éclaircie au soleil sous le tilleul.
		float couronne=(1.-smoothstep(6.421,8.515,length(p.xz-vec2(-10.8,-1.65))))*smoothstep(.18,5.,p.y);
		float cote=smoothstep(-12.611,-7.31,p.x+voile*.581);
		float lumiere=smoothstep(7.,11.25,p.y);
		c*=1.-.315*couronne*(1.-lumiere);
		c+=vec3(.047,.063,.029)*cote*couronne*lumiere*voile;
		// La brume de la vasque suit la colonnade d'eau quand on en fait le tour.
		float t=max(.0,dot(-vue.xz,r.xz)/max(.001,dot(r.xz,r.xz)));
		vec3 jet=vue+t*r;
		float distance_jet=length(jet.xz);
		float hauteur=fenetre(jet.y,3.621,6.617,.494)*smoothstep(t-2.,t+1.53,d);
		float portee=1.-smoothstep(4.5,14.,abs(d-t));
		float embruns=fenetre(distance_jet,1.377,2.743,.711)*fenetre(jet.y,1.763,2.61,.743);
		c+=vec3(.081,.238,.156)*embruns*portee*smoothstep(.316,.726,grain(jet.xy*.47+vec2(.31,TIME*.179)));
		float gerbe=exp(-distance_jet*distance_jet*6.37)*hauteur;
		float eclat=exp(-abs(jet.y-4.77)*.961)*hauteur*(1.-smoothstep(.03,1.1,distance_jet));
		c+=vec3(.215,.386,.327)*(gerbe+.56*eclat);
		float vasque=(1.-smoothstep(3.8,4.56,length(p.xz)))*smoothstep(.081,.352,p.y);
		c*=1.-.271*vasque;
		float tronc=1.-smoothstep(.533,1.27,length(p.xz-vec2(-10.8,-1.65)));
		c*=1.-.23*couronne*(1.-cote);
		c=mix(c,c*vec3(.94,1.174,.691),tronc);
		c*=1.-.157*fenetre(p.x,-16.31,-8.182,.31)*fenetre(p.z,-3.93,2.104,.219)*dalle;
		float lampion=fenetre(p.x,-2.111,.497,.253)*fenetre(p.z,-32.432,-25.5,1.11);
		c=mix(c,c*.961+vec3(.01,.011,.008),lampion);
		// Le lait de chaux du fond reçoit la réverbération du bassin.
		float logis=fenetre(p.x,-36.,-1.,2.)*fenetre(p.z,-38.,-20.,2.46)*smoothstep(.831,2.1,p.y);
		c=c*mix(vec3(1.),vec3(1.37,1.35,1.293),logis);
		float auvent=fenetre(p.z,11.331,24.86,1.7)*dalle;
		c+=vec3(.077,.086,.084)*auvent*max(vec3(.0),fin-.195);
		c=mix(c,c*.51+grain1*vec3(.407,.384,.417)+vec3(.007,.009,.012),.916*couronne);
		c*=1.-.37*couronne*(1.-cote);
		c=mix(c,c*vec3(.818,.798,.72),tronc*smoothstep(.0,.157,p.y));
		c*=mix(vec3(1.),vec3(.931,1.038,.78),fenetre(p.z,-3.,10.146,1.721)*fenetre(p.x,-21.,4.46,2.)*dalle);
		c+=vec3(.031,.054,.074)*auvent*max(vec3(.0),fin-.209);
		c+=vec3(.017,.034,.008)*smoothstep(.42,.85,voile)*dalle*arbuste;
		c*=1.-.314*fond*smoothstep(.72,2.,p.y)*(1.-smoothstep(6.7,14.,p.y))*(1.-couronne);
		c+=vec3(.009,.013,.017)*fond*smoothstep(2.42,3.98,p.y);
		float surface=fenetre(p.x,-18.874,9.242,1.3)*fenetre(p.z,11.413,22.017,1.52)*dalle;
		float usure=grain(vec2(p.x*.219+p.z*.117,p.z*.189));
		c*=1.-.142*surface*smoothstep(.472,.831,usure);
		float ciel=derriere(d);
		if(ciel>.0){
			float azimut=clamp(.454-.92*r.x+1.33*r.y,.0,1.);
			vec3 azur=mix(vec3(.862,1.173,1.234),vec3(.214,.334,.697),azimut*.761);
			azur+=vec3(.179,.171,.143)*(moutons(oeil,r)-.434);
			c=mix(c,azur,ciel);
		}
		// Le feuillage découpe des trouées dans l'ombre du tronc et des
		// branches. Le motif reste au sol, dans le repère du tilleul.
		vec2 racines=p.xz-vec2(-10.8,-1.65);
		vec2 frange=racines+vec2(.332,-.094)*max(.0,4.29-p.y);
		float feuillage=grain(frange*.00211+vec2(.051,.031));
		float feuilles=grain(frange*.0196+vec2(.000087*sin(TIME*.871),.0315));
		float ramure=grain(frange*.00638+vec2(.314,.827));
		float trouee=feuillage*.343+feuilles*.294+ramure*.363;
		float rayon_ombre=length(frange*vec2(.834,1.083))+.771*feuillage+1.311*ramure;
		float dessous=1.-smoothstep(4.591,6.574,rayon_ombre);
		float lumiere_herbe=1.-smoothstep(.162,.382,p.y);
		float midi=(1.-smoothstep(6.6,7.15,p.y))*smoothstep(-.171,.051,p.y);
		float plancher=fenetre(p.x,-20.3,1.564,1.1)*fenetre(p.z,-7.282,9.622,1.021);
		float ombrelle=dessous*plancher*lumiere_herbe;
		float flocon=smoothstep(.537,.746,trouee)*smoothstep(1.724,6.161,rayon_ombre);
		vec3 vert_froid=vec3(.024,.061,.021)+c*vec3(.223,.319,.278);
		vert_froid+=vec3(.223,.292,.067)*flocon*(.607+feuilles);
		c=mix(c,vert_froid,ombrelle*.913);
		float bord_ombre=1.-smoothstep(.15,1.139,abs(rayon_ombre-5.76));
		c+=vec3(.061,.098,.021)*bord_ombre*lumiere_herbe*smoothstep(.52,.799,feuilles);
		float ecorce=(1.-smoothstep(.717,1.552,length(racines-vec2(.181,-.041)*p.y)))*midi;
		float veine=grain(vec2(p.x*.0543+p.z*.0213,p.y*.0041));
		c=mix(c,c*vec3(.301,.634,.524)+vec3(.029,.041,.016)*(.54+veine),ecorce*.821);
		float eclaircie=smoothstep(.479,.693,veine)*smoothstep(.26,1.513,p.y);
		c+=vec3(.091,.091,.028)*ecorce*eclaircie*feuillage;
		// Rabattre le voile blanc près des baies. Seul l'avant de l'auberge
		// reçoit le reflet de la pelouse, pas le porche latéral dans la ruelle.
		float ecran=smoothstep(1.241,4.61,p.y);
		float arriere=fenetre(p.z,-64.,-19.,2.23)*fenetre(p.x,-43.,14.,2.)*ecran;
		float sommet_rue=fenetre(p.y,7.39,19.36,1.141);
		float voute=fenetre(p.x,-1.311,13.,.213)*fenetre(p.z,-25.843,-22.33,.41)*ecran;
		float loge=fenetre(p.x,-4.,11.232,1.37)*fenetre(p.z,-56.,-42.,2.413);
		float echelons=fenetre(p.x,-42.,-23.,1.21)*fenetre(p.z,-15.,-1.6,1.76);
		c=mix(c,max(c*1.081-vec3(.048,.044,.052),vec3(.012)),arriere*.881);
		c=mix(c,c*vec3(.77,.862,.805)+vec3(.016,.017,.023),voute*(1.-sommet_rue)*.637);
		c=mix(c,c*.74+vec3(.019,.017,.027),loge*(1.-sommet_rue)*.871);
		c*=1.-.137*echelons*ecran;
		c*=1.-.247*vasque*(1.-smoothstep(-2.741,1.26,p.x));
		c+=vec3(.074,.067,.039)*vasque*smoothstep(.43,3.94,p.x)*feuillage;
		float jour_rue=fenetre(p.z,-22.,-7.92,1.47)*fenetre(p.x,-33.5,11.,1.638)*dalle;
		c+=vec3(.093,.126,.159)*jour_rue;
		float nappe=fenetre(p.x,-18.62,-5.7,.119)*fenetre(p.z,11.902,16.531,.079);
		c=mix(c,c*vec3(1.13,.888,.941),nappe*smoothstep(.721,.941,p.y)*.761);
		float feuilles_hautes=couronne*smoothstep(4.761,7.143,p.y);
		c=mix(c,c*vec3(.601,.608,.717)+vec3(.011,.013,.012),feuilles_hautes*.939);
		c+=vec3(.012,.029,.035)*ombrelle*(.754+.253*ramure);
		c+=vec3(.043,.047,.034)*vasque*(.614+.466*feuilles);
		c+=vec3(.453,.607,.596)*gerbe*eclat;
		float pied_jet=fenetre(p.y,.181,1.176,.176)*fenetre(length(p.xz),3.593,4.244,.143);
		c+=vec3(.082,.069,.043)*pied_jet*smoothstep(-1.131,2.1,p.x);
		c+=vec3(.073,.051,.069)*voute*sommet_rue;
		c+=vec3(.069,.034,.057)*voute*(1.-sommet_rue);
		c+=vec3(.031,.062,.015)*echelons*ecran;
		float dos=nappe*fenetre(p.y,.641,1.226,.143);
		c=mix(c,c*vec3(.731,1.034,1.08)+vec3(.036,.054,.021),dos*.587);
		c+=vec3(.009,.021,.036)*surface;
		float dallage=fenetre(p.x,-21.,9.,.211)*fenetre(p.z,11.06,22.07,.371);
		c*=1.-.487*dallage*dalle*smoothstep(.367,.711,1.-fin.g-.77*fin.r);
		// Des branches principales aux petites feuilles. Toutes les taches
		// sont projetées dans le plan du sol, sur les fleurs et sur l'herbe.
		vec2 p_f=frange*vec2(.877,1.936)+vec2(.0067*sin(TIME*1.21),.06);
		float ombre_portee=grain(p_f*.008)+.17*grain(p_f*.034);
		float semence=grain(p_f*.021+vec2(.123,.613));
		float clairiere=smoothstep(.601,.756,.774*ombre_portee+.226*semence);
		float bordure=smoothstep(1.71,4.418,rayon_ombre);
		float lueur=ombrelle*(.116+.845*bordure)*clairiere;
		c*=1.-.177*ombrelle*smoothstep(.373,.678,ombre_portee);
		c+=vec3(.113,.184,.068)*lueur*(.787+.616*feuilles);
		c*=1.-.251*ecorce*(1.-smoothstep(.0,1.739,p.y));
		c+=vec3(.031,.028,.012)*ecorce*pow(veine,3.);
		// Le fond de la rue doit garder le dessin des carrés de chaux.
		c*=1.-.154*arriere*smoothstep(5.242,10.118,p.y)*smoothstep(.13,.74,fin.g-fin.r+.381);
		c*=1.-.226*echelons*smoothstep(7.938,8.52,p.y);
		c=mix(c,c*vec3(1.,.844,.941),echelons*fenetre(p.y,7.99,13.,.213)*.456);
		float vitrine=fenetre(p.y,.1,3.763,.41)*echelons;
		c=mix(c,c*vec3(1.001,1.034,.866)+vec3(.061,.108,.031),vitrine*smoothstep(.087,.386,fin.r-fin.b)*.887);
		float foyer=fenetre(p.x,-2.16,12.,1.126)*fenetre(p.z,-55.,-42.,.167);
		c=mix(c,c*vec3(.319,.446,.519)+vec3(.011,.026,.067),foyer*fenetre(p.y,8.821,9.875,.3)*.831);
		// Rive de la fontaine au soleil, contrefort à l'ombre.
		float gauche=1.-smoothstep(-2.844,1.343,p.x);
		c*=1.-.337*gauche*pied_jet;
		c+=vec3(.086,.098,.091)*(1.-gauche)*pied_jet;
	}
	vec3 finjour=fin;
	if (soir>0.) {
		// Le soir, la lumière des fenêtres tombe en travers de la rue.
		// La face du muret et son retour suivent la pente de la haie réelle.
		float z_rive = p.z + .21172*(2.514-clamp(p.x,-4.33,2.514));
		float pres=fenetre(p.x,-8.17,4.49,4.84)*fenetre(p.z,5.72,22.17,4.45);
		float couchant=smoothstep(1.795,4.22,p.x+.107*(p.z-13.));
		float pres_sol=pres*dalle;
		float haie=fenetre(p.x,-2.496,2.346,.474)*fenetre(p.z,7.63,11.132,.172);
		float feuille=haie*smoothstep(.205,.416,p.y);
		// Suivre la coupe du chanfrein au lieu d'éclairer un rectangle.
		float bord=2.651+.2817*clamp(9.845-p.z,.0,2.169)+1.299*clamp(7.676-p.z,.0,1.331)
			-.1128*clamp(p.z-9.845,.0,.736)-1.204*clamp(p.z-10.581,.0,.465);
		float cote_pave=smoothstep(-.102,.139,p.x-bord);
		float pave=cote_pave*fenetre(p.x,1.78,4.76,.297)*fenetre(p.z,6.11,10.996,.241)*dalle;
		float pelouse=(1.-cote_pave)*fenetre(p.x,-4.991,5.13,.217)*
			fenetre(p.z,5.101,11.02+.213*(min(p.x,2.008)-2.008),.143);
		float rive=fenetre(z_rive,16.137,17.432,.193)*fenetre(p.x,-4.29,2.637,.069);
		finjour=mix(fin,grain1,.458+.146*feuille);
		finjour=mix(finjour,grain2,.188);
		finjour=mix(finjour,large,.054);
		finjour*=mix(vec3(1.),vec3(.852,.854,.868),pres);
		finjour*=1.-.231*feuille;
		finjour*=mix(vec3(1.),vec3(.889,.727,.744),pres*(1.-dalle));
		finjour+=vec3(.005,.007,.004)*feuille;
		finjour+=vec3(.016,.011,.006)*pave*(.25+.971*voile);
		// Les quatre emprises suivent les rayons de BUIS[8:12] dans
		// gazon_tilleul.py. La lumière rasante du gazon ne doit jamais
		// traverser les branches basses, même à hauteur de brin.
		float pied_buis=min(
			min(length(p.xz-vec2(1.543,9.807))-.461,length(p.xz-vec2(2.003,9.182))-.248),
			min(length(p.xz-vec2(.098,9.848))-.316,length(p.xz-vec2(-.679,9.622))-.193));
		float sous_feuilles=haie*(1.-smoothstep(.049,.237,pied_buis))*(1.-smoothstep(.205,.35,p.y));
		float interne=(1.-smoothstep(-.037,.376,pied_buis))*haie*dalle;
		pelouse*=1.-sous_feuilles;
		finjour+=vec3(.013,.010,.007)*pres_sol;
		float semis=smoothstep(.074,.086,p.y)*pelouse*(1.-smoothstep(.137,.209,p.y));
		finjour+=vec3(.008,.003,.002)*pres_sol*couchant;
		finjour+=vec3(.041,.060,.012)*semis*(.59+.741*voile);
		finjour+=vec3(.05,.041,.013)*pave*smoothstep(.083,.126,p.y);
		finjour+=vec3(.004,.008,.001)*semis*(.487+.61*voile);
		finjour*=mix(vec3(1.),vec3(1.038,1.233,1.179),semis);
		finjour*=1.-.284*pres_sol*(1.-semis)*(1.-rive)*smoothstep(14.4,16.4,z_rive);
		finjour*=1.-.517*pres_sol*couchant*fenetre(p.z,10.474,18.733,.543);
		finjour+=vec3(.01,.009,.005)*rive*pres_sol*(.457+.539*voile);
		finjour*=1.-.536*pres*smoothstep(17.052,18.271,z_rive)*(1.-smoothstep(19.356,22.214,z_rive));
		finjour*=1.-.596*interne;
		finjour=mix(finjour,vec3(.148,.198,.039)*(voile*.416+.823),semis*.024);
		finjour+=.111*max(large-.263,vec3(.0));
		// Les claveaux du jardin ont leur propre lit à 141 mm. Sur la vue
		// plongeante sa teinte se perdait dans la réponse du gazon voisin.
		float pierre=fenetre(p.y,.137,.145,.004);
		float bord_vertical=(1.-smoothstep(.096,.153,abs(p.x-bord)))*fenetre(p.z,7.665,10.581,.069);
		float bord_horizontal=1.-smoothstep(.092,.149,abs(p.z-11.02-.213*(min(p.x,2.008)-2.008)));
		float pierre_soir=pierre*pres*max(bord_vertical,bord_horizontal);
		float ocre=grain(p.xz*.0111+vec2(.416,.136));
		vec3 tuile=vec3(.244,.164,.03)*(.611+.377*ocre)+fin*.467;
		tuile*=.839+.167*smoothstep(.18,.47,fin.r);
		finjour=mix(finjour,tuile,pierre_soir*.782);
		finjour=mix(finjour,finjour*vec3(.827,.811,.835),semis*(1.-pierre_soir)*.777);
		finjour=mix(finjour,finjour*.797+vec3(.012,.017,.007),feuille*.317);
		finjour=mix(finjour,finjour*vec3(1.061,1.076,.841),pave*.573);
		// Les extrémités des brins restent claires à contre-jour. Les
		// graminées de la rive répondent aux mêmes trous dans la frondaison.
		float brin=fenetre(p.y,.093,.234,.013)*pelouse*(1.-pierre_soir);
		vec2 stries=vec2(p.x*1.126-p.y*.286+p.z*.144,p.z*.416);
		float reflet_brins=grain(stries*.091);
		float raie=grain(stries*.0371);
		float reflet_haut=smoothstep(.112,.177,p.y)*brin;
		finjour+=vec3(.052,.061,.029)*reflet_haut*(1.-interne)*(.103+1.348*reflet_brins);
		finjour+=vec3(.053,.044,.026)*brin*(1.-interne)*(.27+.915*raie);
		float semelle=fenetre(p.y,.125,.129,.0013)*pres*max(bord_vertical,bord_horizontal);
		finjour*=1.-.397*semelle;
		finjour*=1.-.088*pierre_soir*(.47+raie);
		// Le joint suit la coupe de chaque pierre du chanfrein. Sur la
		// descente, le tronçon de 2,254 m compte quatre dalles de grès.
		float vers_angle=clamp((9.845-p.z)/2.169,.0,1.);
		float joints_rive=4.*vers_angle;
		if (p.z>9.845) joints_rive=(p.z-9.845)/.736;
		if (p.z>10.581) joints_rive=(p.z-10.581)/.465;
		float pas_pierre=abs(fract(joints_rive+.5)-.5);
		float trait=(1.-smoothstep(.007,.036,pas_pierre))*bord_vertical;
		float section=grain(vec2(floor(joints_rive)*.0317,.4821));
		float veine_sol=grain(p.xz*.147);
		vec3 rehaut=vec3(.039,.032,.024)*(.279+.516*section+.538*veine_sol);
		finjour+=rehaut*pierre_soir;
		finjour*=1.-.497*trait*pierre_soir;
		// Conserver la nervure propre à chaque feuille dans la pénombre.
		vec3 litiere=(.376*fin+.107*grain1)*vec3(.923,.954,.634)
			+vec3(.014,.019,.006)*(.291+.857*raie);
		finjour=mix(finjour,litiere,sous_feuilles);
	}
	ALBEDO=mix(c,finjour,soir);
	ALPHA=air;
}

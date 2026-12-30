// Air des ruelles. Le reflet sur les baies est calculé dans leur tableau,
// derrière le fer et devant les objets de la pièce, sous tous les angles.
vec3 jour_de_verre(vec3 ton,vec3 r,vec3 oeil,float d,vec3 ciel) {
	if (oeil.x>=2.401 || r.x<.012 || soir>=.989) return ton;
	float entree=(2.471-oeil.x)/r.x;
	if(d<=entree+.006) return ton;
	vec3 q=oeil+entree*r;
	float lobe=abs(fract((q.z-8.42)/1.07+.5)-.5)*1.07;
	float arc=2.648+.474*sqrt(max(.0,1.-pow(lobe/.409,2.)));
	float vitre=fenetre(q.z,6.874,9.899,.019)*fenetre(q.y,1.214,arc,.009)*(1.-smoothstep(.392,.409,lobe));
	float reflechi=.196+.662*pow(1.-r.x,.56);
	float patine=grain(.041*q.zy+vec2(.079*r.x,.06*r.z));
	float devers=smoothstep(.86,2.361,q.y)*.537+.463;
	vec3 verre=vec3(.127,.153,.127)+vec3(.191,.226,.237)*devers*(.631+.724*patine);
	verre+=ciel*pow(1.-r.x,3.)*.194;
	return mix(ton,verre,vitre*reflechi*(1.-soir));
}

vec3 cour_et_rue(vec3 base,vec3 oeil,vec3 r,vec3 p,float d,float ciel,float est,vec2 st) {
	vec3 origine=mix(vec3(2717.,-.322,3344.),vec3(3179.,.348,2803.),est);
	vec3 q=oeil-origine;
	vec3 t=p-origine;
	float cour=est*smoothstep(-10.21,-6.27,q.z);
	float plein=1.-cour;
	float lointain=smoothstep(5.83,33.2,d);
	vec3 teinte=textureLod(scene,st,1.414).rgb;
	vec3 lueur=textureLod(scene,st,2.744).rgb;
	vec3 ton=mix(base,teinte,.164+.291*lointain+.142*soir);
	ton=mix(ton,lueur,.029+.073*lointain);
	vec3 matin=mix(vec3(.779,.987,1.022),vec3(.603,1.318,1.369),est);
	if(est>.0 && plein>.0 && ciel>.0) {
		// Brume bleutée dans l'axe des deux sorties, plus chaude vers les créneaux.
		float cirrus=moutons(oeil,normalize(vec3(r.x-.147,1.732*r.y,r.z)));
		float regard=smoothstep(.25,.78,-r.x)*smoothstep(.06,.68,-r.z);
		vec3 nappe=mix(vec3(.486,.936,1.107),vec3(.842,.978,1.043),regard);
		nappe+=vec3(.172,.107,.081)*smoothstep(.133,.844,cirrus);
		matin=mix(matin,nappe,plein*est);
	}
	if(cour>.0) {
		float nuages=moutons(oeil,r);
		float etage=smoothstep(.432,.894,r.y+nuages*.16);
		float strie=moutons(oeil,normalize(vec3(r.x+.074,r.y*2.83,r.z)));
		float voile=grain(r.xy*vec2(.591,2.311)+.013*nuages);
		float bris=grain(r.xy*vec2(1.43,5.171)+.159*voile);
		vec3 azur=mix(vec3(.367,.789,.868),vec3(.064,.168,.492),etage);
		azur*=.553+.248*nuages+.144*voile;
		azur*=vec3(.936,1.192,1.196);
		azur+=vec3(.146,.222,.298)*smoothstep(.391,.754,nuages);
		azur+=vec3(.151,.171,.172)*smoothstep(.366,.85,.311*voile+.144*bris+.545*strie);
		azur+=.031*pow(1.-abs(voile-.5),12.);
		azur+=vec3(.308,.373,.214)*(1.-smoothstep(.1,.627,r.y));
		float renvoi=smoothstep(.347,.918,-r.x)*smoothstep(.286,.62,r.y);
		azur=mix(azur,vec3(.849,1.228,1.246),renvoi*.662);
		matin=mix(matin,azur,cour);
		float bassin=1.-smoothstep(5.453,5.51,length(t.xz));
		bassin*=fenetre(t.y,-.034,.732,.047)*fenetre(length(t.xz),4.728,5.49,.044);
		float reflet=grain(t.xz*.147);
		float dessus=smoothstep(.681,.704,t.y);
		float v=dot(ton,vec3(.245,.665,.09));
		vec3 bord=vec3(.149,.204,.123)*(.219+1.296*v+.245*reflet);
		float joint=abs(t.y-.351);
		bord*=.512+.488*smoothstep(.0,.019,joint);
		bord+=vec3(.417,.478,.314)*dessus*(.331+.843*v);
		// Deux rangs décalés de claveaux, en pierre plus claire sur la tranche.
		if(bassin>.001){
			// puits_clair place les 58 secteurs par (sin(a), cos(a)).
			float azimut=atan(t.x,t.z)*(58./6.28318530718)-.48*step(.351,t.y);
			float ligne=abs(fract(azimut+.5)-.5);
			float pierre=grain(vec2(floor(azimut+.5),57.4+step(.351,t.y)));
			float coupe=smoothstep(.006,.026,ligne);
			bord*=.671+.576*pierre;
			bord*=.162+.838*coupe;
			bord+=vec3(.059,.066,.049)*smoothstep(.0,.026,ligne)*(1.-smoothstep(.016,.039,ligne));
		}
		float bord_proche=1.-smoothstep(12.,17.,d);
		ton=mix(ton,bord,cour*bassin*.951*bord_proche);
	}
	if(est<.5)ton=jour_de_verre(ton,r,q,d,matin);
	float vitre=smoothstep(1.48,5.971,t.y)*smoothstep(1.721,16.527,d);
	float brume=lointain*(.037+.121*vitre);
	float arc=est*(1.-smoothstep(-2.,-.881,t.x))*smoothstep(-17.291,-9.376,t.z)*plein;
	float nord=smoothstep(13.71,26.99,d)*plein;
	float eclaircie=pow(max(.0,dot(r,normalize(vec3(.103,.313,-1.)))),8.);
	float haut=smoothstep(1.671,6.771,t.y+.013*d);
	float ogive=est*fenetre(q.z,-36.,-16.,3.3)*smoothstep(.065,.542,r.z);
	haut*=1.-.271*ogive;
	haut*=1.-.873*cour*fenetre(oeil.y,1.,2.55,.47)*fenetre(t.y,-.89,3.54,.864);
	haut=max(haut,smoothstep(.441,.766,r.y)*.45);
	brume+=plein*(.019+.051*eclaircie)*vitre;
	brume+=.104*nord*haut+.106*arc*haut;
	brume+=.179*plein*est*smoothstep(25.871,43.617,d)*smoothstep(-1.013,1.522,t.y);
	float rue_nord=plein*est*smoothstep(.429,.976,-r.z)*smoothstep(7.942,17.92,d);
	brume+=.135*rue_nord*smoothstep(.677,5.794,t.y);
	brume+=.018*lointain;
	brume+=.008*smoothstep(1.,9.,d);
	vec3 air=mix(vec3(.216,.331,.311),matin,haut*(.81+.19*eclaircie));
	air=mix(air,vec3(.178,.376,.347),rue_nord*(1.-smoothstep(3.999,8.885,t.y))*.872);
	brume*=1.-.851*ogive*smoothstep(-12.712,-6.531,t.z);
	brume*=1.-.573*ogive*(1.-smoothstep(5.441,6.11,t.y));
	brume*=1.-.753*cour*(1.-smoothstep(2.413,4.17,t.y));
	ton=mix(ton,air,(1.-soir)*clamp(brume,.0,.975));
	ton+=vec3(.411,.392,.358)*arc*smoothstep(7.067,10.414,t.y)*(1.-soir);
	ton+=vec3(.006,.008,.003)*est*plein*fenetre(t.x,-10.61,-9.843,.163)*fenetre(t.z,-28.746,-23.746,.731)*smoothstep(1.77,3.294,t.y);
	float proche=1.-smoothstep(1.612,2.261,d);
	float loggia=(1.-est)*proche*fenetre(q.z,-4.,2.,.521);
	ton=mix(ton,teinte,loggia*.374);
	ton=mix(ton,lueur,loggia*.093);
	ton*=1.-.065*est*plein*smoothstep(.651,.927,-t.x-6.123)*(1.-smoothstep(.412,.791,r.y));
	ton+=vec3(.042,.037,.023)*pow(max(.0,dot(r,normalize(vec3(-.25,.737,-.594)))),5.31)*smoothstep(4.4,8.981,t.y)*plein*(1.-soir);
	ton+=vec3(.037,.045,.041)*smoothstep(.098,.768,lueur.g)*(1.-soir);
	ton+=vec3(.002,.003,.004)*soir;
	if (soir<.999) {
		float e=plein*ogive*fenetre(t.z,-23.57,-21.481,.443)*smoothstep(3.21,6.511,t.y);
		float contre=pow(max(.0,dot(r,normalize(vec3(-.337,.661,.637)))),5.774);
		ton+=vec3(.085,.062,.032)*contre*e*(1.-soir);
		ton*=mix(vec3(1.),vec3(.951,.948,.954),plein*est*.472);
		ton*=mix(vec3(1.),vec3(1.06,1.,.928),cour*.788);
	}
	float clairiere=smoothstep(2.121,6.879,t.y)*cour*fenetre(t.x,2.03,13.291,.5);
	ton+=vec3(.011,.015,.013)*clairiere*fenetre(t.z,-8.812,-7.956,.381);
	float logis=(1.-est)*fenetre(t.z,-4.826,4.169,.429);
	ton=mix(ton,lueur,.434*logis*(1.-soir)*proche);
	ton*=1.-.231*logis*proche;
	ton*=1.-.222*clairiere*fenetre(t.x,5.24,8.981,.17)*fenetre(t.y,1.96,7.44,.37);
	ton*=1.-.472*cour*fenetre(t.z,-8.512,1.026,.118)*smoothstep(13.316,13.835,t.x)*(1.-smoothstep(8.621,8.977,t.y));
	ton+=vec3(.169,.136,.11)*smoothstep(3.427,4.968,t.y)*exp(-abs(t.x-2.57)*1.844)*(1.-est)*plein*(1.-soir)*smoothstep(2.396,4.522,d);
	ton*=1.-.394*ogive*smoothstep(3.618,4.835,d)*(1.-smoothstep(.032,.311,r.y));
	float ouverture=ogive*smoothstep(20.31,26.895,d)*smoothstep(4.21,6.835,t.y);
	ton+=vec3(.144,.129,.124)*ouverture*fenetre(t.z,-12.348,-7.672,.46);
	vec3 soir_table=ton+vec3(.004,.002,.001)*fenetre(t.z,8.269,10.631,.058)*fenetre(t.y,1.088,1.563,.051);
	ton=mix(ton,soir_table,soir*(1.-est));
	float mur_haut=fenetre(t.z,-41.383,-25.23,1.)*fenetre(t.x,-10.511,-9.984,.173);
	ton*=mix(vec3(1.),vec3(.996,1.128,.927),mur_haut*(1.-smoothstep(4.539,5.044,t.y)));
	float creneau=cour*smoothstep(8.911,9.369,t.y)*smoothstep(13.458,13.814,t.x);
	ton*=1.-.336*creneau;
	float acrotere=cour*fenetre(t.x,-12.734,-11.574,.168)*fenetre(t.z,-.683,6.835,.128)*smoothstep(7.278,8.118,t.y);
	ton*=1.-.331*acrotere;
	float parapet=cour*fenetre(t.x,5.255,13.933,.039)*fenetre(t.z,-8.416,-7.77,.061)*smoothstep(8.017,8.873,t.y);
	ton+=vec3(.247,.253,.227)*parapet*(1.-soir);
	ton=mix(ton,teinte,proche*logis*.149);
	float altitude=smoothstep(8.771,11.67,t.y+.02*d);
	float horizon=plein*smoothstep(21.33,36.431,d)*smoothstep(.086,.346,r.y)*altitude;
	horizon*=1.-.851*est*plein*fenetre(t.x,-10.851,-5.072,.081)*fenetre(t.z,-41.24,-8.067,.31);
	ton=mix(ton,matin,horizon*.893*(1.-soir));
	if(ciel>.0)ton=mix(ton,mix(matin,verriere(oeil,r,base),soir),ciel);
	return ton;
}

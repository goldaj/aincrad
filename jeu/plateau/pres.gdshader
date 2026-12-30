shader_type spatial;
// La prairie occidentale au soleil haut et le champ dans la lumière rasante.
// Les ombres des nuages et le vent traversent les prés à l'échelle du monde.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"
#include "res://plateau/epis.gdshaderinc"

const vec2 luzerne=vec2(-203.6,1689.);
const vec2 cereales=vec2(-127.61,1836.13);
const vec3 foyer=vec3(-.13115,.22827,.96472);

float cannelures(vec2 s,float t) {
	vec2 v=s*vec2(.078,.336)+vec2(.037,-.052)*t;
	float a=grain(v*.458);
	float b=grain(v*1.117-.093*a);
	float c=grain(v*1.886+vec2(.121*b,.028));
	return clamp(.5+(a-.5)*.81+(b-.5)*.563+(c-.5)*.317,.0,1.);
}

vec3 midi(vec3 base,vec3 flou,vec3 large,vec3 p,float d) {
	vec3 ton=mix(base,flou,.276+.334*smoothstep(18.,59.,d));
	ton=mix(ton,large,.054+.179*smoothstep(24.,221.,d));
	float soleil_vert=smoothstep(.009,.077,ton.g-ton.r);
	vec2 xy=p.xz-luzerne;
	float sol=1.-smoothstep(15.,29.,p.y);
	float frais=sol*(1.-smoothstep(18.,59.,length(xy)));
	float blanc=smoothstep(.282,.62,ton.r)*smoothstep(.238,.472,ton.b);
	float terre=smoothstep(.019,.121,ton.r-ton.g)*(1.-blanc)*smoothstep(4.,12.,xy.y);
	float tache=cannelures(xy,TIME*.327);
	float ombre=grain(xy*.0127+vec2(TIME*.0017,.0));
	float ellipse=length(vec2((xy.x+(xy.y-5.)*.086)*.328,(xy.y-6.349)*.123));
	float creux=(1.-smoothstep(.521,1.249,ellipse+.176*(tache-.471)));
	float sat=.798+.117*creux+.263*tache+.522*(ombre-.5);
	float talus=smoothstep(.467,.823,ellipse)*(1.-smoothstep(1.007,2.973,ellipse));
	sat*=1.-.663*talus*smoothstep(.417,.763,.721-tache*.42+ombre*.136);
	float coupe=1.-smoothstep(1.437,5.334,xy.y);
	sat*=1.-.263*coupe;
	float reflet=(1.-smoothstep(2.94,7.143,abs(xy.x)))*smoothstep(3.616,6.897,xy.y);
	sat+=.173*reflet*creux;
	vec3 tonte=mix(ton,large,.078+.053*creux);
	tonte=tonte*vec3(.501,1.362,.347)*sat;
	tonte+=vec3(.008,.04,.003)*soleil_vert;
	tonte+=vec3(.001,.05,.002)*creux;
	tonte*=1.-.204*smoothstep(.0,.326,.582-tache);
	// Les bords de la sente sont plus frais que le milieu, battu à sec.
	vec3 terre_claire=vec3(.019,.049,.03)+ton*vec3(.417,.643,.663);
	terre_claire*=.378+.881*smoothstep(-.116,.698,tache);
	terre_claire+=vec3(.171,.158,.092)*smoothstep(16.,26.,xy.y);
	tonte=mix(tonte,terre_claire,terre);
	// La lumière tient à la surface. Les galets conservent leur veine.
	float pierre=(1.-smoothstep(.005,.051,abs(base.g-base.r)))*(1.-smoothstep(.17,.359,base.r));
	pierre=max(pierre,(1.-smoothstep(.015,.132,base.g-base.r))*smoothstep(.001,.036,base.r-base.b)*smoothstep(.003,.051,base.r-base.g));
	float prairie_basse=(1.-smoothstep(17.,24.,xy.y))*(1.-smoothstep(4.32,8.1,abs(xy.x)));
	tonte=mix(tonte,mix(base,flou,.243)*vec3(1.128,1.077,1.04),pierre*prairie_basse);
	tonte=mix(tonte,ton*vec3(.932,.667,.813),blanc);
	tonte+=vec3(.029,.121,.011)*smoothstep(.74,1.147,tache+.237*ombre)*creux;
	float sillon=sin(xy.y*5.311+.926*xy.x+tache*4.97)+.73*sin(xy.y*2.081-xy.x*.67+ombre*4.);
	float bandes=smoothstep(.057,.684,sillon)*smoothstep(.19,.708,tache);
	tonte*=1.+(.16-bandes)*.34*creux;
	float bordure=fenetre(abs(xy.x),1.811,14.,1.218)*fenetre(xy.y,1.33,4.114,2.127);
	tonte*=1.-.381*bordure*(1.-smoothstep(.327,.781,base.g));
	tonte+=vec3(.054,.073,.065)*smoothstep(.316,.759,tache)*fenetre(xy.y,6.,10.,3.);
	tonte+=vec3(.011,.041,.013)*smoothstep(.431,.609,ton.g);
	// Le moindre brin doit hériter d'un peu de la lumière diffuse.
	tonte*=mix(vec3(1.),vec3(.851,.997,.614),creux);
	tonte+=vec3(.021,.012,.01)*bordure*smoothstep(.02,.203,abs(base.g-base.r));
	float terrain_sec=fenetre(p.x,-195.,-186.,2.)*fenetre(p.z,1699.,1723.,5.);
	vec3 ombre_ligne=vec3(.597,.543,.541);
	tonte*=mix(vec3(1.),ombre_ligne,terrain_sec*terre*(1.-smoothstep(.15,.83,tache)));
	// Le fond de la cuvette reçoit davantage de lumière. C'est le
	// versant du creux, indépendamment de la direction de marche.
	float clairiere=fenetre(xy.y,9.3,18.16,4.72)*fenetre(xy.x,-4.24,2.617,3.54);
	float soleil_pre=1.-smoothstep(.42,.952,ellipse);
	tonte+=vec3(.02,.036,.012)*soleil_vert*(1.-soleil_pre);
	tonte+=vec3(.067,.097,.012)*clairiere*soleil_vert;
	tonte=mix(tonte,large*vec3(.861,1.474,.735)+vec3(.162,.272,.146),.397*clairiere*soleil_vert);
	tonte*=mix(vec3(1.),vec3(.695,1.112,.488),soleil_pre);
	tonte+=vec3(.063,.075,.032)*(1.-smoothstep(1.886,4.224,xy.y));
	tonte+=vec3(.026,.043,.012)*bordure;
	tonte*=1.-.178*bordure*(1.-smoothstep(.081,.714,base.g));
	tonte+=vec3(.051,.031,.018)*pierre*prairie_basse;
	tonte=mix(tonte,vec3(.341,.25,.124)+.329*tonte,terre*terrain_sec*.548);
	// Vers le col le piétinement se concentre au milieu de la piste.
	// La frange reprend la teinte des herbes au bord du passage.
	float chemin=fenetre(p.z,1701.,1734.,8.)*fenetre(p.x,-195.,-185.,1.4)*terre;
	float lisere=abs(p.x+190.793-.041*(p.z-1707.))+.613*(tache-.348);
	float rive=1.-smoothstep(.573,1.399,lisere);
	vec3 limon=vec3(.242,.226,.139)+tonte*vec3(.701,.672,.551);
	vec3 accotement=vec3(.008,.068,.009)+tonte*vec3(.303,.947,.204);
	float caillou=grain(xy*2.881+.063*grain(sqrt(abs(xy))));
	limon*=.647+.413*caillou+.351*tache;
	tonte=mix(tonte,mix(accotement,limon,rive),.918*chemin);
	tonte*=mix(vec3(1.),vec3(.507,.969,.361),creux*fenetre(xy.y,5.91,8.941,2.77));
	tonte+=vec3(.018,.114,.003)*fenetre(xy.y,11.,18.16,4.52)*soleil_vert;
	tonte=max(tonte,vec3(.003,.011,.002));
	ton=mix(ton,tonte,frais);
	float fines=fenetre(p.z,1711.,1725.,6.)*fenetre(p.x,-216.,-195.,7.);
	ton=mix(ton,large*vec3(.816,1.176,.731)+vec3(.049,.111,.048),.239*fines);
	float sapins=fenetre(p.x,-181.3,-127.,13.)*fenetre(p.z,1728.,1766.,7.);
	float noisetiers=fenetre(p.x,-268.,-226.,9.)*fenetre(p.z,1733.,1769.,5.);
	float bois=max(sapins,noisetiers)*smoothstep(.62,1.531,p.y);
	float basses=fenetre(p.x,-239.,-202.,7.)*fenetre(p.z,1752.,1759.,9.);
	float feuilles=smoothstep(.157,.531,ton.g);
	float arbres=max(bois,basses*smoothstep(.511,2.426,p.y));
	float epines=fenetre(p.z,1728.,1736.4,2.39)*fenetre(p.x,-178.37,-168.,3.02)*smoothstep(.77,1.87,p.y);
	float un=1.-.731*feuilles*(1.-.75*sapins);
	vec3 forets=ton*(1.027-.69*un);
	forets+=vec3(.029,.026,.023)*un;
	forets+=vec3(.124,.173,.013)*feuilles*feuilles;
	ton=mix(ton,forets,arbres);
	ton=mix(ton,ton*vec3(.329,.231,.366)+vec3(.017,.01,.028),.813*epines);
	float cote=smoothstep(40.,209.,d)*(1.-arbres);
	vec3 vert=ton*vec3(.953,1.201,.899);
	vert+=vec3(.019,.036,.023)+vec3(.109,.14,.012)*(ombre-.5);
	ton=mix(ton,vert,soleil_vert*cote);
	float nuage=smoothstep(51.,281.,d);
	vec3 air=mix(vec3(.233,.624,.739),vec3(.609,.935,.866),smoothstep(234.,591.,d));
	ton=mix(ton,air,.823*nuage);
	float arbres_du_fond=fenetre(p.z,1744.,1767.,5.)*fenetre(p.x,-181.87,-159.,5.);
	ton=mix(ton,vec3(.063,.107,.079)+base*.19,.591*arbres_du_fond);
	float plateau=fenetre(p.z,1848.,1957.,21.)*fenetre(p.x,-188.,-58.,27.);
	ton+=vec3(.06,.069,.101)*plateau;
	float ile=.0;
	if (p.y>8.) {
		float une=1.-smoothstep(69.,73.,length(p.xz-vec2(132.1,2217.)));
		float deux=1.-smoothstep(43.,48.,length(p.xz-vec2(-127.61,2087.)));
		float trois=1.-smoothstep(54.,60.,length(p.xz-vec2(-374.71,2311.)));
		float quatre=1.-smoothstep(39.,44.,length(p.xz-vec2(-359.69,1931.)));
		ile=max(max(une,deux),max(trois,quatre))*smoothstep(11.,14.,p.y)*smoothstep(81.,190.,d);
	}
	if (ile>.0) {
		float haze=smoothstep(244.,634.,d);
		// Dans le creux du lointain, la brume se détache du manteau.
		haze*=1.-.824*smoothstep(580.,647.,d);
		vec3 azur=mix(vec3(.009,.051,.131),vec3(.183,.623,.795),haze);
		vec3 dessous=mix(base,flou,.681)*vec3(.196,.229,.327);
		dessous+=azur*vec3(.667,.867,.89);
		dessous+=vec3(.07,.103,.015)*soleil_vert;
		dessous*=mix(vec3(1.),vec3(.796,1.033,1.098),.553);
		ton=mix(ton,dessous,ile);
	}
	return ton;
}

vec3 incendie(vec3 oeil,vec3 r,float soir_pre) {
	float n=moutons(oeil,r);
	vec2 plan=oeil.xz+r.xz*(223.-oeil.y)/max(.119,.084+r.y);
	vec2 uv=plan*vec2(.000546,.000396)+vec2(-.000529,.000122)*TIME;
	float b=grain(uv+vec2(.218*n,.0));
	float c=grain(uv*vec2(4.44,12.117)+.041*n);
	float gerbe=(b-.461)*.121+(c-.57)*.09;
	float h=smoothstep(.011,.228,r.y);
	vec3 a=mix(vec3(.408,1.148,.943),vec3(.265,.828,1.038),h);
	a+=vec3(.244,.316,.242)*(n-.519)+gerbe*.443;
	if (soir_pre<.001) return a;
	float ecart=1.-min(1.,dot(foyer,r));
	float ouest=1.-smoothstep(.014,.336,ecart);
	float facteur=clamp(.827*n+.435*b+.138*c-.223,.0,1.);
	float violet=smoothstep(.058,.17,r.y+.054*(b-.5));
	vec3 feu=mix(vec3(.374,.086,.09),vec3(.055,.032,.107),violet);
	feu=mix(feu,vec3(.991,.113,.357),ouest*.416);
	feu+=vec3(.116,.055,.05)*(facteur-.47)*(.075+.602*ouest);
	float bourrelet=grain(uv*vec2(.684,1.129)+vec2(.087*b,.038*n));
	float dos=clamp(.608*bourrelet+.404*b+.056*(c-.527),0.,1.);
	feu+=vec3(.154,.069,.061)*smoothstep(.331,.762,facteur)*ouest;
	feu*=1.-.527*smoothstep(.421,.696,dos)*smoothstep(.031,.153,ecart)*ouest;
	feu+=vec3(.327,.08,.04)*exp(-abs(r.y-.178-.099*(bourrelet-.489))*33.)*ouest;
	feu+=vec3(.094,.067,.041)*smoothstep(.475,.717,dos)*ouest;
	feu+=vec3(.472,.342,.318)*exp(-ecart*35.);
	feu+=vec3(.431,.371,.305)*exp(-ecart*187.);
	feu+=vec3(.256,.166,.137)*exp(-abs(r.y-.136)*39.)*ouest;
	float rive=exp(-abs(r.y-.113)*17.)*(1.-smoothstep(.025,.229,ecart));
	feu+=vec3(.54,.278,.165)*rive;
	vec2 cumul=uv*vec2(1.61,1.14)+vec2(.055*b,.011*n);
	float masse=grain(cumul)*.558+grain(cumul*4.631+vec2(.042,.014)*n)*.347+.095*c;
	float bourgeon=smoothstep(.416,.633,masse);
	float bord=exp(-abs(masse-.502)*17.);
	float debut=exp(-abs(r.y-.173)*15.)*ouest;
	feu*=1.-.516*bourgeon*debut;
	feu+=vec3(.153,.092,.057)*debut*bord;
	float eclair=exp(-abs(length(r-foyer)-.139)*266.);
	feu*=1.-.21*smoothstep(.062,.202,r.y)*smoothstep(.003,.051,ecart)*ouest;
	feu+=vec3(.113,.041,.046)*exp(-abs(r.y-.163)*66.)*ouest;
	feu+=vec3(.103,.078,.045)*eclair*smoothstep(.1,.294,r.y);
	return mix(a,feu,soir_pre);
}

// Les épis sombres de l'avant-plan restent lisibles à contre-jour.
// Les bandes dépendent de la pente, les lames d'herbe des couleurs
// du vrai champ, les trouées du mouvement général des nuages.
vec3 vesperal(vec3 base,vec3 flou,vec3 large,vec3 p,float d,vec3 r,vec3 oeil) {
	vec3 ton=mix(base,flou,.681);
	vec2 v=p.xz-cereales;
	vec2 s=sillon_du_pre(p.xz);
	float angle=max(.0,dot(r,foyer));
	float n=cannelures(s*vec2(1.19,1.189),TIME*.671);
	float campagne=(1.-smoothstep(27.,46.,length(v)))*smoothstep(-2.,.06,oeil.y);
	float ombre=1.-smoothstep(3.,7.,p.y);
	float dos=clamp(.069+.79*smoothstep(104.,209.,d)+.393*smoothstep(24.,41.,p.y),.0,1.);
	float lit=smoothstep(.184,.622,ton.r);
	vec3 colline=vec3(.024,.009,.016)+mix(ton,large,.311)*vec3(.209,.069,.116);
	colline*=vec3(.961,.991,1.156)*(.773+.516*lit);
	float crete=smoothstep(.1,.197,r.y);
	float recule=smoothstep(65.,117.,d);
	colline+=vec3(.082,.015,.021)*crete;
	float rubis=exp(-abs(r.y-.161)*28.);
	colline+=vec3(.131,.032,.024)*rubis*smoothstep(.261,.692,large.r)*smoothstep(41.,71.,d);
	colline+=vec3(.32,.107,.116)*pow(angle,17.)*recule;
	colline+=vec3(.013,.009,.004)*smoothstep(.375,.611,n)*crete;
	vec3 pied=vec3(.022,.009,.012)+ton*vec3(.052,.031,.026);
	pied+=vec3(.023,.011,.008)*pow(angle,7.);
	colline=mix(colline,pied,dos);
	float ombrelle=fenetre(p.x,-174.,-82.,2.)*fenetre(p.z,2062.,2113.,3.)*smoothstep(20.3,23.,p.y);
	colline*=1.-.677*ombrelle;
	// Soleil bas sur les crêtes voisines. Les pentes tournées vers
	// l'ouest sont plus chaudes que le revers de la même roche.
	vec3 nord=normalize(cross(dFdx(p),dFdy(p))+vec3(.00001));
	if(nord.y<.0)nord=-nord;
	float talus=smoothstep(.161,.614,dot(nord,normalize(vec3(.891,.231,.393))));
	float amont=fenetre(p.y,6.,36.,5.)*fenetre(d,59.,326.,52.)*(1.-ombrelle);
	colline+=vec3(.193,.046,.023)*amont*talus;
	colline+=vec3(.103,.018,.012)*amont*exp(-abs(r.y-.093)*18.);
	colline+=vec3(.024,.004,.001)*amont*(1.-talus);
	float front=fenetre(d,41.,432.,61.)*(1.-ombrelle);
	float adret=smoothstep(.011,.131,r.y);
	float crans=smoothstep(.148,.842,n)*smoothstep(.183,.614,large.r);
	colline*=1.-.621*front*(1.-.673*adret);
	colline+=vec3(.193,.016,.063)*adret*crans*front;
	float levre=fenetre(p.y,33.852,34.483,.277)*fenetre(p.x,-388.,-318.,6.)*fenetre(p.z,1894.,1966.,9.);
	colline+=vec3(.038,.013,.006)*levre;
	float vapeur=pow(angle,51.)*smoothstep(37.,95.,d);
	colline+=vec3(.324,.183,.111)*vapeur*(1.-dos);
	colline+=vec3(.412,.284,.221)*pow(angle,59.)*exp(-abs(p.y-7.9)*.26)*recule;
	colline+=vec3(.017,.017,.024)*(1.-smoothstep(8.,14.,p.y));
	colline+=vec3(.043,.008,.012)*smoothstep(.173,.252,angle)*exp(-abs(r.y-.147)*43.)*smoothstep(41.,71.,d);
	float descente=1.-smoothstep(.0,.147,r.y);
	float couche=(1.-smoothstep(.73,.989,angle))*smoothstep(41.,71.,d);
	colline*=1.-.849*descente*couche;
	colline+=vec3(.014,.007,.012)*descente*couche;
	float bas_cote=(1.-smoothstep(.067,.119,r.y))*smoothstep(27.,64.,d);
	float layon=grain(p.xz*.0121);
	float poudre=smoothstep(.372,.791,layon)*smoothstep(.036,.131,r.y);
	colline*=1.-.679*bas_cote*(1.-.777*pow(angle,47.));
	colline+=vec3(.036,.014,.017)*poudre*front;
	colline+=vec3(.116,.069,.056)*pow(angle,71.)*front*(1.-ombrelle);
	colline+=vec3(.059,.021,.009)*adret*(1.-talus)*crans;
	vec3 herbe=ton;
	if(campagne>.0) {
		float densite=1.-smoothstep(5.4,18.3,distance(p.xz,vec2(-132.79,1846.633)));
		vec3 sol=or_du_pre(s,vague_du_pre(s,TIME),.5,.0);
		float clair=smoothstep(.137,.39,ton.r);
		float terre=clamp((ton.r+.36*ton.g-.045)/(.043+large.r+.36*large.g),.0,2.1);
		sol*=.97+.39*(terre-.87);
		float jour=smoothstep(3.,10.,s.y);
		float a=mix(.806,.414,jour);
		ton=mix(ton,large,.151);
		ton*=mix(vec3(.817,.95,1.081),vec3(1.014,.949,.894),jour);
		herbe=mix(sol,ton,densite*a);
		herbe+=vec3(.121,.095,.044)*pow(angle,26.);
		herbe+=vec3(.018,.012,.017)*(1.-jour);
		herbe+=vec3(.061,.031,.011)*smoothstep(.66,.93,base.r)*clair*(1.-jour);
		herbe*=vec3(1.039,1.019,.944);
		float contre=fenetre(s.y,2.76,8.11,4.53);
		float vapeur_lit=smoothstep(6.8,14.7,s.y+.914*n);
		float rafale=clamp(.471+.46*vague_du_pre(s*.71,TIME)+.418*(n-.538),.0,1.);
		herbe*=mix(vec3(1.),vec3(.941,.692,.72),contre);
		herbe+=vec3(.024,.005,.006)*(1.-smoothstep(2.62,4.446,s.y));
		herbe*=1.+.612*(rafale-.451)*vapeur_lit*(1.-smoothstep(13.71,23.18,s.y));
		herbe+=vec3(.115,.077,.039)*smoothstep(.59,.919,rafale)*contre;
		float tache_chaude=1.-smoothstep(2.7,7.36,s.y);
		herbe*=1.-.206*smoothstep(.22,.74,n)*tache_chaude;
		herbe+=vec3(.004,.019,.016)*tache_chaude*smoothstep(.52,.827,n);
		herbe=mix(herbe,herbe*vec3(1.16,.684,.718),.468*contre*(1.-rafale));
	}
	return mix(colline,herbe,campagne*ombre);
}

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r;
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 flou=textureLod(scene,SCREEN_UV,1.42).rgb;
	vec3 large=textureLod(scene,SCREEN_UV,3.682).rgb;
	float ciel=derriere(d)*smoothstep(-.076,.042,r.y);
	float jour=1.-smoothstep(57.,175.,length(oeil.xz-luzerne));
	float bas=1.-smoothstep(69.,172.,length(oeil.xz-cereales));
	float soir_pre=smoothstep(.32,.954,soir);
	vec3 ton=vec3(.0);
	if(ciel<.999) {
		if(soir_pre<.999) ton=midi(base,flou,large,p,d);
		if(soir_pre>.001) ton=mix(ton,vesperal(base,flou,large,p,d,r,oeil),soir_pre);
	}
	if(ciel>.001) ton=mix(ton,incendie(oeil,r,soir_pre),ciel);
	if(soir_pre>.001) {
		vec3 avant=normalize(-INV_VIEW_MATRIX[2].xyz);
		float vis=smoothstep(.729,.961,dot(avant,foyer));
		// Réflexions optiques alignées sur la source. Leur écart suit
		// la tête et rétrécit quand on fait face au couchant.
		vec3 t=avant-foyer/max(.08,dot(avant,foyer));
		float ecart=length(r-normalize(avant+t*.689));
		vec3 a=normalize(avant+t*1.614);
		vec3 q=r-a;
		float y=dot(q,normalize(t+vec3(.000001)));
		float x=length(q-t*y/max(.000001,length(t)));
		float gerbe=exp(-x*x*36.);
		vec3 reflets=vec3(.092,.077,.166)*exp(-36.*ecart);
		reflets+=vec3(.127,.072,.007)*gerbe*exp(-154.*(y+.076)*(y+.076));
		reflets+=vec3(.029,.154,.05)*gerbe*exp(-259.*(y-.029)*(y-.029));
		reflets+=vec3(.012,.036,.088)*gerbe*exp(-172.*(y-.133)*(y-.133));
		ton+=vis*soir_pre*reflets*vec3(.781,1.141,1.039);
	}
	float aire=mix(jour,bas,soir_pre)*(1.-smoothstep(14.,55.,oeil.y));
	aire*=smoothstep(-8.,-.94,oeil.y);
	aire*=1.-smoothstep(.423,.932,r.y);
	ALBEDO=max(ton,vec3(.001));
	ALPHA=aire;
}

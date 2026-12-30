// Balayage de la lumière du soir sur la place. Le haut de la coupole
// et les dallages à l'ombre des galeries ne reçoivent pas le même bain.

// Les ombres du soir partent des six pieds de la seconde ligne.
// Leur position suit le plan de la Cité, indépendamment de la caméra.
float portee_des_lampes(vec2 f) {
	float rideau=0.;
	if (f.y>41. && f.y<174.) {
		for(int j=0;j<3;j++){
			float az=radians(j==0?17.04:(j==1?35.681:54.79));
			vec2 ecart=f-151.61*vec2(sin(az),cos(az));
			for(int k=0;k<2;k++){
				vec2 q=vec2(dot(ecart,vec2(-.991,-.133)),dot(ecart,vec2(-.133,.991)));
				float flou=.406+.021*abs(q.x);
				float reel=1.-smoothstep(2.021,2.469+flou,abs(q.y));
				rideau=max(rideau,reel*fenetre(q.x,-114.,.04,12.76));
				ecart.x=f.x+sin(az)*151.61;
			}
		}
	}
	return rideau;
}

// Le dernier reflet passe sur les trois premières travées du levant.
// Rive et fûts sont dans le même espace que de jour.
vec3 braise(vec3 teinte, vec3 base, vec3 p, vec3 n, float r, float d) {
	vec2 f=p.xz-vec2(2834.,3062.);
	float a=atan(f.x,-f.y);
	float feu=smoothstep(.647,.849,soir)*(1.-smoothstep(.877,.991,soir));
	feu*=fenetre(a,.123,.208,.114)*fenetre(r,195.16,219.6,8.351);
	feu*=1.-smoothstep(6.34,17.872,p.y);
	if (feu<.001) return teinte;
	float voile=grain(p.xz*.48);
	float patine=grain(p.xz*.052+p.y*.107+voile*.106);
	float cuivre=grain(p.xy*.141+p.z*.159);
	float valeur=dot(base,vec3(.23,.71,.06));
	float z=217.-r;
	float nez=1.-smoothstep(.336,.624,abs(r-202.759));
	float marche=smoothstep(202.715,202.938,r);
	vec2 uv=vec2(a*r/.856,(z+.062)/.437);
	uv.x+=mod(floor(uv.y),2.)*.5;
	float lit=grain(floor(uv)*.082);
	vec2 bord=abs(fract(uv)-.5);
	float creux=max(smoothstep(.472,.5,bord.x),smoothstep(.446,.5,bord.y));
	creux*=1.-smoothstep(9.,22.,d);
	float lumiere=exp(-length((p.xz-vec2(2869.75,2863.713))*vec2(.121,.173)));
	float foyer=.251+.832*lit+.441*patine;
	foyer*=1.-.618*creux;
	foyer*=.421+.853*lumiere;
	foyer*=1.-.509*marche;
	vec3 pierre=vec3(.133,.011,.029)*foyer*mix(.67,1.173,voile)+vec3(.014,.004,.011);
	pierre*=.672+.654*pow(max(.011,grain(p.xz*.109)),.67);
	vec3 retrait=vec3(.028,.002,.009)*(cuivre*.64+.819);
	vec3 mur=vec3(.019,.003,.013)+min(.869,valeur)*vec3(.234,.023,.047);
	float brillant=pow(max(0.,dot(n,normalize(vec3(.337,.238,.832)))),3.16);
	vec3 bronze=mur*(.613+1.83*brillant)*(.515+.511*cuivre+.416*patine);
	bronze+=vec3(.084,.009,.018)*(.379+.676*brillant);
	float arceau=pow(max(0.,dot(n,normalize(vec3(.384,.139,.896)))),5.893);
	bronze*=.44+.389*arceau+.214*patine;
	bronze+=vec3(.417,.073,.114)*brillant*smoothstep(.08,.38,n.y);
	float pied=length(f-vec2(32.053,-202.378));
	float pilier=1.-smoothstep(1.619,1.836,pied);
	float tailloir=smoothstep(.49,.74,n.y)*(1.-smoothstep(.487,.634,p.y));
	vec3 seuil=mix(mur,retrait,nez);
	vec3 rouge=mix(mix(seuil,pierre,tailloir),bronze,pilier);
	rouge*=.913+.087*smoothstep(1.449,1.989,pied);
	rouge*=1.-.514*smoothstep(203.521,207.51,r);
	return mix(teinte,rouge,feu);
}

vec3 cuivres(vec3 teinte, vec3 base, vec3 p, vec3 n, float a, float d) {
	vec2 f=p.xz-vec2(2834.,3062.);
	float aube=1.-smoothstep(193.,232.,a);
	float lumiere=smoothstep(-113.,91.,(f.x-.321*f.y)+.062*p.y);
	float pan=smoothstep(-32.,23.,f.x+61.-.319*f.y+.038*p.y);
	float bras=(1.-smoothstep(13.,31.,abs(f.y+.186*f.x+35.)))*(1.-smoothstep(-2.,14.,f.x));
	vec3 ombre=vec3(.178,.033,.031);
	vec3 terre=p.y<2. ? vec3(1.412,.776,.534) : vec3(1.056,.868,.721);
	vec3 suite=teinte*mix(ombre,terre,.313*lumiere+.687*pan);
	float bord=fenetre(a,165.,221.,28.);
	suite*=1.-.423*bord;
	float pavage=(1.-smoothstep(.131,.633,p.y))*(1.-smoothstep(208.,222.,a));
	vec2 uv=vec2(atan(f.x+.0002,f.y+.0002),a);
	float bandeau=1.-smoothstep(.242,.723,abs(a-148.034));
	float bris=grain(p.xz*.0111);
	float clairs=grain(p.xz*.0236+.148*bris);
	float terebinthe=grain(p.xz*.124+clairs*.12);
	float oxyde=.464+.731*clairs+.365*terebinthe;
	float taches=exp(-abs(terebinthe-.562)*16.86);
	float assise=floor(a/.971);
	float angle=floor(uv.x*(assise+.5)*.527+mod(assise,2.)*.5);
	float carre=grain(vec2(angle,assise)*.106);
	float dallage=.763+.297*grain(p.xz*.043)+.296*(bris-.5)+.163*carre;
	dallage*=1.-.161*(1.-smoothstep(.056,.118,abs(fract(a/.971)-.5)));
	float trait=1.-smoothstep(.3,1.12,abs(mod(a+.12,14.)-7.));
	float tour=1.-smoothstep(.26,1.14,abs(cos(uv.x*42.)*a*.028));
	vec3 mosa=vec3(.524,.247,.131)*dallage*(1.-.078*trait-.061*tour)*oxyde;
	mosa*=.14+.54*pan+.32*lumiere;
	mosa*=1.-.842*bras;
	suite=mix(suite,mosa,pavage*smoothstep(6.,31.,a)*.474);
	suite*=1.-pavage*.143*taches;
	float plaque=pavage*smoothstep(80.,101.,f.y)*smoothstep(116.,143.,a);
	suite=mix(suite,suite*vec3(.516,.573,.648)+vec3(.028,.009,.012),plaque);
	suite+=vec3(.016,.003,.008)*pavage*(1.-pan)*smoothstep(15.,58.,f.y);
	if (pavage>.01) suite*=1.-pavage*.691*portee_des_lampes(f);
	suite*=1.-pavage*.367*exp(-abs(f.x+.187*f.y-10.715)*.035)*smoothstep(.01,51.,f.y);
	suite*=1.-.712*bandeau;
	suite*=1.-.419*pavage*fenetre(a,148.52,209.,9.)*(1.-pan);
	suite*=1.-.241*pavage*fenetre(a,156.,196.,7.14)*pan;
	// Les lampes captent le même jour rasant sur le fût et sur leurs bagues.
	float lanterne=fenetre(a,147.2,156.1,2.1)*smoothstep(.338,.942,p.y)*smoothstep(68.,84.,f.y);
	float bronze=smoothstep(-.479,.724,dot(n,normalize(vec3(-.479,.551,-.629))));
	float eclat=pow(max(0.,dot(n,normalize(vec3(-.637,.154,-.751)))),6.);
	vec3 veille=vec3(.056,.026,.016)+min(base,vec3(1.))*vec3(.616,.341,.18)*bronze;
	veille+=vec3(.203,.127,.073)*eclat;
	veille*=1.-.692*exp(-abs(p.y-2.084)*1.48)-.496*exp(-abs(p.y-1.153)*3.76);
	suite=mix(suite,veille*(.31+.636*pan),lanterne*.907);
	// Les bas-reliefs au pied du portail prennent la couleur des
	// dalles émaillées par réflexion. Le seuil lui-même demeure bleu.
	float eteint=1.-smoothstep(.12,.247,base.b-base.r);
	float pieds=1.-smoothstep(4.,11.,p.y);
	float reflet=(1.-smoothstep(13.71,22.26,a))*pieds*eteint*(1.-smoothstep(26.,49.,d));
	float creux=dot(n,normalize(vec3(.623,.518,.385)));
	float centre=smoothstep(-.224,.857,creux);
	vec3 ecarlate=min(base,vec3(1.63))*vec3(.624,.096,.183)*(.409+.943*centre);
	ecarlate+=vec3(.027,.005,.013);
	suite=mix(suite,ecarlate,reflet);
	float horloge=(1.-smoothstep(9.73,11.,a))*smoothstep(7.,11.,p.y);
	float haut=smoothstep(55.,82.,p.y);
	float poli=.331+.926*smoothstep(-.354,.382,-.77*n.x-.19*n.z+.428*n.y);
	vec3 campanile=base*vec3(1.112,1.215,1.017)*poli+vec3(.029,.013,.008);
	float cadran=fenetre(p.y,58.827,66.112,.44)*smoothstep(5.916,6.207,a);
	float rayon_cadran=length(vec2(min(abs(f.x),abs(f.y)),p.y-62.65));
	float couronne=fenetre(rayon_cadran,3.257,4.089,.154);
	campanile*=1.-.419*smoothstep(56.,58.6,p.y);
	campanile=mix(campanile,campanile*1.73+vec3(.167,.152,.073)*smoothstep(.033,.183,base.r),cadran);
	campanile=mix(campanile,vec3(.296,.104,.029)*(.368+.856*poli),couronne*cadran*.887);
	campanile*=1.-.54*smoothstep(67.27,79.18,p.y);
	float eclaire=pow(max(0.,dot(normalize(vec3(-.487,.81,-.32)),n)),9.);
	vec3 calotte=vec3(f.x,(p.y-73.127)*1.4112,f.y);
	float rg=length(calotte);
	vec3 cf=normalize(calotte);
	float demi=pow(max(0.,dot(cf,normalize(vec3(-.317,.764,-.541)))),20.);
	vec3 flamme=vec3(.072,.027,.014)+vec3(.316,.116,.052)*smoothstep(-.34,.864,-cf.x);
	float pli=pow(abs(cos(atan(f.x,f.y+.001)*10.)),82.);
	flamme*=.914+.171*(1.-pli)+.135*cos(atan(f.x,f.y+.001)*20.);
	flamme+=demi*vec3(1.19,.783,.473);
	campanile=mix(campanile,flamme,fenetre(rg,5.982,6.918,.281)*smoothstep(71.78,72.359,p.y)*.923);
	campanile+=vec3(.142,.075,.033)*eclaire*smoothstep(71.3,77.13,p.y);
	float lanternon=smoothstep(66.45,67.26,p.y)*(1.-smoothstep(71.24,72.23,p.y));
	campanile*=1.-.527*lanternon;
	campanile*=1.-.264*fenetre(p.y,55.971,58.616,.24);
	campanile+=vec3(.28,.231,.169)*cadran*smoothstep(.072,.631,base.r);
	campanile*=1.-.491*exp(-abs(p.y-57.973)*3.232);
	float tige=smoothstep(22.,44.,p.y)*(1.-smoothstep(56.,58.,p.y));
	campanile=mix(campanile,campanile*vec3(.761,.702,.653)+vec3(.083,.038,.007),tige);
	campanile*=1.-.388*lanternon;
	suite=mix(suite,campanile,horloge);
	vec3 final_soleil=mix(teinte,suite,soir*(1.-smoothstep(220.,273.,a)));
	return braise(final_soleil,base,p,n,a,d);
}

// Le grain de la pierre et les deux lèvres de la gravure sont indépendants
// des joints du dallage de la Cité, même à quelques centimètres des marches.
vec3 pierre_arrivee(vec3 teinte, vec3 p, vec3 n, float d) {
	vec2 q=p.xz-vec2(2856.24,2945.86);
	vec2 tablier=vec2(dot(q,vec2(.83038,-.55720)),dot(q,vec2(.55720,.83038)));
	float t=fenetre(tablier.y,-3.18,4.421,.176)*(1.-smoothstep(3.,3.12,abs(tablier.x)));
	t*=smoothstep(.196,.267,p.y);
	float relief=grain(tablier*.293+p.y*.069);
	float air=dot(n,normalize(vec3(.012,.563,.816)));
	float versant=smoothstep(-.728,.477,air);
	float flanc=smoothstep(.15,.83,tablier.y);
	float bloc=fenetre(tablier.y,-.491,.128,.17)*fenetre(p.y,.951,3.116,.13);
	float h=dot(teinte,vec3(.28,.61,.11));
	float fibre=grain(tablier*.054+p.y*.146);
	vec3 breche=vec3(.754,.687,.521)*(.914+.152*fibre+.127*(relief-.5));
	vec3 dalle=mix(teinte,breche,.079+.073*flanc);
	dalle*=.314+.834*versant;
	dalle=mix(dalle,dalle*vec3(.712,.827,.757)+vec3(.054,.062,.047),bloc);
	vec3 pierre=teinte*vec3(1.037,.928,.832)*(.274+versant*.842);
	pierre+=vec3(.368,.299,.194)*(.079+.698*versant);
	dalle=mix(dalle,pierre,smoothstep(2.42,3.461,p.y));
	dalle+=vec3(.226,.269,.216)*smoothstep(.598,.76,n.y)*exp(-length(tablier-vec2(.2,1.497))*.924);
	dalle*=.221+.921*smoothstep(.008,.193,h);
	float doux=smoothstep(2.,11.,d);
	dalle=mix(dalle,dalle*vec3(.96,.887,.833)+vec3(.094,.094,.056),.054+.254*doux);
	float colore=dot(n,normalize(vec3(.669,.39,.572)));
	float biseau=fenetre(abs(tablier.x),2.22,2.77,.16)*smoothstep(.832,1.56,p.y);
	dalle*=1.-biseau*(.381-.178*colore);
	float axe_pointe=tablier.y>0.?3.54:-2.656;
	vec2 relatif=tablier-vec2(sign(tablier.x)*2.504,axe_pointe);
	float pinacle=(1.-smoothstep(.231,.283,max(abs(relatif.x),abs(relatif.y))));
	float tige=fenetre(tablier.y,-2.698,-.835,.13)*(1.-smoothstep(.91,1.14,abs(tablier.x)));
	float frotte=.537+.343*versant+.172*relief;
	vec3 ivoire=mix(vec3(.101,.09,.059),vec3(1.41,1.318,.993),smoothstep(-.192,.641,n.z+n.y*.67));
	dalle=mix(dalle,ivoire*frotte,.933*pinacle*smoothstep(.839,1.442,p.y));
	dalle+=vec3(.274,.218,.204)*tige*smoothstep(3.125,4.804,p.y)*(.241+.715*versant);
	// L'inclinaison du glacis laisse voir la tranche polie au-dessus des dents.
	float glacis=fenetre(p.y,3.575,4.955,.06)*smoothstep(.128,.168,n.y)*(1.-smoothstep(.359,.39,n.y));
	vec3 tuile=mix(vec3(.126,.096,.073),vec3(.817,.728,.562),versant);
	dalle=mix(dalle,tuile*(.814+.286*fibre+.126*relief),glacis*.726);
	// Deux faces se lisent de biais au débouché du palier.
	float patine=fenetre(p.y,5.121,12.737,.17)*tige;
	float rehaut=1.-smoothstep(.14,.431,abs(tablier.x));
	float soir_face=smoothstep(-.362,.748,dot(n,vec3(.5572,.053,.83038)));
	vec3 eclat=mix(vec3(.382,.233,.206),vec3(1.03,.957,.784),soir_face);
	dalle*=mix(vec3(1.),eclat,patine*.683);
	dalle+=vec3(.209,.169,.108)*patine*rehaut*soir_face;
	// Seuil calcaire et ombres des pinacles, dans les axes de la stèle.
	float palier=fenetre(p.y,.62,.856,.082)*smoothstep(.611,.933,n.y);
	float sole=1.-smoothstep(2.94,3.126,abs(tablier.x));
	float patine_sol=.727+.269*grain(.730*tablier)+.286*grain(.201*tablier);
	float plan=palier*sole;
	dalle=mix(dalle,dalle*vec3(.83,.914,.614)*patine_sol+vec3(.019,.046,.023),.823*plan);
	// Le bandeau calcaire diffuse le soleil entre les deux palmes.
	float claire=exp(-length((tablier-vec2(.13,1.081))*vec2(.622,.31)));
	dalle+=plan*claire*vec3(.217,.192,.266)*patine_sol;
	float gravure=fenetre(tablier.x,-1.533,1.533,.017)*bloc;
	vec3 teinte_pierre=mix(vec3(.254,.242,.193),vec3(.701,.678,.503),smoothstep(.015,.418,h));
	dalle=mix(dalle,teinte_pierre*(.912+.143*fibre+.13*relief),gravure*.589);
	float projection=clamp(dot(relatif,vec2(.084,-.556)),.0,1.0);
	float ombre=length(relatif-projection*vec2(.268,-1.754));
	dalle*=1.-.711*(1.-smoothstep(.179,.299,ombre))*plan;
	float haut_pierre=1.-smoothstep(.342,.591,n.y);
	dalle*=1.-.143*pinacle*haut_pierre;
	dalle+=vec3(.34,.32,.271)*pinacle*max(.0,n.y)*smoothstep(2.681,2.813,p.y);
	float emmarchement=fenetre(tablier.y,3.09,4.521,.099)*(1.-smoothstep(.751,.865,p.y));
	dalle*=1.-emmarchement*(.142+.397*(1.-max(0.,n.y)));
	dalle+=vec3(.058,.096,.073)*smoothstep(.828,.99,n.y)*(1.-smoothstep(2.84,3.1,tablier.y));
	dalle*=1.-.212*(1.-smoothstep(.09,.22,dot(teinte,vec3(.24,.62,.14))));
	return mix(teinte,dalle,t);
}

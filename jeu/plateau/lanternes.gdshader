shader_type spatial;
// Cité du Départ, de la promenade de rive au quartier du Fer.
// Seules les matières vues à travers la couche humide reprennent du
// contraste. Les faîtes, cours, rues et arbres sont les volumes du sol.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"

float valeur(vec3 c) { return dot(c,vec3(.2126,.7152,.0722)); }

#include "res://plateau/hauteurs_cite.gdshaderinc"

// Moellons, efflorescences et humidité sous les rejets des éperons.
// La rive suit le rayon du disque. Le portail forme une seconde retraite.
vec3 murs(vec3 p, vec3 n, vec3 c, float x, float rho) {
	float y=(p.y+2.056)/mix(1.,1.083,smoothstep(133.,150.,x));
	float u=atan(p.x-2834.,p.z+218.)*4978.;
	vec2 st=vec2(u,y);
	float mousse=grain(st*vec2(.0023,.00163));
	float couche=grain(st*.00491+vec2(.61,.13));
	float joint=grain(st*vec2(.052,.031));
	float coulure=grain(st*vec2(.0156,.00256));
	vec2 assise=vec2((u+.834*mod(floor(y*.712),2.))*.389,y*.712);
	vec2 b=abs(fract(assise)-.5);
	float j=smoothstep(.419,.489,max(b.x,b.y));
	float fil=grain(floor(assise)*.0113);
	float rouille=smoothstep(.573,.764,coulure+.19*(fil-.5));
	float herbier=.47*mousse+.32*couche+.21*coulure+.618*(1.-smoothstep(.0,19.,y));
	float vigne=smoothstep(.449,.627,herbier+.248*(joint-.51));
	float a=abs(mod(abs(u)-147.348+46.493,92.986)-46.493);
	float relief=(1.-smoothstep(8.9,10.43,a))*smoothstep(4983.3,4984.,rho);
	float ombre=fenetre(a,7.23,11.67,2.54)*(1.-relief);
	float retour=fenetre(x,40.,67.1,2.9);
	float portique=1.-smoothstep(75.,86.,x);
	float corniche=smoothstep(62.1,65.9,y);
	float s=clamp(.19+.29*n.y-.19*n.x+.054*mousse+.084*couche+.116*coulure+.124*joint+.12*fil-.132*j,0.,1.);
	s*=1.-.771*ombre-.381*fenetre(y,59.,62.,2.);
	s*=.54+.46*smoothstep(-.3,11.,y);
	vec3 pierre=mix(vec3(.068,.063,.043),vec3(.82,.687,.534),s);
	pierre*=mix(vec3(1.),vec3(.967,.819,.719),rouille);
	vec3 brun=mix(vec3(.109,.089,.057),vec3(.591,.479,.389),s);
	vec3 humide=mix(brun,vec3(.069,.129,.034)*(.591+1.414*joint),vigne);
	vec3 sec=mix(humide,pierre,clamp(relief+retour+corniche+portique*.32+smoothstep(.29,.83,n.y),0.,1.));
	sec*=.719+.531*grain(st*.0561);
	float toits=smoothstep(67.92,70.2,y);
	float ombres=clamp(.312+.857*valeur(c)*1.87,.17,1.331);
	sec=mix(sec*ombres,c,.121+.22*portique);
	return mix(sec,c*vec3(1.643,.914,.584)+vec3(.084,.041,.013),toits);
}

// Une trouée de lumière rencontre l'air humide. Les foyers appartiennent
// à la ville. Le toit ou la couronne plus proche coupe le reflet.
vec3 perle(vec3 oeil,vec3 r,float d, vec3 point,float diam, float signe) {
	vec3 v=point-oeil;
	float l=length(v);
	vec3 delta=(l*r-v)/(diam*.71);
	delta.x-=delta.y*.272;
	delta.y*=.886;
	float q=dot(delta,delta);
	float halo=exp(-q*.041);
	float axe=exp(-9.*abs(delta.x)-.47*abs(delta.y))*.249;
	float goutte=exp(-q*.538);
	vec3 couleur=mix(vec3(.006,.142,1.),vec3(.044,1.,.063),smoothstep(-.781,.536,delta.y));
	float vert=exp(-q*.089);
	float danse=.792+.173*sin(TIME*.646+point.z*.0613);
	float devant=smoothstep(l-36.,l,d)*smoothstep(.20,.87,-r.z);
	return ((vec3(.913,.978,1.)+couleur)*axe+pow(goutte,4.)*vec3(1.18,1.51,2.77)
		+couleur*(.117*vert+2.231*goutte+.019*halo))*danse*devant*signe;
}

vec3 irisation(vec3 oeil,vec3 r,float d) {
	vec3 v=vec3(0.);
	vec3 origine=vec3(2834.,0.,-218.);
	v+=perle(oeil,r,d,origine+vec3(-226.,34.,3092.),10.77,.976);
	v+=perle(oeil,r,d,origine+vec3(-88.,34.,3110.),8.99,.972);
	v+=perle(oeil,r,d,origine+vec3(-183.,34.,3457.),7.93,.89);
	v+=perle(oeil,r,d,origine+vec3(402.,34.,3145.),13.11,1.);
	v+=perle(oeil,r,d,origine+vec3(-337.,34.,4081.),10.76,.94);
	v+=perle(oeil,r,d,origine+vec3(-276.75,34.,3817.),8.23,.816);
	v+=perle(oeil,r,d,origine+vec3(29.6,34.,4021.),6.521,.973);
	v+=perle(oeil,r,d,origine+vec3(-183.,34.,4047.),6.618,.831);
	v+=perle(oeil,r,d,origine+vec3(-298.,34.,3732.),27.71,.192);
	v+=perle(oeil,r,d,origine+vec3(-248.,34.,4241.),7.62,.87);
	return v;
}

// Le ciel de l'axe est éclairé de l'ouest. Grande nappe latérale et
// reflets plus froids sur l'étain du palais, indépendants du cadre.
vec3 ete(vec3 oeil,vec3 r,float d,vec3 p,float x) {
	vec3 v=vec3(2834.,32.,2804.)-oeil;
	float l=length(v);
	vec3 offset=l*r-v;
	float q=length(offset.xy*vec2(.816,1.677));
	float amorce=1.-smoothstep(l-157.,l+28.,d);
	float haut=smoothstep(-31.,398.,offset.y);
	float iridescent=grain(p.xz*.000811+vec2(.000117*TIME,0.));
	float rai=grain(vec2(offset.x*.00027,offset.y*.00281)+vec2(.00033*TIME,.07));
	float nappe=grain(vec2(offset.x*.011+offset.y*.00018,.57))*.458+grain(vec2(offset.x*.00109,.347))*.541;
	float faisceau=pow(max(0.,nappe),3.7)*smoothstep(-63.,52.,offset.y)*exp(-q*.0018);
	float foyer=exp(-q*.00327)*.153+exp(-q*q*.000244)*.071+faisceau*.328;
	float eclair=smoothstep(-.114,.394,-r.z);
	float bleu=smoothstep(-.603,.861,-r.x)*haut;
	float ampleur=(.643+.209*iridescent+.184*(rai-.541));
	vec3 feu=vec3(.471,1.587,1.147)*foyer*(1.-amorce);
	feu+=vec3(.241,.565,.388)*bleu*ampleur*smoothstep(-270.,-94.,-offset.x);
	feu+=vec3(.016,.229,.197)*smoothstep(4031.,5221.,d)*haut;
	return feu*eclair;
}

// Vue vers les toits. L'humidité de la terrasse du palais intercepte une
// part du soleil. Sa réponse dépend du rayon 3D de chaque œil.
void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r;
	vec3 n=face(p,r);
	float x=abs(p.x-2834.);
	float z=p.z+218.;
	float rho=length(p.xz-vec2(2834.,-218.));
	float zone=1.-smoothstep(2595.,3154.,length(oeil.xz-vec2(2834.,5568.)));
	zone*=smoothstep(218.,341.,oeil.y)*(1.-smoothstep(1867.,2386.,oeil.y));
	zone*=smoothstep(-.068,.064,-r.y)*smoothstep(123.,427.,d);
	float distance_plan=length(p.xz-oeil.xz);
	float visible=(1.-smoothstep(.882*limite,limite+28.,distance_plan))*fenetre(z,880.,5103.,454.);
	float quartier=visible*(1.-smoothstep(1854.,2928.,x));
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 brouillard=textureLod(scene,SCREEN_UV,2.075).rgb;
	vec4 humidite=air_du_plateau(p,oeil);
	float epaisseur=min(humidite.a,.827);
	vec3 sous=max(vec3(.001),(base-epaisseur*humidite.rgb)/(1.-epaisseur));
	vec3 diffus=max(vec3(.001),(brouillard-epaisseur*humidite.rgb)/(1.-epaisseur));
	float soleil_haut=max(1.-smoothstep(853.,1081.,oeil.y),smoothstep(7218.,7502.,oeil.z));
	float horloge=length(p.xz-vec2(2834.,3062.));
	float place=1.-smoothstep(222.,239.,horloge);
	float galerie=fenetre(horloge,202.,231.,1.89);
	float avenue=fenetre(z,3479.,4933.,4.)*(1.-smoothstep(36.,49.,x));
	float eau=fenetre(z,3961.,4151.,10.)*(1.-smoothstep(201.,219.,x));
	float bosquet=fenetre(z,3882.,4242.,34.)*(1.-smoothstep(263.,311.,x));
	float palais=fenetre(z,2882.,3076.,7.)*(1.-smoothstep(99.,161.,x));
	float crete=fenetre(rho,4925.,4992.,4.)*smoothstep(.41,2.63,p.y)*(1.-smoothstep(703.,714.,x));
	float maison=(1.-max(max(max(place,bosquet),avenue),palais))*(1.-crete)*(1.-smoothstep(4916.,4931.,rho));
	float ciel_ouvert=grain(p.xz*.000098+TIME*.000012);
	float vert=smoothstep(.918,1.157,sous.g/max(.071,sous.r))*smoothstep(.016,.117,sous.g-sous.b);
	float toit=smoothstep(4.01,5.79,p.y)*smoothstep(.039,.597,n.y)*(1.-vert);
	float argile=smoothstep(1.284,1.926,sous.r/max(.032,sous.g));
	float brique=1.-smoothstep(1.09,1.52,sous.r/max(sous.g,.024));
	float tige=1.-smoothstep(.063,.22,valeur(sous));
	vec3 ton=mix(sous,diffus,.13);
	ton*=mix(vec3(.139,.175,.191),vec3(1.63,1.588,1.511),toit)*maison+vec3(1.-maison);
	ton=mix(ton,sous*vec3(.113,.145,.096),vert*.87);
	float blanc=smoothstep(.15,.644,valeur(sous));
	vec3 lait=vec3(1.082,1.091,1.043)*(blanc*.671+.299);
	ton=mix(ton,mix(lait,sous*vec3(.958,.772,.563),argile),maison*toit*.486);
	ton=mix(ton,vec3(.027,.043,.049),tige*maison*.38);
	ton=mix(ton,sous*vec3(1.13,1.16,1.227),max(avenue*(1.-bosquet),place)*.9);
	ton=mix(ton,sous*vec3(.848,1.312,1.041),eau*(1.-smoothstep(-.015,.3,p.y)));
	ton=mix(ton,sous*vec3(.338,.524,.271),bosquet*vert);
	float voie=avenue*(1.-.922*smoothstep(1.391,4.52,p.y))*(1.-eau);
	ton=mix(ton,vec3(.845,.816,.692)*(.686+.336*valeur(sous)),voie*.771);
	ton=mix(ton,vec3(.678,.638,.575)*(.611+.632*valeur(sous)),place*(1.-smoothstep(.384,2.52,p.y))*.853);
	if (galerie>.002) {
		float haut_arc=1.+.618*smoothstep(3142.,3198.,z);
		float toit_rouge=smoothstep(21.981,23.296,p.y/haut_arc)*(1.-smoothstep(2.861,8.911,abs(217.-horloge))*.31);
		vec3 tuile=vec3(.443,.104,.051)*(.791+.617*valeur(sous)+.101*n.x);
		ton=mix(ton,mix(ton*vec3(.762,.74,.503),tuile,toit_rouge),galerie);
	}
	if (crete>.0) ton=mix(ton,murs(p,n,sous,x,rho),crete);
	float bord=smoothstep(4967.,4985.,rho);
	ton=mix(ton,vec3(.153,.473,.043)*(.689+.885*grain(p.xz*.0067)),bord*fenetre(p.y,-2.3,.77,.67));
	ton=mix(ton,vec3(.019,.048,.033)+sous*.055,bord*(1.-smoothstep(-4.3,-1.2,p.y)));
	float route=(1.-smoothstep(16.7,22.17,x))*fenetre(z,4902.,5004.,2.81)*fenetre(p.y,-6.84,2.1,1.63);
	ton=mix(ton,vec3(.923,.868,.738)*(.932+grain(p.xz*.0134)*.286),route*.874);
	ton=mix(ton,vec3(.153,.449,.019)*(.791+.493*grain(p.xz*.00441)),fenetre(p.y,-1.23,.71,.593)*fenetre(rho,4931.,4997.,.581)*(1.-route)*.849);
	float aube=smoothstep(20.,241.,4174.-z)*(1.-smoothstep(1.,2750.,x))*.027;
	float voile=smoothstep(3112.,5021.,6897.-z);
	vec2 v=p.xz-vec2(2365.,2437.);
	float bande=smoothstep(84.,1912.,-v.y)*(1.-smoothstep(410.,1980.,abs(v.x)));
	vec3 lumiere=vec3(.407,.859,.944)*.43+vec3(.575,.604,.573)*.537;
	float ecrin=smoothstep(.062,.371,p.y)*(1.-smoothstep(5.33,6.37,p.y));
	float rue_fine=maison*(1.-vert)*(1.-ecrin)*smoothstep(-3.,.299,p.y);
	float lumiere_rue=grain(p.xz*.000826)*.062+rue_fine*.126;
	ton+=vec3(.236,.213,.221)*maison*lumiere_rue;
	ton=mix(ton,sous*vec3(.733,.896,.852)+vec3(.066,.043,.039),toit*argile*maison*.587);
	// Les enduits chaulés du quartier reflètent le ciel. Garder aux terres
	// cuites leur valeur propre au voisinage des acrotères de même teinte.
	float couleur_mur=maison*(1.-vert)*smoothstep(1.86,5.13,p.y);
	float plafond=maison*(1.-vert)*smoothstep(4.09,8.2,p.y);
	float auvent=clamp(.05+.822*toit+.084*n.y,.0,1.);
	vec3 platre=vec3(.739,.756,.681)*(.657+.547*valeur(sous)+.115*ciel_ouvert);
	vec3 tuiles=vec3(.61,.188,.072)*(.172+1.414*valeur(sous));
	ton=mix(ton,mix(tuiles,platre,brique),plafond*auvent*.597);
	ton+=vec3(.014,.028,.021)*couleur_mur*(1.-toit);
	ton+=vec3(.031,.01,.004)*tige*couleur_mur;
	ton=mix(ton,ton*vec3(.852,.904,.912)+vec3(.027,.051,.056),(.081+.809*soleil_haut)*argile*maison);
	ton=mix(ton,vec3(.637,.563,.439)*(.684+valeur(sous)*.466),maison*(1.-vert)*fenetre(p.y,-.211,.543,.72)*.048);
	vec3 chaux=mix(vec3(.021,.032,.056),vec3(.207,.188,.176),smoothstep(.166,.593,valeur(sous)));
	chaux+=vec3(.02,.057,.091)*smoothstep(.126,.528,valeur(diffus));
	ton=mix(ton,mix(vec3(.024,.031,.047)+.046*diffus,chaux,smoothstep(.417,5.61,p.y)),maison*(1.-vert)*(1.-toit)*.826);
	ton=mix(ton,vec3(.783,.86,.801)*(.139+.816*valeur(sous))+.17*sous,maison*toit*brique*.503);
	ton=mix(ton,vec3(.072,.268,.086)*(.447+.671*valeur(sous)),bosquet*(1.-vert)*(1.-eau)*(1.-smoothstep(2.4,4.4,p.y))*.417);
	ton=mix(ton,vec3(.723,.673,.586)*(.861+.619*valeur(sous)),fenetre(x,209.,228.,2.)*fenetre(z,3950.,4161.,13.)*(1.-smoothstep(.508,2.38,p.y))*.899);
	float ile=eau*fenetre(p.y,-1.106,.013,.081);
	ton=mix(ton,vec3(.156,.311,.043)*(.836+grain(p.xz*.011)*.666),ile*.824);
	float allee=eau*fenetre(z,4053.,4068.,9.2)*smoothstep(-.58,-.33,p.y)*(1.-smoothstep(1.37,1.85,p.y));
	ton=mix(ton,vec3(.934,.87,.688),allee*.571);
	float reflet=eau*(1.-smoothstep(-1.264,-1.053,p.y));
	ton=mix(ton,vec3(.049,.47,.424)*(.716+.405*grain(p.xz*vec2(.00091,.013)))+sous*.216,reflet*.837);
	ton+=vec3(.098,.279,.124)*reflet*pow(grain(p.xz*vec2(.00161,.0162)),4.);
	float lueur=aube+pow(1.-smoothstep(0.,964.,length(p.xz-vec2(2771.,2204.))),2.1)*.27;
	lueur+=.229*pow(1.-smoothstep(0.,218.,horloge),2.);
	lueur*=1.-.974*palais;
	lueur+=.392*bande;
	ton*=mix(.546,1.117,soleil_haut);
	ton=mix(ton,lumiere,(.002+.131*voile+.021*ciel_ouvert)*soleil_haut);
	float parvis=(1.-smoothstep(11.,13.,x))*fenetre(z,3267.,3293.,3.);
	float flanc=smoothstep(3280.,3361.,z)*place*fenetre(p.y,2.,55.,5.73);
	float hauts=fenetre(p.y,57.,69.,.761);
	float bronze=smoothstep(.03,.89,valeur(sous));
	ton=mix(ton,ton*.366+vec3(.129,.138,.119),flanc*(1.-galerie)*.814);
	ton=mix(ton,ton*vec3(.907,1.011,.776)+vec3(.164,.193,.111)*bronze,parvis);
	ton=mix(ton,mix(vec3(.114,.077,.046),vec3(.938,.911,.834),smoothstep(.417,.768,valeur(sous))),hauts*parvis);
	ton=mix(ton,ton*vec3(.27,.317,.204),galerie*(1.-smoothstep(12.,17.9,p.y))*.813);
	ton+=vec3(.67,1.49,1.34)*(lueur+.144*voile)*soleil_haut;
	// Du jardin, l'intrados des grandes galeries passe à l'ombre.
	float sud=smoothstep(3142.,3198.,z);
	float traversee=fenetre(horloge,198.,232.,2.);
	float sommet=mix(27.5,44.1,sud);
	float y_tour=p.y/sommet;
	float fleche=atan(p.x-2834.,p.z-3062.)*100./TAU;
	float pilier=1.-smoothstep(.052,.124,abs(fract(fleche)-.5));
	float sol_intra=1.-smoothstep(.042,.183,y_tour);
	float ombre=traversee*(1.-avenue)*(1.-palais)*(1.-sol_intra*.654);
	float clef=smoothstep(.661,.761,y_tour);
	float relief=1.-smoothstep(.87,.916,y_tour);
	vec3 structure=mix(vec3(.051,.061,.041),vec3(.209,.162,.083),clef);
	structure=mix(structure,vec3(.829,.649,.383)*(.484+valeur(sous)*.678),pilier*(1.-sol_intra));
	structure=mix(structure,vec3(.816,.747,.564),fenetre(y_tour,.716,.842,.027)*sud*.634);
	structure=mix(structure,vec3(.288,.054,.023)*(.657+.598*valeur(sous)),1.-relief);
	ton=mix(ton,structure,ombre*.618);
	ton=mix(ton,vec3(.053,.081,.052)+.138*ton,place*(1.-traversee)*(1.-parvis)*fenetre(p.y,1.46,6.357,.77)*.581);
	ton=mix(ton,vec3(.088,.098,.067)+ton*.227,parvis*(1.-smoothstep(-.01,2.21,p.y))*.836);
	ton=mix(ton,vec3(.187,.244,.268),.17*(1.-soleil_haut));
	ton=mix(ton,0.666*ton+vec3(.274,.307,.324)*valeur(ton),.793-.267*soleil_haut);
	ton+=vec3(.021,.017,.024)*tige*(1.-soleil_haut);
	float mur_fer=fenetre(z,2699.,3073.,21.)*(1.-smoothstep(143.,175.,x))*smoothstep(1.,8.,p.y);
	ton=mix(ton,ton*vec3(.072,.157,.142)+vec3(.011,.026,.014),mur_fer*soleil_haut);
	ton*=1.-.516*(1.-soleil_haut)*mur_fer;
	ton+=vec3(.074,.224,.197)*soleil_haut*maison*(.037+.844*toit)*(1.-smoothstep(283.,1224.,p.x-2834.));
	ton+=vec3(.006,.011,.017)*soleil_haut*maison*(1.-smoothstep(227.,948.,x));

	vec3 ombre_portee=vec3(.007,.062,.003)*(.443+.636*grain(p.xz*.00743));
	float plantation=fenetre(z,3882.,4247.,19.43)*(1.-smoothstep(277.,298.,x))*(1.-eau);
	ton=mix(ton,ombre_portee+ton*.189,plantation*(1.-avenue)*.826);
	vec3 final=mix(base,ton,quartier);
	final+=vec3(.087,.273,.249)*(1.-quartier)*soleil_haut*smoothstep(1638.,2861.,d);

	float ete_actif=smoothstep(862.,1984.,d)*soleil_haut;
	vec3 rayons=ete(oeil,r,d,p,x)*ete_actif;
	final+=rayons*.62;
	float degrade=1.-smoothstep(.008,.113,-r.y);
	vec2 azur=r.xz/(1.498+r.y);
	float coton=grain(azur*.96+vec2(.000087*TIME,.106))*.734+.266*grain(r.xy*5.176);
	final=mix(final,vec3(.172,.814,.851)*(.867+.664*coton)+vec3(.087,.211,.147),degrade*soleil_haut*.77);
	float brume_sol=smoothstep(2086.,3542.,d)*.164;
	if (r.y<.0) final+=vec3(.083,.063,.071)*brume_sol*soleil_haut;
	// Éviter la scintillation de chaque rive de tuile à des kilomètres.
	float altitude=fenetre(z,1721.,5038.,294.);
	float fond=smoothstep(2287.,4913.,d);
	float recul=altitude*maison*(1.-mur_fer)*(.041+.147*soleil_haut);
	final=mix(final,final*.855+.296*brouillard,recul);
	final=mix(final,final*vec3(.784,1.08,1.06)+vec3(.008,.113,.093),soleil_haut*fond);
	final+=vec3(.029,.033,.031)*soleil_haut*maison*altitude*toit;
	final=mix(final,final*vec3(.739,.756,.63)+vec3(.029,.033,.011)*grain(p.xy*.04),crete*soleil_haut*.6);
	float mur_bas=fenetre(rho,4640.,5148.,122.)*fenetre(p.y,-186.,-3.,3.);
	final=mix(final,vec3(.038,.062,.032)+sous*.046,soleil_haut*mur_bas);
	float teinte=grain(floor(p.xz/26.)*.1451);
	float face_argile=smoothstep(1.307,1.991,sous.r/max(.052,sous.g));
	vec3 tuile=vec3(.456,.11,.041)*(.647+teinte*.421);
	float faubourg=maison*altitude*(1.-vert)*smoothstep(4.23,7.618,p.y);
	final=mix(final,tuile*.67+final*.319,faubourg*face_argile*.449);
	final=mix(final,final*vec3(.867,.852,.749)*(.831+.317*teinte),faubourg*(1.-face_argile)*.816);
	final=mix(final,final*vec3(.87,1.116,.937)+vec3(.121,.148,.045),soleil_haut*place*.705);
	float jardin=fenetre(z,3899.,4226.,39.)*(1.-smoothstep(240.,316.,x));
	final+=vec3(.006,.061,.041)*jardin*eau;
	final*=1.-.311*(1.-soleil_haut)*jardin*vert;
	float pignon=fenetre(z,3961.,4122.,7.)*fenetre(2834.-p.x,121.,174.,8.)*smoothstep(.12,12.7,p.y);
	final+=vec3(.029,.006,.003)*pignon;
	// Un halo étroit tire le regard jusqu'au point où la lumière touche le dôme.
	vec3 axe_fer=vec3(2834.,63.4,2805.)-oeil;
	vec3 dist_fer=length(axe_fer)*r-axe_fer;
	float rayon_fer=length(dist_fer.xy);
	float clair=exp(-rayon_fer*.037)*smoothstep(length(axe_fer)-146.,length(axe_fer)-22.,d);
	final+=vec3(.616,1.26,1.127)*soleil_haut*clair;
	float coeur=fenetre(z,2994.,3069.,9.)*(1.-smoothstep(17.,25.,x));
	final=mix(final,final*1.173+vec3(.182,.147,.122),coeur*(1.-soleil_haut)*fenetre(p.y,6.,40.,1.4));
	float pont=fenetre(z,4927.,5001.,2.14)*(1.-smoothstep(15.,18.,x))*fenetre(p.y,-3.69,.85,.411);
	final=mix(final,vec3(.96,.883,.668)*(.747+.77*grain(p.xz*.08)),pont*.878);
	float herbe=fenetre(rho,4934.,4999.,2.)*fenetre(p.y,-2.59,-1.019,.289)*(1.-pont);
	final=mix(final,vec3(.193,.482,.063)*(.528+grain(p.xz*.015)),herbe*.842);
	float voussure=length(vec2(x,(p.y-23.)*1.32));
	float creux=fenetre(z,4911.,4943.,5.)*fenetre(voussure,14.,27.,1.441)*smoothstep(19.,31.,p.y);
	final*=1.-creux*.58;
	final=mix(final,final*vec3(.953,.872,.819)+vec3(.047,.031,.011),soleil_haut*maison*(1.-fond)*.819);
	// Lumière rasante entre les deux pointes. Les verrières restent
	// visibles en contre-jour malgré le trajet dans la brume de la ville.
	float cloche=mur_fer*smoothstep(9.,27.,p.y);
	float hauteur=1.-smoothstep(77.,123.,p.y);
	float garde=fenetre(z,2872.,3060.,13.)*smoothstep(.76,3.713,p.y)*(1.-smoothstep(69.,95.,x));
	final=mix(final,vec3(.043,.194,.141)+sous*vec3(.151,.178,.117)+vec3(.237,.418,.341)*clair,
		cloche*soleil_haut*(.593+.244*(1.-hauteur)));
	final+=vec3(.513,.521,.431)*place*soleil_haut*pow(1.-smoothstep(.0,201.,horloge),2.);
	final=mix(final,vec3(.979,.83,.641)*(.973+valeur(sous)*.21),voie*soleil_haut*(1.-bosquet)*.56);
	final=mix(final,vec3(.001,.027,.046)+final*vec3(.157,.244,.268),flanc*(1.-galerie)*(1.-parvis)*(1.-soleil_haut)*.704);
	final=mix(final,final*vec3(.872,.832,.758),faubourg*(1.-soleil_haut)*.677);
	// Le fût, la coupole et ses deux épingles ont chacun un galbe réel.
	// N'utiliser la normale de la calotte que sur le métal de ce volume.
	vec3 axe_dome=p-vec3(2834.,41.22,2774.);
	float courbe=1.-smoothstep(.758,2.38,abs(length(axe_dome*vec3(1.,1.069,1.))-29.62));
	float dome=courbe*smoothstep(40.61,42.01,p.y)*garde;
	float cintrage=clamp(dot(normalize(axe_dome),normalize(vec3(-.197,.913,.51))),0.,1.);
	vec3 email=vec3(.011,.107,.079)+vec3(.347,.68,.56)*pow(cintrage,4.4);
	float lumiere_fer=pow(cintrage,11.46);
	float fleches=fenetre(x,38.,51.,1.216)*fenetre(z,3013.,3045.,4.)*smoothstep(30.,48.,p.y);
	float rotonde=fenetre(z,2995.,3052.,9.)*(1.-smoothstep(15.,24.,x))*smoothstep(1.,6.,p.y);
	final=mix(final,vec3(.024,.135,.133)+sous*.182,garde*soleil_haut*.541);
	final=mix(final,vec3(.007,.067,.067)+sous*.366,fleches*soleil_haut*.91);
	final=mix(final,email+vec3(.927,.974,.824)*lumiere_fer,dome*soleil_haut*.933);
	final=mix(final,sous*.389+vec3(.517,.762,.606),soleil_haut*rotonde*.374);
	float pelouse=fenetre(z,3491.,3518.,2.12)*(1.-smoothstep(39.,53.,x))*fenetre(p.y,-1.,.276,.681);
	final=mix(final,vec3(.514,.482,.428)*mix(.636,1.938,soleil_haut),pelouse);
	float soir_pierre=(1.-soleil_haut)*place*fenetre(p.y,-.93,.726,.42);
	final=mix(final,sous*.16+vec3(.393,.363,.321),soir_pierre*.484);
	vec3 rues=clamp(final,vec3(.014,.019,.036),vec3(1.));
	float alentours=clamp(altitude*soleil_haut*(1.-palais)*(1.-place)*smoothstep(2751.,4260.,d)*maison,0.,1.);
	vec3 sec=rues*vec3(1.126,.987,.922);
	final=mix(final,sec*vec3(1.,.755,.791)+vec3(.033,.011,.029),alentours*(1.-smoothstep(3061.,3725.,z))*.829);
	// Réponse des cours à la couleur du ciel et des corniches voisines.
	float centre_ville=(1.-soleil_haut)*maison*altitude;
	float clair_mur=centre_ville*(1.-vert)*(1.-toit)*smoothstep(.231,3.892,p.y);
	float au_jour=clamp(valeur(diffus)*.851+valeur(sous)*.181,.0,1.);
	final+=vec3(.137,.151,.117)*au_jour*clair_mur;
	final+=vec3(.014,.019,.016)*centre_ville;
	final=mix(final,final*vec3(.835,.789,.707)+vec3(.026,.028,.027),face_argile*centre_ville*.701);
	float traversee_lac=eau*(1.-soleil_haut);
	final=mix(final,final*vec3(.927,.843,.653),traversee_lac*.871);
	final+=vec3(.014,.053,.026)*traversee_lac*grain(vec2(p.x*.0021,p.z*.045));
	float mur_ville=fenetre(p.y,.641,69.,2.6)*crete;
	final+=vec3(.015,.083,.012)*mur_ville*soleil_haut*(.921+.48*grain(p.xy*.0024))*(.33+.67*smoothstep(42.,65.,x));
	final+=vec3(.024,.082,.021)*soleil_haut*herbe;
	float voile_lointain=soleil_haut*smoothstep(3660.,5814.,d);
	final+=vec3(.163,.247,.188)*voile_lointain*altitude*(1.-garde);
	final+=vec3(.043,.079,.077)*cloche*soleil_haut*(1.-dome);
	final=mix(final,final*vec3(.747,.989,.974)+vec3(.043,.024,.016),voile_lointain*.79);
	// Conserver la chaleur de la tuile sous le reflet bleu des parements.
	float joint=grain(p.xz*.161);
	float creme=toit*(1.-face_argile);
	final*=1.+(.226*joint-.096)*centre_ville*creme;
	final=mix(final,vec3(.093,.093,.069)+.189*sous,ombre*relief*(1.-pilier)*(1.-sol_intra)*(1.-soleil_haut)*.544);
	final=mix(final,vec3(.01,.033,.021)+final*.334,centre_ville*vert*.751);
	final=mix(final,final*vec3(1.05,1.038,.947)+vec3(.037,.017,.007),centre_ville*creme*.658);
	float recul_fer=1.-smoothstep(42.,186.,x);
	final+=soleil_haut*vec3(.054,.078,.056)*recul_fer*fenetre(z,2428.,3186.,317.);
	final=mix(final,final*1.287-vec3(.071,.098,.043),mur_ville*soleil_haut*.639);
	float matinal=soleil_haut*max(voie,place);
	final+=vec3(.103,.187,.047)*matinal*grain(p.xz*.086);
	float parcelles=maison*fenetre(z,1365.,4916.,117.)*smoothstep(1483.,2172.,d);
	if(parcelles>.001) {
		float pas=clamp(PROJECTION_MATRIX[0][0]/max(1.,d),.58/VIEWPORT_SIZE.x,2.44/VIEWPORT_SIZE.x);
		vec3 corniche=cour_et_chaperon(p,SCREEN_UV,pas,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX);
		final=aerien_de_la_cite(final,p,n,soleil_haut,parcelles,vert,d,sous,corniche);
	}
	if(eau>.0){
		vec2 rive=vec2(p.x-2834.,z);
		if(reflet>.0){
			vec3 nappe=miroir_de_la_loge(final,rive,r);
			final=mix(final,nappe,reflet);
		}
		// Les îlots interrompent le reflet. La passerelle suit les mêmes
		// deux alignements que le trajet du plateau.
		float prairie=ile*(1.-smoothstep(.09,.31,p.y));
		float plante=grain(p.xz*.00273);
		vec3 pelouse_lac=mix(vec3(.036,.103,.015),vec3(.168,.284,.064),smoothstep(.154,.713,plante));
		final=mix(final,pelouse_lac,prairie*.867);
		final*=1.-.331*vert*eau;
		float verre=fenetre(rive.x,-162.,-118.,1.4)*fenetre(z,4050.,4073.,1.8);
		if (verre>.0) {
			float tuile_p=smoothstep(25.46,27.28,p.y);
			float trumeau=smoothstep(.367,.465,abs(fract((rive.x+140.)/7.)-.5));
			vec3 vitre=mix(vec3(.103,.203,.194),vec3(.529,.478,.356),trumeau);
			vec3 parc=mix(vitre,vec3(.286,.079,.031)*(.71+.327*grain(p.xz*.0161)),tuile_p);
			final=mix(final,parc,verre*smoothstep(7.46,9.113,p.y)*.86);
		}
	}
	float aile=fenetre(z,3896.,4233.,3.331)*(1.-smoothstep(196.,269.,x));
	float frondaisons=aile*(1.-eau)*(1.-avenue);
	final=mix(final,vec3(.01,.033,.016)+final*vec3(.213,.282,.113),frondaisons*.796);
	final+=vec3(.039,.081,.017)*frondaisons*vert*smoothstep(3.,17.,p.y)*(.18+1.13*grain(p.xz*.0024));
	float allee_sud=avenue*(1.-aile)*(1.-smoothstep(1.476,5.4,p.y));
	final*=1.-.396*allee_sud*smoothstep(29.,39.,x);
	float couvert=avenue*(1.-aile)*smoothstep(1.6,4.737,p.y);
	final=mix(final,vec3(.017,.117,.016)*(.54+.84*grain(p.xz*.0121))+final*.137,couvert*vert);
	float fenetre_parvis=avenue*(1.-soleil_haut)*(1.-bosquet);
	final*=1.-.271*fenetre_parvis*smoothstep(32.,43.,x);
	float axe_pont=4058.+(p.x<2836.?-.03571:.03571)*(p.x-2836.);
	float marche=fenetre(p.x-2834.,-117.,113.,3.)*fenetre(p.y,-.31,.293,.074)*fenetre(z,axe_pont-1.144,axe_pont+1.144,.642);
	final=mix(final,vec3(.527,.368,.179),marche*.538);
	float rempart=crete*fenetre(p.y,.836,63.,1.081)*soleil_haut;
	final=mix(final,final*vec3(.848,.658,.79)+vec3(.038,.042,.016),rempart*.953);
	final+=vec3(.146,.079,.048)*smoothstep(61.,72.,p.y)*crete*soleil_haut;
	float faubourgs=(1.-soleil_haut)*ombre*(1.-smoothstep(.531,.946,y_tour));
	final=mix(final,vec3(.026,.043,.037)+final*.271,faubourgs*(1.-pilier)*.728);
	if(crete>.0 && soleil_haut>.001) {
		final=mix(final,eperons_du_sud(final,p,n,rho,x,z),soleil_haut*crete);
	}
	// Fond de place à l'ombre, haut du tambour et rayons sur les douves.
	float contrejour_palais=palais*soleil_haut;
	float portes_fer=fenetre(z,2931.,3087.,24.)*(1.-smoothstep(56.,109.,x));
	float cible_fer=contrejour_palais*portes_fer*fenetre(p.y,.641,112.,1.596);
	vec3 fut=vec3(.011,.078,.073)+vec3(.146,.201,.154)*clamp(valeur(sous)*2.,.0,1.1);
	vec3 clartes=vec3(.316,.628,.553)*clair+vec3(.097,.096,.076)*smoothstep(24.,36.,p.y);
	final=mix(final,fut+clartes,cible_fer*(1.-dome)*.797);
	final+=vec3(.231,.311,.28)*soleil_haut*dome*pow(cintrage,7.);
	final*=1.-.181*soir_pierre;
	final*=1.-.12*(1.-soleil_haut)*ombre*(1.-pilier);
	float halo_pierre=smoothstep(3421.,4482.,d)*soleil_haut;
	final+=vec3(.077,.19,.175)*halo_pierre*(1.-garde)*exp(-x*.0086);
	float ombre_jardin=bosquet*(1.-eau)*(1.-avenue);
	final=mix(final,final*vec3(.718,.765,.802)+vec3(.007,.008,.01),ombre_jardin*.884);
	final=mix(final,final*vec3(.966,.956,.86)+vec3(.003,.011,.003),eau*(1.-vert)*.811);
	// Les aiguilles restent distinctes de la calotte même vues de la porte.
	float hauteur_fer=fenetre(p.y,28.,92.,2.);
	float tours=fenetre(abs(x-41.68),-1.,4.399,.711)*fenetre(z,3021.3,3034.8,1.3);
	final=mix(final,final*vec3(.093,.183,.291)+vec3(.011,.026,.057),tours*hauteur_fer*soleil_haut*.954);
	final+=soleil_haut*vec3(.607,1.126,1.173)*clair*clair;
	final+=soleil_haut*vec3(.134,.116,.113)*cloche*pow(cintrage,7.)*dome;
	float est=soleil_haut*maison*smoothstep(-121.,416.,p.x-2834.)*(1.-smoothstep(3474.,4671.,d));
	final*=1.-vec3(.153,.162,.209)*est;
	// Mousse du parterre. Les allées ouest et sud restent visibles
	// dans la lumière réfléchie par le miroir du pavillon.
	float humide=aile*vert*(1.-avenue);
	final+=vec3(.009,.021,.011)*humide*(1.-eau);
	final+=vec3(.016,.052,.04)*eau*reflet;
	final*=1.-.184*rayon_fer/(rayon_fer+523.)*soleil_haut*voile_lointain;
	final+=rayons*.38;
	if (soleil_haut<.991) final+=irisation(oeil,r,d)*(1.-soleil_haut);
	final=mix(final,base,smoothstep(.13,.91,soir));
	ALBEDO=max(vec3(.001),final);
	ALPHA=zone;
}

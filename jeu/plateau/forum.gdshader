shader_type spatial;
// Cité du Départ. Lumière diffuse de la cour, métal martelé et seuil du Fer.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"
#include "res://plateau/cuivres.gdshaderinc"

vec3 verriere(vec3 oeil, vec3 r, vec3 dessous) {
	float h=r.y;
	float nuages=moutons(oeil,r);
	float haut=smoothstep(.116,.488,h+.223*(nuages-.51)+.028);
	float eclair=1.-smoothstep(.231,.813,h);
	float traits=smoothstep(.371,.814,nuages);
	float rides=moutons(oeil+vec3(91.,11.,-31.),normalize(r*vec3(1.,.616,1.)));
	vec2 stries=vec2(r.x*.137,r.y*.455)+vec2(.028*rides,.039*nuages);
	float marbrure=grain(stries)*.731+.269*grain(stries*3.037);
	float fissures=1.-smoothstep(.0,.049,abs(.502-marbrure));
	float nervures=.066*fissures+.111*smoothstep(.56,.85,marbrure);
	vec3 azur=mix(vec3(.037,.133,.226),vec3(.365,.722,.817),.27*rides+.521*nuages);
	vec3 matin=mix(vec3(.381,1.063,1.142),azur,haut);
	matin+=vec3(.171,.253,.227)*max(.0,eclair-.386);
	matin+=vec3(.076,.097,.083)*traits+vec3(.33,.352,.354)*haut*(marbrure-.51)+nervures*haut;
	matin+=vec3(.024,.087,.08)*(1.-smoothstep(.217,.718,h));
	matin*=1.-.533*smoothstep(.28,.769,h)*(1.-.77*nuages);
	matin=mix(matin,dessous*vec3(.62,1.12,1.24),.023+.065*haut);
	float coulures=grain(vec2(.113*r.x+.021*rides,.774*h+.044*nuages));
	matin+=vec3(.042,.106,.091)*(1.-smoothstep(.162,.525,h));
	matin*=.985-.138*smoothstep(.275,.527,h)+(.426*coulures-.196)*haut;
	vec2 etendue=vec2(r.x*.129,r.y*.804)+.03*nuages;
	float panaches=.729*grain(etendue)+.271*grain(2.13*etendue+.023*nuages);
	float gloire=smoothstep(.393,.736,panaches+.032*fissures);
	vec3 canopee=mix(vec3(.101,.282,.543),vec3(.495,.762,.888),gloire);
	canopee+=vec3(.08,.121,.113)*(marbrure-.519)+.106*fissures*panaches;
	matin=mix(matin,canopee,.696*smoothstep(.32,.709,h));
	float transparence=smoothstep(.331,.53,h);
	matin=mix(matin,vec3(.386,.732,.888)+.193*(gloire-.29),.327*transparence);
	matin*=1.-.199*exp(-abs(h-.561)*8.22)*smoothstep(.441,.882,panaches);
	vec2 pente=r.xy*vec2(.237,1.083)+vec2(.022*rides,.013*nuages);
	float nuage_haut=grain(pente);
	float plumes=smoothstep(.372,.71,nuage_haut+.177*(grain(1.9*pente)-.57));
	float aurore=1.-smoothstep(.471,.504,h);
	matin*=1.-.191*aurore*smoothstep(.314,.486,h);
	matin+=vec3(.078,.132,.065)*plumes*(1.-smoothstep(.366,.745,h));
	matin*=1.-vec3(.183,.138,.049)*smoothstep(.681,.77,h)*plumes;
	// Percées bleu turquoise au-dessus du palais. Les petites nappes
	// d'écume du ciel ont une orientation distincte de la corniche.
	float nord=1.-smoothstep(.831,.994,r.z+1.);
	float haut_nord=smoothstep(.227,.681,h+.054*(fissures-.49));
	vec2 passe=vec2(r.x+.127*r.y,r.y-r.x*.147)*vec2(.781,1.94);
	float masse=grain(passe+.193*panaches);
	float chapelet=smoothstep(.377,.766,.371*grain(passe*3.48)+.449*masse+.18*gloire);
	vec3 azur_haut=mix(vec3(.114,.351,.574),vec3(.692,1.042,1.151),chapelet);
	azur_haut+=.133*vec3(.74,1.021,1.102)*smoothstep(.662,.952,fissures+.21*masse);
	matin=mix(matin,azur_haut,nord*haut_nord*.652);
	matin*=mix(vec3(1.),vec3(.827,1.09,1.066),nord);
	// À l'ouest, le ciel bleu s'éclaircit vers la découpe des arcades.
	float couchant=smoothstep(.128,.68,-r.x)*smoothstep(.262,.642,h);
	vec3 lavande=mix(vec3(.119,.218,.526),vec3(.734,.917,1.173),.613*gloire+.387*chapelet);
	lavande+=vec3(.23,.18,.214)*(panaches-.41)+.118*fissures;
	matin=mix(matin,lavande,.71*couchant);
	float feu=clamp(.25+.45*r.x-.371*h+.076*(nuages-.5),0.,1.);
	float ambre=clamp(1.094+(.443*r.x-.963*h)+.097*(nuages-.5)+.082*(rides-.45),.03,1.);
	float front=smoothstep(.518,.869,h-.304*r.x+.059*(nuages-.5));
	ambre=mix(ambre,ambre*.761+.123,.341*front);
	vec3 orage=mix(vec3(.061,.055,.057),vec3(.423,.113,.046),smoothstep(.208,.653,ambre));
	vec3 cuivre=mix(orage,vec3(1.175,.273,.012),smoothstep(.396,.807,ambre));
	cuivre+=vec3(.29,.489,.048)*smoothstep(.083,.384,feu);
	cuivre+=vec3(.047,.046,.023)*smoothstep(.676,.902,nuages)+nervures*vec3(.867,.535,.264);
	cuivre*=.82+.259*rides;
	cuivre+=vec3(.109,.13,.076)*(1.-front)*smoothstep(.123,.826,ambre)*(.76+.18*rides);
	cuivre*=mix(vec3(1.),vec3(.92,.951,.59),smoothstep(.376,.789,ambre));
	cuivre+=vec3(.799,.731,.323)*max(0.,fissures-.4)*.123;
	vec3 graphite=vec3(.046,.044,.036)+vec3(.174,.132,.093)*(.476*plumes+.396*nuages);
	cuivre=mix(cuivre,graphite,.767*front*front);
	cuivre+=vec3(.073,.057,.032)*plumes*(1.-smoothstep(.1,.323,ambre));
	return mix(matin,cuivre,soir);
}

// Eclat de la feuille d'étain, vu à travers la brume de la place.
// Les rayons s'arrêtent aux montants et varient avec la distance.
vec3 eclat(vec3 oeil,vec3 r,float d) {
	vec3 foyer=mix(vec3(2834.47,62.346,2791.83),vec3(2843.28,44.389,2807.61),soir);
	vec3 q=foyer-oeil;
	float l=max(.01,length(q));
	vec3 a=q/l;
	float k=dot(r,a);
	vec3 delta=(r-a)*l;
	float rayon=length(delta);
	float visible=smoothstep(l-7.9,l-2.6,d)*smoothstep(.24,.89,-r.z);
	visible*=smoothstep(2815.,2862.,oeil.z)*(1.-smoothstep(28.,67.,oeil.y));
	float angle=atan(delta.x+.001,delta.y+.001);
	float star=pow(abs(cos(3.*angle+.183)),67.)*.183+pow(abs(sin(angle-.034)),63.)*.184;
	star+=pow(abs(sin(29.*angle+.74)),5.)*.053+pow(abs(sin(12.*angle+.24)),6.)*.07;
	float arc=exp(-rayon*.082);
	float v=arc*(.263+star*(1.053+.781*soir))+exp(-rayon*.19)*.397+exp(-rayon*rayon*.037)*.932;
	vec3 ton=mix(vec3(.964,1.041,.891),vec3(2.151,1.119,.135),soir);
	vec3 second=vec3(2834.31,46.13,2807.82)-oeil;
	float point=length(second);
	float reflet=length(r*point-second);
	float vu=smoothstep(point-5.3,point-2.6,d)*smoothstep(2815.,2862.,oeil.z);
	float etincelle=exp(-reflet*.164)*.322+exp(-reflet*reflet*.015)*.347;
	float rayon_fin=pow(abs(cos(13.*angle-.197)),73.)*.362;
	float soleil_couche=exp(-rayon*.151)*rayon_fin*soir;
	v+=soleil_couche;
	float masque=smoothstep(27.,71.,point)*(1.-smoothstep(28.,67.,oeil.y));
	float aveuglant=exp(-rayon*.273)*1.04+exp(-rayon*rayon*.33)*3.096+arc*star*1.93;
	return ton*((v*(.754-.266*soir)+soir*aveuglant)*visible*smoothstep(.986,1.,k)+etincelle*vu*masque*(1.-.993*soir));
}

vec3 galerie(vec3 base, vec3 p, vec3 n, float d, float x) {
	float retraite=abs(p.z-2781.52);
	float brume=exp(-max(.0,p.y-.316)*.584);
	float pieds=1.-smoothstep(1.59,1.846,p.y);
	float garde=(1.-smoothstep(.367,.441,abs(x-7.513)))*pieds;
	float piliers=fenetre(x,8.48,10.731,.34)*fenetre(p.z,2766.07,2799.69,.23);
	float relief=grain(p.zy*.146+.021*p.x);
	float nervure=grain(p.zy*.527+relief*.132);
	float patine=grain(p.zy*.033+nervure*.038);
	float fonte=grain(p.zy*1.038+.067*nervure);
	float haut=1.-smoothstep(3.21,10.48,p.y);
	float halo=1.-smoothstep(1.19,7.63,abs(p.z-2786.515));
	float jour=smoothstep(2796.892,2797.67,p.z);
	// Les grandes colonnes prennent la lumière du sud. Adoucir le reflet
	// d'une facette à la suivante sans modifier les moulures des pieds.
	float axe=min(abs(p.z-2767.75),abs(p.z-2776.93));
	axe=min(axe,min(abs(p.z-2786.515),abs(p.z-2795.6)));
	// Le dernier retour prend le jour sur son flanc en arrivant de l'allée.
	axe=mix(axe,abs(p.z-2797.948)*1.25,jour);
	float eclaire=mix(abs(n.x),1.-smoothstep(.013,1.251,axe),.883*fenetre(p.y,1.683,18.16,.393));
	float fonderie=(.379*nervure+.196*relief+.218*patine+.207*fonte);
	float echelle=clamp(.981+(fonderie-.49)*2.371,.211,1.677);
	vec3 marbre=vec3(.123,.129,.143)*(.092+.908*eclaire)*echelle;
	marbre*=max(.361+.639*halo,jour*.831)*(.031+.969*haut);
	vec3 sombre=base*vec3(.049,.046,.039)+vec3(.004,.004,.006);
	sombre+=marbre*piliers*(.75+.25*smoothstep(.23,1.32,p.y));
	sombre+=vec3(.009,.009,.011)*echelle*piliers*haut;
	// L'autre rang reçoit la lueur basse du vestibule et l'éclat des bagues.
	float rang=min(abs(p.z-2769.647),abs(p.z-2777.58));
	rang=min(rang,min(abs(p.z-2780.18),min(abs(p.z-2787.995),abs(p.z-2795.168))));
	float rebord=fenetre(p.y,10.462,10.981,.087);
	float file_haute=fenetre(x,10.723,12.122,.086)*fenetre(p.z,2768.7,2797.212,.37);
	file_haute*=1.-smoothstep(.73,.923,rang-.309*rebord);
	float bleui=pow(abs(n.x),1.847);
	float lueur=exp(-retraite*.077)*(.343+.657*haut);
	sombre+=vec3(.019,.02,.024)*file_haute*echelle*(.362+.638*bleui)*(.1+.921*haut+.284*rebord);
	sombre+=vec3(.018,.014,.017)*lueur*(.212+2.128*brume);
	sombre+=vec3(.024,.026,.057)*brume*(.39+.61*smoothstep(3.,16.,d));
	float brume_lointaine=smoothstep(10.,15.17,d)*exp(-max(.0,p.y-.15)*.177);
	sombre+=vec3(.021,.017,.027)*brume_lointaine;
	vec3 rampe=base*vec3(.073,.073,.083)+vec3(.009,.009,.017);
	float profil=fenetre(p.y,1.417,1.54,.02);
	rampe+=vec3(.056,.057,.086)*smoothstep(1.443,1.562,p.y)*(.57+.43*bleui)*(.81+.19*echelle);
	rampe*=1.-.39*profil;
	rampe+=vec3(.043,.038,.057)*brume*(1.-smoothstep(.42,.582,p.y));
	sombre=mix(sombre,rampe,garde);
	float dallage=1.-smoothstep(.37,.444,p.y);
	return mix(sombre,sombre*.312+base*.461,dallage);
}

// Dalles des deux parvis. Les dalles cintrées sont taillées en secteurs
// concentriques. La largeur des joints reste exprimée en mètres.
vec2 pavage(vec2 uv,vec2 coord,float portee) {
	float g=grain(coord*.618+vec2(.342,.13));
	float h=grain(coord*.872+vec2(.171,.28));
	uv+=vec2(.026*(g-.46),.041*(h-.52));
	uv.x+=.5*mod(floor(uv.y),2.);
	vec2 id=floor(uv);
	float lot=grain(id*.019+vec2(.38,.09));
	float nuance=grain(id*.087);
	float tache=fract(52.982*fract(dot(id,vec2(.16543,.351921))));
	// Lissage du bord, y compris au joint de deux rangs décalés.
	vec2 pixel=max(vec2(.0001),vec2(portee*.0022,abs(fwidth(uv.y))));
	vec2 bord=abs(fract(uv)-.5);
	vec2 bordure=vec2(.485,.467)+.022*(nuance-.514)+.016*(g-.476);
	vec2 joint=smoothstep(bordure-pixel*.49,bordure+pixel*.6,bord);
	vec2 rive=smoothstep(bordure-pixel*.49-.038,bordure-pixel*.13,bord);
	float raie=max(joint.x,joint.y)*(1.-smoothstep(.082,.56,pixel.y));
	float biseau=max(rive.x,rive.y)*(1.-smoothstep(.084,.27,pixel.y));
	float lit=(.246+1.092*lot+.528*nuance+.173*(h-.61)+.452*(tache-.521));
	lit+=biseau*(fract(uv.y)-.45)*.209;
	return vec2(lit,raie);
}
vec3 dalle(vec3 base, vec3 p, float d, float x) {
	vec2 centre=p.xz-vec2(2834.,3062.);
	float r=length(centre);
	vec2 axe=p.xz-vec2(2834.,2888.482);
	float rayon_pave=length(axe);
	float bloc=fenetre(rayon_pave,1.636,14.31,1.8);
	// Une longueur constante pour chaque assise. Tour complet en un
	// nombre entier de blocs pour que l'ultime joint retrouve le premier.
	float angle=atan(axe.x+.0001,-axe.y+.0001);
	float rang=rayon_pave/.398;
	float nb=floor((floor(rang)+.5)*2.117+.5);
	vec2 arc=vec2(angle*nb*.15915494,rang);
	vec2 uv=vec2(centre.x/1.055,-r/.466);
	vec2 champ=pavage(uv,p.xz,d);
	vec2 arcades=pavage(arc,p.xz,d);
	arcades.x=clamp(1.013+1.275*(arcades.x-1.018),.294,1.886);
	vec2 details=mix(champ,arcades,bloc);
	float raie=details.y*(.933-.561*smoothstep(5.41,12.41,d));
	float nuage=grain(p.xz*.092);
	float gris=dot(base,vec3(.281,.607,.112));
	float surface=details.x*(.887+.205*nuage)*(.741+.45*clamp(gris,0.,.925));
	float gorge=1.-smoothstep(14.,21.,x);
	float jour=1.-smoothstep(2788.,2818.,p.z);
	float auvent=smoothstep(199.68,206.,r)*(1.-gorge*smoothstep(2749.,2784.,p.z));
	float proche=1.-smoothstep(3040.,3045.,p.z);
	float bordure=(1.-smoothstep(.26,2.,abs(r-191.2)))*(1.-gorge);
	float chanfrein=.5+.5*cos(r*4.8+.28*(nuage-.5));
	float seuil=fenetre(p.z,2801.,2871.,12.)*gorge;
	float allee=fenetre(p.z,2811.,2904.,12.)*(1.-smoothstep(5.,19.,x));
	float teinte=smoothstep(2.4,18.,d)+.057*(nuage-.5);
	vec3 pierre=mix(vec3(.424,.568,.467),vec3(.616,.786,.547),teinte);
	vec3 ivoire=pierre*surface*(1.-.647*raie)*(.86+.26*allee+.37*seuil);
	ivoire*=1.-.31*bordure*(.6+.4*chanfrein);
	ivoire=mix(ivoire,base*.447+vec3(.153,.212,.126)*(1.-.71*raie),.139);
	ivoire*=1.-.714*auvent;
	float pieds=length(vec2(x-19.283,p.z-2858.01));
	float feuille=length(vec2(x-17.968,(p.z-2824.)*.52));
	ivoire*=.488+.512*smoothstep(2.04,5.87,pieds);
	ivoire*=.572+.428*smoothstep(2.54,8.33,feuille);
	ivoire*=.931+.069*smoothstep(.72,2.4,x);
	ivoire*=1.+.127*seuil;
	ivoire*=mix(vec3(1.),vec3(.777,.893,.758),bloc);
	float poussiere=grain(p.xz*.052);
	float ovale=smoothstep(38.,146.,r)*(1.-smoothstep(168.,196.,r));
	ivoire*=1.+ovale*(.186*(grain(centre*.018)-.5)+.067*(poussiere-.5));
	ivoire*=1.+.117*bloc-.061*allee;
	// Les bords de l'ombre s'écartent sur l'allée, dans l'axe du passage.
	// La transition suit les assises. Elle ne suit pas le regard.
	float recul_dalle=max(.0,2882.984-p.z);
	float largeur=2.234+1.213*recul_dalle;
	float sombre=bloc*smoothstep(2872.43,2878.925,p.z)*(1.-smoothstep(2883.089,2887.875,p.z));
	float cote=smoothstep(.254,1.013,(x+.135*(nuage-.51))/largeur);
	float rayon_ombre=1.-smoothstep(5.71,12.42,x+.451*(poussiere-.5));
	float aile=cote*(.292+.564/(1.+pow(recul_dalle*.718,1.674)))*rayon_ombre;
	// Éclaircie diffuse du calcaire lointain, sans déplacer les ombres.
	aile*=1.-.913*smoothstep(12.88,52.,d);
	vec3 reflets=mix(vec3(1.258,1.156,1.238),vec3(1.109,.832,1.127),cote);
	ivoire*=mix(vec3(1.),reflets*(1.-aile),sombre);
	ivoire+=vec3(.001,.002,.013)*aile*sombre;
	ivoire*=1.-.32*exp(-abs(p.z-2827.394)*2.12)*(1.-smoothstep(5.62,7.32,x));
	ivoire*=1.+.128*fenetre(p.z,2853.,2881.,8.)*gorge*smoothstep(4.,12.,d);
	vec3 cuivre=base*vec3(1.747,.986,.886)*(.849+.31*surface);
	cuivre+=vec3(.14,.044,.017)*(.79-.76*auvent);
	cuivre*=1.-.48*raie;
	vec3 fin=mix(ivoire,cuivre,soir);
	return mix(base,fin,proche*(1.-jour)*(1.-smoothstep(136.,173.,abs(centre.x))));
}

vec3 palais(vec3 base, vec3 p, vec3 r, float d, vec3 n, float x) {
	float rayon=length(p.xz-vec2(2834.,2774.));
	float porche=fenetre(p.z,2807.24,2810.57,.352)*(1.-smoothstep(9.89,10.64,x));
	float blanc=porche*smoothstep(19.3,20.056,p.y);
	float fut=porche*fenetre(x,7.218,8.795,.29);
	float lune=fenetre(p.y,41.2,68.79,.54)*(1.-smoothstep(29.62,30.23,rayon))*(1.-smoothstep(2801.16,2804.61,p.z));
	float haut=smoothstep(30.,64.1,p.y);
	float relief=grain(p.xy*.052+p.z*.019);
	float ronce=grain((p.xy+.7*p.zy)*.141);
	float eclaire=clamp(dot(n,normalize(vec3(-.338,.693,.487))),0.,1.);
	float fresque=smoothstep(12.,57.,d);
	float verre=fenetre(p.z,2804.38,2805.59,.131)*fenetre(p.y,31.,45.,1.02);
	vec3 mur=base*vec3(.234,.206,.139)*(.701+.366*relief);
	float encre=clamp(dot(base,vec3(.22,.68,.10)),.0,.73);
	mur+=vec3(.011,.013,.012)*(.447+.553*smoothstep(2.,21.,d));
	mur+=vec3(.015,.016,.012)*(1.-smoothstep(16.,32.,p.y))*(.36+.73*eclaire);
	mur=mix(mur,base*vec3(.343,.324,.213)+vec3(.013,.018,.012),verre*.8);
	vec3 pierre=base*vec3(.731,.714,.719)*(.888+.159*relief);
	pierre+=vec3(.083,.091,.096);
	float ecusson=length(vec2(x-7.933,p.y-26.141));
	pierre*=1.-.229*(1.-smoothstep(.72,.958,ecusson))*(1.-smoothstep(.08,.973,n.y));
	mur=mix(mur,pierre,blanc);
	mur=mix(mur,base*vec3(.486,.56,.58)+vec3(.038,.041,.045),fut*(1.-blanc));
	float dedans=fenetre(p.z,2762.24,2803.87,1.62)*(1.-smoothstep(14.39,15.59,x));
	mur=mix(mur,galerie(base,p,n,d,x),dedans*(1.-smoothstep(23.5,26.75,p.y)));
	vec3 devers=normalize(vec3(p.x-2834.,(p.y-41.14)*1.074,p.z-2774.));
	float angle=abs(dot(-r,devers));
	float fresnel=pow(1.-clamp(angle,.0,1.),3.);
	float reflexion=pow(max(0.,dot(devers,normalize(vec3(.106,.691,.708)))),13.221);
	vec3 fer=vec3(.089,.139,.114)+vec3(.137,.186,.157)*haut*haut;
	fer*=.248+.481*exp(-abs(p.x-2834.)*.077)+.156*relief;
	fer+=vec3(.638,.712,.664)*reflexion+vec3(.141,.219,.182)*fresnel;
	// Joints des quartiers et mince reflet de cuivre sur la calotte.
	float nervures_dome=atan(devers.x,devers.z);
	float maille=smoothstep(.467,.5,abs(fract(nervures_dome*2.546479+.5)-.5));
	float solin=smoothstep(.416,.5,abs(fract((p.y+.167)*.386)-.5));
	float reflechi=pow(max(.0,dot(devers,normalize(vec3(-.263,.72,.636)))),12.34);
	fer+=vec3(.143,.222,.168)*reflechi*(.414+.881*relief);
	fer*=1.-(.224*maille+.083*solin)*smoothstep(3.,16.,rayon);
	fer*=.725+.34*relief;
	fer=mix(fer,mix(vec3(.021,.017,.027),vec3(.282,.119,.084),haut)+vec3(.612,.231,.067)*reflexion,soir);
	mur=mix(mur,fer*(.681+.235*soir)+base*vec3(.016,.012,.008),lune);
	float calotte=length(vec2(x,p.z-2803.98));
	float bulbe=(1.-smoothstep(10.211,10.84,calotte))*fenetre(p.y,35.488,47.584,.41)*smoothstep(2802.86,2804.38,p.z);
	vec3 demi_ton=normalize(vec3(p.x-2834.,(p.y-35.53)*.878,p.z-2803.98));
	float flamme=pow(max(0.,dot(demi_ton,normalize(vec3(.05,.68,.74)))),8.);
	vec3 etain=vec3(.101,.139,.114)*(.44+.217*relief)+vec3(.686,.664,.592)*flamme;
	mur=mix(mur,etain*(.839+.61*encre),bulbe*.962);
	float joues=fenetre(p.z,2801.48,2812.98,.49)*fenetre(x,10.971,28.216,.36);
	float joues_hautes=fenetre(p.z,2793.12,2804.26,.46)*fenetre(x,22.641,42.048,.271);
	float petite=joues*fenetre(p.y,20.63,29.52,.47);
	float socle=joues*(1.-smoothstep(20.35,21.21,p.y));
	vec3 profond=vec3(.033,.046,.048)+min(vec3(.078,.094,.084),mur*.615)*(.7+.34*relief);
	float plombure=smoothstep(.71,.991,abs(sin((p.y+.26)*1.291)));
	profond+=vec3(.016,.023,.021)*(.741+.347*relief);
	profond*=1.-.236*plombure*fenetre(p.y,6.,11.,.4);
	mur=mix(mur,profond,socle*.921);
	float haute=joues_hautes*fenetre(p.y,35.04,45.21,.47);
	float nervure=.4+.234*grain(p.xy*.118);
	vec3 cuivre=vec3(.051,.057,.044)*(.71+nervure)+vec3(.071,.077,.055)*pow(eclaire,4.);
	mur=mix(mur,cuivre,max(petite,haute)*.985);
	float dentelle=fenetre(p.z,2810.8,2814.98,1.)*fenetre(p.y,31.96,35.81,.47);
	mur+=dentelle*vec3(.097,.107,.079)*(.42+eclaire);
	float rampe=fenetre(p.z,2803.2,2807.89,1.)*fenetre(x,7.011,23.,.841)*fenetre(p.y,28.73,42.66,1.3);
	mur*=1.-.276*rampe;
	mur+=vec3(.073,.086,.084)*pow(max(0.,1.-abs(p.y-44.87)/3.),2.)*(1.-smoothstep(1.,27.,x));
	float ogive=fenetre(p.z,2783.12,2804.9,.37)*fenetre(p.y,2.6,25.79,.25)*(1.-smoothstep(7.21,8.13,x));
	mur=mix(mur,mur*.162+vec3( .012,.013,.012),ogive*smoothstep(17.,47.,d));
	vec3 ombre_portail=vec3(.019,.024,.016)+vec3(.024,.043,.039)*(1.-smoothstep(8.,23.,p.y));
	float renfoncement=fenetre(p.z,2757.,2807.46,1.23)*(1.-smoothstep(7.05,7.44,x));
	mur=mix(mur,ombre_portail+min(mur*.137,vec3(.019)),renfoncement*fenetre(p.y,.62,27.23,1.)*fresque*.93);
	float epine=smoothstep(29.,44.,p.y)*max(1.-smoothstep(3.,4.87,abs(x-41.68)),1.-smoothstep(2.64,4.,abs(x-38.6)));
	vec3 plomb=min(base*vec3(.296,.302,.327),vec3(.334,.417,.33));
	plomb*=.883+.286*eclaire;
	vec3 sommet=plomb+vec3(.027,.033,.031)+eclaire*vec3(.151,.169,.181);
	sommet*=1.-.364*exp(-abs(p.y-59.311)*1.1)-.351*exp(-abs(p.y-73.342)*.93);
	sommet*=vec3(.654,.711,.742)+vec3(.217,.251,.221)*abs(n.z);
	// L'étain reflète le ciel sur les flancs du fût. Les bagues restent
	// d'un métal plus sombre aux deux hauteurs de la cour.
	float axe_fleche=mix(38.6,41.68,smoothstep(2794.,2808.,p.z));
	float filets_plomb=.5+.5*cos((x-axe_fleche)*7.331);
	float anneau_haut=fenetre(p.y,72.862,74.494,.312)+fenetre(p.y,57.123,59.238,.131);
	float pointe=exp(-abs(x-axe_fleche-.13)*1.216);
	sommet*=vec3(.81,.758,.797)*(.62+.52*filets_plomb);
	sommet+=vec3(.177,.196,.183)*pointe*smoothstep(31.67,48.36,p.y);
	sommet*=1.-.378*anneau_haut;
	mur=mix(mur,sommet,epine);
	float croix=fenetre(p.z,2772.86,2775.13,.297)*(1.-smoothstep(1.69,2.4,x))*smoothstep(68.51,70.13,p.y);
	mur=mix(mur,vec3(.076,.056,.031)+.063*base,croix);
	float feuillage=smoothstep(.002,.047,base.g-base.r)*smoothstep(.003,.052,base.g-base.b);
	float jardin=fenetre(p.z,2820.,2831.34,.87)*(1.-smoothstep(5.89,6.91,x));
	float ifs=fenetre(p.z,2812.98,2842.81,.19)*fenetre(x,12.73,23.49,1.13);
	float montee=smoothstep(2.94,15.731,p.y);
	float retiens=grain((p.xy+.174*p.zy)*vec2(.286,.118));
	float lierre=grain(p.xy*.447+p.zy*.043);
	float eau=grain(p.xy*.734+p.zy*.192);
	float cime=smoothstep(3.96,12.92,p.y);
	float lumiere=.446+.417*cime+.237*relief+.143*(ronce-.5);
	vec3 plante=base*vec3(.45,.741,.389)*lumiere;
	plante+=vec3(.013,.019,.005);
	float clair=clamp(dot(n,normalize(vec3(-.16,.753,.414))),0.,1.);
	float fraicheur=clamp((cime-.481)*1.424+.613*clair+.236*(ronce-.5),0.,1.);
	plante+=vec3(.089,.164,.039)*fraicheur*(.261+.739*jardin);
	plante*= .641+.419*ronce+.307*eau;
	float pousse=smoothstep(.15,.691,ronce*.372+eau*.429+retiens*.291);
	float trouee=grain(p.xy*.064+p.zy*.021);
	plante*=.232+.439*pousse+.701*trouee;
	float jets=grain(p.xy*.391+p.zy*vec2(.127,.049));
	float jeunes=smoothstep(.491,.837,jets*.756+eau*.337+.166*(lierre-.47));
	plante*=.414+.358*cime+.241*jeunes;
	vec2 key=vec2(p.x-2834.,p.y*.87)+.27*(eau-.521);
	float trou=length(key-vec2(.256,6.073));
	float grappe=smoothstep(.388,.635,grain(p.xy*.089+p.z*.038));
	plante*=mix(vec3(1.),vec3(.692,.893,1.019)*(.531+.721*grappe),jardin*(1.-smoothstep(.0,4.264,trou)));
	plante+=vec3(.103,.13,.033)*jardin*jeunes*smoothstep(5.68,13.43,p.y);
	plante+=vec3(.104,.169,.028)*jeunes*(.273+.83*cime);
	plante+=vec3(.015,.033,.019)*jardin;
	plante+=vec3(.091,.126,.024)*pousse*clair;
	plante*=.971+.121*smoothstep(.0,.47,n.y);
	vec3 abri=vec3(.004,.012,.006)+.369*min(vec3(.117,.254,.057),plante);
	abri*=.64+.193*montee+.286*retiens+.36*lierre;
	float jet=pow(smoothstep(.332,.868,lierre)*smoothstep(.436,.72,retiens),1.379);
	abri+=vec3(.068,.174,.017)*jet*(.51+.63*eau);
	abri+=vec3(.092,.162,.024)*jeunes*smoothstep(.33,.86,lierre);
	// La tête de chaque if prend le jour, le cœur reste presque bleu.
	float feston=abs(fract((x-.27*sin(1.644*p.y+.517*sin(p.y)))*.529)-.5);
	float clairiere=1.-smoothstep(.041,.183,feston);
	abri*=.681+.279*smoothstep(.21,.76,eau);
	abri+=vec3(.082,.211,.024)*clairiere*(.294+.906*grappe)*(.352+montee);
	plante=mix(abri,plante,jardin);
	plante*=.81+.19*jardin;
	float port=smoothstep(3.018,3.264,p.y);
	float coins=fenetre(x,5.384,6.108,.031);
	vec3 rebord=base*vec3(1.94,1.852,1.677)+vec3(.509,.543,.303);
	rebord=mix(rebord,base*vec3(.627,.33,.13),coins*.91);
	mur=mix(mur,rebord,jardin*(1.-port));
	mur=mix(mur,plante,clamp(jardin*port+ifs*smoothstep(.113,.827,feuillage),0.,1.));
	float joint_gazon=fenetre(p.z,2808.5,2843.37,.17)*fenetre(x,12.798,22.86,.163)*(1.-smoothstep(.649,.772,p.y));
	mur=mix(mur,vec3(.131,.232,.053)*(.38+.83*retiens+.17*eau),joint_gazon*.867);
	mur+=fresque*vec3(.017,.029,.034)*(1.-smoothstep(2.7,22.17,p.y))*(1.-.83*jardin);
	mur*=mix(vec3(1.),vec3(.472,.346,.286),soir*(1.-lune));
	float coucher=soir*smoothstep(51.,89.,d)*(1.-smoothstep(30.,48.,p.y));
	mur*=1.-coucher*(.827*blanc+.614*jardin);
	mur+=vec3(.034,.012,.009)*coucher*(1.-blanc)*(1.-jardin);
	return mur;
}

// Pierre d'appareil au revers des arcs. Le lit tourne avec l'hémicycle.
float assises(vec3 p,float force,float r) {
	float angle=atan(p.x-2834.+.00001,3062.-p.z+.00001);
	vec2 uv=vec2(angle*r*.749,p.y*1.83);
	uv.x+=mod(floor(uv.y),2.)*.5;
	vec2 l=abs(fract(uv)-.5);
	float bord=max(smoothstep(.471,.499,l.x),smoothstep(.449,.499,l.y));
	float id=grain(floor(uv)*.061);
	float age=grain(p.xy*.042+vec2(.031*p.z));
	return 1.+force*((id-.499)*.709+(age-.521)*.436-.518*bord);
}


// Profils tournés des colonnes. Le bronze poli accroche la lumière sur
// la courbure réelle, même lorsque les facettes ne font plus qu'un pixel.
vec3 fonderie(vec3 p,vec3 n,vec3 base,float r,float d,float q) {
	float angle=atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494;
	float a=(fract(angle)-.5)*.06283185;
	float plan=cos(a)*r;
	float retrait=plan<209.436?204.9:plan<222.?214.092:229.1;
	float local=sin(a)*r;
	if (retrait==214.092) local-=sign(p.x-2834.)*.398;
	vec2 profil=normalize(vec2(local,retrait-plan)+vec2(.0001));
	float eclat=dot(profil,vec2(-.221,.975));
	float venant=clamp(dot(profil,vec2(.094,.995)),.0,1.);
	float bas=smoothstep(.316,1.58,p.y);
	float hauteur=1.-smoothstep(8.012,13.93,p.y);
	float reflet=pow(max(0.,eclat),4.4)*(.476+.524*pow(1.-abs(n.y),2.));
	reflet+=.201*pow(max(0.,dot(profil,vec2(.691,.722))),2.);
	float terni=.81+.093*grain(p.xy*.312)+.08*grain(p.zy*.066);
	vec3 teinte=mix(vec3(.019,.024,.014),vec3(.483,.482,.328),reflet);
	teinte+=vec3(.057,.053,.041)*venant;
	teinte+=vec3(.074,.071,.061)*pow(max(0.,eclat),26.);
	teinte*=terni*(.679+.321*bas)*(.39+.61*hauteur);
	teinte*=.76+.451*max(.0,n.y)-.456*max(0.,-n.y);
	float corps=smoothstep(4.41,7.89,p.y);
	teinte+=vec3(.144,.153,.102)*venant*q*(.72+.28*corps);
	vec3 ombres=vec3(.022,.033,.017)+base*vec3(.033,.039,.022)+vec3(.052,.073,.047)*reflet;
	teinte=mix(teinte,ombres,smoothstep(208.213,212.631,r)*.878);
	float bord=pow(1.-clamp(profil.y,0.,1.),2.1);
	float flamme=pow(max(0.,dot(profil,vec2(.293,.956))),9.13);
	float modele=smoothstep(.011,.872,p.y)*(1.-smoothstep(12.,14.1,p.y));
	float redent=1.-smoothstep(.08,.188,abs(n.y));
	teinte+=vec3(.063,.053,.043)*flamme*modele;
	teinte*=mix(1.,.778+.064*redent-.264*bord,modele);
	teinte*=1.-.318*modele*(1.-smoothstep(.012,.719,profil.y));
	teinte+=vec3(.01,.013,.007)*modele;
	teinte+=vec3(.146,.121,.047)*reflet*smoothstep(39.,92.,d);
	teinte=mix(teinte,teinte*1.173+vec3(.096,.104,.057)*venant,smoothstep(38.,124.,d));
	// Éclat satiné des deux premières fontes. La gorge porte l’ombre
	// de la panse et les joncs reflètent la pierre claire du parvis.
	float large=fenetre(abs(p.x-2834.),16.331,23.914,.13)*modele;
	float rainure=exp(-abs(p.y-3.536)*5.317)+.785*exp(-abs(p.y-8.524)*8.372);
	float patine=grain(vec2(sin(a)*28.43,p.y*.061)+.117);
	float nacre=pow(max(0.,dot(profil,vec2(.184,.983))),12.7);
	float bombement=.292+.708*smoothstep(-.71,.295,n.y);
	float penombre=.671+.393*(1.-abs(n.y));
	float satin=pow(max(0.,dot(profil,vec2(.124,.992))),34.7);
	float eclisse=pow(max(0.,dot(profil,vec2(-.508,.861))),14.1);
	vec3 mat=vec3(.029,.031,.014)+vec3(.154,.151,.093)*reflet+vec3(.112,.118,.074)*nacre;
	mat+=vec3(.328,.336,.294)*satin+vec3(.094,.088,.062)*eclisse;
	mat*=bombement*penombre*(.941+.294*patine);
	mat*=1.-.622*rainure;
	mat+=vec3(.043,.047,.029)*pow(max(0.,eclat),5.2);
	teinte=mix(teinte,mat,large*(.891-.617*smoothstep(22.,66.,d)));
	teinte*=1.-large*(.439*rainure+.164*max(0.,-n.y));
	teinte*=.583+.417*smoothstep(.29,.874,p.y);
	float prolonge=modele*(1.-large)*(1.-smoothstep(206.,209.,r));
	float anneaux=exp(-abs(p.y-2.861)*3.764)+.463*exp(-abs(p.y-1.812)*9.63);
	teinte+=vec3(.118,.111,.063)*nacre*prolonge;
	teinte*=1.-prolonge*clamp(.664*anneaux+.486*bord,.0,.81);
	return teinte;
}

vec3 galerie_rose(vec3 base,vec3 p,float d,vec3 n,float r) {
	float x=abs(p.x-2834.);
	float ombre=smoothstep(204.68,207.51,r);
	float est=fenetre(p.x,2896.,2921.,3.)*fenetre(p.z,2853.,2881.,2.61);
	float voute=fenetre(p.y,15.238,24.61,.114);
	float sous=1.-smoothstep(15.06,15.301,p.y);
	float fond=smoothstep(224.6,227.57,r);
	float hauteur=smoothstep(3.39,14.61,p.y);
	float a=abs(n.y);
	float face_nord=smoothstep(.04,.81,n.z*.76-n.x*.47);
	vec3 chair=base*vec3(1.326,1.082,.917);
	float ocre=dot(base,vec3(.249,.62,.131));
	float alt=smoothstep(16.862,21.737,p.y);
	float id=assises(p,1.,r);
	vec3 vert=mix(vec3(.179,.208,.116),vec3(.026,.053,.034),alt);
	vec3 fond_cour=vec3(.298,.336,.226)*(.42+.757*(1.-hauteur))*id;
	fond_cour+=base*vec3(.239,.313,.228)*(.221+.704*(1.-hauteur));
	// Marquer les meurtrières au fond sans éclair artificiel.
	float meurtriere=fenetre(p.y,6.741,8.795,.084);
	// Retour de pierre, tangent à la dernière pile de l'angle est.
	vec2 axe_est=p.xz-vec2(2834.,3062.);
	vec2 pilier_est=vec2(dot(axe_est,vec2(.94088077,.33873792)),217.-dot(axe_est,vec2(.33873792,-.94088077)));
	float pause_est=est*fenetre(pilier_est.x,4.217,6.23,.098)*fenetre(pilier_est.y,-.812,11.632,.143);
	float acier=1.-smoothstep(.074,.262,abs(abs(pilier_est.y-6.017)-1.976)-.281);
	fond_cour*=1.-.873*meurtriere*pause_est*acier;
	float trav=abs((fract(atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494)-.5)*14.4);
	meurtriere*=1.-smoothstep(.312,.46,abs(trav-1.335));
	fond_cour*=1.-.919*meurtriere*(1.-smoothstep(.189,.458,ocre));
	float haute_cour=smoothstep(2.043,9.331,p.y);
	fond_cour*=.882+.188*haute_cour;
	float retour=fenetre(r,206.99,211.576,.13)*fenetre(x,19.86,23.431,.246);
	float joue=fenetre(r,205.986,211.68,.289)*fenetre(x,17.063,22.944,.281);
	fond_cour=mix(fond_cour,vec3(.291,.317,.203)*id,joue*.63);
	fond=max(fond,max(retour*(1.-smoothstep(.08,.47,n.z)),pause_est));
	float brille=smoothstep(-.53,1.,n.x*.423+n.z*.873);
	float frotte=pow(max(0.,dot(n,normalize(vec3(-.381,.273,.884)))),5.);
	vec3 bronze=vec3(.111,.087,.043)+vec3(.486,.386,.216)*pow(brille,1.62);
	bronze+=vec3(.126,.138,.136)*frotte+vec3(.076,.081,.043)*ocre;
	bronze*=.756+.247*min(.89,ocre)+.216*smoothstep(1.324,6.08,p.y);
	float bas=smoothstep(20.,88.,d);
	vec3 vert_de_gris=mix(vec3(.036,.033,.014),vec3(.197,.157,.081),brille);
	vert_de_gris+=vec3(.186,.176,.141)*frotte+base*vec3(.171,.158,.093);
	vert_de_gris*=.754+.369*smoothstep(.09,3.126,p.y);
	bronze=mix(vert_de_gris,bronze,.238+.762*bas);
	bronze*=1.-.646*hauteur;
	bronze*=1.-.356*smoothstep(204.043,211.417,r);
	float f=cos((fract(atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494)-.5)*.06283185)*r;
	float approche=fenetre(r,202.21,216.76,.18);
	float parvis=fenetre(x,16.368,23.826,.336)*fenetre(p.z,2844.23,2861.38,.67);
	float pied=max((1.-smoothstep(1.728,2.079,trav))*max(fenetre(f,203.13,206.61,.269),fenetre(f,212.241,215.979,.104)),parvis);
	bronze=mix(bronze,fonderie(p,n,base,r,d,ocre),min(pied,approche));
	bronze*=1.-.317*smoothstep(210.,213.,r)*(1.-smoothstep(218.,221.,r));
	fond*=1.-pied*(1.-max(retour,pause_est));
	fond=max(fond,retour*.931);
	chair=mix(chair,mix(bronze,fond_cour,fond),sous);
	float gorge=smoothstep(203.79,204.82,r);
	chair=mix(chair,chair*vec3(.951,.954,.923)*(.641+.392*id),voute*(1.-gorge));
	float embrasure=1.-smoothstep(.68,1.14,abs(p.y-18.141)*.096+alt*.993);
	vec3 douelle=(vert*(.793+.211*ocre)+vec3(.013,.012,.006))*id;
	douelle*=.812+.188*embrasure;
	douelle*=.67+.34*ombre;
	chair=mix(chair,douelle,gorge*voute);
	chair=mix(chair,douelle*.721,voute*smoothstep(203.1,204.18,r)*smoothstep(.58,.93,a));
	float seuil=smoothstep(15.303,15.666,p.y)*(1.-smoothstep(15.846,16.076,p.y));
	chair*=1.-.431*seuil;
	float col_ouvert=smoothstep(4.511,5.166,trav)*fenetre(p.y,14.063,15.717,.552);
	chair=mix(chair,vert*.618,col_ouvert*smoothstep(204.561,206.72,r));
	float corniche=fenetre(p.y,24.998,26.743,.176);
	chair+=vec3(.312,.267,.218)*corniche*(1.-ombre);
	float fenetres=fenetre(p.y,26.779,28.021,.18);
	chair*=1.-.58*fenetres*smoothstep(203.69,204.46,r);
	chair*=1.-.247*smoothstep(25.24,28.714,p.y)*smoothstep(206.19,213.72,r);
	chair+=vec3(.064,.046,.023)*(1.-ombre)*smoothstep(26.,29.,p.y);
	// Les bandes de taille et les épingles reprennent les joints des travées.
	float epine=(1.-smoothstep(.565,.88,trav))*fenetre(p.y,14.911,29.52,.61);
	float jour=fenetre(p.y,23.769,24.929,.132)*(1.-ombre);
	float encadrement=(1.-smoothstep(.084,.153,abs(trav-.683)))*voute;
	float rail=(1.-smoothstep(.184,.316,abs(p.y-23.373)))*(1.-ombre);
	vec3 rose=vec3(.873,.622,.459)*(.741+.234*face_nord+.222*id);
	chair*=mix(1.,.693+.339*id,voute*(1.-ombre));
	chair=mix(chair,rose,epine*(1.-ombre)*.61);
	chair*=1.-.414*encadrement;
	chair*=1.-.289*rail;
	chair*=1.-.416*jour*smoothstep(.156,.35,trav);
	chair*=1.-.259*fond*smoothstep(4.1,10.48,p.y)*sous;
	chair*=1.-.057*fond;
	chair*=1.-.256*pied*fenetre(p.y,1.822,3.073,.28)*sous;
	chair*=1.-.291*pied*fenetre(p.y,11.93,14.18,.49);
	// La rangée contre le mur reçoit le jour réfléchi par l’allée.
	// La variation de l’appareil doit rester perceptible à travers les deux files.
	float seconde=fenetre(r,211.311,217.472,.369)*sous*fenetre(x,24.45,79.48,1.56);
	vec3 indirect=vec3(.108,.139,.082)*(.739+.26*id+.358*brille)*(1.23-.63*hauteur);
	chair=mix(chair,indirect,.33*seconde);
	float tige=fenetre(r,202.49,207.217,.481)*sous*fenetre(x,25.,95.,1.);
	chair+=vec3(.084,.066,.032)*tige*(1.-hauteur*.641)*brille;
	// L'ombre du bandeau descend sur la maçonnerie et les deux
	// bagues sont dans la lumière réfléchie depuis les dalles.
	float raccord=fenetre(r,202.533,230.224,.28)*sous;
	float contact=1.-smoothstep(.364,1.498,p.y);
	float architrave=smoothstep(11.52,14.279,p.y);
	chair*=1.-raccord*(.535*contact+.527*architrave);
	chair*=1.-fond*.223*smoothstep(3.296,10.392,p.y)*sous;
	chair*=1.-.439*exp(-abs(p.y-3.57)*4.57)*tige;
	float liseret=exp(-abs(p.y-3.876)*7.);
	chair+=vec3(.226,.196,.152)*liseret*tige;
	chair*=1.-.337*(1.-smoothstep(.012,.417,trav))*tige*smoothstep(4.18,13.07,p.y);
	chair=mix(chair,chair*vec3(1.05,1.02,1.012),voute*(1.-ombre));
	chair*=1.-.282*(1.-smoothstep(3.,11.,x))*sous;
	vec3 maitre=mix(base,chair,.612)*vec3(1.039,.898,.825)*(.762+.319*face_nord);
	maitre*=1.-.412*ombre;
	maitre*=1.-.72*voute*ombre;
	float soleil_cote=1.-smoothstep(2839.,2865.,p.x);
	maitre*=.291+.382*soleil_cote;
	maitre+=vec3(.391,.327,.218)*(1.-ombre)*soleil_cote*(1.-sous);
	maitre+=vec3(.021,.017,.024)*(1.-soleil_cote);
	maitre*=1.-.562*(1.-soleil_cote)*smoothstep(8.,34.,d);
	maitre*=1.-.211*soleil_cote*ombre*sous;
	maitre+=mix(vec3(.018,.013,.024),vec3(.028,.026,.008),soleil_cote)*(.62+.38*sous);
	maitre*=mix(vec3(1.),vec3(.61,.729,.88),ombre*sous*(1.-soleil_cote));
	maitre*=1.-.478*encadrement;
	maitre*=1.-.457*(1.-smoothstep(.565,.991,trav))*sous;
	maitre+=vec3(.298,.219,.165)*epine*(1.-ombre)*(.32+.68*soleil_cote);
	maitre*=1.-.378*jour;
	maitre*=1.-.322*rail;
	maitre+=vec3(.162,.099,.071)*epine*(1.-ombre)*soleil_cote;
	float faite=smoothstep(27.93,29.06,p.y);
	chair*=mix(vec3(1.),vec3(.458,.389,.297),faite*epine);
	float couronnement=smoothstep(23.37,26.047,p.y)*(1.-smoothstep(28.,28.38,p.y));
	chair+=vec3(.19,.178,.134)*couronnement*(1.-ombre)*(1.-epine);
	chair*=1.-.632*exp(-abs(p.y-15.121)*3.053);
	// Les ajours du parapet restent sombres sur les deux files de travées.
	float ajours=fenetre(p.y,26.653,28.632,.193)*smoothstep(204.653,206.17,r);
	chair*=1.-.68*ajours;
	// Les vides entre meneaux d'ivoire se lisent depuis le sol.
	float rive_nord=1.-smoothstep(2889.,2916.,p.z);
	float arase=fenetre(p.y,26.687,27.977,.156)*rive_nord;
	float portail=fenetre(r,202.71,204.483,.072);
	float filets=smoothstep(.173,.38,trav);
	float embrun=1.-smoothstep(203.411,203.786,r);
	vec3 jonc=mix(vec3(.059,.021,.014),vec3(1.071,.93,.792),embrun);
	chair=mix(chair,jonc,arase*portail*filets*.956);
	float bec=fenetre(p.y,28.167,29.247,.182)*rive_nord;
	chair+=vec3(.393,.386,.301)*bec*(1.-ombre);
	float fer_faite=smoothstep(29.514,30.125,p.y)*rive_nord;
	chair*=mix(vec3(1.),vec3(.306,.304,.251),fer_faite);
	float parement=fenetre(p.y,15.57,24.702,.391)*(1.-gorge)*rive_nord;
	chair*=mix(vec3(1.),vec3(.802,.828,.748)*(.477+.522*id),parement*(1.-epine));
	// Lorsque les colonnes ne font que quelques pixels, la normale
	// reconstruite chevauche la pierre au fond. Le rayon du tour donne
	// un dégradé stable, distinct dans chacune des deux files.
	float lointain=smoothstep(32.,81.,d);
	float azimut=atan(p.x-2834.+.00001,3062.-p.z+.00001)*15.915494;
	float lateral=sin((fract(azimut)-.5)*.06283185)*r;
	float file_arriere=smoothstep(209.,211.,r);
	float flanc=cos((fract(azimut)-.5)*.06283185)*r;
	float excentre=fenetre(x,16.33,23.91,.56)*file_arriere;
	lateral-=.398*sign(p.x-2834.)*excentre;
	vec2 profil=normalize(vec2(lateral,mix(204.9,214.092,file_arriere)-flanc)+vec2(.0001));
	float eclisse=pow(max(.0,dot(profil,vec2(.291,.956))),12.14);
	float ligne=pow(max(.0,dot(profil,vec2(-.231,.973))),3.77);
	float traverse=fenetre(p.y,3.546,12.284,.774);
	float anneau=exp(-4.463*abs(p.y-3.554))+.681*exp(-5.181*abs(p.y-1.812));
	float bordure=exp(-5.224*abs(p.y-3.921))+.679*exp(-5.312*abs(p.y-1.47));
	vec3 ombre_portique=vec3(.052,.043,.023)*(.624+.487*id);
	vec3 laiton=ombre_portique+vec3(.273,.206,.091)*ligne+vec3(.777,.616,.383)*eclisse;
	laiton+=vec3(.092,.082,.041)*bordure;
	laiton*=1.-.619*anneau;
	laiton*=.71+.312*traverse;
	laiton*=.56+.44*smoothstep(.129,1.66,p.y);
	laiton*=1.-.481*smoothstep(10.73,15.,p.y);
	vec3 contre_jour=vec3(.021,.028,.011)+vec3(.037,.053,.019)*ligne;
	contre_jour+=vec3(.064,.061,.027)*eclisse+vec3(.023,.026,.008)*bordure;
	contre_jour*=1.-.649*anneau;
	float file_aplomb=(1.-smoothstep(1.751,1.986,trav))*fenetre(f,203.231,215.824,.42);
	file_aplomb=max(file_aplomb,parvis);
	file_aplomb*=fenetre(p.y,.392,14.61,.39)*rive_nord*(1.-pause_est);
	chair=mix(chair,mix(laiton,contre_jour,file_arriere),file_aplomb*lointain*(.826-.491*parvis));
	float abaque=fenetre(p.y,14.581,15.77,.372)*rive_nord;
	chair*=1.-.441*abaque;
	float dentelle=fenetre(p.y,24.636,26.237,.157)*(1.-ombre)*(1.-epine);
	chair+=vec3(.161,.191,.167)*dentelle*rive_nord;
	chair*=1.-.341*(1.-smoothstep(.15,.303,abs(p.y-26.534)))*(1.-ombre);
	maitre*=1.-.841*ajours;
	maitre+=vec3(.184,.117,.061)*(1.-soleil_cote)*(1.-smoothstep(2843.,2897.,p.x))*brille;
	maitre*=1.-.317*architrave;
	maitre*=1.-.622*faite*epine;
	return mix(chair,maitre,soir);
}

#include "res://plateau/venelles.gdshaderinc"

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r;
	vec3 n=face(p,r);
	float x=abs(p.x-2834.);
	float a=length(p.xz-vec2(2834.,3062.));
	float air=(1.-smoothstep(354.,459.,length(oeil.xz-vec2(2834.,3008.))));
	air*=smoothstep(-1.,1.,oeil.y)*(1.-smoothstep(154.,218.,oeil.y));
	float loin=smoothstep(24.,166.,d);
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	base=mix(base,textureLod(scene,SCREEN_UV,1.318).rgb,.154+.253*loin);
	base=mix(base,textureLod(scene,SCREEN_UV,2.52).rgb,.114*loin);
	float ciel=derriere(d)*smoothstep(-.122,.048,r.y);
	float galerie=fenetre(a,201.91,231.7,1.02)*(1.-smoothstep(31.46,33.2,p.y));
	float fer=fenetre(p.z,2669.,2815.53,4.)*(1.-smoothstep(65.,83.,x));
	fer=max(fer,fenetre(p.z,2811.,2838.61,.571)*(1.-smoothstep(23.41,24.25,x))*(1.-smoothstep(24.47,26.4,p.y)));
	galerie*=1.-fer*(1.-smoothstep(2836.93,2839.,p.z));
	float bord_if=fenetre(p.z,2831.23,2842.484,.714)*fenetre(x,13.54,23.49,.47);
	fer=max(fer,bord_if*(1.-smoothstep(24.77,29.964,p.y)));
	galerie*=1.-bord_if;
	float sol=smoothstep(.612,.923,n.y)*fenetre(p.y+.00125*(p.z-3062.),-.026,.066,.027);
	vec3 ton=base;
	if (fer>.001) ton=mix(ton,palais(base,p,r,d,n,x),fer);
	if (galerie>.001) ton=mix(ton,galerie_rose(base,p,d,n,a),galerie);
	if (sol>.001 && p.z>2796. && a<261.9) ton=mix(ton,dalle(base,p,d,x),sol);
	float mist=smoothstep(43.,139.,d)*exp(-max(.0,p.y-.15)*.112);
	float abri=smoothstep(1.43,18.3,d)*(1.-smoothstep(33.,69.,d))*galerie;
	ton*=1.-.093*abri;
	ton*=1.-.092*galerie;
	ton*=1.-.094*fer*fenetre(x,14.,33.,1.5)*(1.-smoothstep(19.8,28.46,p.y));
	float avenant=fenetre(a,202.533,229.32,.236)*fenetre(p.y,.341,.471,.019)*smoothstep(.674,.798,n.y);
	if(avenant*galerie>.001) ton=mix(ton,dalle(base,p,d,x)*vec3(.873,.869,.829),avenant*galerie);
	float auvent=fenetre(a,217.,234.,7.);
	ton*=1.-.146*auvent*(1.-smoothstep(.43,3.8,p.y));
	float reflet=smoothstep(2802.,2807.,p.z)*exp(-abs(p.z-2810.)*.065)*exp(-abs(p.y-.571)*.57);
	ton+=vec3(.062,.082,.086)*reflet*(1.-smoothstep(13.,31.,x))*(1.-soir);
	float topiaire=fenetre(p.z,2819.017,2831.331,1.514)*(1.-smoothstep(5.171,7.312,x));
	ton+=mix(vec3(.081,.109,.113),vec3(.048,.011,.007),soir)*mist*(1.-.86*topiaire);
	ton+=mix(vec3(.007,.009,.006),vec3(.018,.012,.009),soir)*loin;
	if (a<273. && soir>.001) ton=cuivres(ton,base,p,n,a,d);
	if (abs(p.z-2945.86)<6. && abs(p.x-2856.24)<6.) ton=pierre_arrivee(ton,p,n,d);
	if (ciel>.001) ton=mix(ton,verriere(oeil,r,base),ciel);
	float points=fenetre(p.z,2801.25,2815.17,2.)*smoothstep(46.,60.,p.y)*(1.-smoothstep(2.527,3.44,abs(x-41.68)));
	ton+=points*(vec3(.022,.03,.021)+vec3(.158,.191,.164)*smoothstep(.19,.92,n.x))*(1.-soir);
	ton+=eclat(oeil,r,d);
	float est_rue=step(3000.,oeil.x);
	vec2 localite=oeil.xz-mix(vec2(2717.,3344.),vec2(3179.,2792.),est_rue);
	float etroit=(1.-smoothstep(18.,31.,abs(localite.x)))*(1.-smoothstep(32.,43.,abs(localite.y)));
	etroit*=smoothstep(-.8,.26,oeil.y)*(1.-smoothstep(10.,21.,oeil.y));
	if(etroit>.0) {
		ton=mix(ton,cour_et_rue(base,oeil,r,p,d,ciel,est_rue,SCREEN_UV),etroit);
		air=max(air,etroit);
	}
	ALBEDO=ton;
	ALPHA=air;
}

shader_type spatial;
// Cité du Départ. Lumière diffuse de la cour, métal martelé et seuil du Fer.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"
#include "res://plateau/cuivres.gdshaderinc"

vec3 verriere(vec3 oeil, vec3 r, vec3 dessous) {
	float h=r.y;
	float nuages=moutons(oeil,r);
	float haut=smoothstep(.213,.647,h+.254*(nuages-.51));
	float eclair=1.-smoothstep(.231,.813,h);
	float traits=smoothstep(.468,.97,nuages);
	vec3 azur=mix(vec3(.024,.174,.307),vec3(.421,.813,.933),nuages);
	vec3 matin=mix(vec3(.429,.984,1.118),azur,haut);
	matin+=vec3(.171,.253,.227)*max(.0,eclair-.386);
	matin+=vec3(.096,.114,.103)*traits;
	matin=mix(matin,dessous*vec3(.62,1.12,1.24),.024+.101*haut);
	float feu=clamp(.29+.423*r.x-.286*h+.091*(nuages-.5),0.,1.);
	float ambre=clamp(1.127+(.393*r.x-.816*h)+.137*(nuages-.5),.03,1.);
	vec3 orage=mix(vec3(.019,.026,.031),vec3(.209,.087,.059),smoothstep(.0,.63,ambre));
	vec3 cuivre=mix(orage,vec3(1.347,.253,.057),smoothstep(.547,.827,ambre));
	cuivre+=vec3(.249,.748,.073)*smoothstep(.087,.508,feu);
	cuivre+=vec3(.074,.071,.068)*smoothstep(.686,.939,nuages);
	return mix(matin,cuivre,soir);
}

// Eclat de la feuille d'étain, vu à travers la brume de la place.
// Les rayons s'arrêtent aux montants et varient avec la distance.
vec3 eclat(vec3 oeil,vec3 r,float d) {
	vec3 foyer=mix(vec3(2834.,55.89,2793.1),vec3(2844.23,52.33,2797.71),soir);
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
	float arc=exp(-rayon*.084);
	float v=arc*(.157+star*(2.86+1.002*soir))+exp(-rayon*.245)*.921+exp(-rayon*rayon*.352)*3.94;
	vec3 ton=mix(vec3(1.09,1.13,1.04),vec3(2.012,.981,.338),soir);
	return ton*v*visible*smoothstep(.986,1.,k);
}

vec3 galerie(vec3 base, vec3 p, vec3 n, float d, float x) {
	float retraite=abs(p.z-2781.52);
	float brume=exp(-max(.0,p.y-.316)*.584);
	float pieds=1.-smoothstep(1.59,1.846,p.y);
	float garde=(1.-smoothstep(.367,.441,abs(x-7.513)))*pieds;
	float piliers=fenetre(x,8.48,11.284,.34)*fenetre(p.z,2766.07,2796.94,.26);
	float relief=grain(p.zy*.146+.021*p.x);
	float nervure=grain(p.zy*.527+relief*.132);
	float patine=grain(p.zy*.033+nervure*.038);
	float eclaire=pow(max(.0,abs(n.x)),3.06);
	float halo=1.-smoothstep(1.19,7.63,abs(p.z-2786.13));
	float haut=1.-smoothstep(2.53,10.48,p.y);
	float fonderie=(.514*nervure+.229*relief+.257*patine);
	float echelle=clamp(.981+(fonderie-.49)*1.71,.414,1.64);
	vec3 marbre=vec3(.113,.121,.113)*eclaire*echelle*(.267+.733*halo)*(.122+.878*haut);
	vec3 sombre=base*vec3(.149,.094,.084)+vec3(.003,.002,.006);
	sombre+=marbre*piliers*(.376+.622*smoothstep(.94,2.,p.y));
	float lueur=exp(-retraite*.077)*(.343+.657*haut);
	sombre+=vec3(.021,.017,.024)*lueur*(.212+2.128*brume);
	sombre+=vec3(.048,.051,.101)*brume*(.39+.61*smoothstep(3.,16.,d));
	sombre=mix(sombre,base*vec3(.147,.132,.107)+vec3(.002,.003,.006),garde);
	float dallage=1.-smoothstep(.37,.444,p.y);
	return mix(sombre,sombre*.312+base*.461,dallage);
}

// Joints décalés de la cour. Rayons des pierres de l'hémicycle
// et ligne de coupe commune au seuil et à la rosace du clocher.
vec3 dalle(vec3 base, vec3 p, float d, float x) {
	vec2 centre=p.xz-vec2(2834.,3062.);
	float r=length(centre);
	float courbe=smoothstep(8.,58.,abs(centre.x));
	float angle=atan(centre.x+.0001, -centre.y+.0001);
	vec2 uv=vec2(centre.x,-r);
	uv.y=mix(centre.y,-r,.901+.09*courbe);
	uv/=vec2(1.28,.522);
	uv.x+=.5*mod(floor(uv.y),2.);
	vec2 largeur=clamp(fwidth(uv),vec2(.0002),vec2(.5));
	vec2 bord=abs(fract(uv)-.5);
	vec2 joint=smoothstep(vec2(.489,.481)-largeur*.6,vec2(.489,.481)+largeur*.62,bord);
	float raie=max(joint.x,joint.y)*(1.-smoothstep(.094,.29,largeur.y));
	float morceau=grain(floor(uv)*.0171);
	float valeur=grain(p.xz*.147);
	float surface=.86+.19*morceau+.144*valeur;
	float gorge=1.-smoothstep(17.,22.,x);
	float jour=1.-smoothstep(2788.,2818.,p.z);
	float auvent=smoothstep(199.68,206.,r)*(1.-gorge*smoothstep(2749.,2784.,p.z));
	float proche=1.-smoothstep(3040.,3045.,p.z);
	float bordure=1.-smoothstep(.26,2.,abs(r-191.2));
	float chanfrein=.5+.5*cos(r*4.8+.28*(valeur-.5));
	float lumiere=(.766+.663*empreinte(x,24.));
	vec3 ivoire=vec3(.667,.823,.633)*surface*(1.-raie*.722)*lumiere;
	float courant=fenetre(p.z,2801.,2902.,10.)*fenetre(x,0.,15.,6.);
	ivoire*=1.+.139*courant;
	ivoire*=1.-.39*bordure*(.6+.4*chanfrein);
	float gris=dot(base,vec3(.281,.607,.112));
	ivoire*=.458+.96*clamp(gris,0.,.811);
	ivoire=mix(ivoire,base*.447+vec3(.259,.346,.247)*(1.-.44*raie),.271);
	ivoire*=1.-.766*auvent;
	vec3 cuivre=base*vec3(1.747,.986,.886)*(.849+.31*surface);
	cuivre+=vec3(.14,.044,.017)*(.79-.76*auvent);
	cuivre*=1.-.48*raie;
	vec3 fin=mix(ivoire,cuivre,soir);
	return mix(base,fin,proche*(1.-jour)*(1.-smoothstep(136.,173.,abs(centre.x))));
}

vec3 palais(vec3 base, vec3 p, vec3 r, float d, vec3 n, float x) {
	float rayon=length(p.xz-vec2(2834.,2774.));
	float porte=fenetre(p.z,2804.1,2807.06,.53)*(1.-smoothstep(14.55,16.91,x));
	float lune=fenetre(p.y,32.62,61.97,1.)*(1.-smoothstep(28.1,29.,rayon));
	float haut=smoothstep(23.41,58.31,p.y);
	float feuillage=smoothstep(-.008,.101,base.g-base.r)*smoothstep(.0,.109,base.g-base.b);
	float relief=grain(p.xy*.052+p.z*.019);
	vec3 mur=base*vec3(.396,.291,.179)*(.688+.334*relief);
	mur+=vec3(.012,.017,.013)*(.319+.681*smoothstep(3.,25.,d));
	vec3 ouverture=base*vec3(.784,.719,.673);
	mur=mix(mur,ouverture,porte);
	vec3 plante=base*vec3(.832,1.112,.557)*(.928+.337*relief);
	mur=mix(mur,plante,feuillage);
	float dedans=fenetre(p.z,2762.24,2803.87,1.62)*(1.-smoothstep(14.39,15.59,x));
	vec3 cathedrale=galerie(base,p,n,d,x);
	mur=mix(mur,cathedrale,dedans);
	vec3 devers=normalize(vec3(p.x-2834.,p.y-33.54,p.z-2774.));
	float angle=abs(dot(-r,devers));
	float fresnel=pow(1.-clamp(angle,.0,1.),3.);
	float reflexion=pow(max(0.,dot(devers,normalize(vec3(.067,.629,.749)))),49.);
	vec3 fer=vec3(.046,.078,.073)+vec3(.129,.172,.184)*haut*haut;
	fer*=.242+.562*exp(-abs(p.x-2834.)*.077)+.142*relief;
	fer+=vec3(.472,.523,.493)*reflexion+vec3(.142,.161,.182)*fresnel;
	fer=mix(fer,mix(vec3(.021,.017,.027),vec3(.282,.119,.084),haut)+vec3(.612,.231,.067)*reflexion,soir);
	mur=mix(mur,fer*.926+base*vec3(.016,.012,.008),lune);
	float mt=smoothstep(19.2,34.4,p.y)*(1.-lune);
	vec3 plomb=min(base*vec3(.674,.609,.592),vec3(.622,.713,.714));
	mur=mix(mur,plomb,mt*.777);
	mur*=mix(vec3(1.),vec3(.587,.496,.456),soir*(1.-lune));
	float epine=smoothstep(42.,60.,p.y)*(1.-smoothstep(3.,7.,abs(x-47.)));
	mur=mix(mur,min(mur,vec3(.33,.31,.291)),epine);
	float ventre=smoothstep(26.,30.6,p.y)*(1.-smoothstep(32.,33.42,p.y))*(1.-smoothstep(24.,29.,x));
	mur*=1.-.508*ventre;
	return mur;
}

vec3 galerie_rose(vec3 base,vec3 p,float d,vec3 n,float r) {
	float ombre=smoothstep(204.68,210.,r);
	float voute=smoothstep(12.54,14.58,p.y)*(1.-smoothstep(23.64,24.41,p.y));
	float sous=1.-smoothstep(12.944,14.31,p.y);
	float fond=smoothstep(211.,225.45,r);
	float hauteur=smoothstep(2.51,13.3,p.y);
	float a=abs(n.y);
	float face_nord=smoothstep(.04,.81,n.z*.76-n.x*.47);
	vec3 chair=base*vec3(1.191,1.123,.997);
	float ocre=dot(base,vec3(.249,.62,.131));
	vec3 ombre_linteau=vec3(.113,.138,.074)*(.154+min(.281,ocre)*.566+.697*(1.-smoothstep(14.68,22.,p.y)));
	vec3 fond_cour=base*vec3(.674,.766,.547)*(.561+.56*(1.-hauteur));
	fond_cour+=vec3(.071,.064,.039)*(1.-hauteur);
	vec3 bronze=base*vec3(.694,.728,.573)*(.492+.803*face_nord);
	bronze+=vec3(.021,.017,.007)*(.39+.61*hauteur);
	bronze+=vec3(.103,.083,.05)*smoothstep(.48,.86,n.z)*(1.-hauteur);
	chair=mix(chair,mix(bronze,fond_cour,fond),sous);
	chair=mix(chair,ombre_linteau,max(ombre,smoothstep(201.8,204.26,r)*smoothstep(.831,.92,a))*voute);
	chair*=1.-.389*hauteur*max(sous,ombre);
	// Ombres de la clef et du garde-corps. La vue sous la corbeille
	// reste lisible depuis la galerie.
	float plafond=smoothstep(23.74,24.087,p.y)*(1.-smoothstep(24.183,24.49,p.y));
	chair=mix(chair,ombre_linteau*.971,plafond*smoothstep(203.65,205.34,r));
	float intrusion=smoothstep(203.78,205.67,r);
	chair=mix(chair,ombre_linteau*.64,smoothstep(207.,214.,r)*fenetre(p.y,16.9,24.22,.43));
	chair*=1.-.302*intrusion*voute*(1.-smoothstep(205.9,211.76,r));
	chair*=1.-.427*smoothstep(24.77,27.47,p.y)*smoothstep(203.19,204.77,r);
	chair+=vec3(.064,.046,.023)*(1.-ombre)*smoothstep(26.,29.,p.y);
	vec3 maitre=base*vec3(.829,.626,.482)*(.761+.315*face_nord);
	maitre*=1.-.661*ombre;
	float soleil_cote=1.-smoothstep(2839.,2865.,p.x);
	maitre*=.394+.408*soleil_cote;
	maitre+=vec3(.257,.124,.042)*(1.-ombre)*soleil_cote*(1.-sous);
	return mix(chair,maitre,soir);
}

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
	base=mix(base,textureLod(scene,SCREEN_UV,1.318).rgb,.164+.231*loin);
	base=mix(base,textureLod(scene,SCREEN_UV,2.52).rgb,.114*loin);
	float ciel=derriere(d)*smoothstep(-.122,.048,r.y);
	float galerie=fenetre(a,201.91,231.7,1.02)*(1.-smoothstep(31.46,33.2,p.y));
	float fer=fenetre(p.z,2669.,2815.53,4.)*(1.-smoothstep(65.,83.,x));
	float sol=smoothstep(.612,.923,n.y)*fenetre(p.y+.00125*(p.z-3062.),-.026,.066,.027);
	vec3 ton=base;
	if (fer>.001) ton=mix(ton,palais(base,p,r,d,n,x),fer);
	if (galerie>.001) ton=mix(ton,galerie_rose(base,p,d,n,a),galerie);
	if (sol>.001 && p.z>2796. && a<231.9) ton=mix(ton,dalle(base,p,d,x),sol);
	float mist=smoothstep(59.,144.,d)*exp(-max(.0,p.y-.15)*.173);
	float abri=smoothstep(1.43,18.3,d)*(1.-smoothstep(33.,69.,d))*galerie;
	ton*=1.-.246*abri;
	ton*=1.-.139*galerie;
	ton*=1.-.384*fer*fenetre(x,14.,33.,1.5)*(1.-smoothstep(19.8,28.46,p.y));
	float auvent=fenetre(a,217.,234.,7.);
	ton*=1.-.486*auvent*(1.-smoothstep(.43,3.8,p.y));
	float reflet=smoothstep(2802.,2807.,p.z)*exp(-abs(p.z-2810.)*.065)*exp(-abs(p.y-.571)*.57);
	ton+=vec3(.242,.296,.311)*reflet*(1.-smoothstep(13.,31.,x))*(1.-soir);
	ton+=mix(vec3(.061,.083,.086),vec3(.048,.011,.007),soir)*mist;
	ton+=mix(vec3(.008,.011,.008),vec3(.018,.012,.009),soir)*loin;
	if (a<273. && soir>.001) ton=cuivres(ton,base,p,n,a,d);
	if (abs(p.z-2945.86)<6. && abs(p.x-2856.24)<6.) ton=pierre_arrivee(ton,p,n,d);
	if (ciel>.001) ton=mix(ton,verriere(oeil,r,base),ciel);
	ton+=eclat(oeil,r,d);
	ALBEDO=ton;
	ALPHA=air;
}

shader_type spatial;
// Théâtre du premier plateau. Joints arrondis par le passage, patine de calcaire,
// ombre réelle des hauts gradins et des galeries latérales sur l'orchestre.
render_mode cull_disabled,unshaded,fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

// Même module que bati_plan.degres. Toutes les valeurs radiales
// ci-dessous sont exprimées en fraction de ce module.
const float RANGS=14.;
const float DIVISION=2.;
const float BANC=12.18/RANGS;
const float MARCHE=BANC/DIVISION;
const float HAUTEUR=4.32/RANGS;

float ligne(float x, float ep) {
	float a = abs(fract(x+.5)-.5);
	float pas = max(.001,fwidth(x));
	return (1.-smoothstep(ep*.56,ep+.43*pas,a))*(1.-smoothstep(.41,1.08,pas));
}

vec3 paroi(vec3 p,vec3 n,vec3 mat) {
	vec2 uv = abs(n.x)>.71 ? p.zy : p.xy;
	if(abs(n.y)>.81)uv=p.xz;
	vec2 t = uv/vec2(.869,.437);
	t += vec2(.021,.016)*(poussiere(t*.562)-.5);
	float rang=floor(t.y);
	t.x+=mod(rang,2.)*.487+.029*rang;
	float mur=poussiere(floor(t)*.077);
	float mouche=poussiere(uv*.982);
	float v=max(ligne(t.x,.009),ligne(t.y,.017));
	mat*=.738+.395*mur+.143*mouche;
	mat*=1.-v*(.378+.378*mouche);
	mat+=vec3(.118,.107,.079)*ligne(t.y-.028,.021)*mouche;
	return mat;
}


// Roseaux de verre et lumières des loges. Calcul en mètres dans l'espace
// commun des trois niveaux de détail. Les deux ouvertures restent libres.
float rayon_lampe(vec3 delta, float puissance) {
	return 1./(1.+puissance*dot(delta,delta));
}

vec3 coulisses(vec3 p, vec3 n, vec3 c, float s, float h, float grain, float d, vec3 ton) {
	float baie=pan(p.x,-15.86,-8.368,.136)*pan(p.z,.48,5.75,.172);
	float rue=pan(p.z,5.33,9.67,.218);
	float passage=pan(p.x,9.992,11.475,.081)*pan(p.z,-.877,5.308,.034)*(1.-smoothstep(2.623,2.839,p.y));
	float rampe=pan(p.x,-1.06,1.187,.055)*pan(p.z,3.718,5.286,.059)*(1.-smoothstep(2.771,3.103,p.y));
	float zone=max(max(baie,rue),max(passage,rampe));
	if(zone<.001) return ton;
	float lampe=0.;
	float porte=0.;
	float environ=.127+.144*grain+.095*n.y;
	float auvent=pan(p.x,-3.427,5.823,.437)*pan(p.z,5.28,8.659,.254)*(1.-smoothstep(3.116,3.456,p.y));
	if(baie>.002) {
		vec3 luminaire=vec3(abs(p.x+11.942)-2.397,p.y-3.52,p.z-.918);
		lampe+=rayon_lampe(luminaire,.883);
		lampe+=rayon_lampe(vec3(abs(p.x+11.929)-1.625,p.y-2.185,p.z-5.807),1.165);
		lampe+=rayon_lampe(vec3(p.x+16.316,p.y-2.185,abs(p.z-2.686)-1.438),1.165);
		porte=.311*rayon_lampe(vec3(p.x+11.929,.46*(p.y-1.6),p.z-4.91),.525);
		porte+=.277*rayon_lampe(vec3(p.x+15.412,.52*(p.y-1.53),p.z-2.687),.601);
		porte+=.199*rayon_lampe((p-vec3(-12.012,1.568,2.217))*vec3(.768,.545,1.),.266);
		// Réflexion de la lumière entrée par l’œil. L'ombre de chaque montant
		// et des toiles reste celle de la géométrie projetée dans la banque.
		vec2 rayon=p.xz+(4.736-p.y)*incidence-vec2(-13.395,2.17);
		float bord=smoothstep(.727,1.424,length(rayon));
		porte+=.197*(1.-bord);
		porte+=.087*max(n.z,0.)*(1.-smoothstep(.59,1.479,p.z));
		environ+=.061;
	}
	if(max(rue,rampe)>.002) {
		float lanterne=clamp(round((p.x-1.195)/3.6072),-1.,1.);
		lampe+=1.17*rayon_lampe(p-vec3(1.195+lanterne*3.6072,2.786,7.29),.764);
		porte+=.243*smoothstep(1.42,4.264,abs(p.x-1.195))*auvent;
		porte+=.149*rayon_lampe(p-vec3(.07,1.811,3.82),.54);
		porte+=.168*smoothstep(5.842,9.21,p.z);
		environ+=.117;
	}
	if(passage>.002){
		lampe+=1.33*rayon_lampe(vec3(p.x-10.731,p.y-2.353,abs(p.z-2.167)-1.401),1.871);
		porte+=.233*smoothstep(1.226,3.306,abs(p.z-2.166));
		environ*=.641;
	}
	float frottement=1.-.367*smoothstep(-.852,.116,n.y)*(1.-smoothstep(.02,.483,p.y));
	float jour=(environ+porte)*(.788+.194*smoothstep(-.14,.72,h)+.155*grain)*frottement;
	vec3 couleur=c*(vec3(.932,.963,1.124)*jour+vec3(1.133,1.031,.862)*max(h,0.)*s);
	couleur=mix(couleur,c*vec3(.087,.113,.209)*(.531+jour),soir);
	couleur+=c*vec3(1.,.616,.304)*lampe*(.319+.977*soir);
	if(touche==9. || touche==23.) {
		vec3 or_laitonne=vec3(.41,.236,.081);
		couleur+=or_laitonne*(.181+.719*lampe)*smoothstep(.51,.957,abs(h));
	}
	if(touche==7.) couleur=c*vec3(1.84,1.692,1.434)+vec3(.189,.097,.022);
	if(touche==43. || touche==44.) couleur+=c*(.073+.091*max(0.,n.z))*(1.-.62*soir);
	// Sous les arcades, l'éclairement diffus s'éteint au pied du mur et
	// entre deux baies. Dans l'atelier le mur du fond est tourné à l'ombre.
	float angle_mur=min(abs(p.x+15.35),abs(p.x+8.50));
	float envers=1.-smoothstep(.0,.91,min(angle_mur,min(abs(p.z-.52),abs(p.z-4.85))));
	float talon=1.-smoothstep(.019,.824,p.y);
	float sous_toit=1.-smoothstep(.123,.77,abs(p.y-4.4));
	float contact=baie*(.194*envers+.241*talon+.18*sous_toit);
	contact+=auvent*(.331*talon+.194*(1.-smoothstep(0.,.77,abs(p.z-5.276))));
	couleur*=1.-min(.738,contact);
	float bois=touche==2.?1.:0.;
	couleur*=mix(vec3(1.),vec3(.869,.939,1.034),bois);
	float matite=max(bois,touche==21.||touche==44.?1.:0.);
	couleur=mix(couleur,vec3(dot(couleur,vec3(.252,.672,.076))),.097*matite);
	couleur*=.894+.143*grain;
	// Les deux passages étroits s'ouvrent sur le plein soleil. La pierre
	// sombre reste perceptible de près au sortir de la rue.
	float profond=passage*pan(p.z,-.669,4.876,.597);
	profond=max(profond,pan(p.z,3.825,8.55,.937)*pan(p.x,-2.116,1.897,.538)*pan(p.y,.083,3.171,.253));
	float adaptation=smoothstep(3.451,17.356,d)*profond;
	couleur=mix(couleur,couleur*.067+vec3(.016,.017,.024)*(.711+.346*grain),adaptation);
	return mix(ton,couleur,zone);
}

// Auge du revers de scène. Trois centres d'impact sous les becs de cuivre,
// avec des rides qui s'élargissent et s'amortissent sur la même surface.
vec3 eau_de_scene(vec3 p, vec3 n, float grain, vec3 vue) {
	vec2 plan=p.xz-vec2(16.34,3.888);
	float angle_oeil=1.-clamp(dot(n,vue),0.,1.);
	float fresnel=pow(angle_oeil,3.);
	float rides=0.;
	float mousse=0.;
	float fond=sin(plan.x*19.4+sin(plan.y*6.01+TIME*.745))*.048;
	for(int i=-1;i<=1;i++) {
		vec2 onde=plan-vec2(float(i)*.811,0.);
		float r=length(onde)+.006*sin(onde.x*36.+TIME*1.164)*cos(onde.y*15.);

		float phase=r*52.4-TIME*(6.73+float(i)*.39)+float(i);
		float crete=sin(phase+.281*sin(1.7*TIME+plan.y*4.6));
		rides+=pow(max(0.,crete),5.)*(1.-smoothstep(.043,.519,r));
		fond+=.098*crete*(1.-smoothstep(.035,.676,r));
		mousse+=1.-smoothstep(.014,.146,r+fond*.095);
	}
	float mur=max(smoothstep(1.261,1.596,abs(plan.x)),smoothstep(.136,.35,abs(plan.y+.11)));
	vec3 ton=mix(vec3(.016,.118,.123),vec3(.066,.51,.488),.57+fond+.436*grain-.47*mur);
	ton=mix(ton,vec3(.511,.77,.774),.341*fresnel+.509*mousse);
	ton+=vec3(.207,.439,.395)*rides;
	ton+=vec3(.35,.15,.046)*smoothstep(.254,.386,fond+grain*.39);
	if(p.y>.602) {
		float chute=sin(p.y*37.+TIME*16.76+plan.x*16.98);
		ton=vec3(.165,.518,.512)*(.827+.297*chute+.211*grain);
		float reflet=pow(max(0.,dot(n,normalize(vec3(.64,.172,.748)))),6.);
		ton+=vec3(.735,.791,.739)*(.111+.521*fresnel+.23*rides+.614*reflet);
	}
	return ton*mix(vec3(1.),vec3(.367,.237,.199),soir);
}

void fragment() {
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 p=position_locale;
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(n,oeil-monde)<0.)n=-n;
	n.xz=mat2(vec2(.996802,.079915),vec2(-.079915,.996802))*n.xz;
	vec3 a=normalize(vec3(incidence.x,1.,incidence.y));
	float h=dot(n,a);
	float s=soleil_local(p,n);
	float v=smoothstep(-.179,.341,h)*s;
	// Même décalage d'axe que dans coulisses_plan.py. À l'intérieur,
	// les anneaux du parquet partagent le centre du premier rang.
	const float derive=1.08/(21.12-8.94);
	float dx=p.x-derive*21.12;
	float r=(derive*dx+sqrt(dx*dx+(1.-derive*derive)*p.z*p.z))/(1.-derive*derive);
	float radial=dx+derive*r;
	if(r<8.94) r=length(p.xz-vec2(1.08,0.));
	float d=distance(oeil,monde);
	vec2 proj=p.xy+p.z*vec2(.491,.863);
	float tache=poussiere(proj*.119);
	float trou=poussiere(proj*.566+.113*tache);
	float chaux=poussiere(proj*2.347+.058*trou);
	float grain=tache*.354+trou*.452+chaux*.194;
	vec3 c=pinceau(COLOR.rgb,p,n,UV);
	if(touche==4.) c=paroi(p,n,c);
	if(touche==2.){
		float a1=poussiere(p.xz*vec2(2.46,.096)+.03*grain);
		float a2=poussiere(p.xz*vec2(9.34,.182)+a1*.071);
		c*=.577+.514*a1+.324*a2;
		c*=mix(vec3(1.,.959,.977),vec3(.997,1.044,1.017),smoothstep(.28,.65,tache));
	}
	float k=clamp(.27+.352*n.y+.161*h+.255*grain,.136,1.);
	vec3 ton=c*(vec3(.201,.193,.19)*(.479+.799*k)+vec3(.201,.192,.176)*v+vec3(.714,.758,.801)*max(0.,h)*s);
	float ruine = smoothstep(-1.3,-.74,p.z);
	if(p.z<-.76 && r>=8.824 && p.y<5.64){
		float polie=.169+.831*smoothstep(-.14,.91,n.y);
		float niveau=abs(fract(p.y/HAUTEUR+.5)-.5);
		float ass=fract((r-8.94+.012)/BANC);
		float intime=fract((r-8.94+.016)/MARCHE);
		float aval=1.-smoothstep(.08,.996,ass);
		float pied=1.-smoothstep(8.86,14.18,r);
		ton*=mix(vec3(.717,.731,.521),vec3(1.02,1.03,1.),polie);
		float giron=1.-smoothstep(.062,.134,niveau);
		float doux=mix(1.-smoothstep(.043,1.,intime),aval,giron);
		float jus=mix(.247,.897,doux)+.31*(grain-.5);
		float patine=smoothstep(.61,.978,ass);
		jus*=.692+.274*smoothstep(8.76,19.74,r);
		jus*=1.-.39*patine;
		ton*=mix(vec3(1.),vec3(.633,.81,.82),smoothstep(4.,12.,p.x)*.743);
		ton*=vec3(1.,1.029,.782)*jus;
		float passage=1.-smoothstep(.058,.121,abs(ass-.857));
		ton*=1.-.135*passage;
		ton+=vec3(.039,.032,.006)*pow(doux,4.)*max(n.y,0.);
		float loge=smoothstep(7.,11.,p.x)*smoothstep(-7.3,-1.3,p.z)*(1.-smoothstep(2.6,3.223,p.y));
		ton*=mix(vec3(1.),vec3(.714,.816,.692),loge);
		ton*=mix(vec3(1.),vec3(.793,.803,.714),smoothstep(14.,21.,r)*smoothstep(1.7,4.4,p.y));
		if(p.x>8.46 && p.z>-.323*p.x && p.y>2.669){
			ton=mix(ton,c*vec3(.35,.362,.28)*(.47+.683*grain)+vec3(.734,.721,.594)*max(n.y,0.)*s,.829);
		}
		ton*=1.-.37*(1.-aval)*pied*(1.-niveau);
		ton*=.961+.186*smoothstep(8.91,16.3,r);
	}
	if(p.y<.923 && r<8.93 && p.z<.09){
		float bord=smoothstep(6.32,9.12,r);
		ton*=vec3(.791,.874,.597)*(1.-.231*bord);
		ton*=1.-.214*(1.-smoothstep(.14,.46,abs(r-8.9)));
		if(touche==2.){
			ton*=1.-.647*ligne((p.x+7.41)*29./14.82,.021);
			ton=mix(ton,ton*vec3(.489,.64,.59),smoothstep(.63,.936,grain)*.743);
		}
		ton*=1.-.267*smoothstep(-1.498,-.548,p.z)*(1.-smoothstep(.086,.311,p.y));
	}
	float retour=pan(p.x,-1.34,1.34,.154)*pan(p.z,3.55,5.48,.174);
	ton*=1.-.743*retour*(1.-smoothstep(3.432,3.691,p.y));
	float assise=smoothstep(.62,2.127,p.y);
	ton*=mix(vec3(1.),mix(vec3(.71,.682,.649),vec3(1.),assise),ruine);
	if(touche==25.) ton=c*vec3(.941,.955,1.293);
	ton*=.726+.551*grain;
	float lointain=smoothstep(14.,42.,d);
	float voile=ruine*smoothstep(.96,6.51,p.y)*(.129+.079*lointain);
	vec3 azur=mix(vec3(.291,.197,.278),vec3(.701,.663,.911),smoothstep(.12,.62,h));
	ton=mix(ton,azur,voile);
	if(p.z>.085 && p.y>.719){
		float cote=pan(p.x,6.803,7.44,.038)*pan(p.z,.71,3.913,.24);
		cote+=pan(p.x,-8.746,-6.564,.126)*pan(p.z,.41,3.831,.206);
		float portail=pan(p.x,-1.149,1.255,.047)*pan(p.z,3.54,8.615,.21);
		ton*=mix(vec3(1.),vec3(.44,.451,.54),min(1.,cote));
		ton*=mix(vec3(1.),vec3(1.323,1.379,1.191),smoothstep(.12,.517,h));
		float loges=pan(p.x,-6.034,5.483,.72)*pan(p.z,1.704,4.031,.54);
		ton*=mix(vec3(1.),vec3(1.058,1.052,1.001),loges*(.468+.532*s));
		ton*=mix(vec3(1.),vec3(.715,.78,.825),cote);
		float aile=pan(p.x,6.822,15.46,.17)*pan(p.z,.738,5.338,.17);
		ton*=mix(vec3(1.),vec3(.806,.861,.934),aile);
		ton*=mix(vec3(1.),vec3(.233,.22,.316),portail*(1.-smoothstep(2.84,3.146,p.y)));
	}
	if(p.z>5.28 && p.z<8.631 && p.y<3.19 && abs(p.x-1.195)<4.616)ton*=.14;
	if(p.z>-.92 && p.z<5.4 && p.y<2.755 && abs(p.x-10.731)<.864)ton*=.471;
	if(p.y>5.54 && r>20.663){
		float sommet=smoothstep(.761,.985,n.y);
		float veinure=poussiere(proj*1.155);
		float lichen=smoothstep(.572,.84,grain+.147*(veinure-.5));
		ton*=mix(vec3(.806,.803,.684),vec3(1.357,1.368,.903),sommet);
		ton*=1.-.602*lichen;
		ton*=.792+.394*veinure;
	}
	// En haut du dernier rang l'ombre des colonnes se prolonge sur le chemin.
	if(p.y>5.54 && r>20.663 && n.y<.71){
		ton*=vec3(.864,.966,.817);
	}
	if(p.y>.12 && p.y<.781 && p.z<-.43 && abs(p.x)<9.62){
		float bordure=pan(p.x,-1.03,1.03,.04);
		ton=mix(ton,vec3(.564,.47,.273)*(.744+.471*grain),.243+.32*bordure);
	}
	// Le ciel froid se réfléchit sous les tablettes. Les deux loges restent baignées d'ocre.
	if(p.y>1.91 && p.z>-.72){
		float axe=pan(p.x,-5.64,4.83,1.133)*pan(p.z,1.667,3.626,.31);
		float pan_gauche=pan(p.x,6.53,7.37,.114)*pan(p.z,.581,3.984,.168);
		ton*=mix(vec3(1.),vec3(.643,.657,.756),pan_gauche);
		ton+=vec3(.084,.083,.162)*pan_gauche*smoothstep(2.31,5.63,p.y);
		float haut=smoothstep(3.683,4.04,p.y);
		ton+=vec3(.061,.053,.029)*haut*axe*(.811+.342*grain);
	}
	// Pied assombri de chaque dalle et reprise de taille au milieu du gradin.
	if(r>8.906 && r<21.094 && p.z<-.87 && p.y<4.326){
		float pas=BANC;
		float strie=ligne((r-8.94)/pas-.512,.009);
		float chant=mix(.63,1.052,smoothstep(.058,.476,abs(fract((r-8.94)/pas+.02)-.5)));
		float secteur=1.-smoothstep(.907,1.226,abs(atan(radial,-p.z)));
		ton*=mix(vec3(1.),vec3(.864,.903,.865)*(.516+.617*chant-.216*strie),secteur);
		float nez=ligne((r-8.94)/pas-.03,.031);
		ton+=vec3(.071,.061,.025)*nez*secteur;
	}
	if(p.x>8.943 && p.z>-.226*p.x && p.y>.061){
		float patine=pan(p.x,9.02,13.775,.623)*pan(p.z,-3.,.07,.1);
		ton=mix(ton,vec3(.101,.102,.069)+ton*vec3(.861,.831,.78),.687*patine);
		float arc=pan(p.x,9.983,11.46,.21)*pan(p.z,-.92,.17,.23);
		ton*=1.-.625*arc*(1.-smoothstep(2.209,2.638,p.y));
	}
	float ombre=pan(p.x,-1.148,1.335,.02)*pan(p.z,3.612,4.234,.168)*(1.-smoothstep(2.726,3.08,p.y));
	ton=mix(ton,c*vec3(.593,.497,.376),ombre*smoothstep(.676,.85,abs(p.x-.093)));
	ton*=1.-.12*pan(p.x,6.743,6.918,.037)*smoothstep(1.71,2.938,p.z);
	if(p.y<.074 && r<8.93 && p.z<0.){
		float creux=1.-smoothstep(.074,.529,abs(r-8.077));
		ton*=vec3(.913,.978,.909)*(1.-creux*.097);
		ton+=vec3(.058,.037,.018)*smoothstep(.729,.873,grain);
	}
	float cimes=smoothstep(.92,3.867,p.y);
	ton+=vec3(.081,.058,.063)*ruine*cimes*pan(p.x,-6.18,5.63,.357)*(1.-smoothstep(3.815,4.223,p.z));
	ton+=vec3(.068,.056,.031)*pan(p.z,-1.14,-.111,.201)*pan(p.y,.661,.781,.07)*pan(p.x,-9.6,9.6,.234);
	float couchant = smoothstep(-12.,5.,p.z);
	// Les marches sont deux fois moins profondes que les sièges. Le changement de
	// niveau donne le contraste, pas une bande opaque peinte en travers des girons.
	if(p.z<-.21 && r>8.906 && r<21.12 && p.y<4.326) {
		float angle=degrees(atan(radial,-p.z));
		float cote=min(abs(angle+46.581),abs(angle+80.412));
		cote=min(cote,min(abs(angle-52.537),abs(angle-70.577)));
		float pente=min(cote,abs(angle-12.053));
		float marche=1.-smoothstep(3.38,3.72,pente);
		float surface_horizontale=smoothstep(.147,.76,n.y);
		float bord=smoothstep(.036,.743,fract((r-8.94+.006)/BANC));
		float noir=1.-smoothstep(3.48,4.64,pente);
		ton*=1.-.126*marche-.416*(1.-surface_horizontale)*noir;
		ton*=mix(vec3(1.),vec3(.768,.797,.661),smoothstep(.4,4.,-p.x));
		ton*=mix(vec3(1.),vec3(.811,.828,.72),pan(p.x,-2.61,3.54,2.4));
		ton+=vec3(.066,.065,.044)*surface_horizontale*(1.-marche)*(1.-bord);
		ton+=vec3(.037,.038,.007)*surface_horizontale*(1.-marche)*smoothstep(.107,.537,grain);
		float pied=fract((r-8.94+.008)/MARCHE);
		vec3 quart=vec3(.043,.029,.016)+vec3(.294,.266,.127)*(1.-smoothstep(.071,1.,pied));
		quart*=.668+.506*grain;
		quart*=.874+.221*s;
		quart*=.69+.31*smoothstep(.763,2.973,pente);
		ton=mix(ton,quart,marche*surface_horizontale*.651);
		ton*=1.-.297*marche*(1.-surface_horizontale)*smoothstep(.98,3.11,pente);
	}
	// Percements et embrasures des tours latérales.
	if(p.z>1.31 && p.z<4.114 && p.y>1.07 && abs(p.x)<6.27) {
		float creux=pan(p.y,1.173,3.719,.127);
		float jour=smoothstep(.37,.86,n.y);
		float fond=pan(p.x,-5.27,-2.62,.321)+pan(p.x,1.813,4.306,.321);
		float arcade=pan(p.z,2.781,3.68,.176);
		ton*=1.-.392*creux*fond*arcade;
		ton+=vec3(.083,.097,.083)*creux*fond*(.336+.783*grain);
		if(touche==25.) ton=mix(ton,vec3(.019,.017,.041),.883);
		float mur=pan(p.z,3.616,3.821,.007);
		ton=mix(ton,c*vec3(.753,.676,.544),mur*pan(p.y,.92,3.114,.149)*pan(abs(p.x),.904,1.32,.014));
		ton*=1.-.122*creux*(1.-jour)*smoothstep(.913,1.497,abs(p.x));
	}
	// La loge et le palier prolongent les assises de l'anneau.
	if(p.x>6.427 && p.z<1.726){
		float haut_degre=pan(p.z,-9.491,1.738,1.847)*smoothstep(1.506,2.919,p.y);
		float bord_haut=pan(p.x,9.047,20.84,.646)*haut_degre;
		float expose=smoothstep(.017,.84,n.y);
		vec3 pierre=vec3(.158,.157,.083)*(.623+.886*grain);
		pierre+=vec3(.069,.084,.099)*smoothstep(3.,4.517,p.y);
		pierre+=vec3(.558,.604,.438)*expose;
		ton=mix(ton,pierre,bord_haut*.813);
		float sous_voute=pan(p.x,9.011,12.493,.19)*pan(p.z,-1.011,.053,.08)*pan(p.y,.619,3.158,.23);
		float bord_baie=smoothstep(.602,.728,abs(p.x-10.731));
		ton=mix(ton,vec3(.171,.158,.096)*(.619+.81*grain),sous_voute*bord_baie*.819);
	}
	if(p.z>.003 && p.y>.85 && p.y<5.189 && p.x< -7.413){
		ton+=vec3(.133,.087,.033)*pan(p.x,-15.575,-8.613,.309)*pan(p.z,.037,.136,.152);
		ton=mix(ton,ton*vec3(.88,.943,1.131)+vec3(.094,.058,.049),pan(p.x,-8.11,-7.16,.532));
	}
	float tableau=pan(p.z,3.474,4.089,.014)*pan(p.y,.758,3.156,.027);
	float chanfrein=pan(abs(p.x-.044),.826,1.203,.049);
	ton=mix(ton,c*vec3(.887,.83,.688)*(.814+.379*grain),tableau*chanfrein*.956);
	float entree=pan(p.y,.721,2.927,.143)*pan(p.z,4.074,8.52,.11);
	ton=mix(ton,vec3(.027,.024,.044)+ton*.231,entree*pan(p.x,-.835,.924,.17));
	float loge_haute=pan(p.x,-5.601,4.653,.123)*pan(p.z,2.07,3.143,.047);
	ton+=vec3(.023,.026,.008)*loge_haute*smoothstep(3.616,3.94,p.y);
	float gradin_haut=pan(p.x,9.174,18.447,.633)*pan(p.z,-7.828,.173,.147);
	float usure=pan(p.x,8.666,18.347,2.734)*pan(p.z,-9.438,1.3,1.331)*smoothstep(2.37,3.717,p.y);
	ton*=1.-.208*usure*(1.-smoothstep(.203,.74,grain));
	// Le dernier rayon passe au-dessus du seuil du vomitoire. La patine
	// occupe ses joues, la tranche supérieure reste claire.
	float rive=pan(p.x,9.183,19.483,.873)*pan(p.z,-3.212,1.752,.717)*smoothstep(2.387,3.396,p.y);
	ton+=vec3(.113,.122,.069)*rive*(.724+.531*grain);
	float ouest=pan(p.x,5.118,13.037,.634)*pan(p.z,-14.056,-5.482,1.778);
	ton*=1.-.183*ouest;
	float lumiere_loge=pan(p.y,1.263,3.546,.197)*pan(p.z,2.218,3.692,.342)*loge_haute;
	ton+=vec3(.041,.059,.028)*lumiere_loge*smoothstep(.04,.62,n.x+.34);
	float voile_voute=pan(p.x,-2.496,1.92,.133)*pan(p.z,2.01,2.437,.039)*pan(p.y,.783,1.044,.034);
	ton+=vec3(.014,.027,.02)*voile_voute;
	ton*=1.-.318*(1.-smoothstep(.0,.54,n.y))*gradin_haut;
	float carrelage=pan(p.y,-.087,.176,.261)*pan(p.z,-8.734,-.94,.178);
	ton*=1.-.049*carrelage;
	// Intrados de la loge latérale. La découpe de sa joue gauche est
	// visible sur plusieurs mètres avant que le mur de fond apparaisse.
	float tunnel=pan(p.x,9.999,11.464,.028)*pan(p.z,-.851,5.221,.037)*(1.-smoothstep(2.36,2.671,p.y));
	ton=mix(ton,vec3(.014,.019,.016)+ton*.076,tunnel);
	float jupe=pan(p.x,9.971,11.514,.067)*pan(p.z,-1.157,-.845,.021)*pan(p.y,2.027,2.72,.174);
	ton*=1.-.437*jupe;
	float socle=pan(abs(p.x),1.027,3.184,.011)*pan(p.z,2.21,3.637,.148)*pan(p.y,.76,1.087,.018);
	ton*=mix(vec3(1.),vec3(.449,.629,.596),socle*(1.-smoothstep(.58,.93,n.y)));
	float rade=pan(p.z,-.671,2.71,1.092)*pan(p.x,-9.613,9.631,.374)*pan(p.y,.679,.845,.074);
	ton*=mix(vec3(1.),vec3(.842,.943,.878),rade);
	ton+=vec3(.016,.017,.013)*lointain;
	ton=mix(ton,ton*vec3(.26,.122,.095)*(.546+.541*couchant)+vec3(.004,.006,.013),soir);
	// La teinte le long de l'allée se poursuit sur le retour de la baie.
	// L'usure se lit à l'arête des sièges, la tranche reste en retrait.
	if(p.x>8.831 && p.z<.1 && r<21.14 && p.y>1.174) {
		float transition=smoothstep(1.165,1.386,atan(radial,-p.z));
		float tournant=pan(p.y,2.597,5.473,.427)*transition;
		float face=smoothstep(.103,.803,n.y);
		float biais=clamp((atan(radial,-p.z)-.4224*3.14159265)/(1.493-.4224*3.14159265),0.,1.);
		float nez=fract((r-8.94)/BANC+3.*(1.-cos(biais*3.14159265)));
		float assise_retour=(.41+.401*smoothstep(.018,.85,1.-nez))*(.77+.317*grain);
		vec3 calcaire=vec3(.151,.144,.072)*(.719+.528*grain);
		calcaire+=vec3(.713,.746,.544)*face*assise_retour;
		ton=mix(ton,calcaire*(1.-soir*.878),tournant*.817);
	}
	float ombre_porte=pan(p.z,3.71,4.33,.092)*pan(p.y,.779,3.242,.062)*pan(p.x,-1.066,1.236,.171);
	ton*=1.-.268*ombre_porte;
	if(p.x>6.769 && p.x<14.412 && p.z>.363 && p.z<.971 && p.y>3.491) {
		ton=mix(ton,c*(.261+.284*grain)+vec3(.042,.039,.037),.613);
		if(touche==25.) ton=vec3(.033,.023,.039);
	}
	// Rebond diffus sur les pierres, jusque dans les contremarches.
	if(p.y<5.56 && r>8.906 && r<21.12 && p.z<-.91) {
		float horizontal=smoothstep(.15,.83,n.y);
		float relief=smoothstep(.016,.106,max(max(ton.r,ton.g),ton.b));
		vec3 ombre_douce=vec3(.103,.091,.058)*(.693+.639*grain);
		ton+=ombre_douce*(1.-.78*horizontal)*(1.-.61*relief)*(1.-.83*soir);
	}
	if(p.x>13.86 && p.x<18.691 && p.z>3.173 && p.y<4.021) {
		vec3 local=p-vec3(16.34,0.,3.268);
		float u=abs(local.x)-1.836;
		float v=local.y-2.195;
		float lampe=1./(1.+6.2*(u*u+v*v)+2.17*(local.z-.74)*(local.z-.74));
		float rebond=.329*(1.-smoothstep(.14,1.06,local.y))+.196*max(0.,n.z);
		ton+=c*(vec3(.193,.266,.253)*rebond+vec3(1.229,.617,.219)*lampe*(.464+.764*soir));
		if(touche==7.) ton=vec3(1.674,1.103,.438);
		if(touche==9.) {
			float poli=pow(max(0.,dot(n,normalize(vec3(.62,.425,.656)))),13.);
			ton+=c*vec3(.151,.126,.118)*(.311+.71*grain)+vec3(.464,.308,.162)*poli;
		}
		if(touche==25.) {
			vec2 pave=vec2(local.x+.053,local.y+.015)/.154;
			float joints=max(ligne(pave.x,.022),ligne(pave.y,.024));
			float carreau=poussiere(floor(pave)*.71);
			float bord=ligne(pave.y-.045,.021)+ligne(pave.x-.048,.014);
			ton=mix(ton,vec3(dot(ton,vec3(.246,.659,.095))),.198);
			ton*=vec3(.619,.719,.542)*(.671+.483*carreau);
			ton+=vec3(.048,.076,.067)*bord*(.327+.763*grain);
			ton=mix(ton,vec3(.081,.109,.089),.579*joints);
			ton+=vec3(.203,.133,.079)*lampe;
		}
		if(touche==6. && abs(local.x)<1.674 && p.y<1.519) {
			vec3 vue=normalize(oeil-monde);
			vue.xz=mat2(vec2(.996802,.079915),vec2(-.079915,.996802))*vue.xz;
			ton=eau_de_scene(p,n,grain,vue);
		}
	}
	ton=coulisses(p,n,c,s,h,grain,d,ton);
	ALBEDO=distance_rue(ton,monde,oeil);
}

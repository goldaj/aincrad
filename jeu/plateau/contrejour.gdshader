shader_type spatial;
// La couche d'air du couchant du 001 s'intercale entre les opaques et
// les embruns. Les masses en suspension dépendent du rayon de chaque œil.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D profondeur : hint_depth_texture, filter_nearest, repeat_disable;
uniform sampler2D scene : hint_screen_texture, filter_linear_mipmap, repeat_disable;
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
#include "res://plateau/reflets_fleches.gdshaderinc"
#include "res://plateau/plan_jardin.gdshaderinc"
uniform vec2 pile = vec2(-1302.,1677.9);
uniform vec3 flamme = vec3(-848.,70.073,1685.8);

void vertex() {
	POSITION = vec4(VERTEX.xy,1.,1.);
}

float nuage(vec2 p) {
	return textureLod(bruit,p,0.).r;
}

// Bancs de nuages sombres à la limite du regard. Un anneau autour du lac
// donne une parallaxe et garde une échappée sous les parties hautes.
// L'inversion chaude dans le lointain étire visuellement leurs sommets.
float epaule(float x, float largeur) {
	float t = abs(x)/largeur;
	return (1.-smoothstep(.0,1.36,t))*.39 + .61*max(0.,1.-t);
}

vec3 bancs(vec3 ciel, vec3 oeil, vec3 r, float jour, float frange) {
	vec2 axe = normalize(r.xz+vec2(.0001));
	vec2 a = oeil.xz-vec2(-848.,1686.);
	float b = dot(a,axe);
	float d = sqrt(max(.0,868.*868.-dot(a,a)+b*b))-b;
	vec2 loin = a+axe*d;
	float az = atan(-loin.x,-loin.y);
	float y = oeil.y+r.y*d/max(.0001,length(r.xz));
	float nord = epaule(az+.094,.264);
	float hauteur = -9.+59.*epaule(az-1.602,.235)+16.*epaule(az-1.253,.296);
	hauteur += 41.1*epaule(az-1.016,.226)+29.*epaule(az-.879,.176)+36.*epaule(az-.593,.391);
	hauteur += 82.7*epaule(az-.289,.173)+67.*epaule(az-.185,.32);
	hauteur += 83.*nord+72.*epaule(az+.239,.411);
	float ride = nuage(loin*.00201);
	hauteur += (ride-.5)*11.+2.73*(frange-.5)+sin(az*21.)*3.1;
	float ombre = (1.-smoothstep(hauteur-3.,hauteur+4.3,y));
	float repli = 1.-smoothstep(hauteur-79.,hauteur-16.,y);
	vec3 rc = mix(vec3(.143,.064,.054),vec3(.699,.213,.086),jour);
	rc *= .733+.34*ride+.243*repli;
	vec3 manteau = mix(rc,ciel,.041+.243*jour+.076*repli);
	return mix(ciel,manteau,1.*ombre*smoothstep(-.228,-.10,r.y));
}

// Deux nappes de vapeur portent la lumière sous la voûte. La nappe
// inférieure glisse vers l'est, les cirrus supérieurs restent en travers.
vec3 crepuscule(vec3 oeil, vec3 r, float jour, float couchant) {
	float h = r.y;
	vec2 p = oeil.xz+r.xz*(250./max(.167,.209+h));
	vec2 q = p*.00073+TIME*vec2(.00041,-.00015);
	float a = nuage(q);
	float b = nuage(q*2.7+vec2(.097*a,-.072*a));
	float c = nuage(q*9.24+vec2(-.087*b,.222*a));
	float d = nuage(q*29.12+vec2(.067*b,.121*c));
	float masse = .428*a+.29*b+.188*c+.094*d;
	float diffusion = smoothstep(.166,.562,h)*(.143+.23*jour);
	float eclair = clamp(.746*jour+.159-.561*h+.406*(masse-.5)+diffusion+.112*smoothstep(.22,.62,h),0.,1.);
	float bas = 1.-smoothstep(-.108,.416,h+.097*(masse-.5));
	float feu = clamp(.65*eclair+.57*bas-.264+.11*couchant,0.,1.);
	float lavis = clamp((1.-eclair)*1.57-.29+.21*(.5-a),0.,1.);
	vec3 ombre = mix(vec3(.136,.068,.059),vec3(.012,.017,.022),lavis);
	vec3 haut = mix(ombre,vec3(.922,.224,.059),smoothstep(.162,.918,eclair));
	vec3 bas_ciel = mix(vec3(.174,.063,.041),vec3(1.19,.281,.067),feu);
	bas_ciel = mix(bas_ciel,vec3(1.151,.633,.096),smoothstep(.497,.992,jour)*(.632+.374*bas));
	vec3 ciel = mix(haut,bas_ciel,bas);
	ciel+=vec3(.243,.087,.033)*smoothstep(.143,.763,h)*(.33+.587*jour);
	float voile = smoothstep(.328,.692,masse);
	float bord = smoothstep(.491,.622,masse)*(1.-smoothstep(.63,.75,masse));
	float puits = clamp(.23+.81*(1.-jour)+.837*h,0.,1.);
	ciel *= 1.-puits*(.229*voile+.167*(c-.421)+.077*(d-.413));
	ciel += vec3(.23,.095,.028)*(bord*.38+pow(abs(d-.336),2.)*.43)*feu;
	vec2 s = vec2(p.x-p.y*.151,p.y*.297+p.x*.15)*.003451;
	float fil = nuage(s*vec2(.351,2.733)+.245*a);
	float traine = smoothstep(.682,.878,fil+.133*b)*(1.-smoothstep(.04,.19,abs(h-.081)));
	ciel += vec3(.121,.079,.023)*traine;
	ciel *= mix(vec3(.796,.831,.911),vec3(.91,.814,.737),jour);
	ciel = bancs(ciel,oeil,r,jour,d);
	float orage=(1.-smoothstep(.137,.83,jour))*smoothstep(.071,.386,h+.267*(masse-.5)+.172*(c-.481));
	ciel=mix(ciel,vec3(.013,.016,.023)+vec3(.028,.023,.028)*(.54*b+.46*d),orage*.741);
	// La lumière qui traverse les nuages effiloche la limite du banc sombre.
	float trouee=smoothstep(.316,.747,.364*a+.31*b+.24*c+.086*d);
	float cirrus=smoothstep(.374,.81,.466*fil+.367*c+.167*d);
	ciel+=vec3(.113,.041,.016)*orage*(.151+.782*trouee+.547*cirrus);
	ciel*=vec3(1.141,1.086+.046*jour,1.13-.498*jour);
	ciel*=mix(vec3(1.),vec3(1.08,.835,.79),smoothstep(.107,.661,jour)*.598);
	float etincelle=smoothstep(.296,.739,couchant)*exp(-9.67*abs(h-.087));
	ciel+=vec3(.205,.083,.012)*etincelle;
	float sillon = r.y-.088-.019*r.x+.049*r.z+.0139*a;
	ciel += vec3(.196,.109,.066)*exp(-abs(sillon)*131.)*smoothstep(.073,.767,jour)*(.37+.69*b);
	// Le dessous du front de nuages prend la lumière de la trouée ouest.
	// L'angle de la lisière ambrée dépend du rayon dans le monde, le vent
	// disperse les filaments plus haut. La crête garde sa propre parallaxe.
	float ouest=-r.x/max(.001,length(r.xz));
	float levant=smoothstep(.074,.41,h)*smoothstep(.0,.66,h+ouest*.226+.188);
	float fin_orage=h-.26*ouest+.128*(b-.5)+.086*(a-.5)+.044*(c-.5);
	float couvercle=smoothstep(.296,.798,fin_orage);
	float roux=smoothstep(-.472,.872,ouest-.28*h+.163*(a-.532));
	vec3 miel=mix(vec3(.74,.136,.049),vec3(1.418,.617,.131),roux);
	miel=mix(miel,vec3(.11,.027,.014),.773*smoothstep(.117,.568,fin_orage));
	vec3 ardoise=vec3(.021,.017,.024)+vec3(.077,.037,.023)*(.89*a+.38*cirrus);
	vec3 trouee_ouest=mix(miel,ardoise,couvercle);
	vec2 stries=vec2(ouest+.287*r.z,h+.614*r.z+.07*b+.021*c);
	float lin=nuage(stries*vec2(.123,.531)+vec2(.216,TIME*.000256));
	float boucles=stries.x+.737*stries.y+.173*b+.061*fil+.019*c+.007*d;
	float liseron=(1.-smoothstep(.0,.033,abs(fract(boucles*4.631)-.5)))*smoothstep(.276,.716,lin);
	trouee_ouest*=.659+.436*b+.244*c-.063*d;
	trouee_ouest+=vec3(.106,.066,.049)*(.413+roux)*(.721*liseron+.371*smoothstep(.569,.698,lin));
	ciel=mix(ciel,trouee_ouest,.921*levant*smoothstep(-.35,.067,-r.z));
	float soie=smoothstep(.04,.419,h)*smoothstep(.091,.561,r.z*-1.);
	ciel=mix(ciel,ciel*vec3(.727,.796,1.067),soie*(1.-roux)*.673);
	// Quelques trouées rases accrochent le bord froid des cumulus.
	float front=(1.-smoothstep(.125,.788,ouest))*smoothstep(.094,.299,h+.076*(b-.5)+.033*(c-.481));
	float front_haut=1.-smoothstep(.294,.617,h);
	vec3 revers=vec3(.017,.016,.02)+vec3(.071,.058,.049)*(.809*b+.277*c+.268*cirrus);
	ciel=mix(ciel,revers,front*(.961*front_haut+.423*(1.-front_haut)));
	float laine=smoothstep(.27,.694,h)*smoothstep(.195,.831,ouest);
	ciel+=vec3(.038,.041,.016)*laine*ciel;
	ciel*=mix(vec3(1.),vec3(1.064,.644,.743),smoothstep(.19,.587,jour)*(1.-smoothstep(.641,.993,jour))*(1.-levant));
	// Un banc d'air sec entre la vallée et la mer de nuages.
	float coulee=exp(-19.1*abs(h-.021+.032*(a-.5)))*smoothstep(.752,.987,ouest);
	ciel+=vec3(.439,.237,.056)*coulee;
	float baie=smoothstep(.096,.543,ouest)*(1.-smoothstep(.473,.984,ouest));
	ciel=mix(ciel,ciel*vec3(1.038,.713,.825)+vec3(.087,.007,.002),baie*front_haut);
	float dessous_rouge=(1.-smoothstep(-.143,.433,ouest))*smoothstep(.231,.469,h);
	ciel*=mix(vec3(1.),vec3(.688,.521,.627),dessous_rouge);
	// La rive nord reste sous le front froid. La bande au-dessus de
	// la corniche est projetée sur le plafond, à l'échelle du vallon.
	vec2 voute=oeil.xz+r.xz*(100.-oeil.y)/max(.041,h);
	float menace=smoothstep(1721.,1861.,voute.y+39.*(a-.5)+13.*(b-.4))*smoothstep(.064,.239,h);
	float creux=smoothstep(.327,.937,ouest);
	float froid=1.-smoothstep(.223,.487,ouest-.171*(a-.5));
	vec3 ombre_froide=vec3(.029,.031,.034)*(.438+.529*b+.666*d);
	vec3 reflets=mix(ciel*vec3(.416,.287,.478),ciel*vec3(.917,.609,.706),creux);
	ciel=mix(ciel,mix(reflets,ombre_froide,.816*froid),menace*.967);
	ciel*=mix(vec3(1.),mix(vec3(.386,.54,.732),vec3(.764,.694,.863),creux),menace);
	ciel+=vec3(.019,.032,.006)*(1.-menace)*smoothstep(.247,.791,roux)*(1.-smoothstep(.119,.186,h));
	float cirque=(1.-menace)*smoothstep(.288,.67,h);
	ciel*=mix(vec3(1.),mix(vec3(.516,1.016,1.087),vec3(.849,.669,.326),roux),cirque*.861);
	ciel*=mix(vec3(1.),vec3(.937,1.18,1.046),(1.-menace)*front_haut*roux);
	// L'ombre de la pile portée dans la brume rejoint son chapiteau.
	// L'intersection en plan garde son écart angulaire depuis tout le vallon.
	vec2 axe = normalize(r.xz+vec2(.00001));
	vec2 delta = pile-oeil.xz;
	float touche = dot(axe,delta);
	float ecart = abs(axe.x*delta.y-axe.y*delta.x);
	float y = oeil.y+touche*r.y/max(.0001,length(r.xz));
	float foudre = smoothstep(141.,414.,touche)*smoothstep(77.,101.,y);
	float rayon = 35.641+.619*(1.-smoothstep(102.,122.,y))+1.121*(a-.5)+.57*(b-.5);
	float colonne = foudre*(1.-smoothstep(rayon-1.08,rayon+1.62,ecart));
	colonne *= 1.-smoothstep(329.,489.,y);
	ciel = mix(ciel,vec3(.225,.089,.092)*(.714+.292*masse)+.095*ciel,colonne*.847);
	return ciel;
}

// Poussière dorée frappée de côté. Même ombre nuageuse sur les arbres,
// la craie et l'herbe quand la caméra tourne ou redescend à hauteur d'œil.
vec3 rive(vec3 teinte, vec3 p, vec3 oeil, float d, float jour, float soleil_rasant, vec3 normale) {
	vec2 q = p.xz+soleil.xz*(91.-p.y)*.87;
	float ombre = nuage(q*.0028+vec2(.00059,.00026)*TIME);
	float fente = nuage(q*.01061+.076*ombre);
	float lisiere = nuage(q*.03585-.13*fente);
	float nuages = smoothstep(.38,.691,.657*ombre+.239*fente+.146*lisiere);
	float percee = clamp(.089+.987*nuages,.0,1.12);
	float loin = smoothstep(21.,111.,d);
	vec4 air = air_du_plateau(p,oeil);
	// Les formes ombrées restent lisibles à travers l'or de l'horizon.
	vec3 couleur = max(vec3(0.),teinte-air.rgb*air.a*1.059);
	vec3 ambre = vec3(.703,.638,.468);
	float est = smoothstep(.086,.907,jour);
	float eclaire = mix(.071,.376,percee)*mix(.138,1.17,est);
	vec3 roches = couleur*mix(vec3(.787,.73,.697),ambre*1.72,est);
	roches *= eclaire;
	float etage = smoothstep(46.,61.,p.y);
	float sombre = mix(.28,.92,est)*(.368+.395*percee);
	float doux = smoothstep(202.,783.,d);
	vec3 reflet = mix(vec3(.021,.017,.014),vec3(.136,.071,.047),doux);
	reflet *= mix(.49,1.684,est);
	vec3 bas = mix(vec3(.004,.006,.008),vec3(.085,.039,.023),soir*doux);
	vec3 haut = mix(roches,teinte*vec3(1.27,.854,.673),.125*sombre);
	haut += reflet*.46;
	vec3 vallee = roches*vec3(.94,1.091,.926)+reflet+bas;
	vec3 plan = mix(vallee,haut,etage);
	plan += vec3(.021,.012,.004)*soleil_rasant;
	// Éclaircies sur les pâtures et les ombres entre les rideaux de pins.
	float vert = smoothstep(.007,.062,couleur.g-.468*couleur.r-.087*couleur.b);
	float coup = clamp(percee*percee*(.113+.887*est),.0,1.23);
	// Ouvrir trois plans entre la nappe et la lisière supérieure.
	float pente_nord = 1.-smoothstep(153.,421.,distance(p.xz,vec2(-886.,1602.)));
	float penombre = smoothstep(2.,11.,p.y)*(1.-smoothstep(37.,53.,p.y));
	float sous_bois = smoothstep(.057,.438,max(couleur.g,couleur.r));
	plan *= 1.-.667*pente_nord*sous_bois*penombre;
	float brumes = smoothstep(81.,301.,d)*(1.-smoothstep(.0,53.,p.y));
	plan += vec3(.022,.016,.018)*brumes*pente_nord;
	float lumiere = exp(-abs(p.z-1696.+.426*(p.x+989.))*.047);
	float rive_eclairee = exp(-.126*abs(p.z-1669.+(p.x+898.)*.484));
	float eclaircie = (1.-smoothstep(3.,11.,p.y))*pente_nord;
	plan += vec3(.184,.126,.024)*(lumiere+.679*rive_eclairee)*vert*eclaircie;
	plan += vec3(.063,.079,.023)*vert*coup;
	float col = smoothstep(25.,57.,p.y)*(1.-smoothstep(57.,68.,p.y));
	plan += vec3(.076,.043,.018)*col*smoothstep(286.,641.,d);
	float adret = 1.-smoothstep(58.,184.,distance(p.xz,vec2(-918.,1643.)));
	plan = mix(plan,plan*vec3(.247,.209,.202)+vec3(.029,.031,.027),
			adret*.887*smoothstep(2.,7.,p.y)*(1.-smoothstep(31.,37.,p.y)));
	// Les épaules de la crête prennent des couleurs de plus en plus proches
	// de l'air au-delà des premiers rideaux de pins.
	float brise = smoothstep(154.,441.,d)*smoothstep(-.107,.018,(p.y-oeil.y)/max(d,.001));
	vec3 ombre_col = mix(vec3(.171,.068,.047),vec3(.611,.267,.071),jour);
	plan = mix(plan,ombre_col*.725+.094*plan,.892*brise);
	float lait = pow(jour,7.)*smoothstep(329.,706.,d)*smoothstep(7.,58.,p.y);
	plan = mix(plan,vec3(1.026,.627,.289),lait*.854);
	// La forêt retrouve des plans détachés dans la brume, avec un
	// contre-jour plus chaud que les trouées au pied des arbres.
	float mat = smoothstep(147.,343.,d)*(1.-smoothstep(1527.,1691.,p.z));
	mat *= 1.-smoothstep(47.,72.,p.y);
	float adouci = smoothstep(.007,.17,(p.y-oeil.y)/max(d,.001)+.13);
	vec3 brouillard = mix(vec3(.086,.048,.033),vec3(.899,.25,.056),smoothstep(.011,.85,jour));
	plan = mix(plan,brouillard*(.42+.33*adouci)+.13*teinte,mat*(.33+.36*adouci));
	// Des éclaircies de pâture et des rubans de lisière à différentes échelles.
	// Le motif suit le relief. Gorge et route gardent leurs propres valeurs.
	vec2 tertre = vec2(p.x+961.,p.z-1683.);
	float biais = dot(tertre,vec2(.34,.94));
	float arrondi = length(vec2(tertre.x/72.,(biais+6.84*sin(.057*tertre.x))/26.));
	float pente_est = (1.-smoothstep(.257,.994,arrondi+.163*(lisiere-.5)))*(.486+.514*smoothstep(-3.,9.,biais+1.79*ombre));
	float eclairement = mix(.13,1.,smoothstep(.026,.929,normale.y));
	float manteau = (.192+.683*eclairement)*(.357+.528*fente+.383*ombre+.183*nuages);
	float val = smoothstep(1.81,3.8,p.y)*(1.-smoothstep(24.,36.,p.y));
	float sentier = exp(-1.68*abs(biais-.082*tertre.x+1.85*sin(.181*tertre.x)));
	float filet_or = smoothstep(65.,101.,d);
	plan += vec3(.171,.155,.029)*pente_est*val*manteau*(.932+1.285*sentier)*filet_or;
	vec2 raie=vec2(p.x+951.,p.z-1668.);
	float route=raie.y+.432*raie.x-1.487*sin(.423*raie.x)+2.084*cos(.228*raie.x);
	float front=smoothstep(1532.,1653.,p.z)*(1.-smoothstep(1701.,1734.,p.z));
	float ecluse=front*(1.-smoothstep(2.4,8.5,abs(route)))*(1.-smoothstep(22.,71.,abs(raie.x)));
	plan+=vec3(.094,.058,.018)*ecluse*eclairement*val*filet_or;
	plan*=1.-.144*ecluse*eclairement*val;
	float sillon=1.-smoothstep(.033,.577,abs(route));
	plan+=vec3(.114,.077,.032)*ecluse*sillon*val*(.312+fente);
	float saulaie=1.-smoothstep(.55,.984,length(vec2(p.x+829.,p.z-1623.)/vec2(65.,51.)));
	plan=mix(plan,plan*.399+vec3(.024,.022,.017)+vec3(.017,.014,.006)*lisiere,
			saulaie*smoothstep(58.,114.,d)*smoothstep(2.,5.,p.y)*(1.-smoothstep(13.,31.,p.y)));
	vec2 c = vec2(p.x+1138.,p.z-1718.);
	float herbe = length(c*vec2(.0031,.0065));
	float coteau = sin(dot(p.xz,vec2(.031,.092))+1.01*fente+.97*ombre);
	float breche = smoothstep(.026,.978,coteau)*(.261+.931*manteau);
	float apercu = (1.-smoothstep(.56,1.04,herbe))*smoothstep(3.,22.,p.y)*(1.-smoothstep(31.,35.,p.y));
	plan += vec3(.236,.183,.022)*apercu*(.053+.882*breche)*eclairement;
	float futaie = smoothstep(128.,297.,d)*smoothstep(6.,33.,p.y);
	plan = mix(plan,plan*vec3(.395,.433,.509)+vec3(.027,.013,.012),
			futaie*.772*(1.-smoothstep(1496.,1687.,p.z)));
	float plateau = smoothstep(61.46,61.676,p.y)*(1.-smoothstep(61.87,62.17,p.y));
	float nappe=1.-smoothstep(68.,84.,abs(p.x-flamme.x));
	nappe*=smoothstep(1631.,1661.,p.z)*(1.-smoothstep(1686.,1687.,p.z));
	plateau*=nappe;
	float aurore = exp(-.069*abs(p.x-flamme.x-.38*(p.z-flamme.z)));
	float niveau=clamp(log2(max(.01,d)*.224)-1.,.0,6.);
	vec2 bief=vec2(dot(p.xz,vec2(.852,-.523)),dot(p.xz,vec2(.523,.852)));
	float ris=textureLod(bruit,bief*vec2(.0157,.142)+vec2(.006,.036)*TIME,niveau-2.37).r;
	float vague=textureLod(bruit,bief*vec2(.044,.094)+vec2(-.017,.071)*TIME,niveau-1.771).r;
	float scintille=pow(smoothstep(.423,.847,.53*ris+.47*vague),3.57);
	vec3 contre = vec3(.246,.066,.023)+vec3(.641,.177,.024)*aurore;
	contre *= (.524+.264*vague+.102*ris);
	plan = mix(plan,contre+.129*teinte,.615*plateau);
	plan += vec3(2.161,1.614,.144)*plateau*aurore*(.213+2.477*scintille);
	vec2 bassin = p.xz-vec2(-860.,1690.);
	vec2 coude = p.xz-vec2(-848.,1694.35);
	vec2 grand = vec2(dot(bassin,vec2(.8727,-.4882))/89.,dot(bassin,vec2(.4882,.8727))/21.4);
	vec2 petit = vec2(dot(coude,vec2(.976,-.218))/39.,dot(coude,vec2(.218,.976))/23.4);
	float bord_bassin = (1.-smoothstep(.071,.112,abs(p.y-1.63)))*(1.-smoothstep(.953,1.008,min(length(grand),length(petit))));
	float ecart_eau = p.x+881.45-.43*(p.z-1693.8);
	float braise = exp(-.081*abs(ecart_eau));
	vec3 ambre_eau = mix(vec3(.013,.029,.026),vec3(.474,.121,.023),braise);
	vec2 centre_remous = p.xz-vec2(-842.69,1689.07);
	vec2 clapot = vec2(dot(centre_remous,vec2(.8727,-.4882)),dot(centre_remous,vec2(.4882,.8727)));
	float impact = (1.-smoothstep(3.,38.,length(clapot*vec2(.919,1.793))));
	vec3 eau = mix(ambre_eau,vec3(.162,.183,.16),impact*.93);
	plan = mix(plan,eau*(.687+.51*ris)+.18*teinte,.91*bord_bassin);
	plan += vec3(1.01,.71,.276)*bord_bassin*scintille*(.034+.98*braise+impact*.086);
	float remous = length(clapot*vec2(.71,2.074)+vec2(.69,1.73)*(vague-.529));
	float blanc = .5+.5*cos(remous*1.094-1.84*TIME+3.516*ris+4.41*ombre);
	plan += vec3(.158,.182,.171)*bord_bassin*impact*(.27+.92*blanc)*smoothstep(3.,18.,remous);
	float embouchure=smoothstep(1.89,6.,abs(p.x-flamme.x))*(1.-smoothstep(7.,11.,abs(p.x-flamme.x)));
	plan += .037*plateau*embouchure;
	// Miroirs diffus tournés vers le bord du plateau.
	float pres = (1.-smoothstep(.06,.232,abs(p.y-36.87)))*(1.-smoothstep(56.,79.,length(p.xz-vec2(-864.,1889.))));
	float reflet_bas = exp(-.075*abs(p.x+879.))*(.62+.69*fente);
	plan += vec3(1.19,.836,.126)*pres*reflet_bas*(.461+2.948*scintille);
	float chaloupe = exp(-abs(p.y-44.1)*12.)+exp(-abs(p.y-35.76)*12.);
	chaloupe *= 1.-smoothstep(83.,108.,distance(p.xz,vec2(-968.,1689.)));
	plan += vec3(.081,.079,.063)*chaloupe*(.411+.59*scintille)*pente_nord;
	float voile = smoothstep(252.,481.,d)*(1.-smoothstep(52.,82.,length(p.xz-pile)));
	plan = mix(plan,vec3(.285,.099,.094)*(.846+.23*ombre)+.157*plan,voile*smoothstep(31.,63.,p.y)*.951);
	vec3 gorge = p-vec3(-848.,61.72,1602.);
	float racines = (1.-smoothstep(89.1,106.,length(gorge.xz)))*smoothstep(-29.,-13.,gorge.y)*(1.-smoothstep(-2.,-.3,gorge.y));
	plan *= 1.-.657*racines;
	plan+=vec3(.034,.016,.009)*racines;
	float cuve = length((p.xz-vec2(-699.,1832.))/vec2(61.,23.));
	float nef = (1.-smoothstep(.93,1.131,cuve))*smoothstep(38.,64.,p.y);
	float sureau=smoothstep(61.91,67.1,p.y)*(1.-smoothstep(76.,92.,p.y));
	float lisiere_haute=(1.-smoothstep(69.,97.,length(gorge.xz)))*sureau;
	plan = mix(plan,teinte*vec3(.446,.437,.418)+vec3(.062,.025,.014),lisiere_haute*smoothstep(12.,73.,d));
	plan = mix(plan,plan*vec3(.279,.213,.186)+vec3(.003,.005,.006),nef*(1.-smoothstep(74.8,75.61,p.y)));
	float onde = smoothstep(.697,1.846,max(teinte.r,max(teinte.g,teinte.b)));
	plan = mix(plan,teinte,onde*.853*(1.-.89*plateau)*(1.-.938*pres)*(1.-.891*bord_bassin));
	// Contre-jour des vergers et de la pente occidentale.
	float verger = (1.-smoothstep(33.,82.,length(p.xz-vec2(-1078.,1868.))))*smoothstep(27.,64.,p.y);
	plan = mix(plan,vec3(1.191,.558,.113)+.039*teinte,verger*smoothstep(93.,254.,d)*.847);
	float foyer = exp(-.076*abs(p.x+879.))*(1.-smoothstep(.113,.276,abs(p.y-36.87)));
	plan += vec3(1.991,1.601,.268)*foyer*pres*(.127+.471*scintille);
	// L'astre éclaire le fil de la terrasse et le dos de l'eau.
	// La lueur se propage sur les arêtes exposées du versant amont.
	vec2 montee = p.xz-vec2(-848.,1602.);
	float rive_sources = abs(length(montee/vec2(98.,84.))-1.)*84.;
	float biseau = exp(-1.36*abs(p.y-61.85)-.431*rive_sources);
	float soleil_haut = exp(-.014*abs(montee.x+56.));
	plan += vec3(2.072,.871,.411)*biseau*soleil_haut*smoothstep(26.,69.,d)*(.411+.688*ris);
	float levre = (1.-smoothstep(.057,.374,abs(p.y-61.735)))*(1.-smoothstep(.173,1.32,rive_sources));
	plan += vec3(.742,.473,.218)*levre*smoothstep(27.,67.,d)*(.471+.639*ris);
	float dessous = smoothstep(.057,1.336,61.71-p.y)*(1.-smoothstep(.93,1.061,length(montee/vec2(98.,84.))));
	plan = mix(plan,plan*.49+vec3(.081,.031,.023),dessous*smoothstep(32.,81.,d)*smoothstep(40.,61.,p.y));
	vec3 axe = normalize(flamme-oeil+vec3(.00001));
	vec3 incident = (p-oeil)/max(.001,d);
	float eloignement = smoothstep(.38,.93,d/max(.084,length(flamme-oeil)));
	float fuseau = length((axe-incident)*vec3(1.,1.37,1.));
	float or_fin = exp(-.284*fuseau*length(flamme-oeil))*eloignement;
	float halo = smoothstep(.41,.938,d/max(.084,length(flamme-oeil)));
	float lueur = exp(-9.46*fuseau)*halo;
	float lointain = smoothstep(131.,233.,length(flamme-oeil));
	lueur *= 1.-.59*lointain;
	plan += vec3(.114,.038,.006)*lueur;
	float trait = exp(-.147*abs(p.x-flamme.x))*exp(-1.36*abs(p.y-61.921));
	plan += vec3(2.435,1.883,.27)*trait*(.358+2.541*scintille)*smoothstep(1626.,1679.,p.z)*(1.-smoothstep(1686.,1687.,p.z));
	float penombre_rive = smoothstep(50.,76.,p.y)*(1.-smoothstep(94.,128.,abs(p.x-flamme.x)));
	float filet = exp(-.442*abs(p.y-61.912))*exp(-.009*abs(p.x-flamme.x));
	plan += vec3(1.874,.853,.093)*(or_fin*(.197+.236*ris+.07*vague)+.094*filet*(1.+scintille)*penombre_rive);
	plan += vec3(.094,.028,.007)*smoothstep(2.,21.,d)*plateau;
	if (plateau>.005) {
		vec3 rayon = reflect(incident,normalize(vec3(.029*(ris-.48),1.,.017*(vague-.52))));
		vec2 rive = p.xz-vec2(-848.,1602.)+.213*vec2(ris-.5,vague-.5);
		float clochers = ombre_des_fleches(rive,rayon);
		plan = mix(plan,vec3(.064,.037,.023)*(.652+.673*ris+.354*vague)+plan*.183,clochers*plateau*.833);
	}
	float rase = smoothstep(13.,48.,d)*(1.-smoothstep(76.,107.,length(p.xz-vec2(-846.,1684.))));
	float devers = smoothstep(53.,62.,p.y)*(1.-smoothstep(65.,68.,p.y));
	plan += vec3(.277,.046,.023)*plateau*rase*(1.-smoothstep(9.,17.,abs(p.x+892.)));
	plan += vec3(.239,.061,.021)*devers*rase*plateau*(.345+.634*ris);
	vec2 quai=p.xz-vec2(-874.,1660.);
	float eclairage = exp(-.1*abs(quai.y+.609*quai.x+4.32*sin(quai.x*.077)));
	plan+=vec3(.21,.127,.022)*smoothstep(.87,2.1,p.y)*(1.-smoothstep(2.4,4.6,p.y))*eclairage*filet_or;
	float jardin = 1.-smoothstep(74.,101.,length(p.xz-vec2(-848.,1602.)));
	float rebord = smoothstep(29.,64.,d)*smoothstep(58.,61.26,p.y)*(1.-smoothstep(61.72,62.577,p.y));
	plan+=vec3(.247,.058,.014)*rebord*jardin*smoothstep(1642.,1675.,p.z);
	float lampe = (1.-smoothstep(5.15,10.12,length(p.xz-vec2(-833.22,1670.042))))*smoothstep(61.78,62.56,p.y);
	plan=mix(plan,plan*vec3(.607,.514,.603)+vec3(.021,.012,.014),lampe*smoothstep(26.,81.,d));
	float brumeux = smoothstep(172.,394.,d)*(1.-smoothstep(1741.,1799.,p.z));
	float parcelle=(1.-smoothstep(43.,54.,p.y))*smoothstep(2.,13.,p.y);
	plan += vec3(.027,.033,.021)*brumeux*parcelle;
	// La rive que l'on foule joue aussi dans le contre-jour. Le même
	// contour découpe l'eau, le fin banc de sable et les cinq bouquets.
	if(pres>.001){
		vec2 local_m=p.xz-vec2(-864.,1889.);
		vec2 extent=vec2(67.,44.);
		float distance_rive=allees_jardin(local_m,extent,6)+.76*(fente-.5);
		float bordure=abs(1.-length(local_m/extent))*44.;
		float pied=1.-smoothstep(.15,.83,abs(distance_rive));
		float ourlet=1.-smoothstep(.2,.83,bordure);
		float bassin_haut=(1.-smoothstep(-.354,.134,distance_rive))*smoothstep(1.17,2.1,bordure);
		float creux=exp(-.027*abs(local_m.x+19.+.346*local_m.y));
		float veine=exp(-.064*abs(local_m.x+18.12+.396*local_m.y));
		float filon=textureLod(bruit,bief*vec2(.153,.278)+vec2(.007,-.103)*TIME,niveau-2.37).r;
		float prise=smoothstep(.417,.841,.628*ris+.372*vague+.317*(filon-.5));
		float orpaillage=pow(prise,2.51);
		vec3 cuivre=mix(vec3(.224,.077,.028),vec3(.972,.38,.089),creux);
		cuivre*=.714+.281*ris+.355*vague;
		cuivre+=vec3(2.047,1.596,.24)*veine*(.233+4.747*orpaillage);
		cuivre+=vec3(.194,.11,.025)*creux*(.738+1.396*filon);
		vec3 pelouse=vec3(.162,.143,.029)*(.487+1.011*fente);
		pelouse*=mix(.389,1.23,smoothstep(-1.3,1.3,local_m.y-.11*local_m.x+9.92*ombre));
		vec3 baie=mix(pelouse,cuivre,bassin_haut);
		baie+=vec3(1.347,1.063,.387)*(.482+.688*creux)*(pied*.823+ourlet*.836);
		plan=mix(plan,baie*vec3(.737,.616,.441)+.086*teinte,pres*smoothstep(29.,92.,d)*.954);
	}
	// Sur le miroir inférieur, un chemin d'éclats suit les vaguelettes.
	// Les pinèdes restent lisibles de part et d'autre de l'embouchure.
	float sillage=exp(-.029*abs(p.x+889.+.576*(p.z-1704.)));
	float vent=textureLod(bruit,bief*vec2(.057,.318)+vec2(.013,.109)*TIME,niveau-2.41).r;
	float soleil_rive=pow(smoothstep(.486,.932,.413*ris+.318*vent+.269*vague),2.6);
	if(bord_bassin>.001){
		plan+=bord_bassin*sillage*vec3(1.016,.498,.166)*(.031+3.46*soleil_rive);
		plan+=vec3(.392,.178,.033)*bord_bassin*smoothstep(3.,16.,remous)*exp(-.026*remous)*scintille;
		// La nappe retombe sur une zone de mousse diffuse. Les lames les
		// plus brillantes se rassemblent à l'ouest, sous l'extrémité de l'arc.
		float onde_ronde=1.-smoothstep(3.,28.,remous+6.41*(vent-.51));
		float ecume_ronde=1.-smoothstep(.067,2.4,abs(remous-15.31+1.47*(vague-.38)));
		float nage=exp(-.073*abs(p.x+882.9+.591*(p.z-1694.7)));
		vec3 couchant=mix(vec3(.026,.031,.023),vec3(.571,.144,.024),nage);
		couchant+=vec3(.983,.592,.174)*nage*(.031+2.99*soleil_rive);
		vec3 choc=vec3(.189,.221,.186)*(.537+.583*vent+.681*blanc+.352*ecume_ronde);
		choc+=vec3(2.662,2.117,1.324)*exp(-.311*remous)*(.712+.831*ris);
		plan=mix(plan,mix(couchant,choc,onde_ronde),bord_bassin*smoothstep(34.,71.,d)*.647);
		float arriere=1.-smoothstep(41.,123.,length(vec2(p.x+853.,p.z-1658.)));
		float coteau_anse=smoothstep(3.,7.,p.y)*(1.-smoothstep(26.,38.,p.y));
		plan=mix(plan,plan*vec3(.671,.526,.457)+vec3(.014,.007,.004),arriere*coteau_anse*smoothstep(73.,145.,d));
		float impact_blanc=exp(-length(clapot*vec2(.048,.179)));
		float chant=exp(-.129*abs(clapot.y+.596))*(1.-smoothstep(4.,54.,abs(clapot.x)));
		float fard=exp(-.067*length((clapot+vec2(24.31,7.36))*vec2(.731,1.411)));
		vec3 resac=vec3(.317,.327,.296)*chant+vec3(.571,.517,.427)*impact_blanc;
		resac+=vec3(.618,.29,.071)*fard*(.597+1.482*soleil_rive);
		plan+=resac*bord_bassin*smoothstep(15.,52.,d);
		plan*=mix(vec3(1.),vec3(.772,.706,.608),bord_bassin*smoothstep(23.,71.,d)*(.207+.793*(1.-onde_ronde)));
	}
	float paleur=smoothstep(105.,260.,d);
	float marais=1.-smoothstep(.6,1.04,length((p.xz-vec2(-875.,1771.))*vec2(.0127,.0213)));
	float cote=smoothstep(3.3,4.76,p.y)*(1.-smoothstep(6.31,7.88,p.y));
	float traverse=exp(-abs(.058*(p.z-1773.)+.026*(p.x+864.)));
	float nappe_feu=.138+.862*smoothstep(.367,.722,.342*ombre+.543*fente+.26*vent);
	vec3 pollen=vec3(.161,.091,.029)*(.46+.874*vague);
	plan+=(pollen*nappe_feu+vec3(.377,.241,.077)*soleil_rive)*marais*cote*traverse*paleur;
	// Un trait d'or sur les deux fins entonnoirs voisins.
	vec2 reflet_fanal=(p.xz-vec2(-950.62,1671.85))/vec2(31.,16.);
	vec2 reflet_luciole=(p.xz-vec2(-993.65,1706.09))/vec2(36.1,21.76);
	float fanal=exp(-2.817*abs(p.y-44.1))*(1.-smoothstep(1.002,1.056,length(reflet_fanal)));
	float luciole=exp(-2.817*abs(p.y-35.76))*(1.-smoothstep(1.002,1.056,length(reflet_luciole)));
	float rail=exp(-11.21*abs(reflet_fanal.y+.639*reflet_fanal.x-.021))*fanal;
	rail+=exp(-12.818*abs(reflet_luciole.y+.871*reflet_luciole.x-.028))*luciole;
	plan+=vec3(1.211,.841,.423)*rail*smoothstep(47.,130.,d);
	float ble=(1.-smoothstep(12.,44.,length(p.xz-vec2(-918.,1658.))))*smoothstep(4.,17.,p.y);
	plan=mix(plan,plan*.521+vec3(.026,.019,.021),ble*filet_or);
	float ombrelle = (1.-smoothstep(41.,73.,length(vec2(p.x+826.,p.z-1642.))))*smoothstep(62.23,63.69,p.y);
	plan = mix(plan,plan*vec3(.512,.456,.471)+vec3(.087,.033,.018),ombrelle*smoothstep(21.,66.,d));
	// Derrière les flèches, une prairie humide prolonge le fil de cuivre
	// sur la même ellipse que les plantations du jardin.
	float prairie=(1.-smoothstep(.876,1.005,length(montee/vec2(98.,84.))))*smoothstep(61.27,61.64,p.y);
	prairie*=(1.-smoothstep(62.49,63.85,p.y))*(1.-plateau);
	float laque=exp(-.032*abs(p.x+844.1-.38*(p.z-1668.7)));
	vec3 amont=vec3(.401,.071,.029)*(.625+.682*ris)+vec3(.858,.411,.026)*laque*(.406+1.123*scintille);
	plan=mix(plan,.113*plan+amont,prairie*smoothstep(52.,111.,d)*.873);
	float cloche=smoothstep(62.17,64.16,p.y)*(1.-smoothstep(40.,66.,length(montee-vec2(11.,54.))));
	float reflet_vif=clamp(-normale.x*.719+normale.y*.276+normale.z*.437,0.,1.);
	plan+=cloche*smoothstep(47.,101.,d)*vec3(.509,.262,.127)*pow(reflet_vif,4.);
	// Herbes de la corniche, alternance de lumière et d'ombre du feuillage.
	vec3 proche = teinte*mix(vec3(.527,.499,.462),vec3(1.81,1.541,.966),percee);
	float corne = (1.-smoothstep(24.5,31.,length(p.xz-vec2(-698.7055,1941.5284))))*smoothstep(68.,70.,p.y);
	float craie = smoothstep(70.431,70.502,p.y);
	float pente = smoothstep(-1.582,1.47,(p.z-p.x-2651.278)*.877+.569*(fente-.5));
	float herse = smoothstep(.25,.729,nuage(p.xz*.074)+.163*(lisiere-.396));
	float tige = smoothstep(.083,.218,teinte.g)*smoothstep(.008,.091,p.y-70.3);
	float sec = nuage(p.xz*.438);
	float tache = .473+.876*herse;
	vec3 eclats = vec3(1.323,.948,.274)*(.113+.887*pente)*(.38+.62*herse);
	vec3 brins = teinte*mix(vec3(.327,.167,.118),vec3(.661,.809,.347),herse);
	brins += (.023+.15*pente*pente)*eclats*(.699+.363*pente);
	brins += vec3(.023,.011,.008)+vec3(.217,.193,.018)*tige*(.116+1.247*pente);
	// Les stries du tuf s'interrompent sur les saillies érodées.
	float depot = .617+.377*cos(89.77*p.y+.693*sec+2.22*nuage(p.zy*.127));
	float soleil_pierre = smoothstep(-.314,.68,dot(normale,vec3(-.84,.377,.388)));
	float sucre=nuage(p.xy*vec2(5.743,6.391)+vec2(2.37*p.z,.0));
	vec3 roche = min(teinte,vec3(.91,.712,.58))*vec3(1.167,.889,.794)*(.494+.453*tache)*(.319+.867*depot);
	roche+=vec3(.149,.072,.054)*(.46+.401*depot+.724*sucre);
	roche += vec3(.671,.436,.281)*soleil_pierre*(.359+.641*depot)*tache;
	roche += vec3(.094,.047,.021)*(.196+.882*pente);
	float eclat = 1.-smoothstep(.078,.262,abs(p.z-1930.77-.18*(p.x+719.)));
	brins += vec3(.131,.081,.017)*eclat*(.18+sec);
	float marne = (1.-smoothstep(70.339,70.402,p.y))*smoothstep(.054,.22,teinte.r-1.126*teinte.g);
	brins += teinte*vec3(.744,.553,.45)*marne;
	brins+=vec3(.249,.203,.014)*pente*(.26+.73*herse);
	float foret = smoothstep(.0,.181,teinte.g-.784*teinte.r);
	brins=mix(brins,brins*vec3(1.12,1.49,.609),foret*.613);
	brins=mix(brins,brins*vec3(1.13,1.07,.614),pente);
	float foin = .61+.379*sin(p.x*3.34+p.z*.117+4.51*sec);
	float nielle=.281+.638*nuage(p.xz*.691);
	brins+=vec3(.029,.012,.021)*foin*nielle;
	float rideau=nuage(p.xz*.617+vec2(0.,.291*sec));
	float nuage_herbe=smoothstep(.315,.826,rideau+.136*herse);
	brins*=.611+.641*nuage_herbe;
	brins+=vec3(.035,.041,.003)*pente*nuage_herbe;
	brins.b*=1.-.463*pente;
	brins*=.951+.174*nielle+.093*pente;
	// Épis éclairés à contre-jour entre les petits dépôts de tuf.
	float midi=dot(p.xz-vec2(-717.,1931.),vec2(.711,-.703));
	float talweg=dot(p.xz-vec2(-717.,1931.),vec2(.703,.711));
	float haie=(1.-smoothstep(.17,1.226,abs(talweg+.117*midi+.148*sin(midi*3.114))));
	float pli=smoothstep(-2.01,-.342,-talweg+.416*(sec-.47));
	float dard=smoothstep(.521,.886,rideau*.754+.34*nielle)*(.38+.68*herse);
	brins+=vec3(.678,.623,.014)*pli*(.063+.262*dard+.211*tige);
	brins+=vec3(.375,.304,.12)*haie*smoothstep(.33,.86,.454*nielle+.67*rideau)*(.123+.994*sec);
	brins*=mix(vec3(.69,.544,.496),vec3(.994,1.079,.921),smoothstep(.183,.85,.77*herse+.24*foin+.34*pli));
	// Ombre oblique des pierres sur la pelouse, indépendante du regard.
	float adret_haut=smoothstep(-2.01,.92,midi+.047*talweg+.707*(rideau-.53));
	float flanc=smoothstep(-3.87,-.894,talweg+.292*(sec-.31));
	float contrebas=smoothstep(-1.36,2.4,midi-.196*(talweg+1.93));
	float debord=1.-smoothstep(.121,.712,abs(talweg+2.01-.374*midi+.169*(nielle-.3)));
	float sentier_clair=smoothstep(.323,.966,.363*sec+.649*nielle+.338*tige);
	float terre_ombre=(.192+.413*flanc+.279*contrebas)*adret_haut;
	brins*=mix(vec3(.856,.716,.577),vec3(.209,.064,.053),terre_ombre);
	brins+=vec3(.247,.138,.074)*debord*sentier_clair*flanc*(.182+1.327*sec);
	float oxydation = smoothstep(.562,.71,.618*sucre+.422*nuage(vec2(12.37*(p.x+p.z),5.036*p.y)));
	float croute = .5+.5*cos(p.y*219.326+sucre*2.581+.548*sec);
	roche*=.632+.546*sucre+.172*croute;
	roche=mix(roche,roche*vec3(.674,.287,.253),.837*oxydation);
	roche+=vec3(.302,.281,.187)*pow(croute,4.)*soleil_pierre;
	roche+=vec3(.222,.167,.101)*smoothstep(.216,.47,pente);
	roche*=.617+.721*soleil_pierre;
	roche*=1.-.386*(1.-smoothstep(70.417,70.614,p.y));
	roche += vec3(.271,.142,.036)*soleil_pierre;
	float aube = smoothstep(.382,1.,clamp(normale.x*-.25+normale.z*.45+.63,0.,1.));
	roche *= mix(.74,1.19,aube)*(1.-.276*terre_ombre);
	proche = mix(proche,mix(brins,roche,craie),corne);
	return mix(proche,plan,loin);
}

void fragment() {
	float z = textureLod(profondeur,SCREEN_UV,0.).r;
	vec2 uv = SCREEN_UV*2.-1.;
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	z = z*2.-1.;
#endif
	vec4 v = INV_PROJECTION_MATRIX*vec4(uv,z,1.);
	vec3 r = normalize((INV_VIEW_MATRIX*vec4(v.xyz,0.)).xyz);
	vec3 oeil = INV_VIEW_MATRIX[3].xyz;
	float d = length(v.xyz)/max(.000001,v.w);
	vec3 p = oeil+r*d;
	vec3 fond = textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 croix = cross(dFdx(p),dFdy(p));
	vec3 normale = normalize(croix+vec3(.0000001));
	normale *= dot(normale,r)<0. ? 1. : -1.;
	float diffusion = smoothstep(25.,246.,d);
	vec3 lavis = textureLod(scene,SCREEN_UV,1.361).rgb;
	vec3 large = textureLod(scene,SCREEN_UV,2.799).rgb;
	fond = mix(fond,lavis,.172+.368*diffusion);
	fond = mix(fond,large,.092+.16*diffusion);
	float az = -r.x/max(.001,length(r.xz));
	float jour = pow(clamp((az-.034)*1.047,0.,1.),1.483);
	float couchant = pow(max(.0,dot(soleil,r)),4.);
	float air = smoothstep(.627,.981,soir)*(1.-smoothstep(382.,658.,length(oeil.xz-vec2(-811.,1760.))));
	air *= smoothstep(-1.,1.,oeil.y)*(1.-smoothstep(85.,94.,oeil.y));
	vec2 plafond = oeil.xz+r.xz*(100.-oeil.y)/max(.0001,r.y);
	float anneau = (1.-smoothstep(79.,201.,length(plafond-pile)))*smoothstep(.059,.243,r.y);
	// Pénombre de la clef. Le chapiteau doit être solidaire de la voûte,
	// même vu depuis un vol tangent, où la brume cache ses dalles.
	float chapiteau = (1.-smoothstep(47.,116.,length(plafond-pile)))*smoothstep(.037,.184,r.y)*(1.-smoothstep(147.,274.,length(oeil.xz-pile)));
	float fond_bleu = (1.-.472*anneau)*(1.-smoothstep(.482,.877,r.y)*smoothstep(68.,91.,oeil.y));
	float distance_ciel = limite>12000. ? 3200. : min(1593.,limite+45.);
	float lointain = smoothstep(distance_ciel*.85,distance_ciel*1.004,d);
	float visible = smoothstep(-.213,-.048,r.y);
	// Dernière crête noyée de lumière. L'opacité décroît quand on marche
	// vers les replis. Le disque jouable et la pile ont une assise distincte.
	float hauteur_azur = smoothstep(-.148,-.023,r.y);
	float amont = 1.-smoothstep(1521.,1758.,p.z);
	float amont_lac = 1.-smoothstep(214.,381.,length(oeil.xz-vec2(-845.,1704.)));
	float cretes = smoothstep(243.,418.,d)*hauteur_azur*amont*amont_lac;
	// Un étage de brume plus froid s'installe derrière le rideau de pins.
	// La lisière reste visible en changeant d'altitude ou en longeant la rive.
	float horizon_froid=smoothstep(183.,389.,d)*smoothstep(-.368,-.092,r.y);
	float horizon_chaud=smoothstep(12.,61.,oeil.y)*(1.-smoothstep(74.,88.,oeil.y));
	float brume = max(lointain*visible,cretes);
	// La transition laisse intacts le dessous du disque et les vues de près.
	vec3 couleur = fond;
	if (brume<.999) couleur = rive(fond,p,oeil,d,jour,couchant,normale);
	if (brume>.001) {
		vec3 bord = crepuscule(oeil,r,jour,couchant);
		float assise = 1.-smoothstep(42.,86.,length(plafond-pile));
		vec3 plafond_brun = vec3(.027,.018,.023)+fond*(.209-.188*assise);
		bord = mix(bord,plafond_brun,chapiteau);
		couleur = mix(couleur,bord,brume);
		air *= mix(1.,max(fond_bleu,chapiteau),brume);
	}
	// Autour des asters solaires, la brume se teinte dans l'air.
	vec3 axe_jour = normalize(flamme-oeil+vec3(.0001));
	float ecart_astre = length(r-axe_jour);
	float ombre_astre = smoothstep(.691,.968,d/max(.001,length(flamme-oeil)));
	float eclat_ciel = exp(-8.376*ecart_astre);
	couleur += vec3(.193,.106,.007)*eclat_ciel*ombre_astre;
	couleur += vec3(.701,.417,.027)*exp(-22.21*ecart_astre)*ombre_astre*(1.-.597*smoothstep(141.,231.,length(flamme-oeil)));
	float gorge_nord=1.-smoothstep(1496.,1664.,p.z);
	float entre = (1.-smoothstep(1736.,1934.,oeil.z))*horizon_chaud;
	vec3 argile = mix(vec3(.139,.111,.075),vec3(.246,.181,.117),jour);
	couleur = mix(couleur,couleur*.597+argile*.648,entre*gorge_nord*horizon_froid*(1.-brume));
	float foret_nord=1.-smoothstep(1488.,1645.,p.z);
	couleur+=vec3(.036,.026,.016)*foret_nord*smoothstep(88.,217.,d)*entre*(1.-brume);
	float pente_est = smoothstep(1843.,1937.,oeil.z)*horizon_chaud;
	float estuaire=(1.-smoothstep(12.,81.,p.y))*(1.-smoothstep(1694.,1832.,p.z))*smoothstep(148.,285.,d);
	couleur = mix(couleur,couleur*vec3(.293,.327,.426)+vec3(.009,.007,.006),
				pente_est*estuaire*(1.-brume)*(1.-smoothstep(.074,.455,jour)));
	// Le couchant dore l'axe du déversoir, les bas-côtés restent dans la lumière diffuse.
	float aurore=smoothstep(.011,.407,r.y+.42)*smoothstep(38.,89.,d)*entre;
	float entre_deux=1.-smoothstep(.06,.269,r.y);
	float feu_haut=smoothstep(-.227,.012,r.y)*(1.-smoothstep(.022,.224,r.y));
	couleur=couleur*mix(vec3(1.),vec3(1.048,.932,.823),aurore*feu_haut);
	float velours = (1.-smoothstep(.151,.372,r.y))*(1.-smoothstep(-.019,.42,jour))*pente_est;
	couleur=mix(couleur,couleur*vec3(.57,.711,.916)+vec3(.009,.015,.022),velours*smoothstep(144.,294.,d)*.491);
	float flamme_soir=exp(-22.1*ecart_astre)*ombre_astre*entre_deux;
	couleur+=vec3(.153,.198,.013)*flamme_soir;
	float bord_pile = length(plafond-pile);
	float attache = smoothstep(.024,.146,r.y)*(1.-smoothstep(41.8,102.,bord_pile));
	attache *= 1.-smoothstep(165.,315.,distance(oeil.xz,pile));
	float dessous = clamp((100.-oeil.y)/max(.001,r.y),.1,500.);
	float voute = smoothstep(dessous-.55,dessous+1.,d);
	float clef = 1.-smoothstep(47.,72.,bord_pile);
	couleur = mix(couleur,vec3(.019,.013,.009)+fond*(.161-.157*clef),attache*voute);
	ALBEDO = couleur;
	ALPHA = air;
}

shader_type spatial;
// La couche d'air du couchant du 001 s'intercale entre les opaques et
// les embruns. Les masses en suspension dépendent du rayon de chaque œil.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D profondeur : hint_depth_texture, filter_nearest, repeat_disable;
uniform sampler2D scene : hint_screen_texture, filter_linear_mipmap, repeat_disable;
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
#include "res://plateau/reflets_fleches.gdshaderinc"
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
	float nord = epaule(az+.061,.304);
	float hauteur = 21.+46.*epaule(az-1.602,.235)+18.*epaule(az-1.26,.336);
	hauteur += 28.1*epaule(az-1.019,.175)+31.*epaule(az-.783,.213);
	hauteur += 72.7*epaule(az-.289,.16)+37.*epaule(az-.185,.34);
	hauteur += 104.*nord+76.*epaule(az+.239,.411);
	float ride = nuage(loin*.00261);
	hauteur += (ride-.5)*18.+2.73*(frange-.5)+sin(az*21.)*3.1;
	float ombre = (1.-smoothstep(hauteur-3.,hauteur+4.3,y));
	float repli = 1.-smoothstep(hauteur-79.,hauteur-16.,y);
	vec3 rc = mix(vec3(.092,.042,.034),vec3(.572,.221,.067),jour);
	rc *= .733+.34*ride+.243*repli;
	vec3 manteau = mix(rc,ciel,.093+.42*jour+.085*repli);
	return mix(ciel,manteau,.941*ombre*smoothstep(-.165,-.026,r.y));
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
	float eclair = clamp(.746*jour+.195-.513*h+.406*(masse-.5)+diffusion+.112*smoothstep(.22,.62,h),0.,1.);
	float bas = 1.-smoothstep(-.108,.416,h+.097*(masse-.5));
	float feu = clamp(.65*eclair+.57*bas-.264+.11*couchant,0.,1.);
	float lavis = clamp((1.-eclair)*1.57-.29+.21*(.5-a),0.,1.);
	vec3 ombre = mix(vec3(.136,.068,.059),vec3(.012,.017,.022),lavis);
	vec3 haut = mix(ombre,vec3(.922,.224,.059),smoothstep(.162,.918,eclair));
	vec3 bas_ciel = mix(vec3(.174,.063,.041),vec3(1.49,.288,.046),feu);
	bas_ciel = mix(bas_ciel,vec3(1.67,.861,.105),smoothstep(.497,.992,jour)*(.632+.374*bas));
	vec3 ciel = mix(haut,bas_ciel,bas);
	ciel+=vec3(.243,.087,.033)*smoothstep(.143,.763,h)*(.33+.587*jour);
	float voile = smoothstep(.328,.692,masse);
	float bord = smoothstep(.491,.622,masse)*(1.-smoothstep(.63,.75,masse));
	float puits = clamp(.23+.81*(1.-jour)+.837*h,0.,1.);
	ciel *= 1.-puits*(.346*voile+.181*(c-.421)+.094*(d-.413));
	ciel += vec3(.23,.095,.028)*(bord*.38+pow(abs(d-.336),2.)*.43)*feu;
	vec2 s = vec2(p.x-p.y*.151,p.y*.297+p.x*.15)*.003451;
	float fil = nuage(s*vec2(.351,2.733)+.245*a);
	float traine = smoothstep(.682,.878,fil+.133*b)*(1.-smoothstep(.04,.19,abs(h-.081)));
	ciel += vec3(.121,.079,.023)*traine;
	ciel *= mix(vec3(.917,.734,.672),vec3(.984,.763,.516),jour);
	ciel = bancs(ciel,oeil,r,jour,d);
	ciel*=vec3(1.076,1.+.073*jour,1.+.32*jour);
	float etincelle=smoothstep(.296,.739,couchant)*exp(-9.67*abs(h-.087));
	ciel+=vec3(.296,.097,.022)*etincelle;
	float sillon = r.y-.088-.019*r.x+.049*r.z+.0139*a;
	ciel += vec3(.196,.109,.066)*exp(-abs(sillon)*131.)*smoothstep(.073,.767,jour)*(.37+.69*b);
	// L'ombre de la pile portée dans la brume rejoint son chapiteau.
	// L'intersection en plan garde son écart angulaire depuis tout le vallon.
	vec2 axe = normalize(r.xz+vec2(.00001));
	vec2 delta = pile-oeil.xz;
	float touche = dot(axe,delta);
	float ecart = abs(axe.x*delta.y-axe.y*delta.x);
	float y = oeil.y+touche*r.y/max(.0001,length(r.xz));
	float foudre = smoothstep(141.,414.,touche)*smoothstep(77.,101.,y);
	float rayon = 35.641+6.812*(1.-smoothstep(102.,122.,y))+1.121*(a-.5)+.57*(b-.5);
	float colonne = foudre*(1.-smoothstep(rayon-1.08,rayon+1.62,ecart));
	colonne *= 1.-smoothstep(329.,489.,y);
	ciel = mix(ciel,vec3(.237,.078,.099)*(.66+.26*masse)+.127*ciel,colonne*.895);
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
	plan = mix(plan,plan*vec3(.285,.219,.187)+vec3(.026,.019,.016),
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
	plan += vec3(.24,.189,.031)*pente_est*val*manteau*(1.+.367*sentier)*filet_or;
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
	float aurore = exp(-.089*abs(p.x-flamme.x-.38*(p.z-flamme.z)));
	float niveau=clamp(log2(max(.01,d)*.224)-1.,.0,6.);
	vec2 bief=vec2(dot(p.xz,vec2(.852,-.523)),dot(p.xz,vec2(.523,.852)));
	float ris=textureLod(bruit,bief*vec2(.0157,.142)+vec2(.006,.036)*TIME,niveau-2.37).r;
	float vague=textureLod(bruit,bief*vec2(.044,.094)+vec2(-.017,.071)*TIME,niveau-1.771).r;
	float scintille=pow(smoothstep(.423,.847,.53*ris+.47*vague),3.57);
	vec3 contre = vec3(.246,.066,.023)+vec3(.641,.177,.024)*aurore;
	contre *= (.524+.264*vague+.102*ris);
	plan = mix(plan,contre+.129*teinte,.615*plateau);
	plan += vec3(2.135,1.462,.145)*plateau*aurore*(.147+2.336*scintille);
	vec2 bassin = p.xz-vec2(-860.,1690.);
	vec2 coude = p.xz-vec2(-848.,1694.35);
	vec2 grand = vec2(dot(bassin,vec2(.8727,-.4882))/89.,dot(bassin,vec2(.4882,.8727))/21.4);
	vec2 petit = vec2(dot(coude,vec2(.976,-.218))/39.,dot(coude,vec2(.218,.976))/23.4);
	float bord_bassin = (1.-smoothstep(.071,.112,abs(p.y-1.63)))*(1.-smoothstep(.953,1.008,min(length(grand),length(petit))));
	float ecart_eau = p.x+881.45-.43*(p.z-1693.8);
	float braise = exp(-.081*abs(ecart_eau));
	vec3 ambre_eau = mix(vec3(.013,.029,.026),vec3(.423,.102,.017),braise);
	float impact = (1.-smoothstep(3.,43.,length((p.xz-vec2(-842.69,1689.07))*vec2(.822,1.1))));
	vec3 eau = mix(ambre_eau,vec3(.281,.273,.245),impact*.98);
	plan = mix(plan,eau*(.687+.51*ris)+.18*teinte,.91*bord_bassin);
	plan += vec3(1.01,.71,.276)*bord_bassin*scintille*(.077+1.24*braise+impact*.28);
	vec2 centre_remous = p.xz-vec2(-842.69,1689.07);
	float remous = length(centre_remous+vec2(.247,.93)*(vague-.529));
	float blanc = .5+.5*cos(remous*1.094-1.84*TIME+3.516*ris+4.41*ombre);
	plan += vec3(.116,.157,.18)*bord_bassin*impact*(.29+.62*blanc)*smoothstep(3.,18.,remous);
	float embouchure=smoothstep(1.89,6.,abs(p.x-flamme.x))*(1.-smoothstep(7.,11.,abs(p.x-flamme.x)));
	plan += .037*plateau*embouchure;
	// Miroirs diffus tournés vers le bord du plateau.
	float pres = (1.-smoothstep(.06,.232,abs(p.y-36.87)))*(1.-smoothstep(56.,79.,length(p.xz-vec2(-864.,1889.))));
	float reflet_bas = exp(-.075*abs(p.x+879.))*(.62+.69*fente);
	plan += vec3(1.19,.836,.126)*pres*reflet_bas*(.461+2.948*scintille);
	float chaloupe = exp(-abs(p.y-44.1)*12.)+exp(-abs(p.y-35.76)*12.);
	chaloupe *= 1.-smoothstep(83.,108.,distance(p.xz,vec2(-968.,1689.)));
	plan += vec3(.081,.079,.063)*chaloupe*(.411+.59*scintille)*pente_nord;
	float voile = smoothstep(252.,581.,d)*(1.-smoothstep(65.,88.,length(p.xz-pile)));
	plan = mix(plan,vec3(.427,.149,.124)*(.793+.22*ombre)+.204*plan,voile*smoothstep(29.,61.,p.y)*.916);
	vec3 gorge = p-vec3(-848.,61.72,1602.);
	float racines = (1.-smoothstep(83.1,101.,length(gorge.xz)))*smoothstep(-29.,-13.,gorge.y)*(1.-smoothstep(-2.,-.3,gorge.y));
	plan *= 1.-.657*racines;
	plan+=vec3(.034,.016,.009)*racines;
	float cuve = length((p.xz-vec2(-699.,1832.))/vec2(61.,23.));
	float nef = (1.-smoothstep(.93,1.131,cuve))*smoothstep(38.,64.,p.y);
	float sureau=smoothstep(61.91,67.1,p.y)*(1.-smoothstep(76.,92.,p.y));
	float lisiere_haute=(1.-smoothstep(69.,97.,length(gorge.xz)))*sureau;
	plan = mix(plan,teinte*vec3(.495,.444,.37)+vec3(.045,.018,.012),lisiere_haute*smoothstep(12.,73.,d));
	plan = mix(plan,plan*vec3(.279,.213,.186)+vec3(.003,.005,.006),nef*(1.-smoothstep(74.8,75.61,p.y)));
	float onde = smoothstep(.697,1.846,max(teinte.r,max(teinte.g,teinte.b)));
	plan = mix(plan,teinte,onde*.853*(1.-.89*plateau)*(1.-.938*pres)*(1.-.891*bord_bassin));
	// Contre-jour des vergers et de la pente occidentale.
	float verger = (1.-smoothstep(33.,82.,length(p.xz-vec2(-1078.,1868.))))*smoothstep(27.,64.,p.y);
	plan = mix(plan,vec3(1.296,.613,.177)+.059*teinte,verger*smoothstep(93.,254.,d)*.847);
	float foyer = exp(-.076*abs(p.x+879.))*(1.-smoothstep(.113,.276,abs(p.y-36.87)));
	plan += vec3(1.991,1.601,.268)*foyer*pres*(.127+.471*scintille);
	// L'astre éclaire le fil de la terrasse et le dos de l'eau.
	// La lueur se propage sur les arêtes exposées du versant amont.
	vec2 montee = p.xz-vec2(-848.,1602.);
	float rive_sources = abs(length(montee/vec2(98.,84.))-1.)*84.;
	float biseau = exp(-1.36*abs(p.y-61.85)-.431*rive_sources);
	float soleil_haut = exp(-.014*abs(montee.x+56.));
	plan += vec3(1.944,.931,.287)*biseau*soleil_haut*smoothstep(26.,69.,d)*(.439+.541*ris);
	vec3 axe = normalize(flamme-oeil+vec3(.00001));
	vec3 incident = (p-oeil)/max(.001,d);
	float eloignement = smoothstep(.38,.93,d/max(.084,length(flamme-oeil)));
	float fuseau = length((axe-incident)*vec3(1.,1.37,1.));
	float or_fin = exp(-.284*fuseau*length(flamme-oeil))*eloignement;
	float halo = smoothstep(.41,.938,d/max(.084,length(flamme-oeil)));
	float lueur = exp(-9.46*fuseau)*halo;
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
		plan = mix(plan,vec3(.053,.027,.018)*(.51+ris+.29*vague)+plan*.102,clochers*plateau*.896);
	}
	float ombrelle = (1.-smoothstep(41.,73.,length(vec2(p.x+826.,p.z-1642.))))*smoothstep(62.23,63.69,p.y);
	plan = mix(plan,plan*vec3(.335,.374,.462)+vec3(.039,.017,.009),ombrelle*smoothstep(21.,66.,d));
	// Herbes de la corniche, alternance de lumière et d'ombre du feuillage.
	vec3 proche = teinte*mix(vec3(.527,.499,.462),vec3(1.81,1.541,.966),percee);
	float corne = (1.-smoothstep(24.5,31.,length(p.xz-vec2(-698.7055,1941.5284))))*smoothstep(68.,70.,p.y);
	float craie = smoothstep(70.438,70.489,p.y);
	float pente = smoothstep(-1.582,1.47,(p.z-p.x-2651.278)*.877+.569*(fente-.5));
	float herse = smoothstep(.25,.729,nuage(p.xz*.074)+.163*(lisiere-.396));
	float tige = smoothstep(.083,.218,teinte.g)*smoothstep(.008,.091,p.y-70.3);
	float sec = nuage(p.xz*.438);
	float tache = .487+.836*herse;
	vec3 eclats = vec3(1.323,.948,.274)*(.113+.887*pente)*(.38+.62*herse);
	vec3 brins = teinte*mix(vec3(.412,.215,.113),vec3(.974,1.126,.367),herse);
	brins += (.023+.15*pente*pente)*eclats*(.699+.363*pente);
	brins += vec3(.027,.009,.006)+vec3(.251,.18,.016)*tige*(.144+1.276*pente);
	// Les stries du tuf s'interrompent sur les saillies érodées.
	float depot = .591+.346*cos(53.*p.y+sec*4.62+3.1*nuage(p.zy*.099));
	float soleil_pierre = smoothstep(-.314,.68,dot(normale,vec3(-.84,.377,.388)));
	vec3 roche = teinte*vec3(1.307,.924,.697)*(.715+.438*tache)*(.409+.943*depot);
	roche += vec3(.737,.532,.283)*soleil_pierre*(.359+.641*depot)*tache;
	roche += vec3(.094,.047,.021)*(.196+.882*pente);
	float eclat = 1.-smoothstep(.078,.262,abs(p.z-1930.77-.18*(p.x+719.)));
	brins += vec3(.131,.081,.017)*eclat*(.18+sec);
	float marne = (1.-smoothstep(70.339,70.402,p.y))*smoothstep(.054,.22,teinte.r-1.126*teinte.g);
	brins += teinte*vec3(.744,.553,.45)*marne;
	brins+=vec3(.249,.203,.014)*pente*(.26+.73*herse);
	float foret = smoothstep(.0,.181,teinte.g-.784*teinte.r);
	brins=mix(brins,brins*vec3(1.12,1.49,.609),foret*.613);
	brins=mix(brins,brins*vec3(1.08,1.092,.798),pente);
	roche += vec3(.271,.142,.036)*soleil_pierre;
	float aube = smoothstep(.382,1.,clamp(normale.x*-.25+normale.z*.45+.63,0.,1.));
	roche *= mix(.74,1.19,aube);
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
	float brume = lointain*visible;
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

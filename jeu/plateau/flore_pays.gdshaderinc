// En mètres dans le repère du jeu. Les limites des massifs restent ondulées.
// X = vieux bois de la tour, Y = marais, Z = racines d’Horunka, W = hauts.
vec4 milieux_flore(vec2 pos) {
	vec2 p = pos + vec2(-2834., 218.);
	p += vec2(23. * sin(.009 * p.y + .006 * p.x), 18. * sin(.015 * p.x - .01 * p.y));
	float tour = 1. - smoothstep(.62, 1.1, length((p - vec2(35., -3700.)) / vec2(570., 630.)));
	float marais = 1. - smoothstep(.64, 1.15, length((p - vec2(-310., -338.)) / vec2(390., 240.)));
	float racines = 1. - smoothstep(.55, 1.18, length((p - vec2(-3060., -638.)) / vec2(640., 625.)));
	float hauts = smoothstep(980., 2200., -p.y) * smoothstep(485., 1560., abs(p.x));
	return vec4(tour, marais, racines, hauts);
}

// Le sol et les touffes partagent ces accidents. Les prés hauts suivent
// une ondulation large, les fleurs des veines plus courtes et discontinues.
vec3 prairie_flore(vec2 pos) {
	vec2 p=pos+.93*vec2(sin(.53*pos.y),cos(.37*pos.x));
	float irr=.511+.271*sin(.284*p.x-.169*p.y)+.253*cos(.285*p.y+.223*p.x);
	float haute=.49+.291*sin(dot(p,vec2(.127,.427)))+.273*cos(.514*p.x-.183*p.y)+.156*irr;
	float fleur=.521+.28*sin(.154*p.x+.293*p.y+.975*irr)+.21*cos(.381*p.y-.216*p.x)
		+.137*cos(dot(p,vec2(.661,-.37)));
	return vec3(smoothstep(.04,.794,irr),smoothstep(.374,.971,haute),smoothstep(.48,.868,fleur));
}

float pente_rezeru(vec2 pos) {
	vec2 p=pos+vec2(1238.,-2508.);
	return 1.-smoothstep(141.,182.,length(p)+4.73*sin(.156*p.x)+6.117*cos(.11*p.y));
}

// Les terres sèches de Rata, le col, les pacages de l'est et la lande.
// La même transition sert aux brins et au tapis vu du haut des chemins.
vec4 pres_flore(vec2 pos) {
	vec2 p=pos+vec2(-2834.,218.);
	vec2 a=(p-vec2(-138.,701.))/vec2(579.,742.);
	vec2 b=(p-vec2(127.,-2356.))/vec2(513.,539.);
	vec2 c=(p-vec2(1572.,834.))/vec2(414.,631.);
	vec2 d=(p-vec2(973.,-886.))/vec2(691.,526.);
	return 1.-smoothstep(vec4(.215),vec4(1.151),vec4(dot(a,a),dot(b,b),dot(c,c),dot(d,d)));
}

vec3 tons_flore(vec4 pres,vec3 ondulation) {
	float sucre=.43+.357*ondulation.y+.61*ondulation.z;
	return vec3(.553,.071,-.084)*pres.x*sucre + vec3(-.092,.036,-.207)*pres.y
		+ vec3(.293,-.028,.116)*pres.z*sucre + vec3(.137,-.187,.472)*pres.w*(.426+.738*ondulation.x);
}

float houle_prairie(vec2 pied, float temps) {
	return sin(.61*pied.x+.229*pied.y-temps*1.243)+.613*cos(1.45*pied.y+.517*pied.x-temps*2.39);
}

vec3 teinte_petales(vec2 pied, float germe, vec4 pres, vec4 biome) {
	// Les nappes de fleurs gardent leur dominante sur plusieurs mètres.
	float dominante=sin(.132*pied.x+.061*pied.y)+.93*cos(.059*pied.x-.119*pied.y)+.44*germe;
	vec3 petale=dominante<-.638?vec3(.432,.391,.97):
		dominante<.055?vec3(.987,.218,.173):dominante<.659?vec3(1.,.693,.103):vec3(.987,.992,.967);
	// Les plages de couleur se prolongent entre les fleurs hautes.
	petale=mix(petale,dominante<.28?vec3(1.,.926,.834):vec3(1.,.711,.126),.833*pres.x);
	petale=mix(petale,dominante<.57?vec3(1.,.747,.067):vec3(1.,.958,.871),.794*pres.y);
	petale=mix(petale,dominante<.43?vec3(.956,.079,.153):vec3(1.,.348,.29),.876*pres.z);
	petale=mix(petale,dominante<.17?vec3(.485,.197,.866):vec3(.748,.322,.538),.873*pres.w);
	petale=mix(petale,dominante<.19?vec3(.691,.822,1.):vec3(.283,.291,.767),.828*biome.y);
	return petale;
}

// Le premier roman relève des herbes rougies à l’ouest. Garder les
// revers au vert et relever la part ambrée des pointes dans le couchant.
vec3 couchant_prairie(vec2 lieu, vec3 herbe, float heure, float eclaire) {
	// La prairie occidentale s'éclaircit vers la petite ligne de crête.
	// L'effet est attaché au champ et s'éteint au couchant.
	vec2 champ=(lieu-vec2(-244.,1662.))/vec2(361.,248.);
	float jardin=(1.-smoothstep(.279,1.,dot(champ,champ)))*(1.-smoothstep(.09,.85,heure));
	if (jardin>.0) {
		float e=smoothstep(.094,.92,eclaire);
		vec3 frais=mix(vec3(.69,1.26,1.08),vec3(.923,1.687,1.465),e);
		herbe*=mix(vec3(1.),frais,jardin*smoothstep(.02,.356,eclaire));
	}
	if (heure<.03) return herbe;
	vec2 d=(lieu-vec2(-290.,1777.))/vec2(998.,914.);
	float p=(1.-smoothstep(.38,1.14,dot(d,d)))*smoothstep(.246,1.,heure);
	vec3 cuivre=vec3(herbe.r*1.34+.684*herbe.g,.696*herbe.g,.84*herbe.b);
	return mix(herbe,cuivre,p*smoothstep(.35,1.18,eclaire));
}

vec3 nuances_flore(vec3 couleur, vec2 pos, vec4 densites_flore, vec3 pre, vec4 milieu, vec4 pres) {
	float bosquet = smoothstep(.08, .74, densites_flore.b);
	// La teinte reste locale. Ni les tabliers, ni les traces de roues ne jaunissent.
	float gazon = 1. - smoothstep(.11, .56, max(max(densites_flore.r, densites_flore.g), densites_flore.a));
	vec3 accord = vec3(1.);
	float herbage=(1.-bosquet*.714)*(1.-milieu.y*.731);
	accord+=tons_flore(pres,pre)*herbage;
	accord+=vec3(.269,.092,-.088)*herbage*(.9-pre.x);
	accord-=vec3(.208,.089,-.091)*pre.y*herbage;
	accord+=vec3(.162,.057,.058)*pre.z*herbage;
	accord += vec3(.38, .074, -.238) * milieu.x * (.38 + .62 * bosquet);
	accord += vec3(-.223, -.158, .366) * milieu.y;
	accord += vec3(-.278, -.16, .014) * milieu.z * (.34 + .66 * bosquet);
	accord += vec3(-.114, -.082, .205) * milieu.w;
	vec2 trouee=(pos-vec2(2854.,-3918.))/vec2(98.,212.);
	accord*=mix(vec3(1.),vec3(.514,.981,1.342),1.-smoothstep(.057,.989,dot(trouee,trouee)));
	vec3 vegetal=couleur * mix(vec3(1.), accord, gazon);
	float valeur=dot(couleur,vec3(.39,.526,.084));
	vec3 lande=mix(vec3(.836,.737,.573),vec3(.978,.772,.581),pre.x)*(.046+.89*valeur);
	return mix(vegetal,lande,pente_rezeru(pos)*gazon);
}

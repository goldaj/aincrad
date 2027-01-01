shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, depth_test_disabled, shadows_disabled, cull_disabled, fog_disabled;

// Nappe basse sous la corniche de l'auberge ou au-delà du bord du plateau.
// Le relief du banc est dans le monde, le premier plan est propre à chaque œil.
uniform float rayon = 4840.;
uniform sampler2D profondeur : hint_depth_texture, filter_nearest, repeat_disable;
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
uniform sampler3D bancs : filter_linear, repeat_enable;
uniform int pas=20;
uniform float soir=.0;
uniform vec3 soleil;

void vertex() {
	POSITION=vec4(VERTEX.xy,1.,1.);
}

vec3 etoiles(vec2 d,float nombre,float intensite) {
	vec2 f=d*nombre;
	vec2 cellule=floor(f);
	vec3 xyz=fract(cellule.xyx*vec3(.1031,.11369,.13787));
	xyz+=dot(xyz,xyz.yzx+19.19);
	vec3 e=fract((xyz.xxy+xyz.yxx)*xyz.zyx);
	vec2 position=fract(f)-.078-.844*e.xy;
	float point=dot(position,position);
	float largeur=.00036+.0017*pow(e.z,16.);
	float net=exp2(-point/largeur);
	float aureole=exp2(-point/(largeur*6.37));
	float force=(1.622*net+.127*aureole)*smoothstep(.694,1.,e.z);
	return mix(vec3(.717,.873,1.51),vec3(1.43,1.194,.82),e.x)*force*intensite;
}

vec3 crepuscule(vec3 d,float ligne) {
	// Vers l'ouest le rouge s'éteint au sud-ouest. L'indigo est au nord.
	float h=max(d.y,.0);
	float feu=smoothstep(-.32,.721,d.z-.078-h*.427);
	vec3 noir=vec3(.003,.004,.014);
	vec3 nuit=mix(noir,vec3(.029,.032,.141),smoothstep(-.91,.37,d.z-h*1.27));
	vec3 violet=mix(vec3(.083,.022,.192),vec3(.571,.056,.104),feu);
	vec3 bande=mix(vec3(.051,.069,.272),vec3(1.682,.113,.034),feu);
	vec3 ciel=mix(nuit,violet,smoothstep(-.56,.471,d.z+.15-h*1.33)*exp(-1.734*h));
	ciel=mix(ciel,bande,exp(-12.97*h));
	ciel+=vec3(.672,.116,.034)*feu*exp(-19.1*h);
	float axe=max(.0,dot(d,soleil));
	vec2 a=d.zy/max(.25,-d.x);
	float scintille=smoothstep(.011,.136,h+.119-.23*feu)*(1.-smoothstep(.78,.993,axe));
	ciel+=scintille*(etoiles(a,29.,.83)+etoiles(a+vec2(.293,.172),48.,.45));
	float nuage=textureLod(bruit,a*vec2(.39,1.611)+vec2(.432,TIME/3600.),1.).r;
	float fil=smoothstep(.521,.792,nuage)*smoothstep(.426,.796,textureLod(bruit,a*vec2(.941,7.23),1.).r);
	vec2 volute=a*vec2(.317,2.483)+vec2(.34,.057);
	volute.y+=.16*a.x*a.x-.214*a.x+.227*nuage;
	float nu=textureLod(bruit,volute,1.).r*.732+textureLod(bruit,volute*2.466,.0).r*.29;
	float plume=smoothstep(.394,.698,nu-.137*fil);
	float filon=smoothstep(.328,.615,nu+fil*.139);
	vec3 baleine=mix(vec3(.126,.082,.301),vec3(.841,.101,.046),feu);
	vec3 bronze=mix(vec3(.027,.018,.116),vec3(.39,.062,.141),feu);
	vec3 filet=mix(baleine,bronze,plume)+vec3(.143,.024,.021)*fil;
	ciel=mix(ciel,filet,.816*filon*exp(-3.74*h));
	ciel+=vec3(.444,.061,.071)*fil*(.177+feu)*exp(-6.*h);
	ciel+=vec3(1.44,.55,.167)*(.456*pow(axe,47.)+1.317*pow(axe,744.)+3.1*smoothstep(.99956,.99984,axe));
	return ciel+ligne*vec3(.236,.089,.043)*feu;
}

vec4 banc(vec3 origine,vec3 d,float distance_utile,vec3 fond,float eclat,bool dehors) {
	float plongee=max(.003,-d.y);
	float avant=max(.0,(origine.y-36.421)/plongee);
	float fond_utile=min(distance_utile,(origine.y-15.67)/plongee);
	float couche=max(.0,fond_utile-avant);
	if (d.y>-.002 || couche<=.003) return vec4(.0);
	int compte=min(72,int(float(pas)*mix(1.85,1.,smoothstep(.051,.469,plongee))));
	float section=couche/float(compte);
	// Décaler les plans d'échantillonnage en suivant le rayon.
	float alea=fract(52.982*fract(dot(floor(d.zy*vec2(1729.,1931.)),vec2(.06711,.005837))));
	vec3 toute=vec3(.0);
	float reste=1.;
	float ambre=smoothstep(-.441,.621,d.z);
	vec3 ombre=mix(vec3(.128,.311,.594),vec3(.036,.024,.114),soir);
	vec3 reflets=mix(vec3(1.293,1.407,1.516),mix(vec3(.262,.383,.781),vec3(1.513,.358,.171),ambre),soir);
	vec2 derive=vec2(4.*TIME/3600.,.179*sin(TAU*TIME/3600.));
	for (int i=0;i<72;i++){
		if (i>=compte || reste<.022) break;
		float t=avant+(float(i)+.206+.588*alea)*section;
		vec3 p=origine+d*t;
		float rive=dehors?smoothstep(rayon,rayon+22.,length(p.xz)):1.-smoothstep(281.,303.,p.x);
		if (rive<=.001) continue;
		vec2 motif=p.xz*vec2(.00418,.00622)+derive;
		float houle=textureLod(bruit,motif*.512+.217,.881).r-.5;
		float hauteur=clamp((36.421-p.y)/21.79+.156*houle,.0,.996);
		vec4 forme=textureLod(bancs,vec3(motif,hauteur),.0);
		float grain=clamp((t-77.)/217.,.0,2.4);
		float fil=textureLod(bruit,motif*3.13+hauteur*.103,grain).r-.5;
		float dentelle=textureLod(bruit,motif*9.39-fil*.086,grain+.677).r-.51;
		float poids=smoothstep(.142,.456,forme.r+.223*fil+.159*dentelle);
		float epaisseur=1.-exp(-.706*section*poids*rive);
		float lumiere=mix(forme.g,forme.b,soir)*.661+.194*forme.a+
			.422*fil+.238*dentelle+.136*(1.-hauteur);
		vec3 couleur=mix(ombre,reflets,smoothstep(.162,.896,lumiere));
		couleur+=vec3(.17,.214,.331)*forme.a*(1.-forme.g)*(.494+.47*soir);
		couleur+=vec3(.994,.443,.177)*eclat*(.106+.477*lumiere);
		if (dehors) {
			couleur=mix(couleur*vec3(.474,.682,.94),couleur,smoothstep(.15,.769,lumiere));
			couleur=mix(couleur,fond,smoothstep(171.,632.,t));
		} else couleur=mix(couleur,fond,smoothstep(64.,479.,t));
		toute+=couleur*(reste*epaisseur);
		reste*=1.-epaisseur;
	}
	return vec4(toute,1.-reste);
}

void fragment() {
	vec3 origine=INV_VIEW_MATRIX[3].xyz;
	float z=textureLod(profondeur,SCREEN_UV,.0).x;
	#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
		vec3 ndc=vec3(SCREEN_UV,z)*2.-1.;
	#else
		vec3 ndc=vec3(SCREEN_UV*2.-1.,z);
	#endif
	vec4 camera=INV_PROJECTION_MATRIX*vec4(ndc,1.);
	vec3 d=normalize(mat3(INV_VIEW_MATRIX)*camera.xyz);
	float profondeur_vue=z<.0000001 ? 7100. : length(camera.xyz)/max(.000001,camera.w);
	float r=length(origine.xz);
	bool dehors=r>rayon-501.;
	float poids;
	float bord;
	if (dehors) {
		// La nappe suit la courbe réelle du disque, même à la tangente.
		poids=smoothstep(rayon-490.,rayon-236.,r)*(1.-smoothstep(127.,188.,origine.y));
		poids*=smoothstep(-.381,.138,dot(d.xz,origine.xz/r))*smoothstep(-2.,12.,origine.y);
		bord=rayon-r;
		origine.y+=21.;
	} else {
		poids=(1.-smoothstep(34.,165.,abs(origine.z-3800.)))*smoothstep(22.,38.77,origine.y);
		poids*=smoothstep(193.,299.,origine.x)*(1.-smoothstep(352.,501.,origine.x));
		poids*=smoothstep(.051,.537,-d.x)*(1.-smoothstep(94.,138.,origine.y));
		bord=origine.x-304.;
	}
	if (poids<.0001 || profondeur_vue<max(2.,bord)) discard;
	float couchant=smoothstep(.03,1.,soir);
	float eclat=pow(max(.0,dot(d,soleil)),21.);
	vec3 lointain=vec3(.132,.157,.371)+vec3(.183,.132,.153)*exp(-abs(d.y)*12.);
	if (couchant>.001 && (!dehors || d.x<-.196)) {
		vec3 couchant_ouest=crepuscule(d,exp(-abs(d.y)*36.));
		lointain=dehors?mix(lointain,couchant_ouest,smoothstep(.196,.753,-d.x)):couchant_ouest;
	}
	vec3 fond=mix(vec3(.748,.926,1.128),lointain,couchant);
	vec4 plume=banc(origine,d,profondeur_vue,fond,eclat,dehors);
	float couche=1.-smoothstep(.003,.051,d.y);
	vec2 fin=origine.xz+d.xz*min(profondeur_vue,973.);
	float air=smoothstep(14.,43.,profondeur_vue)*couche*(dehors?smoothstep(rayon,rayon+30.,length(fin)):1.-smoothstep(272.,302.,fin.x));
	air*=mix(.694,1.,smoothstep(36.,163.,profondeur_vue));
	float haut=couchant*(1.-smoothstep(.198,.746,d.y))*smoothstep(99.,270.,profondeur_vue);
	if (dehors && z>.0000001) haut=.0;
	float voile=clamp(max(air,haut),.0,1.);
	float grain=textureLod(bruit,vec2(d.z*2.1,d.y*3.134)+.641,2.).r;
	vec3 dessous=mix(fond,mix(vec3(.404,.686,.951),vec3(.093,.069,.214),couchant),
		(.21+.74*grain)*smoothstep(.01,.423,-d.y));
	float alpha=plume.a+voile*(1.-plume.a);
	ALBEDO=(plume.rgb+dessous*voile*(1.-plume.a))/max(.0001,alpha);
	ALPHA=poids*alpha;
}

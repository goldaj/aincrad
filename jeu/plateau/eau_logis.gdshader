shader_type spatial;
render_mode blend_mix,cull_disabled,depth_draw_never,shadows_disabled,fog_disabled;

// Une cuve vue de près. Lire uniquement les parois opaques placées derrière l'eau.
uniform sampler2D fond : hint_screen_texture,filter_linear_mipmap,repeat_disable;
uniform sampler2D profondeur : hint_depth_texture,filter_nearest,repeat_disable;
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform vec3 origine_piece;
uniform vec2 arrivee;
uniform int qualite=2;
uniform float soir=.0;
varying vec3 p;
varying vec3 normale;
varying float couche;

void vertex(){
	couche=round(UV2.x);
	p=VERTEX;
	if(couche==24.) {
		float mouvement=.0023*sin(24.*p.z+TIME*2.15)*sin(11.085*p.x-TIME*1.844);
		VERTEX.y+=mouvement;
	} else if(couche==25.) {
		VERTEX.z+=.0028*sin(2.2*TIME+3.1*VERTEX.y);
		VERTEX.x+=.0031*sin(4.1*TIME+9.43*VERTEX.y);
	} else if(couche==26.) {
		VERTEX.y+=.0048*sin(5.1*TIME+37.84*VERTEX.z+VERTEX.x*42.2);
	}
	normale=MODEL_NORMAL_MATRIX*NORMAL;
}

float derriere(vec2 uv, mat4 inv) {
	float d=textureLod(profondeur,uv,0.).x;
	#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
		vec3 ndc=vec3(uv,d)*2.-1.;
	#else
		vec3 ndc=vec3(uv*2.-1.,d);
	#endif
	vec4 q=inv*vec4(ndc,1.);
	return -q.z/max(q.w,.00001);
}

void fragment(){
	// La nappe du jardin (0) est éloignée de la loge. Les filets des fenêtres
	// simulés dans une cuve de proximité ne s'y reflètent pas.
	bool lac=couche==0.;
	bool jet=couche==25.;
	bool bulle=couche==26.;
	vec3 regard=normalize(CAMERA_POSITION_WORLD-origine_piece-p);
	vec3 n=normalize(normale);
	if(dot(n,regard)<.0)n=-n;
	vec2 u=jet?vec2(atan(n.z,n.x+.0001)*.233,p.y*.46+TIME*.592):p.xz;
	vec2 rive=vec2(u.x*2.24-.071*TIME,u.y*1.594+TIME*.108);
	float fil=texture(bruit,rive).r;
	float reflet=texture(bruit,u*vec2(.76,3.98)+TIME*vec2(.12,-.15)).r;
	vec2 defaut=vec2(fil,reflet)-.5;
	float d=length(p.xz-arrivee);
	float onde=sin(d*49.64-TIME*8.46)*exp(-d*3.161);
	vec2 oscillation=defaut*(jet?.578:.105)+onde*.084;
	n=normalize(n+vec3(oscillation.x,jet?.123*reflet:0.,oscillation.y));
	float fresnel=.058+.886*pow(1.-clamp(dot(n,regard),.0,1.),3.);
	vec3 r=reflect(-regard,n);
	float frange=.0;
	if(!lac && !jet && !bulle) {
		vec2 verre=r.xz/max(abs(r.y),.154);
		float baie=1.-smoothstep(.026,.079,abs(sin(verre.x*3.041)));
		frange=(.384+.616*baie)*(1.-smoothstep(.39,1.24,abs(verre.x+.31)))*smoothstep(.02,.949,r.z);
	}
	float eau=-VERTEX.z;
	float longueur=clamp(derriere(SCREEN_UV,INV_PROJECTION_MATRIX)-eau,.0,1.2);
	vec2 lecture=SCREEN_UV+oscillation*min(.117,.269*longueur);
	if(qualite<1||derriere(lecture,INV_PROJECTION_MATRIX)<eau+.004)lecture=SCREEN_UV;
	vec3 dessous=textureLod(fond,lecture,qualite>1?.126:.0).rgb;
	vec3 vert=vec3(.041,.305,.283);
	vec3 bleu=vec3(.102,.387,.473);
	vec3 reflet_haut=mix(vec3(.167,.165,.129),vec3(1.781,1.53,1.114),frange)*(1.-.52*soir);
	float mousse=exp(-d*10.14)*(.445+fil+onde*.266);
	float menisque=1.-smoothstep(.001,.043,longueur);
	vec3 teinte=mix(vert,bleu,clamp(fil+defaut.y*.357,.0,1.));
	vec3 sortie=mix(dessous,teinte,(1.-exp(-2.256*longueur))*(jet?.165:.72));
	sortie=mix(sortie,reflet_haut,clamp(fresnel*.87+.24*frange,.0,.895));
	sortie+=vec3(.57,.831,.765)*(.319*menisque+.157*max(.0,onde)+.094*fil);
	if(jet){
		float bande=sin(59.61*u.x+5.623*fil+2.06*reflet);
		sortie+=vec3(.686,.864,.938)*(.167+.941*pow(max(.0,bande),8.)+.337*reflet);
	}else if(bulle){
		sortie=vec3(.754,.934,.957)*(.721+.418*fil);
	}else sortie=mix(sortie,vec3(.746,.878,.914),clamp(mousse,.0,.631));
	if(lac) {
		vec2 uv=p.xz*vec2(.124,.368);
		float nappe=texture(bruit,uv*.207+vec2(.039*TIME,-.046*TIME)).r;
		float ride=texture(bruit,uv+vec2(reflet*.164,.238*TIME)).r;
		float jour=1.-soir;
		float rive_claire=1.-smoothstep(.0,.56,longueur);
		vec3 teinte_lac=mix(vec3(.008,.127,.189),vec3(.09,.469,.443),nappe);
		teinte_lac+=vec3(.159,.211,.098)*rive_claire;
		float eclat=smoothstep(.636,.839,ride*.627+fil*.373);
		vec3 horizon=mix(vec3(.158,.384,.516),vec3(.527,.779,.813),nappe);
		vec3 ciel=mix(teinte_lac,horizon,clamp(fresnel*.715+.139*ride,.0,.861));
		sortie=mix(dessous,ciel,smoothstep(.0,.52,longueur)*.764+.162);
		sortie+=vec3(.53,.69,.677)*eclat*(.711+.289*nappe);
		// Depuis le haut, faire respirer la rive au soleil rasant. La lueur se
		// déplace avec le regard, sans éclairer les becs de la fontaine.
		float sillage=smoothstep(.932,.998,dot(r,normalize(vec3(-.85,.245,-.41))));
		float scintillement=smoothstep(.715,.844,fil*.42+.58*ride);
		vec3 au_sud=normalize(vec3(-.767,.771,.516));
		sortie+=vec3(.876,.937,1.012)*scintillement*(.33+1.79*pow(max(.0,dot(r,au_sud)),4.));
		float rasant=clamp(.19+.674*fresnel+.088*nappe,.0,1.);
		vec3 couchant=mix(vec3(.005,.037,.046),vec3(.183,.082,.08),rasant);
		couchant=mix(couchant,sortie*vec3(.094,.108,.16),.402);
		couchant+=vec3(.687,.294,.10)*(.09+eclat*.933)*sillage;
		couchant+=vec3(.414,.206,.078)*pow(fresnel,2.)*(.172+.327*nappe+.77*eclat);
		couchant+=vec3(.812,.368,.126)*scintillement*.416;
		sortie=mix(couchant,sortie,jour);
	}
	ALBEDO=vec3(0.);
	ROUGHNESS=.184;
	SPECULAR=.499;
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	EMISSION=sortie;
	ALPHA=jet?.851:(bulle?.612:.964);
}

shader_type spatial;
render_mode cull_disabled,unshaded,blend_mix,depth_draw_never,shadows_disabled;

// La rive, la profondeur des éboulis et les lampes viennent de cette vue.
// En l'absence de reflet à l'écran, le ciel ou le toit de roche prend le relais.
uniform sampler2D opaque : hint_screen_texture,filter_linear_mipmap,repeat_disable;
uniform sampler2D zbuffer : hint_depth_texture,filter_nearest,repeat_disable;
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
// La profondeur optique du lac se mesure en plan depuis sa rive.
uniform sampler2D rive : filter_linear_mipmap,repeat_disable;
uniform vec3 bassin=vec3(0.);
uniform int qualite=2;
uniform float soir=0.;
uniform vec3 soleil;
uniform bool couches_eau=false;
varying vec3 monde;
varying float couche;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	// UV2.y réserve 1 aux plans d'eau couverts en altitude et 2 aux chutes.
	couche=couches_eau?round(UV2.y):.0;
}

float fond(vec2 uv,mat4 retour){
	float profondeur=textureLod(zbuffer,uv,0.).x;
	#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
		vec3 espace=vec3(uv,profondeur)*2.-1.;
	#else
		vec3 espace=vec3(uv*2.-1.,profondeur);
	#endif
	vec4 q=retour*vec4(espace,1.);
	return -q.z/max(q.w,.00001);
}

vec4 image_reflechie(vec3 p,vec3 axe,mat4 projection,mat4 inverse_vue,int n){
	vec4 r=vec4(0.);
	float pas=.28;
	float ancien=0.;
	for(int j=0;j<20;j++){
		if(j>=n)break;
		vec3 q=p+axe*pas;
		if(q.z>-.08)break;
		vec4 ecran=projection*vec4(q,1.);
		vec2 uv=ecran.xy/ecran.w*.5+.5;
		if(any(lessThan(uv,vec2(.002)))||any(greaterThan(uv,vec2(.998))))break;
		float delta=-q.z-fond(uv,inverse_vue);
		if(delta>.0 && ancien<0. && delta<.42+.244*pas){
			vec2 ecart=min(uv,1.-uv);
			r.a=smoothstep(.002,.117,min(ecart.x,ecart.y));
			r.rgb=textureLod(opaque,uv,.64+min(2.4,.062*pas)).rgb;
			break;
		}
		ancien=delta;
		pas+=.24+.238*pas;
	}
	return r;
}

void fragment(){
	bool sous_roche=monde.y<.5||couche>.5;
	vec2 p=monde.xz;
	float k=texture(bruit,p*.288+TIME*vec2(.023,-.017)).r;
	float l=texture(bruit,p*vec2(.49,.879)-TIME*vec2(.037,-.06)).r;
	float m=texture(bruit,p*vec2(1.421,2.067)+TIME*vec2(-.076,.103)).r;
	vec2 onde=vec2(k+.47*m-.735,l-.317*m-.335);
	vec3 normale=normalize(vec3(onde.x*.118,1.,onde.y*.139));
	vec3 n=mat3(VIEW_MATRIX)*normale;
	vec3 dir=normalize(VERTEX);
	vec3 rayon=reflect(dir,n);
	float incidence=clamp(dot(n,-dir),.0,1.);
	float fresnel=.036+.923*pow(1.-incidence,4.);
	float distance_fond=max(.0,fond(SCREEN_UV,INV_PROJECTION_MATRIX)+VERTEX.z);
	float profondeur=distance_fond*max(.18,incidence);
	vec2 uv=SCREEN_UV+onde*.018*min(.92,distance_fond);
	if(qualite<1||fond(uv,INV_PROJECTION_MATRIX)<-VERTEX.z+.019)uv=SCREEN_UV;
	vec3 pierre=textureLod(opaque,uv,.06).rgb;
	vec3 eau=sous_roche?vec3(.014,.226,.194):vec3(.054,.289,.292);
	vec3 eclat=sous_roche?vec3(.066,.369,.39):vec3(.427,.741,.795);
	vec3 nuage=mix(vec3(.29,.49,.672),vec3(.612,.273,.203),soir);
	vec3 v=mat3(INV_VIEW_MATRIX)*rayon;
	vec3 repli=sous_roche?mix(vec3(.022,.048,.095),vec3(.066,.182,.194),.27+k*.63):nuage;
	vec3 image=repli;
	if(qualite>=2 && couche<1.5 && -VERTEX.z<81.) {
		vec4 scene=image_reflechie(VERTEX+n*.043,rayon,PROJECTION_MATRIX,INV_PROJECTION_MATRIX,qualite==2?13:19);
		image=mix(repli,scene.rgb,scene.a*(1.-smoothstep(44.,81.,-VERTEX.z)));
	}
	float frange=1.-smoothstep(.0,.143,profondeur);
	float ride=1.-smoothstep(.02,.11,abs(k-.37+l*.22-m*.43));
	vec3 transmission=exp(-vec3(1.32,.527,.61)*min(21.,profondeur));
	vec3 vasque=mix(eau*.278,eau,exp(-.395*profondeur));
	vec3 diffuse=vasque*(1.-transmission)+pierre*transmission;
	diffuse+=eclat*ride*.15*exp(-abs(profondeur-.48))*smoothstep(.0,.2,distance_fond);
	float vernis=clamp(fresnel+(sous_roche?.298:.138),.0,.944);
	vec3 couleur=mix(diffuse,image,vernis)+eclat*frange*(.156+.325*ride);
	if(!sous_roche)couleur+=vec3(1.,.823,.577)*pow(max(.0,dot(soleil,v)),271.)*1.14;
	if (bassin.z>0. && !sous_roche) {
		vec2 relatif=(p-bassin.xy)/bassin.z;
		float libre=texture(rive,.5+relatif).r;
		float lac=1.-smoothstep(.41,.5,length(relatif));
		float large=smoothstep(.04,.88,libre+.014*(k+l-1.));
		vec3 azur=mix(vec3(.021,.352,.243),vec3(.014,.062,.243),large);
		azur*=mix(vec3(1.),vec3(.87,.64,.59),soir);
		vec3 fond_lac=mix(azur*(.961+.039*l),image,.19+fresnel*.58);
		fond_lac+=eclat*.033*ride*(1.-large);
		fond_lac+=vec3(1.,.839,.55)*pow(max(.0,dot(soleil,v)),246.)*1.41;
		couleur=mix(couleur,fond_lac,lac*smoothstep(.0,.051,libre));
		vec3 lait=mix(vec3(.695,.825,.858),vec3(.881,.499,.311),soir);
		float voile=1.-smoothstep(42.,292.,CAMERA_POSITION_WORLD.y);
		couleur=mix(couleur,lait,lac*voile*.928*smoothstep(183.,855.,-VERTEX.z));
	}
	ALBEDO=couleur;
	ALPHA=.986;
	if(couche>1.5){
		// Les filets passent après les surfaces opaques. L'ordonnée
		// des mailles est proportionnelle au temps de chute.
		vec2 uv_chute=vec2(UV.x*2.,UV.y*1.14-TIME*1.81);
		float fil=texture(bruit,uv_chute).r;
		float glisse=smoothstep(.43,.88,fil+.119*sin(39.*uv_chute.y+7.*UV.x));
		float ecume=smoothstep(.91,1.,UV.y);
		ALBEDO=mix(vec3(.026,.274,.296),vec3(.69,.981,.957),glisse*.73+ecume*.23);
		ALPHA=clamp(.377+.61*glisse+.163*ecume,.0,.98);
	}
}

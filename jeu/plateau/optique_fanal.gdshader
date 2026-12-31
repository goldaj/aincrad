shader_type spatial;
render_mode cull_disabled, unshaded, shadows_disabled;

// Chaque panneau du tambour tourne avec les anneaux. Le foyer et les six
// directions de pleine ouverture sont ceux de la cage, même au loin.
uniform vec3 foyer;
varying vec3 relatif;
varying vec3 monde;
varying vec3 facette;
varying vec3 rayure;

void vertex() {
	relatif=VERTEX-foyer;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	facette=MODEL_NORMAL_MATRIX*NORMAL;
	rayure=COLOR.rgb;
}

void fragment() {
	vec3 vue=normalize(CAMERA_POSITION_WORLD-monde);
	float distance_oeil=length(monde-CAMERA_POSITION_WORLD);
	float azimut=round(atan(relatif.z,relatif.x)*3./PI)*PI/3.;
	vec3 axe=vec3(cos(azimut),0.,sin(azimut));
	vec3 normal=normalize(mat3(MODEL_MATRIX)*axe);
	vec3 limbe=relatif-axe*dot(axe,relatif);
	float r=length(limbe);
	float alignement=clamp(dot(normal,vue),0.,1.);
	float reflet=pow(abs(dot(normalize(facette),vue)),10.);
	float coeur=1.-smoothstep(.242,.382,r);
	// Les épaulements descendent de 69 mm tous les 89 mm. La réflexion
	// du ciel se décale sur chaque flanc du prisme au passage de l'œil.
	float s=(r-.301)/.089;
	float pas=fwidth(s);
	float liseret=(1.-smoothstep(.04,.23+pas,abs(fract(s+.46)-.5)))*(1.-smoothstep(.28,.92,pas));
	float jour=smoothstep(.851,.997,alignement);
	float large=smoothstep(29.,153.,distance_oeil);
	vec3 rayon=reflect(-vue,normalize(facette));
	float ciel=smoothstep(-.47,.65,rayon.y);
	float onde=sin(rayon.y*7.3+rayon.x*3.1)*.059;
	vec3 teinte_base=mix(vec3(.019,.136,.152),vec3(.118,.598,.706),ciel+onde);
	float bord=1.-smoothstep(1.09,1.119,r);
	vec3 feu=mix(teinte_base,rayure,.175)*(.318+reflet*.787+jour*.118);
	feu+=vec3(.456,.772,1.)*liseret*(.131+.472*ciel)*bord;
	feu+=vec3(1.,.616,.183)*(coeur*2.396+jour*jour*(.109+reflet*.543));
	feu+=vec3(1.,.838,.385)*exp(-r*r*5.61)*(.458+jour*1.6);
	ALBEDO=mix(feu,vec3(2.16,1.337,.422)*(.36+jour),large*.918);
}

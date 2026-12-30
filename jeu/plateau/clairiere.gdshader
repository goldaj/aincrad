shader_type spatial;
render_mode unshaded, cull_front, blend_add, depth_draw_never, depth_test_disabled, fog_disabled;

// Ellipsoïdes traversables dans les trouées du 001. Un seul plan arrière
// par rayon, puis intégration jusqu'au premier fragment opaque de chaque œil.
uniform sampler2D profondeur : hint_depth_texture, repeat_disable, filter_nearest;
uniform float soir=0.;
uniform float vent=1.;
varying vec3 entree;
varying vec3 fin;
varying vec4 rayon;
varying float distance_oeil;

// Primitive de (1 - r² - t²)², pour une lumière diffuse, sans arête opaque.
float integrale(float t,float b) {
	float q=t*t;
	return t*(b*b-q*(.6666667*b-.2*q));
}

float traverse(vec3 debut,vec3 parcours) {
	float longueur=length(parcours);
	vec3 u=parcours/max(.00001,longueur);
	float p=-dot(debut,u);
	vec3 ecart=debut+p*u;
	float b=max(.0,1.-dot(ecart,ecart));
	float rayon_transverse=sqrt(b);
	float a=clamp(-p,-rayon_transverse,rayon_transverse);
	float c=clamp(longueur-p,-rayon_transverse,rayon_transverse);
	return max(.0,integrale(c,b)-integrale(a,b));
}

void vertex() {
	entree=(inverse(MODEL_MATRIX)*vec4(INV_VIEW_MATRIX[3].xyz,1.)).xyz;
	fin=VERTEX;
	rayon=INSTANCE_CUSTOM;
	distance_oeil=length(MODEL_MATRIX[3].xyz-MAIN_CAM_INV_VIEW_MATRIX[3].xyz);
}

void fragment() {
	float z=textureLod(profondeur,SCREEN_UV,.0).r;
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	vec3 ndc=vec3(SCREEN_UV,z)*2.-1.;
#else
	vec3 ndc=vec3(SCREEN_UV*2.-1.,z);
#endif
	vec4 vue=INV_PROJECTION_MATRIX*vec4(ndc,1.);
	float opaque=max(.0,-vue.z/max(.000001,vue.w));
	vec3 chemin=(fin-entree)*min(1.,opaque/max(.001,-VERTEX.z));
	float t=vent*TIME+rayon.x*31.7;
	vec3 base=entree+vec3(.103*cos(t*.516),.0,.047*sin(t*.812));
	float brume=traverse(base,chemin);
	// Les lacunes dans la frondaison modulent le cône principal par
	// deux faisceaux de poussière plus fins, ancrés au même trou de lumière.
	vec3 axe=vec3(3.1,1.1,2.4);
	float raie=traverse((base+vec3(-.176,.0,.096))*axe,chemin*axe);
	vec3 rebord=vec3(6.26,1.24,2.76);
	float reflet=traverse((base+vec3(.413,.087,-.206))*rebord,chemin*rebord);
	float lumineux=(.278*brume+.279*raie+.207*reflet)*rayon.y;
	float presence=1.-smoothstep(41.,78.,distance_oeil);
	float feuille=.937+.077*sin(t*.584)+.047*cos(t*.291);
	float contact=smoothstep(.03,1.31,opaque);
	ALBEDO=mix(vec3(.813,1.119,.392),vec3(1.13,.636,.266),soir);
	ALPHA=clamp(lumineux*feuille*presence*contact*(1.-.429*soir),.0,.326);
}

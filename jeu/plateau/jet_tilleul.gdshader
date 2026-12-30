shader_type spatial;
// Jets du tilleul. 0 à 1 est la corde du filet. 2 à 3 mesure son voile d'air.
render_mode unshaded, cull_disabled, depth_draw_never, blend_mix;
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform int qualite=2;
uniform vec3 soleil;
uniform float soir=0.;
varying vec3 axe;
varying vec3 lieu;
varying float phase;

void vertex(){
	lieu=VERTEX*1.56;
	axe=normalize(mat3(MODEL_MATRIX)*NORMAL);
	float t=UV.y;
	phase=lieu.x*2.731+lieu.z*3.114;
	float k=sin(TIME*9.41-17.83*t+phase);
	float j=sin(21.3*t-5.522*TIME+phase);
	float voile=step(1.5,UV.x);
	float f=mix(.007,.027,voile);
	VERTEX+=f*((.28+.722*t)*k+.341*j)*NORMAL;
	VERTEX.xz+=f*t*t*vec2(k,j);
}

void fragment(){
	vec3 oeil=mat3(INV_VIEW_MATRIX)*VIEW;
	vec2 uv=vec2(UV.x+.013*phase,UV.y-1.026*TIME);
	float ruban=texture(bruit,uv*vec2(1.46,1.31)).r;
	float bulle=texture(bruit,uv.yx*vec2(3.47,2.1)+vec2(.92*TIME,.243)).r;
	float jet=clamp(.369*ruban+.631*bulle,.0,1.);
	float impact=smoothstep(.689,.996,UV.y);
	float criniere=smoothstep(4.29,5.51,lieu.y);
	float voile=step(1.5,UV.x);
	vec3 n=normalize(axe+vec3(ruban-.5,bulle-.5,jet-.5)*.51);
	float reflet=abs(dot(oeil,n));
	float bord=pow(1.-clamp(reflet,.0,1.),2.3);
	float haut=smoothstep(.507,.952,dot(normalize(oeil+soleil+vec3(.001,.01,.004)),n));
	float jeton=smoothstep(.591,.709,ruban*.714+bulle*.368);
	float perle=smoothstep(.674,.769,bulle)*smoothstep(.194,.577,UV.y);
	vec3 eau=mix(vec3(.038,.238,.214),vec3(.428,.953,.874),.162+.88*jet);
	eau+=vec3(.28,.627,.681)*(.316+.679*criniere+.316*impact);
	eau+=vec3(1.,.992,.853)*(.74*haut+.59*jeton+.72*perle+.439*bord+.128*impact);
	float corps=.154+.151*ruban+.31*bord+.26*perle+.27*jeton;
	corps*=.571+.379*jet+.157*impact;
	// Diamètre visible du brouillard en coordonnées de la nappe, aucun plan face caméra.
	float voile_air=pow(clamp(reflet,0.,1.),1.073);
	float embue=(.052+.097*impact+.077*criniere)*voile_air;
	embue*=.464+.342*jet+.667*smoothstep(.43,.861,bulle)+.061*float(qualite);
	eau=mix(eau,vec3(.264,1.09,1.123)+vec3(.85,.76,.781)*jeton,voile);
	ALBEDO=eau*mix(vec3(1.),vec3(.41,.429,.559),soir);
	ALPHA=clamp(mix(corps,embue,voile),.0,.95);
}

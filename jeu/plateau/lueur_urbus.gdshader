shader_type spatial;
render_mode unshaded, cull_disabled, blend_add, depth_draw_never, shadows_disabled, fog_disabled;

uniform float portee=750.;
uniform float soir=0.;
varying vec3 monde;
varying vec3 centre;

// Une seule nappe verticale orientée vers le regard. Le disque à 40 m
// interrompt la lumière, les passerelles la masquent aux angles rasants.
void vertex() {
	centre=MODEL_MATRIX[3].xyz;
	vec3 regard=CAMERA_POSITION_WORLD-centre;
	vec3 est=normalize(vec3(regard.z+.00001,0.,-regard.x));
	monde=centre+est*VERTEX.x+vec3(0.,VERTEX.y,0.);
	POSITION=PROJECTION_MATRIX*VIEW_MATRIX*vec4(monde,1.);
}

void fragment() {
	float t=monde.y;
	float dist=length(CAMERA_POSITION_WORLD-centre);
	float demi=abs(UV.x-.5)*2.;
	float elevation=smoothstep(5.,11.,t)*(1.-smoothstep(66.,92.,t));
	float halo=pow(max(0.,1.-demi),3.);
	float coeur=pow(max(0.,1.-demi),15.);
	float devant=smoothstep(9.,42.,length(CAMERA_POSITION_WORLD.xz-centre.xz));
	float strie=.89+.11*sin(UV.x*148.+.46*sin(.15*t+TIME*.3));
	float masque=1.-smoothstep(portee*.862,portee,dist);
	float intensite=mix(.128,.543,smoothstep(45.,217.,dist))+.082*soir;
	float eclat=masque*elevation*strie*devant*intensite;
	ALBEDO=mix(vec3(.146,.643,1.),vec3(.585,.952,1.),coeur);
	ALPHA=eclat*(halo+.56*coeur);
}

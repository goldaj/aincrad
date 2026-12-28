shader_type spatial;
render_mode unshaded, cull_disabled;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float rayon=21.;
uniform float filets=8.;
varying vec3 monde;
varying vec2 p;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	p=VERTEX.xz;
}

// Une seule onde par bouche, centrée sur le point d'impact balistique.
// Au loin on conserve la teinte des cercles, sans leur crénelage.
float impact(vec2 v,float nombre,float r,float temps,float grain,float fin) {
	float pas=TAU/nombre;
	float a=(floor(atan(v.y+.00001,v.x)/pas)+.5)*pas;
	float d=length(v-vec2(cos(a),sin(a))*r);
	float onde=cos(17.2*d-temps*7.9+1.86*grain);
	float mousse=(1.-smoothstep(.055,.719,d))*(.531+.469*grain);
	float vague=(1.-smoothstep(.22,2.62,d))*(.126+.23*onde*fin);
	return mousse+vague;
}

void fragment() {
	float r=length(p);
	if (r>rayon+.09) discard;
	vec4 air=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	float t=TIME;
	float n=texture(bruit,p*.082+vec2(.02,-.018)*t).r;
	float s=texture(bruit,p*.27+vec2(n*.53-t*.035,t*.044)).r;
	float k=r/rayon;
	float fin=1.-smoothstep(.1,.55,length(fwidth(p)));
	float blanc=impact(p,filets,.43*rayon,t,n,fin)+impact(p,filets*2.,.78*rayon,t,s,fin);
	float bord=1.-smoothstep(.056,.496,rayon-r+.135*(n-.53));
	vec3 profond=mix(vec3(.021,.164,.243),vec3(.039,.402,.431),k);
	vec3 fond=profond*(.84+.24*n+.37*s);
	fond*=.68+.32*smoothstep(.15,.26,k);
	float ciel=1.-clamp(normalize(CAMERA_POSITION_WORLD-monde).y,0.,1.);
	fond=mix(fond,vec3(.293,.635,.675),ciel*ciel*(.58+.32*s));
	float reflet=.49*smoothstep(.723,.884,(n*.31+s*.69))+.21*bord;
	vec3 ecume=mix(vec3(.811,.953,1.),vec3(1.,.854,.696),soir);
	fond=mix(fond,ecume,clamp(blanc+reflet,0.,1.));
	ALBEDO=mix(fond,air.rgb,air.a);
}

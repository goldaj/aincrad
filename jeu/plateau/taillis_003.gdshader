shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://plateau/pistes_003.gdshaderinc"
uniform sampler2D relief : filter_nearest,repeat_disable;
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float limite=90.;
uniform float vent=1.;
uniform float soir=0.;
varying vec3 ton;
varying float fleur;

vec2 point(ivec2 cellule) {
	vec3 v=texelFetch(relief,cellule,0).rgb;
	return vec2(dot(v.xy,vec2(2.55,652.8)),v.z);
}

void vertex() {
	vec2 ancre=MODEL_MATRIX[3].xz;
	vec2 grille=clamp((ancre+4920.)*.1,vec2(0.),vec2(983.999));
	ivec2 q=ivec2(grille);
	vec2 d=fract(grille);
	bool haut=d.x+d.y>1.;
	vec2 a=point(haut?q+ivec2(1):q);
	vec2 b=point(q+ivec2(1,0));
	vec2 c=point(q+ivec2(0,1));
	vec2 part=haut?1.-d.yx:d;
	vec2 pied=a+(b-a)*part.x+(c-a)*part.y;
	float m=distance(vec3(ancre.x,pied.x,ancre.y),CAMERA_POSITION_WORLD);
	float alea=fract(dot(ancre,vec2(.153127,.214671)));
	float r=textureLod(bruit,ancre*.024,0.).x;
	float eclaircie=textureLod(bruit,ancre*.093,0.).x;
	float reserve=smoothstep(.86,1.66,voie(ancre))*smoothstep(1.82,2.38,pied.x);
	reserve*=pied.y*(1.-smoothstep(48.,61.,pied.x))*(1.-smoothstep(4909.,4917.,length(ancre)));
	// Les plateaux des sources sont à +29,60 m, au-dessus du masque de rive.
	if (distance(ancre,vec2(-2040.,-170.))<54.) {
		float bord=min(distance(ancre,vec2(-2065.,-165.))-5.321,distance(ancre,vec2(-2016.,-170.))-6.083);
		bord=min(bord,distance(ancre,vec2(-2035.,-204.))-4.745);
		bord=min(bord,distance(ancre,vec2(-2072.,-149.))-3.086);
		bord=min(bord,distance(ancre,vec2(-2017.,-144.))-4.279);
		reserve*=smoothstep(.64,3.8,bord)*.83;
	}
	float poids=reserve*(1.-smoothstep(.76*limite,limite,m));
	poids*=smoothstep(.28,.65,.42*r+.49*eclaircie+.47*alea);
	float couche=VERTEX.y;
	VERTEX*=poids*(.76+.568*r+.47*alea);
	VERTEX.y+=(pied.x-.022)/length(MODEL_MATRIX[1].xyz);
	float souffle=sin(TIME*1.632+ancre.x*.29+ancre.y*.414);
	VERTEX.xz+=vec2(.113,.084)*souffle*vent*poids*max(couche,0.);
	fleur=step(46.5,UV2.x);
	ton=COLOR.rgb*mix(vec3(.636,.84,1.034),vec3(1.368,1.247,.63),r);
	ton*=mix(vec3(1.),vec3(1.254,.946,.801),soir);
	ton*=.742+.591*eclaircie+.142*couche;
}

void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	n=normalize(vec3(n.x,.83+.38*n.y,n.z));
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	ALBEDO=ton;
	SPECULAR=.12;
	ROUGHNESS=.86;
	BACKLIGHT=ton*.52;
	EMISSION=ton*(.061+.223*fleur);
}

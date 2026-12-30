shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
varying vec3 monde;
varying vec3 pierre;
varying float couvert;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX,1.)).xyz;
	pierre = COLOR.rgb;
	couvert = 1.-step(.4,abs(UV2.x-29.));
}

void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 w=pow(abs(n),vec3(4.));
	w/=max(.001,w.x+w.y+w.z);
	// Même repère de roche de part et d’autre des failles, y compris
	// sur les faces tournées vers l'est et le dessous des ressauts.
	vec3 q=monde*vec3(.186,.235,.186);
	vec3 dx=dFdx(q);
	vec3 dy=dFdy(q);
	vec2 nappe=monde.xz+monde.y*vec2(.219,.556);
	float massif=texture(bruit,nappe*.0128).r;
	float veine=texture(bruit,(monde.xy+monde.z*vec2(.54,.18))*vec2(.062,.144)).r;
	float fin=texture(bruit,nappe*.93).r;
	Surface a=scan(7.,q.zy,dx.zy,dy.zy);
	Surface b=scan(7.,q.xy,dx.xy,dy.xy);
	Surface c=scan(7.,q.xz,dx.xz,dy.xz);
	Surface roche=transition(transition(b,a,w.x/max(.0001,w.x+w.z)),c,w.y);
	vec3 gravure=vec3(b.pente,0.)*w.z+vec3(0.,a.pente.yx)*w.x+vec3(c.pente.x,0.,c.pente.y)*w.y;
	// Une traînée diagonale s'interrompt dans les veines tendres.
	float h=monde.y+monde.x*.069+monde.z*.094+.575*veine+.086*fin+massif*.71;
	float lit=smoothstep(.71,.99,sin(h*3.443+veine*1.72))*smoothstep(.21,.76,massif);
	float erode=smoothstep(.277,.691,.47*massif+.33*veine+.20*fin);
	vec3 ton=mix(pierre*vec3(.79,.67,.67),pierre*vec3(1.11,1.127,1.023),erode);
	ton*=.761+1.548*dot(roche.albedo,vec3(.25,.55,.20));
	ton*=.894+.193*lit+.149*fin;
	float mousse=smoothstep(.17,.843,couvert+.78*(veine-.5)+.39*(fin-.5));
	if(mousse>0.) {
		Surface gazon=scan(12.,monde.xz*.281,dx.xz*(.281/.186),dy.xz*(.281/.186));
		vec3 tapis=mix(vec3(.091,.173,.027),vec3(.39,.502,.102),smoothstep(.235,.751,.42*massif+.39*veine+.19*fin));
		tapis*=.64+2.35*dot(gazon.albedo,vec3(.24,.51,.25));
		ton=mix(ton,tapis,mousse);
		gravure=mix(gravure,vec3(gazon.pente.x,0.,gazon.pente.y),mousse);
		roche=transition(roche,gazon,mousse);
	}
	ALBEDO=ton;
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*gravure*.495);
	ROUGHNESS=.57+.39*roche.rugosite;
	AO=.33+.67*roche.cavite;
}
